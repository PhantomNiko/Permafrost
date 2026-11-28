#!/usr/bin/env python3
"""Compare the x64 native EFI stall duration, ABI, status and guards.

Pooka's Free Software License. Firmware calls and hardware waits are intercepted.
"""
import argparse,json,struct,itertools
from pathlib import Path
from kernel_scalars import Kernel
from unicorn import UC_HOOK_CODE
from unicorn.x86_const import *

def exercise(reference,source,mapping):
 symbols=json.loads(mapping.read_text());rows=[]
 for native,path in [(True,reference),(False,source)]:
  address=lambda a:a if native else symbols['recovered_%x'%a]
  lib=Kernel(path.read_bytes(),{'wait':address(0x201e990),'_ws_errorf':0x4fe0000});c=lib.cpu;events=[];hardware=[0];status=[0]
  def hook(kind):
   def callback(cpu,pc,size,user):
    sp=c.reg_read(UC_X86_REG_RSP)
    if kind=='stall':events.append((c.reg_read(UC_X86_REG_RCX),sp&15))
    result=status[0]if kind=='stall'else hardware[0]if kind=='hardware'else 0
    c.reg_write(UC_X86_REG_RAX,result&0xffffffffffffffff);c.reg_write(UC_X86_REG_RIP,int.from_bytes(c.mem_read(sp,8),'little'));c.reg_write(UC_X86_REG_RSP,sp+8)
   return callback
  for pc,kind in [(address(0x201edb0),'hardware'),(address(0x200002f),'fallback'),(0x18000,'stall')]:c.mem_write(pc,b'\xc3');c.hook_add(UC_HOOK_CODE,hook(kind),begin=pc,end=pc)
  cases=[]
  for duration,extended,ready,result in itertools.product([0,1,200,10000,1000000,0xffffffff],[False,True],[0,1],[0,1,-1]):
   c.mem_write(0x2135000,struct.pack('<Q',1)+bytes(24));c.mem_write(0x223bb18,bytes(0x2200));c.mem_write(0x223bb18,struct.pack('<III',0x33454657,11,0x21f8));c.mem_write(0x223bb38,struct.pack('<I',0 if extended else 0x18000));c.mem_write(0x223c190,struct.pack('<Q',0x18000 if extended else 0));hardware[0]=ready;status[0]=result;events.clear()
   actual=lib.call('wait',duration,result_bits=8);expected=1 if ready or result>=0 else 0
   assert actual==expected and events==([]if ready else[(duration,8)]),(native,duration,extended,ready,result,actual,events)
   cases.append((actual,list(events)))
  rows.append(cases)
 assert rows[0]==rows[1]
 print('x64 firmware stall:',len(rows[0]),'native/C duration, legacy/extended pointers, hardware fast paths, stack alignment and EFI status comparisons passed.')
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('reference',type=Path);p.add_argument('source',type=Path);p.add_argument('--map',type=Path,required=True);a=p.parse_args();exercise(a.reference,a.source,a.map)
