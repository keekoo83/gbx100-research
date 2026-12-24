# Electrical measurements

Historical readings transcribed from the experiment notes (not a calibrated instrument record). Measurements were made at different times and configurations using an inexpensive multimeter, a running battery-powered watch, and board ground. Do not average them into an alleged guaranteed logic voltage. Battery condition and contact pressure changed during the tests.

| Observation | Value | Context |
|---|---:|---|
| Early supply reading | ~3.0 V | Battery polarity verified; battery carrier separated for access. |
| Early powered pad readings | 2.95–2.97 V | Approximate readings near supply. |
| F5, F6 | ~2.95–2.96 V each | Earlier powered tests. |
| Battery positive | 2.99 V | Earlier reference reading. |
| Later battery against board ground | 2.81 V | Not necessarily simultaneous battery-negative measurement. |
| F5 against board ground | 2.79 V | Later reading. |
| F6 against board ground | 2.74 V | Later reading. |
| F6 loaded by 1 MΩ to ground | 2.66 V | Weak loading test; not enough to identify function or internal pull resistor geometry. |
| F6 with 10 kΩ loading | 0.0 V indicated | Historical result; mode never verified. |
| F1/F4 | 0.0 V | Running watch. |
| F2/F3 | ~0.077 V | Running watch. |
| F5 loaded test | ~0.23 V | Reset-like symptom noted. |
| Supply when F5 stimulated | ~2.6–2.7 V | Later baseline ~2.8 V. |
| Supply immediately on release | ~2.5 V, returning ~2.8 V | Later test, normal firmware restarted. |
| USB/UART logic output | ~3.2 V | TX/TXD observations independent of watch. |
| ESP32 test divider output | ~2.62 V | Isolated test of divider; nominal expected ~2.72 V. |

No high-speed waveform capture was made with an oscilloscope or calibrated logic analyzer. Static meter readings cannot prove valid clock edges, signal integrity, pull resistance, reset timing or UART direction.

## Physical bench concerns

The stock battery was powered separately from the USB adapters, with a shared board-ground reference. Temporary contacts and solder joints were delicate. Clips supported the assembly, but contact pressure may have changed readings. The supply sag during a reset-like event makes observed behavior ambiguous. Never connect competing supply rails, parallel cells, or 5 V logic to unknown low-voltage circuitry. Avoid further heating or mechanical stress on weakened pads; use proper fixtures and verified level-compatible probes before additional experiments.
