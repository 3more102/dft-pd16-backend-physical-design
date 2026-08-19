# ECO closure flow

Use this directory after routed timing or functional signoff reveals a late issue.

Recommended loop:

1. Freeze the signoff baseline and archive reports.
2. Classify the ECO: functional, setup, hold, DRC/congestion, or power.
3. Generate the smallest logically correct netlist change.
4. Prove equivalence for logic ECOs.
5. Apply physical ECO using spare cells or incremental placement.
6. ECO-route only affected nets when possible.
7. Re-extract parasitics.
8. Re-run setup/hold across all active MCMM scenarios.
9. Re-run affected DRC/LVS and power-integrity checks.
10. Regenerate checksums/manifests before release.

Do not claim an ECO is closed based only on a single-corner timing report.
