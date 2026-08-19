#!/usr/bin/env python3

def shift_lsb_first(capture, incoming_bits, width=16):
    reg = capture & ((1 << width) - 1)
    outgoing=[]
    for bit in incoming_bits:
        outgoing.append(reg & 1)
        reg = ((int(bit) & 1) << (width-1)) | (reg >> 1)
    return outgoing, reg

capture=0xA55A
pattern=[(0x3C3C >> i) & 1 for i in range(16)]
out, updated=shift_lsb_first(capture, pattern)
observed=sum(b << i for i,b in enumerate(out))
assert observed == capture
# With LSB-first incoming bits and this shift convention, final parallel value
# is bit-reversed relative to the serial word; explicitly verify the mechanics.
expected=0
for b in pattern:
    expected=(expected>>1) | (b<<15)
assert updated == expected
print('PASS: boundary-scan capture/shift/update reference model')
