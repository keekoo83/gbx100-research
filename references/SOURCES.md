# Source register

Reference snapshot 2026-12-24. URLs are pointers, not bundled copies. Page citations elsewhere refer to printed body pages. Linked repositories may change; a commit hash was not captured in the original experiment. Report updated evidence with a pinned commit where possible.

| ID | Source | Purpose / provenance |
|---|---|---|
| S01 | [RE01 1.5 MB datasheet, distributor copy](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/7559/r01ds0363ej0100re011500kb.pdf) | R01DS0363EJ0110 Rev.1.10, 29 May 2020; filename can misleadingly end 0100. Local copy directly inspected. |
| S02 | [Renesas official website](https://www.renesas.com/) | Search for RE01 1.5 MB User's Manual: Hardware, flash chapter; manual not acquired. |
| S03 | [GBD-200 PCB project](https://github.com/bitkevin/gbd-200-pcb) | Independent hardware research, 3481 marking, component and test-pad comparison; inspected public README. |
| S04 | [GBD-200 measurements](https://github.com/bitkevin/gbd-200-pcb/blob/main/measurements.md), [pad list](https://github.com/bitkevin/gbd-200-pcb/blob/main/pads.csv), [component notes](https://github.com/bitkevin/gbd-200-pcb/blob/main/components.md) | Detailed external records; compare before transferring labels to other watches. |
| S05 | [gshok-public](https://github.com/gatman45/gshok-public) | Community link supplied in discussion; repo contents could not be independently retrieved for this release. |
| S06 | [FCC ID BBQS0KW exhibits](https://fccid.io/BBQS0KW) | Public regulatory record: internal photos, reference for GBD-100/CW3481 comparison. |
| S07 | [Casio GBX-100 guide 3482](https://support.casio.com/global/en/wat/manual/3482_en/), [GBD-100 guide 3481](https://support.casio.com/global/en/wat/manual/3481_en/), [GBD-200 guide 3506](https://support.casio.com/global/en/wat/manual/3506_en/) | Model/module identity; guide number can differ from PCB print. |
| S08 | [Renesas Flash Programmer](https://www.renesas.com/en/software-tool/renesas-flash-programmer-programming-gui) and [error guide](https://www.renesas.com/rfp-error-guide#no-response) | Official programming tool and no-response explanation. Local CLI docs identified in inventory. |
| S09 | [IAR Embedded Workbench for Arm](https://www.iar.com/embedded-development-tools/iar-embedded-workbench-for-arm) | RE01 device-support files inspected from user installation; no vendor files republished. |
| S10 | [wireless-esp8266-dap](https://github.com/windowsair/wireless-esp8266-dap), [corsacOTA](https://github.com/windowsair/corsacOTA), [elaphureLink](https://github.com/windowsair/elaphureLink) | ESP32 wireless probe upstream dependencies. Follow upstream for supported board/SDK/config. |
| S11 | [pyOCD](https://pyocd.io/), [ESP-IDF](https://docs.espressif.com/projects/esp-idf/en/latest/esp32/), [esptool](https://docs.espressif.com/projects/esptool/en/latest/esp32/) | Diagnostic and ESP development tooling. |
| S12 | [Arm GNU Toolchain](https://developer.arm.com/downloads/-/arm-gnu-toolchain-downloads), [Unicorn](https://www.unicorn-engine.org/), [Unicorn source](https://github.com/unicorn-engine/unicorn) | New generic Cortex-M0+ execution example dependencies. |
| S13 | [Arm documentation](https://developer.arm.com/documentation) | ARMv6-M DDI0419, Cortex-M0+ DDI0484, CoreSight architecture and debug architecture references listed in Renesas datasheet. |
| S14 | [Renesas DA14531](https://www.renesas.com/en/products/da14531) | BLE component candidate; use official documentation to confirm markings and variant. |
| S15 | [Casio worldwide Bluetooth compliance](https://world.casio.com/ce/BLE/) | Compliance link printed on specimen leaflet; leaflet named CW3481 in Mexico/Argentina sections. |

Historical user-generated photographs and consoles are primary observations recounted in [evidence](../evidence/EXPERIMENTS.md). The user-supplied community Reddit discussion was treated as a lead, not proof of MCU or firmware lineage. The source URL for that post was not supplied. Its personal handle and unsupported diagrams are not reproduced.

## File provenance checklist

[Vendor files](vendor-files.csv) records the exact locally supplied files and checksums; it is not a download manifest. Local installation assets are not necessarily freely redistributable. To reproduce analysis, legally obtain the correct versions from the source; compare hashes if identical files are available. Some exact older releases may no longer be publicly offered. The RE01 hardware manual and crypto driver were not among the files.
