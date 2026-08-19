# DFT-PD16 Project Report — v2

## Objective

Demonstrate an end-to-end ASIC methodology in which test architecture is carried from RTL through physical implementation and signoff.

## Design

The design consists of a 16-bit compute tile, 16×16 register file, ALU, control FSM and 64×16 scratchpad. The expanded SoC wrapper adds a March-style MBIST engine and a 16-state JTAG TAP. LBIST LFSR/MISR logic is retained as a separate demonstration path.

## DFT methodology

The baseline implementation targets four scan chains. The flow includes DFT DRC, insertion, stuck-at/transition ATPG hooks, scan-chain balance analysis, formal equivalence, MBIST, JTAG access and an extension point for compression/OCC. Measured ATPG coverage is intentionally left blank until a real run is available.

## Physical design methodology

The backend flow begins from the scan-inserted netlist, targets an initial 65% utilization, then performs placement, scan-aware optimization/reorder, CTS, route, extraction and MCMM STA. Test timing contexts are preserved separately from functional setup/hold. Signoff planning includes IR/EM, DRC/LVS and ECO re-closure.

## Reproducibility

Tool-independent CI validates reference behavior, MBIST fault sensitivity, repository integrity, QoR parsing, signoff-scorecard generation and handoff checksums. Commercial EDA scripts are starter flows that must be adapted to the installed tool release and licensed PDK.

## Completion criterion

The project is complete only when the tapeout checklist and signoff scorecard contain no unresolved/TBD items and the release package has checksummed implementation artifacts plus clean signoff evidence.
