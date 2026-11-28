#!/usr/bin/env python3
"""Compare native ARM32 USB key slots, report IDs, modifiers and key releases.

Pooka's Free Software License.
"""
import argparse,json,itertools
from pathlib import Path
from kernel_scalars import Kernel

def exercise(reference,source,mapping):
 symbols=json.loads(mapping.read_text());rows=[]
 for native,path in [(True,reference),(False,source)]:
  lib=Kernel(path.read_bytes(),{'decode':0x4042b264 if native else symbols['_recovered_4042b264'],'_ws_errorf':0x4fe0000});c=lib.cpu;cases=[]
  for provider,slot,code,modifier,report_id in itertools.product(range(4),range(6),[4,29,30,0x28,0x29,0x2a,0x2d,0x3a,0x4f],[0,2,1,8,0x80],[0,1]):
   c.mem_write(0x405de61c,bytes(100));report=bytearray(8);report[0]=modifier;report[slot+2]=code
   if report_id:report=bytearray([1])+report
   c.mem_write(0x3000000,bytes(report));r=[]
   for phase in ['press','held','release','press']:
    if phase=='release':c.mem_write(0x3000000,bytes([1]if report_id else[])+bytes(8))
    elif phase=='press':c.mem_write(0x3000000,bytes(report))
    r.append(lib.call('decode',provider,report_id,0x3000000,len(report),result_bits=32))
   cases.append((tuple(r),bytes(c.mem_read(0x405de61c,32))))
  rows.append(cases)
 assert rows[0]==rows[1],next((i,x,y)for i,(x,y)in enumerate(zip(*rows))if x!=y)
 print('ARM32 keyboard:',len(rows[0]),'native/C six-slot reports, modifiers, report IDs, held keys and release/repress workflows passed.')
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('reference',type=Path);p.add_argument('source',type=Path);p.add_argument('--map',type=Path,required=True);a=p.parse_args();exercise(a.reference,a.source,a.map)
