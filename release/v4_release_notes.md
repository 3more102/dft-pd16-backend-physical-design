# DFT-PD16 v4.0.0 Release Notes

Version 4 pushes the repository deeper into the DFT/backend boundary: scan topology is now clock-domain aware, redundancy uses a real extra physical row, repair verification is modeled end-to-end, an IEEE-1500-style embedded-core wrapper experiment is included, and signoff gating now includes SI/noise and lockup evidence.

## Key changes

- corrected BISR topology: 64 logical + 1 physical spare row
- integrated BISR remap path into `dft_pd16_soc`
- post-repair MBIST reference verification
- repair fuse-shadow + project-local repair packet
- physical scan planner + domain-crossing lockup checker
- lockup latch/domain bridge RTL demos
- IEEE-1500-inspired WIR/WBR wrapper
- normalized fault-grading pipeline
- SI/crosstalk/useful-skew ECO methodology and tooling
- expanded CI, release audit, scorecard and dashboard

## Validation boundary

The current environment does not provide an HDL simulator or commercial EDA/PDK stack. Therefore SystemVerilog is structurally checked only; synthesis, DFT insertion, ATPG, formal, P&R, STA/SI, IR/EM and physical verification remain external signoff requirements.
