# Bench equipment and setup history

![Logical bench arrangement](../images/bench-overview.svg)

## Equipment reported

- Original ESP32 Dev Module (ESP32-D0WD-V3 rev. 3.1, 4 MB SPI flash, 40 MHz crystal, CP2102 USB bridge).
- A second ESP32 for synthetic peer / isolated validation.
- FT232R USB UART adapter with a selectable supply jumper; logic level checked separately.
- Series resistors, divider resistors, breadboard, low-cost multimeter, temporary mechanical support.
- Original coin-cell supply used independently; the PC supplies USB devices only.
- Mac host, Arduino IDE, ESP-IDF, Python virtual environment, pyOCD, Renesas Flash Programmer CLI.
- IAR and e² studio installation searches on Windows.

## Setup principles

The diagram is a logical system overview, not a wiring prescription or a verified pinout. Before wiring a real target, consult official probe specifications, verify ground and each signal's voltage range and direction, compare board revision, and use appropriate bidirectional level translation for SWD. A simple divider can compromise bidirectional signals and edge timing. Protect the original device and use a known test board for probe validation.

Do not trust a voltage-selector jumper as proof of I/O levels. Do not supply the watch from any UART or debugger supply pin. No simultaneous SWD and SCI sessions on the shared pins. Do not use continuity measurements on a powered PCB.

## Transport software notes

Open-source wireless DAP project: [windowsair/wireless-esp8266-dap](https://github.com/windowsair/wireless-esp8266-dap). Use its instructions for the particular ESP32 build and supported ESP-IDF version; the original checkout revision was not captured. Recursive cloning or submodule initialization is important (a missing corsacOTA include prevented an earlier build). Configure Wi-Fi only locally, restrict network exposure, and use the project's actual pin definitions. Never publish credentials, MAC addresses or local serial port IDs.

Typical tools-only validation is to build the probe, enumerate the probe without the watch, and check communication with a known unrestricted development board before attempting any device-specific diagnostic. The historical target-side ID results are recorded in [the evidence log](../evidence/console-excerpts.txt), not a procedure to gain protected access.

The earlier custom ESP32 probe was useful as a controlled test, but repeated timeouts on the watch made the upstream CMSIS-DAP implementation preferable. The original custom sketch and synthetic-peer sketch are not present in the archive; no claim that they can be rebuilt byte-for-byte.
