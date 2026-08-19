# JTAG + MBIST architecture

The expanded SoC wrapper adds a standard 16-state JTAG TAP with three implemented instructions:

- `IDCODE (0x1)` — shifts a 32-bit project identifier.
- `USER1 (0x2)` — captures DFT status and updates a 32-bit control register.
- `BYPASS (0xF)` — one-bit bypass path.

`USER1[0]` is reserved as an MBIST-start command. The functional clock domain converts its rising edge into a launch pulse. Status includes MBIST done/fail state, failing address and low bytes of expected/observed data.

The current TCK→CLK crossing is intentionally marked as a **simplified educational CDC**. A production implementation must replace it with a reviewed pulse/toggle synchronizer or tool-supported JTAG/DFT infrastructure and must run CDC signoff.
