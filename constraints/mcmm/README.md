# MCMM constraints

This directory separates **modes** from **PVT/RC corners**. The exact Tcl APIs and library objects must be adapted to the installed ICC2/PrimeTime release and the licensed PDK.

Recommended analysis views:

- `FUNC_SETUP`: functional mode, slow/max-delay library + max RC.
- `FUNC_HOLD`: functional mode, fast/min-delay library + min RC.
- `SCAN_SHIFT`: scan-enable active, low-frequency scan clock.
- `AT_SPEED_CAPTURE`: functional launch/capture constraints with test controls fixed.
- `JTAG`: TCK timing only; asynchronous to functional clock.

Never copy example voltage/temperature values into signoff reports unless they match the characterized libraries actually used.
