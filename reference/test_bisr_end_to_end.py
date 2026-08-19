#!/usr/bin/env python3
LOGICAL_ROWS=64
SPARE_PHYSICAL=64

def physical(addr,repair): return SPARE_PHYSICAL if repair is not None and addr==repair else addr
class FaultyMem(list):
    bad=17
    def __setitem__(self,i,v): super().__setitem__(i,(v|1) if i==self.bad else v)
def run_memory_test(mem,repair=None):
    for a in range(LOGICAL_ROWS): mem[physical(a,repair)]=0
    for a in range(LOGICAL_ROWS):
        p=physical(a,repair)
        if mem[p]!=0: return a
        mem[p]=0xFFFF
    for a in reversed(range(LOGICAL_ROWS)):
        p=physical(a,repair)
        if mem[p]!=0xFFFF: return a
        mem[p]=0
    for a in reversed(range(LOGICAL_ROWS)):
        if mem[physical(a,repair)]!=0: return a
    return None
m=FaultyMem([0]*65)
first=run_memory_test(m,None); assert first==17
second=run_memory_test(m,first); assert second is None
assert physical(17,first)==64 and physical(63,first)==63
print('PASS: BISR detect -> spare-row remap -> verification pass')
