# Clock-domain-aware scan stitching and lockup strategy

## Goal
Prevent shift-mode races and excessive hold sensitivity when a scan chain crosses clock domains or phases. The qualified DFT/P&R flow remains authoritative.

## Rules
1. Keep scan cells from the same scan clock domain contiguous where practical.
2. Minimize domain crossings during physical scan reorder.
3. Use a characterized lockup latch when a crossing is unavoidable and methodology requires it.
4. Re-run chain connectivity and length checks after reorder and ECOs.
5. Verify scan-shift hold timing at every test corner.
6. Re-run ATPG pattern simulation after netlist-changing scan ECOs.

Included collateral: `rtl/scan_lockup_latch.sv`, `rtl/scan_domain_bridge_demo.sv`, `tools/scan_stitch_planner.py`, and `tools/scan_lockup_checker.py`.
