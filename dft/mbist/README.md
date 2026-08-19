# Memory BIST

`rtl/mbist_controller.sv` implements a compact destructive March-style sequence against the internal 64×16 scratchpad:

`{↑(w0); ↑(r0,w1); ↓(r1,w0); ↓(r0)}`

The controller records the **first failing address, expected word and observed word**. The direct `mbist_start` pin can launch the test; the JTAG USER1 control register can also request a launch.

This RTL MBIST is intentionally educational. A production SoC normally replaces or augments it with a memory-test/compiler flow tied to the exact SRAM macros, repair architecture, redundancy analysis, and foundry characterization.
