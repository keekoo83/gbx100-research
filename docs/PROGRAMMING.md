# Programming and security research

## Renesas documentation

The provided PDF filename ended in 0100 but the cover identifies **R01DS0363EJ0110, Rev. 1.10, 29 May 2020**, 151 body pages. Use printed page numbers (not necessarily viewer page counters). See [source links](../references/SOURCES.md).

| Location | Relevant facts / scope |
|---|---|
| Overview, pp. 1–13 | RE01 1.5 MB family: Cortex-M0+, up to 64 MHz, 256 KB SRAM, MIP controller, low-power modes and variant-dependent security functions. |
| Table 1.7, pp. 36–37 | In the candidate package, SWD and SCI9 functions share pin locations. Exact board-to-BGA mapping has not been directly traced. |
| §2.4, p.46 | System-bus debug access can be unavailable in certain low-power states. |
| §2.5.6.2, p.55 | MCU status has authentication, sleep and CPU clock-state indicators. |
| §2.7.2.4, pp.59–60 | Debug policy depends on option settings; documentation includes conditional destructive recovery. Do not assume it applies to the specimen. |
| §3.2–3.3, pp.61–62 | Serial, normal and debug startup modes; device mode sampling at reset release. |
| §6.3.3, pp.90–91 | Reset timing is mode-dependent, not a single universal pulse duration. |
| Separate User's Manual: Hardware, chapter 57 | Needed for supported flash/boot protocol, protection and recovery behavior. Not in the acquired datasheet. |

## Three paths considered

| Path | Present assessment |
|---|---|
| Vendor-supported service or authorized development/programming | Preferred first. Verify exact device, documented operation and recovery options before any change. |
| Develop an independent firmware | Application code is feasible on Cortex-M0+ and in emulation; physical installation, hardware initialization and power management remain unproven. |
| Modify an existing vendor firmware | Not demonstrated: no legitimate accessible image or verified signing/update process. No production secrets or private firmware are included. |

The full erase mechanism described by the datasheet is destructive and depends on existing configuration. Its applicability to a retail device was not verified. Do not test erasure in the absence of an authorized, documented recovery plan and acceptance of permanent data/device loss. The project does not publish an unlocking or mass-erasure recipe.

## Read-only debug observations

See [historical log](../evidence/console-excerpts.txt). The probe enumerated before target communication was established. Earlier hand-built ESP32 probe returned invalid ACKs; a synthetic ESP32 peer passed at two nominal clock rates. Later wireless CMSIS-DAP transport yielded target IDs. Connection timing around an external reset mattered in the observed setup; the exact reason was not isolated.

| Item | Result | Meaning |
|---|---|---|
| DPIDR | 0x5BA02477 | A responding debug port. Not an MCU part number. |
| AP0 IDR | 0x74770001 | System-bus access port identified. |
| AP1 IDR | 0x44770002 | Peripheral access port identified. |
| CPUID read via AP0 | Transfer fault | No successful system access; condition may include low-power state. |
| MCU status via AP1 | 0x00000002 | Interpreted using the matching RE01 family register definition: authentication not established, CPU sleep asserted, clock-stop flag clear. This was one snapshot. |
| AP0 CSW | 0x43000012 | Debug-status bit clear under the documented RE01 interpretation. This supports the current access limitation. |

No password guesses, key extraction, option-memory changes, unlock, write, or erase are recorded in the shared experiment set.

## Serial programming

The Mac ARM64 RFP CLI (reported CLI V1.18.0, module/package V3.25.00) listed RE, the connected FTDI device, and a 2-wire UART interface. Read-signature attempts ended in E3000105 (no response). A UART loopback passed; an ESP32 passive monitor saw outgoing transitions near the watch interface. No target response was observed. Mode selection and physical net assignment are not fully established. This result cannot distinguish a security policy from unsuccessful boot entry or an electrical problem.

## Toolchain research

IAR Embedded Workbench for Arm 10.10.2 device support includes RE01/RE01B device files, debug descriptions, SVD, C headers, and MCU/QSPI flashloader assets. The inspected internal-flash loader is an ARM executable intended for a supported debugger context, not evidence that a locked system can be programmed.

An RE-family-specific crypto driver and full hardware manual remain missing. An RX-family TSIP-Lite implementation or an RA-family security driver may provide architectural context, but neither establishes compatible RE01 register access, integration, or device-specific policy. Trusted Firmware-M is likewise not equivalent to a TSIP driver.

Vendor support reported the RE family is retired and recommended RA devices for new designs. That correspondence is summarized, not reproduced. See [inventory](../references/vendor-files.csv).
