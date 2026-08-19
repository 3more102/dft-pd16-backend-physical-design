MASK16 = 0xFFFF

def alu(a: int, b: int, op: int) -> int:
    a &= MASK16; b &= MASK16
    if op == 0x0: return (a + b) & MASK16
    if op == 0x1: return (a - b) & MASK16
    if op == 0x2: return a & b
    if op == 0x3: return a | b
    if op == 0x4: return a ^ b
    if op == 0x5: return (a << (b & 0xF)) & MASK16
    if op == 0x6: return a >> (b & 0xF)
    if op == 0x7:
        sa = a if a < 0x8000 else a - 0x10000
        return (sa >> (b & 0xF)) & MASK16
    if op == 0x8:
        sa = a if a < 0x8000 else a - 0x10000
        sb = b if b < 0x8000 else b - 0x10000
        return 1 if sa < sb else 0
    if op == 0x9: return 1 if a < b else 0
    if op == 0xA: return b
    if op == 0xB: return (~a) & MASK16
    return 0

class CoreModel:
    def __init__(self):
        self.r = [0]*16
    def issue(self, op, ra, rb, rd, imm=0):
        a = 0 if ra == 0 else self.r[ra & 0xF]
        b = imm if op == 0xA else (0 if rb == 0 else self.r[rb & 0xF])
        y = alu(a,b,op)
        if rd & 0xF:
            self.r[rd & 0xF] = y
        self.r[0] = 0
        return y

def lfsr_step(v: int) -> int:
    fb = ((v>>15) ^ (v>>13) ^ (v>>12) ^ (v>>10)) & 1
    return ((v << 1) & MASK16) | fb

def misr_step(sig: int, data: int) -> int:
    # Mirrors the simple demonstrator intent, not a production MISR polynomial.
    fb = ((sig >> 15) & 1) ^ ((data >> 15) & 1)
    new = 0
    for i in range(1,16):
        bit = ((sig >> (i-1)) & 1) ^ ((data >> (i-1)) & 1)
        new |= bit << i
    new |= (fb ^ (data & 1))
    return new & MASK16
