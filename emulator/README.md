# Generic 176×176 display emulator

![Synthetic test pattern](../images/emulator-demo.png)

A newly authored reproduction of the **method**, not the original application or original script. It runs C code on the host or builds Cortex-M0+ Thumb code that can run in Unicorn, collecting synthetic display row writes. The independent Python renderer provides a byte-for-byte oracle. No vendor firmware, keys, hardware connection or proprietary LCD protocol is needed.

## Architecture

```text
C renderer ──> compiler ──> host shared object OR Cortex-M0+ Thumb binary
                                    │
                              host or Unicorn
                                    │
                        176 × (22-byte pixel rows)
                                    │
                     synthetic packet validation + comparison
                                    │
                         independent Python reference
                                    │
                               PNG preview
```

- Geometry: 176×176 pixels, one bit per pixel, bit 7 first; 22 bytes/row × 176 rows = 3872 bytes.
- Model row packet: one synthetic marker, one zero-based row index, then 22 pixel bytes. 4224 total transport bytes; this is **not the RE01 or physical panel wire format**.
- Host mode uses a native C shared library and separately simulates transport in Python. ARM mode executes the same renderer plus an ARM entry routine emitting bytes to a synthetic memory-mapped port, with Unicorn capturing writes.
- All ARM model addresses are chosen by this example. Do not copy the synthetic entry code to a real flash device.

## Quick test: host, no Python dependencies

Linux or macOS with Python 3.9+ and C compiler (on macOS, install the Command Line Tools if needed):

```bash
cd emulator
python3 run.py --host
python3 -m unittest discover -s tests -v
```

Outputs `build/demo.png`. For pure Python only, use `python3 run.py --reference`. That path does not compile or execute native code.

## Native ARM Thumb emulation

Install the Arm GNU Toolchain (a release providing `arm-none-eabi-gcc` and `arm-none-eabi-objcopy`) and add it to PATH. For Linux distributions with packaged cross compilers, the package commonly named `gcc-arm-none-eabi` and its binutils can be used. Refer to the official package instructions for your OS.

```bash
cd emulator
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
arm-none-eabi-gcc --version
arm-none-eabi-objcopy --version
python3 run.py --arm
```

If tool paths differ, set ARM_CC and ARM_OBJCOPY to the appropriate executable paths. The emulation must return normally, collect and validate 176 packets, compare the modeled transport against the ARM-written RAM, and compare the result against the Python oracle. No success is printed for a failed check.

## Verification status

- Historical separate test: the original contributor successfully ran a compiled ARM Cortex-M0+ renderer, received all rows and matched the reference. Its original source files are unavailable to this snapshot.
- This recreated repository's host test and Python tests are run at packaging time; see [verification log](../evidence/archive-verification.txt).
- The ARM path requires the cross compiler and Unicorn, which may not be present in the packaging environment. Its CI workflow is provided so contributors can run it on GitHub Actions. A green host test does not imply a verified ARM test. Check the actual verification log for status.
- This model does not reproduce RE01 sleep, reset, clocks, MIP registers, LCD inversion/refresh, actual display serial signaling, buttons, RTC, BLE or vendor boot behavior. It is not a hardware SDK.

## Extend responsibly

Add independent renderer functions and small model peripherals. Introduce any measured hardware behavior only with public documentation or authorized captures and tests showing the actual format. Keep synthetic addresses and register semantics explicitly separated from hardware.
