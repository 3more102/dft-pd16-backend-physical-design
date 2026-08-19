# Hierarchical Backend Execution Order

1. Freeze partition interfaces and scan-chain boundaries.
2. Synthesize each partition with interface budgets.
3. Create floorplans/abstracts and memory halos.
4. Perform block placement, scan reorder, CTS, route and extraction.
5. Generate timing/physical abstracts and checksum each handoff.
6. Assemble top-level floorplan and power grid.
7. Close top-level clocks, routes and interface timing.
8. Run MCMM, SI, IR/EM, antenna, metal fill and physical verification.
9. Apply ECOs with formal/test regression.
10. Stream out and generate the release manifest.
