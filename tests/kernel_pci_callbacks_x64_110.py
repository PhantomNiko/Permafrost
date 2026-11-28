#!/usr/bin/env python3
"""Compare x64 kext PCI callback argument forwarding with the native kernel.

Pooka's Free Software License. Platform PCI access is intercepted.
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
  lib=Kernel(path.read_bytes(),{'read':address(0x21056c0),'write':address(0x21056d0),'_ws_errorf':0x4fe0000});c=lib.cpu;events=[];status=[0]
  def hook(kind):
   def callback(cpu,pc,size,user):
    args=tuple(c.reg_read(r)for r in [UC_X86_REG_RDI,UC_X86_REG_RSI,UC_X86_REG_RDX,UC_X86_REG_RCX,UC_X86_REG_R8,UC_X86_REG_R9]);events.append((kind,args))
    if kind=='read'and args[5]:c.mem_write(args[5],struct.pack('<I',0x71118086))
    sp=c.reg_read(UC_X86_REG_RSP);c.reg_write(UC_X86_REG_RIP,int.from_bytes(c.mem_read(sp,8),'little'));c.reg_write(UC_X86_REG_RSP,sp+8);c.reg_write(UC_X86_REG_RAX,status[0])
   return callback
  for kind,pc in [('read',address(0x2008a80)),('write',address(0x2008d60))]:c.hook_add(UC_HOOK_CODE,hook(kind),begin=pc,end=pc)
  cases=[]
  for kind in ['read','write']:
   for bus,device,function,offset,width in [(0,1,1,0,4),(2,3,4,0xfc,2),(255,31,7,3,1)]:
    for value in [0,1,0x12345678]:
     status[0]=value;events.clear();c.mem_write(0x3000000,b'\xa5'*16);args=(bus,device,function,offset,width,0x3000004 if kind=='read'else 0x89abcdef);result=lib.call(kind,*args,result_bits=8);assert events==[(kind,args)],(native,kind,args,events);assert result==value&255;cases.append((result,list(events),bytes(c.mem_read(0x3000000,16))))
  rows.append(cases)
 assert rows[0]==rows[1]
 print('x64 PCI callbacks: 18 native/C bus, device, function, offset, width, value and result workflows passed.')
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('reference',type=Path);p.add_argument('source',type=Path);p.add_argument('--map',type=Path,required=True);a=p.parse_args();exercise(a.reference,a.source,a.map)
