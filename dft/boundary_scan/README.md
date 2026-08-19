# Boundary Scan

The v3 TAP adds an educational IEEE-1149.1-style boundary data register with **EXTEST**, **SAMPLE/PRELOAD**, **IDCODE**, **USER1**, and **BYPASS** instructions. `rtl/boundary_scan_register.sv` is parameterized; the SoC wrapper exposes a 16-bit capture/update hook so a chip-level pad ring can bind real input/output boundary cells later.

This repository does not claim foundry boundary-cell qualification. Production insertion must use the target I/O library, BSDL generation/checking, package connectivity, and the DFT tool flow qualified for that technology.
