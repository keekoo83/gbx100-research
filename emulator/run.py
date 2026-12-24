#!/usr/bin/env python3
"""Independent generic geometry renderer: host C and optional emulated Thumb C.
No device connection, real MMIO, protected content, or firmware flashing.
"""
import argparse
import ctypes
import os
from pathlib import Path
import shutil
import struct
import subprocess
import sys
import zlib

ROOT = Path(__file__).resolve().parent
W = H = 176
STRIDE = W // 8
FRAME_BYTES = STRIDE * H
PACKET_BYTES = 2 + STRIDE
CODE = 0x10000
RAM = 0x20000000
PORT = 0x40000000
RETURN = 0x1F000

def reference():
    frame = bytearray(FRAME_BYTES)
    for y in range(H):
        for x in range(W):
            border = x in (3, 172) or y in (3, 172)
            bands = 12 <= y < 28 and 12 <= x < 164 and (x - 12) // 19 % 2 == 0
            grid = 16 <= x < 160 and 38 <= y < 134 and ((x-16)//12 + (y-38)//12) % 2 == 0
            ruler = 146 <= y < 164 and 16 <= x < 160 and ((x-16)%12 < 2 or y == 162)
            if border or bands or grid or ruler:
                frame[y*STRIDE + x//8] |= 128 >> (x % 8)
    return bytes(frame)

def check_rows(stream):
    if len(stream) != H * PACKET_BYTES:
        raise ValueError(f"Expected {H * PACKET_BYTES} transport bytes; got {len(stream)}")
    output = bytearray()
    for y in range(H):
        start = y * PACKET_BYTES
        packet = stream[start:start+PACKET_BYTES]
        if packet[0] != 0xA5 or packet[1] != y:
            raise ValueError(f"Invalid packet marker or order at row {y}")
        output.extend(packet[2:])
    return bytes(output)

def model_stream(frame):
    if len(frame) != FRAME_BYTES:
        raise ValueError("Wrong framebuffer size")
    return b"".join(bytes((0xA5, y)) + frame[y*STRIDE:(y+1)*STRIDE] for y in range(H))

def write_png(path, frame, scale=4):
    if len(frame) != FRAME_BYTES:
        raise ValueError("Wrong framebuffer size")
    if not isinstance(scale, int) or scale < 1:
        raise ValueError("Scale must be a positive integer")
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag+data) & 0xFFFFFFFF)
    rows = bytearray()
    for y in range(H):
        pixels = bytes(238 if frame[y*STRIDE+x//8] & (128 >> (x%8)) else 16 for x in range(W))
        line = b"\0" + b"".join(bytes((p,))*scale for p in pixels)
        rows.extend(line*scale)
    ihdr = struct.pack(">IIBBBBB", W*scale, H*scale, 8, 0, 0, 0, 0)
    Path(path).write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) +
                           chunk(b"IDAT", zlib.compress(bytes(rows))) + chunk(b"IEND", b""))

def require(name):
    if not shutil.which(name):
        raise RuntimeError(f"Required executable not found: {name}")
    return name

def compile_host(build):
    cc = require(os.environ.get("CC", "cc"))
    lib = build / ("render.dylib" if sys.platform == "darwin" else "render.so")
    linkflag = "-dynamiclib" if sys.platform == "darwin" else "-shared"
    subprocess.run([cc, "-std=c99", "-O2", "-Wall", "-Wextra", "-Werror", "-fPIC",
                    linkflag, str(ROOT/"src/render.c"), "-o", str(lib)], check=True)
    module = ctypes.CDLL(str(lib))
    module.render.argtypes = [ctypes.POINTER(ctypes.c_uint8)]
    module.render.restype = None
    data = (ctypes.c_uint8 * FRAME_BYTES)()
    module.render(data)
    return bytes(data)

