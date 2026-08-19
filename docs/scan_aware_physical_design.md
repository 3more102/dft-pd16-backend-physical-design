# Scan-aware physical design

DFT architecture changes backend decisions. The physical flow therefore treats scan as a first-class constraint.

## Floorplan

- Keep scan/test ports accessible and avoid pin placements that force long chain detours.
- Reserve routing capacity around macros and narrow channels.
- Place SRAM/test-controller logic so MBIST control/address/data paths do not create unnecessary congestion.
- Check that JTAG/test clocks have a viable clocking strategy before CTS.

## Placement

Start with logical scan chains from DFT insertion. After placement, analyze physical chain wirelength and rebalance/reorder using the installed DFT/P&R feature set. Preserve chain count/protocol while reducing shift-mode wirelength and congestion.

Record before/after:

- chain lengths in cells
- estimated/actual scan wirelength
- maximum imbalance
- congestion impact
- shift-mode timing

## CTS

Functional clock, scan shift, at-speed capture and JTAG are different timing contexts. Do not time them as one unconstrained clock domain. At-speed DFT requires a reviewed test-clock/OCC architecture; scan shift generally operates much slower.

## Routing

After route, re-check scan connectivity, transition/capacitance, antenna, congestion and test-mode hold. Scan reorder or physical ECOs must not invalidate the ATPG protocol.

## Signoff

A valid backend release includes functional setup/hold **and** test-mode timing evidence, extracted parasitics, DFT DRC/chain checks, ATPG reports, IR/EM, DRC/LVS and final artifact checksums.
