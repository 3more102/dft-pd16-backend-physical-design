# Project Status — v4.0.0

## Verified in the current tool-independent environment

- Python ALU/core reference tests: PASS
- LFSR/MISR reference checks: PASS
- MBIST March-model fault detection: PASS
- BISR logical-row to physical-spare-row mapping: PASS
- BISR detect → allocate spare → remap → second-pass verification: PASS
- BISR fuse-shadow parity model: PASS
- Boundary-scan capture/shift/update reference test: PASS
- IEEE-1500-inspired WIR/WBR serial reference model: PASS
- Four-chain physical scan planner example: PASS; equal 4/4/4/4 cell distribution
- Scan-domain crossing checker example: PASS; 8 crossings, 0 missing-lockup violations
- Normalized fault-grading reference test: PASS
- Project-local BISR repair packet/parity test: PASS
- Timing/SI ECO plan generator: PASS
- BSDL-style package review stub generator: PASS
- Repository integrity audit: PASS
- Structural SystemVerilog sanity check: PASS; not an HDL compile
- Signoff scorecard/dashboard generators: PASS; current release state intentionally INCOMPLETE
- SHA-256 handoff manifest generator: PASS

## RTL/collateral added in v4 but still requiring HDL/EDA qualification

- integrated redundant SRAM + BISR controller path
- scan lockup latch and cross-domain bridge demonstrators
- IEEE-1500-inspired wrapper RTL
- fuse-shadow RTL
- physical scan-planning and lockup normalization workflow
- SI/crosstalk and useful-skew closure methodology

## Requires an external EDA/PDK environment

- HDL compile and simulation regression
- Design Compiler synthesis
- TestMAX/DFT Compiler scan insertion and DFT DRC
- ATPG/fault simulation and actual measured coverage
- clock-domain scan stitching and characterized lockup-cell validation
- core-wrapper DFT qualification
- Formality equivalence
- ICC2 placement, scan reorder, CTS, routing and ECO
- PrimeTime MCMM STA and SI/noise analysis
- extracted power, IR-drop and EM
- low-power/UPF implementation checks
- foundry antenna, fill/density, ERC, DRC and LVS
- actual eFuse/OTP redundancy programming and readback
- final GDS/OASIS release

No unexecuted item is represented as a measured pass.
