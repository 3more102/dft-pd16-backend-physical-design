#!/usr/bin/env python3
def parity(valid,row):
    x=valid
    for i in range(6): x ^= (row>>i)&1
    return x
def load(valid,row,p): return (valid,row,False) if parity(valid,row)==p else (0,0,True)
p=parity(1,17)
assert load(1,17,p)==(1,17,False)
assert load(1,17,p^1)==(0,0,True)
print('PASS: BISR fuse-shadow parity model')
