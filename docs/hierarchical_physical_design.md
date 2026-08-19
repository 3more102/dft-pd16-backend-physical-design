# Hierarchical Physical Design Plan

The v3 hierarchy separates three backend concerns: compute/scan logic, SRAM/test logic, and chip-level test/pad access. Each block should be synthesized and physically characterized before top-level integration.

## Proposed partitions

- **CORE_TILE** — compute datapath, control, LBIST, inserted scan chains.
- **MEM_TEST_TILE** — SRAM macro, MBIST, BISR repair controller, local test routing.
- **TEST_ACCESS_TILE** — TAP, boundary-scan register, IJTAG instruments, test-mode control.

## Block handoff

Each hard/soft block handoff should carry netlist, LEF/abstract, Liberty or extracted timing model, SDC, UPF where applicable, SPEF/RC model, scan-chain endpoints, clock definitions, and checksum manifest. Top-level timing must budget interface uncertainty before block timing is frozen.

## Physical hierarchy checks

Confirm feedthroughs, macro halos, pin access, scan-chain crossings, clock entry points, power-grid continuity, voltage-domain legality, congestion at block boundaries, and top-level DRC/LVS.
