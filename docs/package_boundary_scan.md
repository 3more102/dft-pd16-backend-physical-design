# Package / Boundary-scan Handoff

The chip-level demo uses `dft_pd16_chip.sv`, `boundary_pad_wrapper.sv`, and the 16-bit BSR exposed by the TAP. `dft/package_pins.csv` is the review pin-to-boundary-bit map. `make bsdl` creates a human-review stub only. It requires all 16 boundary bits, exactly once each, with distinct pin names.

For a real package release, replace the demo pads with the target I/O library, reconcile logical ports against bump/bond-pad and package-ball names, generate BSDL from the qualified DFT flow, validate instruction/register lengths, check EXTEST connectivity against package net data, and archive the validated BSDL with package revision and checksum.
