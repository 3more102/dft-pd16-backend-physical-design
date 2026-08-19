# Changelog

## 4.0.0

- Integrated BISR into the SoC SRAM path and corrected the memory model to 64 logical rows plus a distinct physical spare row.
- Added post-repair MBIST verification and one-spare repair-exhaustion behavior.
- Added parity-checked repair fuse-shadow RTL and a technology-neutral repair packet generator.
- Added clock-domain-aware scan-stitch planning, normalized lockup checking, and lockup/cross-domain RTL demonstrators.
- Added an IEEE-1500-inspired WIR/WBR/bypass core-wrapper demonstrator and reference model.
- Added normalized ATPG fault grading without conflating project ratios with vendor-specific coverage semantics.
- Added SI/crosstalk signoff gates, useful-skew review strategy, and timing/SI ECO triage tooling.
- Expanded CI, release audit, scorecard, documentation, and evidence packaging for v4.

## 3.0.0

- Added EXTEST and SAMPLE/PRELOAD boundary-scan data register support to the TAP.
- Added one-spare-row BISR controller and address remapper plus reference tests.
- Added IEEE-1687-inspired SIB/IJTAG demonstrator.
- Added scan compression and OCC control-intent RTL demonstrators.
- Added low-power DFT/UPF skeleton, hierarchical PD plan, spare-cell ECO, antenna/metal-fill guidance.
- Added release dashboard and expanded CI/integrity checks.

## 2.0.0

- Added `dft_pd16_soc` implementation top.
- Added 64×16 scratchpad functional/MBIST ownership mux.
- Added destructive March-style MBIST controller with first-failure capture.
- Added 16-state JTAG TAP with IDCODE, USER1 and BYPASS.
- Added JTAG-to-MBIST control/status hook.
- Added MBIST reference fault-injection tests.
- Added JTAG and MBIST simulation benches.
- Added SVA verification hooks.
- Added MCMM mode strategy and test-mode matrix.
- Added scan compression/OCC integration plan.
- Added scan-aware physical-design methodology.
- Added SRAM macro integration guide.
- Added physical-design checkpoint/configuration collateral.
- Added ECO, IR/EM and DRC/LVS release runbooks.
- Added scan-chain and ATPG report parsers.
- Added signoff readiness scorecard and SHA-256 handoff manifest.
- Updated Synopsys and open-source flows to the expanded SoC top.
