# DFT strategy

## 1. Pre-DFT checks

- clocks defined and controllable
- asynchronous reset controllable in test
- no unresolved latches/black boxes
- deterministic initialization or ATPG constraints documented
- memories classified: flop-based model vs hard SRAM macro

## 2. Scan insertion

Baseline: four balanced full-scan chains. In a real multi-clock extension, create per-domain chains and add lockup elements where required.

## 3. ATPG

Generate at least stuck-at patterns, then transition-delay patterns if the ATPG and at-speed clocking flow are available. Report raw and testable fault counts, coverage, efficiency, aborted faults, and pattern count.

## 4. Memory test

The included scratchpad is synthesizable RTL for portability. When replaced by an SRAM macro, integrate a vendor or generated MBIST controller and bypass/repair mechanisms appropriate to the memory compiler.

## 5. LBIST

The LFSR/MISR logic is educational. Production LBIST requires careful polynomial selection, X-bounding/masking, deterministic top-up patterns, clock/reset control, power analysis, and signature qualification.

## 6. Physical-aware DFT

- balance scan chains to limit shift time
- review scan-chain wirelength after placement
- consider scan reorder after placement if supported
- constrain test modes separately from functional modes
- check test-clock trees and lockup needs
- analyze shift/capture power and IR-drop risk
