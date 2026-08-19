# Boundary Scan + IJTAG + BISR Architecture

Version 3 adds three complementary repair/access layers:

- **Boundary scan:** chip/package interconnect observability and controllability through EXTEST and SAMPLE/PRELOAD.
- **IJTAG-inspired network:** scalable access path for embedded status instruments behind SIBs.
- **BISR:** capture first failing SRAM row and redirect it to a reserved spare row.

These blocks are deliberately modular so a commercial DFT tool can replace or wrap them without changing the functional compute tile. Production qualification still requires BSDL/ICL/PDL generation, macro repair collateral, DFT DRC, ATPG and foundry/library validation.
