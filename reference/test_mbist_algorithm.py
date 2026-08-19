#!/usr/bin/env python3
class Memory:
    def __init__(self, n=64, mask=(1<<16)-1, stuck=None):
        self.data=[0]*n; self.mask=mask; self.stuck=stuck or {}
    def write(self,a,v):
        v &= self.mask
        sa0, sa1 = self.stuck.get(a, (0,0))
        self.data[a] = (v & ~sa0) | sa1
    def read(self,a):
        sa0, sa1 = self.stuck.get(a, (0,0))
        return (self.data[a] & ~sa0) | sa1

def march(mem):
    n=len(mem.data); ones=mem.mask
    for a in range(n): mem.write(a,0)
    for a in range(n):
        if mem.read(a)!=0: return False,a,0,mem.read(a)
        mem.write(a,ones)
    for a in range(n-1,-1,-1):
        if mem.read(a)!=ones: return False,a,ones,mem.read(a)
        mem.write(a,0)
    for a in range(n-1,-1,-1):
        if mem.read(a)!=0: return False,a,0,mem.read(a)
    return True,None,None,None

def main():
    ok,*_=march(Memory()); assert ok
    # Inject a stuck-at-0 bit and a stuck-at-1 bit at distinct addresses.
    ok,a,_,_=march(Memory(stuck={7:(1<<3,0)})); assert not ok and a==7
    ok,a,_,_=march(Memory(stuck={42:(0,1<<9)})); assert not ok and a==42
    print('PASS: MBIST March model detects injected stuck-at-0 and stuck-at-1 faults')
if __name__=='__main__': main()
