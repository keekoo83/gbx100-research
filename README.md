# GBX-100 / CW3481 hardware and firmware research

Independent, community-oriented research into Casio's MIP-display watches, with an emphasis on the CW3481 PCB family, Renesas RE01 microcontrollers, reproducible emulation, and supported firmware development on owned hardware.

**Research snapshot: 24 December 2026.** This is a working notebook, not a finished replacement firmware, flashing tool, or official Casio/Renesas project.

![Neutral monochrome display demonstration](images/emulator-demo.png)

## Start here

| Topic | Where to go |
|---|---|
| Results, limitations, and next milestone | [Research status](docs/STATUS.md) |
| Board identification and component candidates | [Hardware overview](hardware/BOARD.md) |
| Observed pad functions and measurements | [Pad inventory](hardware/pads.csv), [measurements](hardware/MEASUREMENTS.md) |
| Bench setup and diagnostics history | [Bench notes](hardware/BENCH.md), [experiment chronology](evidence/EXPERIMENTS.md) |
| SWD, serial programmer and security findings | [Programming research](docs/PROGRAMMING.md) |
| Host/native ARM emulation and synthetic 176×176 display | [Emulator](emulator/README.md) |
| Reviewed vendor material and public project links | [Sources](references/SOURCES.md), [local file inventory](references/vendor-files.csv) |
| Photos and diagrams | [Image index](images/README.md) |
| Open questions and contribution workflow | [Roadmap](docs/ROADMAP.md), [CONTRIBUTING.md](CONTRIBUTING.md) |

## What has been established

- A GBX-100 specimen has a PCB marking of **3481** and a visually very close layout to the GBD-100 CW3481 regulatory board image. Independent GBD-200 PCB research also identifies a 3481-marked board.
- A low-cost ESP32-based wireless CMSIS-DAP probe returned a genuine SWD debug-port ID and two access-port IDs on the specimen. This is stronger evidence than passive voltage readings alone.
- The observed status and failed system-bus access are consistent with a protected debug interface; complete CPU/flash access has not been demonstrated.
- An FT232R USB/UART adapter passed loopback, and transmit activity from Renesas Flash Programmer reached the monitored bench junction. A reply from the watch and a verified serial boot mode have not been obtained.
- A prior host-based experiment executed compiled Cortex-M0+ instructions and independently checked a 176×176 one-bit framebuffer (3,872 bytes; all 176 rows). This release provides a newly written, generic reproducible demonstration of that approach, not the original script.
- A number of RE01 device descriptors, register definitions and IAR flashloader files were located. Their availability alone does not establish access to a protected target.

## Evidence labels

**Observed:** reported measurements, photographs or console results from the specimen.  
**Documented:** stated in a cited public or vendor document, not necessarily proven for this specimen.  
**Inferred:** consistent with observations and comparison, needs independent confirmation.  
**Unknown:** not yet established.  
**Recreated:** newly authored code or diagram; not an original historical file.

## Boundaries

Research only on hardware you own or have permission to test. No production firmware, credentials, signing keys, protected memory dumps, confidential documents, destructive operations, or device-specific unlocking procedure is distributed here. Preserve original firmware and hardware where possible. Do not treat the synthetic display model as a verified electrical driver. A functioning debugger connection does not prove a safe programming path.

## Credits and independence

Thanks to [BitKevin's GBD-200 PCB investigation](https://github.com/bitkevin/gbd-200-pcb), the community's [gshok-public](https://github.com/gatman45/gshok-public) project (link supplied by a contributor; content not independently retrieved for this snapshot), and [windowsair's wireless DAP](https://github.com/windowsair/wireless-esp8266-dap). Vendor names are used for identification only. No affiliation or endorsement is implied. Third-party materials remain under their respective terms; see [NOTICES](NOTICES.md).

## Quick start (no hardware)

```bash
cd emulator
python3 run.py --host
python3 -m unittest discover -s tests -v
```

For ARM execution, install the ARM GNU toolchain and Python requirements, then follow [the emulator guide](emulator/README.md).
