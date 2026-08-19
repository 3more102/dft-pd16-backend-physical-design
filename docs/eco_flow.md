# Post-route ECO strategy

ECO closure is treated as a signoff loop, not a one-off buffer insertion.

- **Setup ECO:** sizing, Vt swap, buffering, path restructuring where logically safe.
- **Hold ECO:** local delay cells/buffers with setup re-check.
- **Functional ECO:** formal equivalence before and after physical application.
- **DFT ECO:** re-run scan connectivity/DFT DRC and ATPG impact analysis.
- **Physical ECO:** legalize, incremental route, extraction, MCMM STA, DRC/LVS.

Archive before/after reports so QoR regressions are visible.
