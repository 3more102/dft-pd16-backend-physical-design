# Power integrity: IR drop and EM

Physical signoff must use extracted/parasitic-aware activity and the actual technology stack. This repository does not invent IR/EM numbers.

## Inputs

- routed database or GDS/DEF as required by the selected engine
- power/ground net definitions
- extracted parasitics
- library power models
- realistic activity (VCD/SAIF) or a documented vectorless assumption
- package/bump/pad boundary conditions

## Checks

- static IR drop
- dynamic IR drop for representative activity
- current-density / electromigration violations
- weak or disconnected PG regions
- via-array robustness and local hot spots

## Closure loop

`analyze → locate hot spots → strengthen straps/vias or reduce local density → incremental route → re-extract → re-run timing + IR/EM`

Record tool version, PDK stack, scenario, voltage, temperature, activity source, worst drop, worst EM margin and waived violations in the final report.
