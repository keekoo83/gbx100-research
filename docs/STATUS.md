# Status and evidence matrix

Snapshot: 2026-12-24. The research concerns one physical GBX-100 specimen plus public comparisons; absence of evidence is not evidence that a feature is impossible.

| Investigation | Status | Evidence / qualification |
|---|---|---|
| PCB family | Observed + inferred | PCB marked 3481; comparative GBD-100 paperwork and GBD-200 teardown. Exact revisions differ. |
| Main MCU | Strongly inferred | RE01-class debug architecture, comparison with RE01 1.5 MB documentation and GBD-200. Exact SKU R7F0E017D2DBN is a candidate, not legibly verified on this board. |
| BLE SoC | Inferred | Nearby IC marked 531; DA14531 identified on comparable GBD-200. |
| MCU-side debug pins | Observed | Successful DP/AP responses with the established T1/T2 wiring. |
| Reset-like test pad | Observed | F5 stimulation caused reset/time reinitialization. Electrical topology and reset domain still not fully characterized. |
| Serial boot-mode pad | Unknown | F6 is a candidate only; pulling it low did not establish a responding programming session. |
| Debug transport | Observed | DPIDR 0x5BA02477, AP0 IDR 0x74770001, AP1 IDR 0x44770002. |
| System-bus access | Failed | CPUID transfer fault; debug status indicates no established authentication. |
| Security configuration | Unknown | No authenticated session; no option-memory contents, usable credentials or proof of a particular boot policy. |
| Serial programmer | Partial | RE target family supported by RFP CLI; no target signature from specimen. |
| Firmware extraction | Not demonstrated | No stock image readback, plaintext dump or usable backup. |
| Firmware replacement | Not demonstrated | No physical write, erase or independently built firmware executed on the watch. |
| Embedded crypto | Documented for family | Optional TSIP-Lite and security facilities in RE01 family literature. Exact SKU and enabled features must be verified. |
| Display geometry | Historical test | 176×176, monochrome model; row transport and physical electrical behavior not validated. |
| Native ARM test | Historical test | Cortex-M0+ code executed in emulator. 1,079-byte program; 176/176 rows and 3,872-byte framebuffer matched reference. |
| Toolchain assets | Observed | Device descriptions, register maps and flashloaders present in supplied installation files. No TSIP-Lite driver source confirmed. |
| Hardware manual | Missing | RE01 1.5 MB User's Manual: Hardware, particularly flash-memory chapter. |

## Important distinctions

1. **Transport vs access:** receiving a debug ID proves communication, not authorization or readable flash.
2. **Debug authentication vs encryption:** a denied debug memory transfer says nothing conclusive about how an OTA package is encrypted, signed, or stored in flash.
3. **CPU emulation vs board emulation:** the emulator proves code execution and a modeled display path. It does not model production boot ROM, power modes, RTC, BLE, physical display signaling, nor vendor firmware.
4. **Similar boards vs identical boards:** a common PCB marking is valuable evidence, not proof of identical population, firmware, option bytes, or accessible pads.
5. **A timeout is ambiguous:** serial wiring, power stability, wrong mode, device settings, and tool compatibility all remain possible explanations.

## Present blocker

A reliable, supported way to identify/program the original hardware without destroying an irrecoverable stock image has not been established. The exact SKU, serial-mode signal and documented recovery constraints are the priority. More application UI work does not resolve that blocker.
