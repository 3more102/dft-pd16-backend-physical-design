# Verification plan

The repository contains three verification layers:

1. **Reference-model tests** — tool-independent Python checks for ALU/core behavior and the MBIST algorithm.
2. **RTL simulation benches** — functional top-level, MBIST, and JTAG reset/IDCODE tests. Run with an installed SystemVerilog simulator.
3. **Assertions/formal hooks** — SVA properties for DFT status/protocol invariants and a place to add formal proofs.

Recommended regression matrix:

| Test | Functional | Scan | MBIST | JTAG | LBIST |
|---|---:|---:|---:|---:|---:|
| Core smoke | ✓ | | | | |
| Scan shift/capture | | ✓ | | | |
| SRAM healthy MBIST | | | ✓ | | |
| Injected SRAM fault campaign | | | ✓ | | |
| TAP reset + IDCODE | | | | ✓ | |
| USER1 MBIST launch | | | ✓ | ✓ | |
| LBIST deterministic signature | | | | | ✓ |

ATPG coverage is reported only from the actual DFT/ATPG tool run.
