from model import alu, CoreModel, lfsr_step, misr_step

def main():
    vectors = [
        (7,5,0x0,12), (7,5,0x1,2), (0xAA55,0x0F0F,0x2,0x0A05),
        (0xAA55,0x0F0F,0x3,0xAF5F), (0xAAAA,0x5555,0x4,0xFFFF),
        (1,4,0x5,16), (0x8000,1,0x7,0xC000), (1,2,0x8,1),
    ]
    for a,b,op,exp in vectors:
        got=alu(a,b,op)
        assert got==exp, (a,b,op,got,exp)

    c=CoreModel()
    assert c.issue(0xA,0,0,1,7)==7
    assert c.issue(0xA,0,0,2,5)==5
    assert c.issue(0x0,1,2,3)==12
    assert c.r[3]==12 and c.r[0]==0

    v=0xACE1
    seen=set()
    for _ in range(64):
        assert v not in seen
        seen.add(v); v=lfsr_step(v)
    sig=0
    for d in range(32): sig=misr_step(sig,d)
    assert 0 <= sig <= 0xFFFF
    print(f"PASS: {len(vectors)} ALU vectors, core sequence, LFSR/MISR checks; signature=0x{sig:04X}")

if __name__=='__main__': main()
