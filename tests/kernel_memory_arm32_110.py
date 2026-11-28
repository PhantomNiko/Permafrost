#!/usr/bin/env python3
"""Compare ARM32 C memory primitives with native bytes, overlaps and canaries.

Pooka's Free Software License.
"""
import argparse,json,itertools
from pathlib import Path
from kernel_scalars import Kernel

def exercise(reference,source,mapping):
 symbols=json.loads(mapping.read_text());results=[]
 sizes=[0,1,2,3,4,7,8,15,16,17,31,32,33,63,64,65,127,128,255]
 seed=bytes((i*37+11)&255 for i in range(2048))
 for native,path in [(True,reference),(False,source)]:
  address=lambda a:a if native else symbols['_recovered_%x'%a]
  lib=Kernel(path.read_bytes(),dict({'_ws_errorf':0x4fe0000},**{name:address(a) for name,a in [('copy',0x40401e3c),('move',0x404020c0),('fill',0x404025cc)]}))
  rows=[];base=0x3000000
  for size,alignment in itertools.product(sizes,range(4)):
   for name,offset in [('copy',512+i)for i in range(4)]+[('move',512+i)for i in [-33,-17,-16,-7,-4,-3,-1,0,1,3,4,7,16,17,33]]:
    lib.cpu.mem_write(base,seed);destination=512+alignment;origin=offset+alignment
    expected=bytearray(seed);expected[destination:destination+size]=seed[origin:origin+size]
    result=lib.call(name,base+destination,base+origin,size,result_bits=32)
    actual=bytes(lib.cpu.mem_read(base,len(seed)))
    assert result==base+destination and actual==expected,(native,name,size,alignment,offset)
    rows.append((result,actual))
   for value in [0,0xa5,0x1234,-1]:
    lib.cpu.mem_write(base,seed);destination=512+alignment;expected=bytearray(seed);expected[destination:destination+size]=bytes([value&255])*size
    result=lib.call('fill',base+destination,value&0xffffffff,size,result_bits=32);actual=bytes(lib.cpu.mem_read(base,len(seed)))
    assert result==base+destination and actual==expected,(native,'fill',size,alignment,value)
    rows.append((result,actual))
  results.append(rows)
 assert results[0]==results[1]
 print('ARM32 memory:',len(results[0]),'native/C alignment, tail, overlap, fill and full-buffer canary comparisons passed.')
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('reference',type=Path);p.add_argument('source',type=Path);p.add_argument('--map',type=Path,required=True);a=p.parse_args();exercise(a.reference,a.source,a.map)
