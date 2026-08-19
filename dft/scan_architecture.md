# Scan architecture

## Baseline intent

- 4 internal scan chains
- single functional clock reused as scan clock for the baseline lab design
- active-high `scan_enable`
- `test_mode` forces test behavior and is constrained as static in scan-shift mode
- active-low asynchronous reset must be controllable in test mode
- balanced chain lengths after insertion
- preserve dedicated top-level scan ports

## Production considerations

For a larger SoC, replace the simple baseline with clock-domain-aware chains, lockup latches across incompatible clock phases/domains, compression/decompression, test points, OCC for at-speed transition test, MBIST for SRAM macros, JTAG/TAP access, and IEEE 1500/1687 wrappers as appropriate.

## Required reports

1. DFT DRC before insertion
2. preview scan architecture
3. post-insertion chain report
4. max/min chain length and imbalance
5. controllability/observability violations
6. clock/reset DFT rule report
7. ATPG fault coverage and pattern counts
