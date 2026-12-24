# Board and component identification

## Scope and comparison

| Watch | Operating-guide module | PCB / architecture evidence |
|---|---:|---|
| GBX-100 | 3482 | Research specimen marked 3481; compliance leaflet references CW3481. |
| GBD-100 | 3481 | Public internal photograph labelled GBD-100_CW3481; closely matches specimen layout. |
| GBD-200 | 3506 | BitKevin's specimen: PCB marked 3481, RE01 plus DA14531. |
| GBD-H1000 | 3475 | Community report of RE01; not independently established here. |
| GBD-H2000 | 3515 | Community report of multiple processor/firmware resources; not independently established here. |
| DW-H5600 | 3516 | Community report of Nordic/STM-related resources; not independently established here. |

Do not extrapolate the CW3481 mapping to another family without checking the actual board. The GST-B400/CW5657 regulatory photos are **not** CW3481 and were rejected during comparison.

### Specimen features visible in historical photographs

- Round blue-green PCB and orange display flex with white connector.
- Large central square IC, an adjacent metal-can resonator, a smaller IC marked 531 near the RF antenna.
- Battery-side board marking 3481, separate manufacturing marking and gold test/service pads.
- Groups of smaller pads at MCU-side and battery-side edges.
- Thin display flex and fragile pads; white battery carrier and spring contacts.

The public GBD-100 image shows comparable routing, display connector, antenna and test-pad grouping. It does not reveal the buried MCU ball routes or prove every net is shared.

## Component candidates

| Component | Evidence |
|---|---|
| Main microcontroller | Renesas RE01, 1.5 MB class is the leading identification. R7F0E017D2DBN is a candidate from comparable teardown/device documentation. Photograph of specimen did not provide a confidently readable complete marking. |
| BLE | DA14531 candidate (531 top mark and independent GBD-200 identification). |
| Display | Monochrome MIP family. Historical software used 176×176 as the model; physical controller variant and command protocol still need verification. |
| Other ICs | Markings such as 33103/R64X and A421L recorded visually; functional identity not established. Do not assign part numbers from partial marks alone. |

## Pad label provenance

T1/T2/F1–F6/B6 are community labels, **not silkscreen designators or MCU ball labels**. The labels only transfer after confirming board orientation, pad arrangement and measurements against [BitKevin's map](https://github.com/bitkevin/gbd-200-pcb). The public comparison uses display connector and resonator landmarks. See [pad inventory](pads.csv) and [photo index](../images/README.md). No guessed physical positions have been drawn over missing photographs.
