# BISR redundancy and repair-programming flow

Version 4 uses **64 logical rows plus a distinct physical spare row**.

Sequence: MBIST without repair -> capture first failing logical row -> allocate physical spare row 64 -> remap -> rerun MBIST -> if verification fails, declare one-spare repair exhausted -> translate accepted repair into the actual technology-specific fuse/OTP format.

`rtl/bisr_fuse_shadow.sv` is only a volatile parity-checked shadow of external NVM data. It does not model non-volatility or foundry fuse programming.
