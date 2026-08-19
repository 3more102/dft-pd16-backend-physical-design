# SRAM macro integration

The default `scratchpad_64x16.sv` is a synthesizable behavioral memory so the public project has no proprietary macro dependency. For a real backend run, replace it with the SRAM macro supplied/generated for the selected PDK.

## Integration contract

Logical ports required by the current MBIST mux:

- clock
- chip/memory enable
- write enable
- address `[5:0]`
- write data `[15:0]`
- read data `[15:0]`

If the macro uses active-low controls, byte write masks, separate read/write ports, or registered enables, adapt the wrapper while preserving the MBIST protocol latency assumptions.

## Backend collateral needed

- Liberty timing/power model for every active PVT corner
- LEF/abstract view
- GDS/OASIS for stream-out merge
- LVS/CDL/SPICE view as required
- antenna/power intent information
- memory test model and repair metadata when provided by the compiler

## Floorplan treatment

1. Place macro before standard-cell placement.
2. Add halo/channel spacing appropriate to routing/power access.
3. Orient pins toward consumers where practical.
4. Build PG straps/rings using legal PDK layers/vias.
5. Avoid routing chokepoints between macro and core boundary.
6. Re-check MBIST address/data/control timing after placement and route.

## DFT caution

Do not count SRAM bits as covered by flop scan ATPG. Report memory coverage through the actual MBIST/memory-test flow, including repair/redundancy analysis if the macro supports it.
