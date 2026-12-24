# Experiment history

Chronological reconstruction from retained user-reported output and observations; exact dates and original source files are unavailable for many steps. It is not a verbatim lab notebook. Values and failures are retained to avoid duplicating unproductive work.

| ID | Stage | Result and lesson |
|---|---|---|
| E01 | Cortex-M0+ host emulation | Compiled native ARM code executed successfully. The proof was host-only, not an installed watch firmware. |
| E02 | Synthetic MIP renderer | Compiled program reported 1,079 bytes, 176/176 rows, 3,872-byte exact framebuffer comparison. Original application-specific input and output removed. |
| E03 | SDK hunt | e² studio and Windows installation searches did not locate the needed RE-specific security driver. Vendor correspondence reported RE discontinued and documentation unavailable. |
| E04 | IAR device-support discovery | RE01 SVD, headers, debug descriptions, memory maps, environment files and executable flashloaders located. See inventory; driver source still missing. |
| E05 | Board identification | Physical PCB marking 3481; comparison with public GBD-200 and GBD-100 board photos. Wrong GST-B400 photo excluded. Main MCU identification remains inferred. |
| E06 | Battery/pad measurements | Normal watch function with battery extended temporarily; ~3 V initially, later ~2.8 V. Reset-associated sag makes supply continuity uncertain. |
| E07 | ESP32 probe bench test | GPIO input release and low tests passed while isolated. Repeated target attempts ACK 0x7. Sense inputs showed high; this did not prove successful SWD. |
| E08 | Second ESP32 synthetic peer | Correct modeled request; fake ID 0x1A2B3C4D and valid parity at nominal 10 and 100 kHz. First unarmed attempts failed as expected; synthetic success not target evidence. |
| E09 | Additional probe entry variants | All attempted target reads still ACK 0x7. No evidence that a mode sequence solved the problem. |
| E10 | UART loopback | FT232R echoed neutral test payload. No target attached. |
| E11 | Wireless CMSIS-DAP | ESP32 upstream build initially failed due to missing corsacOTA include; later probe enumerated via pyOCD/network. |
| E12 | SWD target IDs | Debug port and two access ports responded during reset-associated testing. Transport established. AP0 CPU memory transfer faulted; AP1 status accessible. |
| E13 | RFP CLI | Mac arm64 executable started and listed RE, FTDI and UART. Signature reads all E3000105. |
| E14 | F5/F6 observation | F5 reset-like behavior; F6 high and weak-loading measurement. Mode candidate low during historical reset test, but watch returned to normal display; no serial reply. No definitive mode identification. |
| E15 | Passive UART edge monitor | Standalone outgoing FTDI signal saw 200 counted transitions. Target-side observation saw outgoing activity but no watch-originated response. Junction observation did not establish actual MCU reception. |
| E16 | Datasheet review | Rev.1.10 confirmed despite filename; debugging, serial boot, conditional recovery policy and reset timing documented. Separate flash hardware chapter unavailable. |
| E17 | Public archive | New generic host/ARM display demo, documents, diagrams, source index and normalized evidence. Not a new target hardware experiment. |

## Reported negative results retained

- No reliable response from original hand-built SWD probe on target, even though its synthetic peer was functional.
- No successful AP0 core-memory access.
- No responding UART boot signature.
- F6 not confirmed as mode select.
- No verified TSIP-Lite driver or full RE01 hardware manual.
- No confirmed stock firmware readback, safe erase, firmware write or physical execution of custom code.

See [console excerpts](console-excerpts.txt) for exact reported values with personal details removed.
