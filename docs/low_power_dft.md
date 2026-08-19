# Low-power-aware DFT Strategy

## Principles

1. Keep TAP/JTAG access in an always-on domain if the final SoC is power-gated.
2. Define test-mode overrides for isolation, retention and power switches.
3. ATPG modes must explicitly state which domains are powered and which clocks are legal.
4. Scan chains should not cross voltage domains without approved level shifters or wrappers.
5. MBIST/BISR must be executable in the memory domain's legal supply state.
6. At-speed capture requires a characterized OCC/clock path in each tested domain.

`constraints/low_power/dft_pd16_low_power.upf` is a technology-neutral skeleton only. No low-power signoff result is claimed.
