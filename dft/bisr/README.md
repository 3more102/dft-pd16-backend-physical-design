# BISR / Memory Redundancy

The v3 BISR demonstrator reserves row 63 as a spare row. On the first MBIST failure, `bisr_controller.sv` captures the bad row and `bisr_address_remap.sv` maps logical accesses to the spare. Failure of the spare row is reported as non-repairable.

This is a one-spare educational architecture. Real SRAM macros use vendor redundancy information, fuse/eFuse/OTP storage, repair analysis algorithms, and macro-specific repair ports/sequences.
