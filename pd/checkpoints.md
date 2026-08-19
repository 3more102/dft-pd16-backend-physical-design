# Physical-design checkpoints

## FP — Floorplan
- die/core dimensions
- utilization
- macro placement/halo
- IO/test pin plan
- PG strategy

## PL — Placement
- legal placement
- cell density
- congestion
- setup estimate
- scan reorder candidate metrics

## CTS — Clock tree
- sink count
- insertion delay
- skew
- clock transition
- functional/test clock assumptions

## RT — Routing
- route DRC
- congestion overflow
- post-route setup/hold
- signal integrity/noise checks where available
- scan connectivity after route

## SO — Signoff
- extracted MCMM STA
- electrical DRC
- IR/EM
- DRC/LVS/ERC
- antenna/density/fill
- ECO closure

## REL — Release
- final stream
- netlist
- SDC/SDF/SPEF
- signoff reports
- checksums
- version/tool/PDK provenance
