# DFT-PD16 v3.0.0 Release Notes

Version 3 extends the project from scan/MBIST/JTAG + backend into advanced chip-test and signoff architecture.

## Added

- EXTEST and SAMPLE/PRELOAD boundary scan through the TAP
- 16-bit boundary scan register and chip-level pad demo wrapper
- one-spare-row BISR controller and address remapper
- IEEE-1687-inspired SIB/IJTAG demonstrator
- 4-to-16 scan decompression / 16-to-4 compaction demonstrator
- at-speed two-capture OCC control-intent sequencer
- low-power DFT strategy and UPF skeleton
- hierarchical physical-design partition plan
- spare-cell ECO strategy
- antenna / metal-fill release methodology
- package pin map and BSDL-style review stub generator
- expanded signoff scorecard and release dashboard
- structural SystemVerilog CI sanity checker
- project SHA-256 manifest generator

## Verified here

Tool-independent Python/reference checks, repository integrity checks, BSDL review-stub generation and structural HDL checks pass. The release gate remains INCOMPLETE because no commercial synthesis, DFT insertion, ATPG, P&R, STA or foundry signoff run has been executed in this environment.

## Not claimed

No fabricated ATPG coverage, timing, PPA, IR/EM, DRC/LVS, antenna, density/fill or GDS/OASIS result is included.
