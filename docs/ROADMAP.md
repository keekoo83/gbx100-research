# Roadmap and contribution priorities

1. **Improve provenance first.** Obtain permissions for original photographs and add redacted copies with orientation, model/module, PCB marking, date, and scale. independently confirm MCU and BLE variant.
2. **Find the hardware manual.** Locate the RE01 1.5 MB hardware user manual and exact revision, especially flash, startup, reset, low-power and MIP chapters. Link publicly distributable source material with a checksum; do not post restricted installation contents.
3. **Create reproducible register/pin references.** Compare public SVD and datasheet against real hardware without exposing production secrets. Document contradictions explicitly.
4. **Validate the electrical setup on an unrestricted board.** Use stable power, level-compatible probe, logic analyzer/scope capture, and a known reference MCU. Document relevant signals, sampling rate and test conditions. Avoid risking a device with already weakened pads.
5. **Establish supported firmware development/recovery.** Ask vendors or service providers about documented development, service and recovery options for the exact part, and verify on appropriate reference hardware. Before any destructive action, establish a recovery plan, valid backup availability, and the owner's explicit acceptance of risk. Do not infer accessibility from the presence of a flashloader.
6. **Expand the emulator independently.** Add clearly modeled RTC, button events, framebuffer/display transport and peripheral abstractions. Prefer clean-room, documented implementations. Keep synthetic and captured hardware behavior separately labeled; use regression tests.
7. **Hardware validation.** Only after a supported programming/development path is established: document the minimal independently authored program, power budget, physical panel timing and repeatable recovery on suitable test hardware. No claim of production watch compatibility until observed.

## Specific open issues

- What exact MCU SKU and silicon revision are on the specimen?
- Which board signal corresponds to the documented mode input? F6 remains unconfirmed.
- Is the failed serial communication due to mode, electrical compatibility, policy, or another cause?
- Which low-power state was active during the debugger status snapshot?
- What exact MLCD panel/controller and transfer format are in this board revision?
- Which public firmware-development documentation survives for RE01?
- Can the exact original demo and historical photos be added following privacy/license review?

Please open a separate issue for each testable claim, include evidence, and avoid treating hypotheses as confirmed pin assignments.
