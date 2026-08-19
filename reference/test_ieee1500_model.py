#!/usr/bin/env python3
WIR_EXTEST=0; WIR_INTEST=1; WIR_SAMPLE=2; WIR_BYPASS=15
def shift_lsb(value,width,bits):
    v=value; out=[]
    for bit in bits:
        out.append(v&1); v=((bit&1)<<(width-1))|(v>>1)
    return v,out
for ir in (WIR_EXTEST,WIR_INTEST,WIR_SAMPLE,WIR_BYPASS): assert 0<=ir<16
wbr=0xA5A55A5A
shifted,out=shift_lsb(wbr,32,[0]*32)
assert shifted==0 and sum((b<<i) for i,b in enumerate(out))==wbr
print('PASS: IEEE-1500-inspired WIR/WBR serial model')
