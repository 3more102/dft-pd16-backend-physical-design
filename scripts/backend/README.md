# Backend stage map

The licensed ICC2 starter (`scripts/synopsys/05_icc2_pnr.tcl`) is intentionally compact. For project reporting, break the run into these checkpoints and archive the database after each stage:

| Stage | Database checkpoint | Minimum evidence |
|---|---|---|
| 00 Import | `import` | link/check-design, clocks, scan ports |
| 10 Floorplan | `floorplan` | utilization, macro/pin plan, PG intent |
| 20 Placement | `placed` | QoR, density, congestion |
| 25 Scan reorder | `scan_reordered` | chain balance + wirelength before/after |
| 30 CTS | `cts` | skew, latency, clock DRC |
| 40 Route | `routed` | route DRC/congestion, extracted QoR |
| 50 Route-opt | `route_opt` | setup/hold + electrical closure |
| 60 Signoff | `signoff` | MCMM, power integrity, DRC/LVS status |
| 70 Release | `release` | GDS/OASIS, netlist, SDF/SPEF, manifest |

Exact save/open commands and database names vary with the implementation environment; keep the stage names stable in reports even when tool syntax changes.
