# Scan compression / OCC integration point

The baseline flow inserts four external scan chains. For a larger design, add compression after plain scan is clean.

Expected architecture:

`ATE channels → decompressor → many internal scan chains → compactor/MISR → ATE channels`

For transition-delay ATPG, introduce an on-chip clock controller (OCC) or supported test-clock architecture for at-speed launch/capture. The exact compression/OCC commands are deliberately not hard-coded here because they depend on the installed TestMAX/DFT Compiler release, licensed features, cell library, and clocking architecture.

Required evidence before claiming completion:

1. DFT DRC clean after compression insertion.
2. Internal/external chain counts and maximum chain length.
3. Compression ratio.
4. X-handling strategy and masked sources.
5. Stuck-at and transition coverage from ATPG reports.
6. Pattern count and estimated tester data volume.
7. At-speed clock protocol and timing constraints.
