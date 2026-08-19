#!/usr/bin/env python3
SPARE_PHYSICAL_ROW = 64

def repair_from_first_failure(fail_addr):
    if fail_addr is None: return None
    return (fail_addr, SPARE_PHYSICAL_ROW)

def remap(addr, repair):
    if not isinstance(repair, tuple): return addr
    bad, spare = repair
    return spare if addr == bad else addr

r=repair_from_first_failure(17)
assert r==(17,64)
assert remap(17,r)==64
assert remap(18,r)==18
assert remap(63,r)==63
assert repair_from_first_failure(None) is None
print('PASS: BISR first-failure row repair maps to physical spare row 64')
