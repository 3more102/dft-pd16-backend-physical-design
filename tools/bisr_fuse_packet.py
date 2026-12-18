#!/usr/bin/env python3
"""Generate a project-local repair packet for translation to external fuse/NVM tooling."""
import argparse,json
from pathlib import Path
def make_packet(valid:int,bad_row:int,addr_w:int=6):
    if addr_w < 1:
        raise ValueError('addr_w must be positive')
    if valid not in (0,1): raise ValueError('valid must be 0 or 1')
    if not 0<=bad_row<(1<<addr_w): raise ValueError('bad_row out of range')
    parity=valid
    for i in range(addr_w): parity ^= (bad_row>>i)&1
    return {'format':'DFT-PD16-REPAIR-PACKET-v1','note':'project-local logical repair packet; not foundry fuse programming data','addr_width':addr_w,'repair_valid':valid,'bad_logical_row':bad_row,'physical_spare_row':1<<addr_w,'even_xor_parity_bit':parity}
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--bad-row',type=int,required=True); ap.add_argument('--valid',type=int,default=1); ap.add_argument('--addr-w',type=int,default=6); ap.add_argument('--out',type=Path,default=Path('results/bisr_repair_packet.json')); a=ap.parse_args(); p=make_packet(a.valid,a.bad_row,a.addr_w); a.out.parent.mkdir(parents=True,exist_ok=True); a.out.write_text(json.dumps(p,indent=2)+'\n'); print(f'wrote {a.out}')
if __name__=='__main__': main()
