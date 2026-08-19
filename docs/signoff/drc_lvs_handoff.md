# DRC/LVS handoff

A final tapeout handoff should contain the exact foundry/PDK signoff runset results rather than generic tool screenshots.

Deliverables:

- final GDS/OASIS
- LVS source netlist
- layer map / stream-out configuration
- black-box or macro declarations
- antenna and density/fill status
- DRC report with zero unwaived errors
- LVS clean summary
- ERC status if required by the process
- checksums for released artifacts

The scripts in this public repository stop at generating a handoff manifest; commercial/foundry decks are never bundled.