def execute_arm(build):
    try:
        from unicorn import Uc, UC_ARCH_ARM, UC_MODE_THUMB, UC_HOOK_MEM_WRITE
        from unicorn.arm_const import UC_ARM_REG_R0, UC_ARM_REG_SP, UC_ARM_REG_LR, UC_ARM_REG_PC
    except ImportError as e:
        raise RuntimeError("Install Python requirements first: python3 -m pip install -r requirements.txt") from e
    cc = require(os.environ.get("ARM_CC", "arm-none-eabi-gcc"))
    objcopy = require(os.environ.get("ARM_OBJCOPY", "arm-none-eabi-objcopy"))
    elf, raw = build/"demo.elf", build/"demo.bin"
    subprocess.run([cc, "-mcpu=cortex-m0plus", "-mthumb", "-Os", "-ffreestanding",
                    "-fno-builtin", "-fno-unwind-tables", "-fno-asynchronous-unwind-tables",
                    "-nostdlib", "-Wall", "-Wextra", "-Werror", "-Wl,--build-id=none",
                    "-T", str(ROOT/"src/link.ld"), str(ROOT/"src/entry.c"),
                    str(ROOT/"src/render.c"), "-lgcc", "-o", str(elf)], check=True)
    subprocess.run([objcopy, "-O", "binary", str(elf), str(raw)], check=True)
    code = raw.read_bytes()
    if not 0 < len(code) < RETURN-CODE:
        raise ValueError("Invalid program size")
    uc = Uc(UC_ARCH_ARM, UC_MODE_THUMB)
    uc.mem_map(CODE, 0x10000)
    uc.mem_write(CODE, code)
    uc.mem_map(RAM, 0x10000)
    uc.mem_map(PORT, 0x1000)
    uc.reg_write(UC_ARM_REG_R0, RAM)
    uc.reg_write(UC_ARM_REG_SP, RAM + 0xFFF8)
    uc.reg_write(UC_ARM_REG_LR, RETURN | 1)
    stream = bytearray()
    def capture(uc, access, address, size, value, user_data):
        if address != PORT or size != 1 or len(stream) >= H*PACKET_BYTES:
            uc.emu_stop()
            return
        stream.append(value & 255)
    uc.hook_add(UC_HOOK_MEM_WRITE, capture, begin=PORT, end=PORT+0xFFF)
    uc.emu_start(CODE | 1, RETURN, count=10_000_000)
    if uc.reg_read(UC_ARM_REG_PC) != RETURN:
        raise RuntimeError("ARM program did not return normally")
    frame = bytes(uc.mem_read(RAM, FRAME_BYTES))
    if frame != check_rows(bytes(stream)):
        raise ValueError("ARM framebuffer/transport mismatch")
    print(f"ARM program: {len(code)} bytes; synthetic transport: {len(stream)} bytes")
    return frame

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--host", action="store_true", help="Compile and execute C using native host compiler")
    mode.add_argument("--arm", action="store_true", help="Compile Cortex-M0+ Thumb and run in Unicorn")
    mode.add_argument("--reference", action="store_true", help="Pure Python reference only; not native code execution")
    parser.add_argument("--output", type=Path, default=ROOT/"build/demo.png")
    args = parser.parse_args()
    build = ROOT/"build"
    build.mkdir(exist_ok=True)
    expected = reference()
    if args.host:
        actual = compile_host(build)
        print("Native HOST C renderer returned (not ARM).")
        # Host-only path tests Python synthetic packet generation, not ARM MMIO.
        actual = check_rows(model_stream(actual))
    elif args.arm:
        actual = execute_arm(build)
        print("Emulated ARM Thumb renderer returned.")
    else:
        actual = check_rows(model_stream(expected))
        print("Pure Python reference only.")
    if actual != expected:
        raise ValueError("Framebuffer differs from independent reference")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    write_png(args.output, actual)
    print(f"Synthetic rows: {H}/{H}; framebuffer: {len(actual)} bytes; exact match")
    print("SUCCESS:", args.output)

if __name__ == "__main__":
    main()
