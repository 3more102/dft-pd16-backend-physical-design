# Fault-injection campaign

Use simulation wrappers/binds rather than modifying production RTL. Suggested campaigns:

- SRAM stuck-at-0 / stuck-at-1 per bit and address.
- transient control upset during MBIST.
- scan-chain broken-link / stuck scan cell for diagnosis exercises.
- X-source injection into compaction paths.

The tool-independent Python test injects two representative SRAM stuck-at faults to prove the March model is sensitive to them. It is not a substitute for gate-level ATPG fault coverage.
