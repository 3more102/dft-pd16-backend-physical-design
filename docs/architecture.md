# Architecture

DFT-PD16 is a deliberately compact 16-bit processing block used as a vehicle for DFT and backend implementation.

## Functional blocks

- **ALU16:** add, subtract, AND, OR, XOR, logical/arithmetic shifts, signed/unsigned compare, pass-immediate, invert.
- **Register file:** 16 registers × 16 bits. R0 is architecturally held at zero.
- **Controller:** four-state transaction FSM (`IDLE → EXEC → WRITEBACK → DONE`).
- **Scratchpad model:** 64 × 16 synchronous RAM example for future MBIST replacement/macro integration.
- **LBIST demonstrator:** 16-bit LFSR stimulus generator + 16-bit MISR response compactor.

## DFT boundary

The synthesizable top exposes `test_mode`, `scan_enable`, four `scan_in`, and four `scan_out` signals so the test interface is explicit. The real scan chains are expected to be created by the DFT insertion step from mapped sequential cells; the RTL scan outputs are only observability placeholders.

## Why this architecture

The block has enough sequential state and control logic to generate non-trivial scan chains and ATPG faults while remaining small enough to iterate rapidly during floorplanning, placement, CTS, routing, and timing closure.
