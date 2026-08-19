# Physical-design flow

## Inputs

- scan-inserted gate-level netlist
- timing libraries
- technology/reference libraries
- SDC
- RC parasitic tech data
- floorplan/power intent

## Stages

1. **Design import and link** — check unresolved references and constraints.
2. **Floorplan** — target 60–70% utilization initially; place macros if the scratchpad becomes a hard SRAM.
3. **Power planning** — rings/straps/mesh according to the PDK and current-density requirements.
4. **Pin placement** — cluster functional and test ports sensibly; avoid unnecessary scan chain crisscrossing.
5. **Placement** — optimize congestion, timing, max transition/fanout, and scan wirelength.
6. **CTS** — build functional/test clock trees, then fix setup/hold interactions.
7. **Routing** — global + detailed routing, antenna/DRC repair where supported.
8. **Extraction** — produce SPEF/parasitics for post-route timing.
9. **STA** — analyze functional setup/hold and scan shift/capture modes.
10. **Physical verification** — DRC/LVS/antenna/fill using PDK-qualified signoff decks.
11. **Handoff** — final GDSII/OASIS, netlist, SDF/SPEF, reports, and checksums.

## DFT-specific backend checks

- scan chain continuity after physical optimization
- chain length/imbalance
- scan-enable timing and fanout
- shift-mode hold robustness
- lockup latch placement when required
- scan/capture power hotspots
