#!/usr/bin/env python3
"""Compare IA32 port instructions and legacy PCI configuration transactions.

Pooka's Free Software License. All hardware port traffic is intercepted.
"""
import argparse,json,struct
from pathlib import Path
from kernel_scalars import Kernel
from unicorn import UC_HOOK_CODE,UC_HOOK_INSN
from unicorn.x86_const import *
def exercise(reference,source,mapping):
 symbols=json.loads(mapping.read_text());rows=[]
 for native,path in [(True,reference),(False,source)]:
  address=lambda a:a if native else symbols['recovered_%x'%a]
  lib=Kernel(path.read_bytes(),{'read':address(0x20f07a0),'write':address(0x20f07d0),'pci-read':address(0x20f0800),'pci-write':address(0x20f0840),'_ws_errorf':0x4fe0000});c=lib.cpu;events=[]
  def read(cpu,port,width,user):events.append(('in',port,width));return (0x12345678 if port==0xcf8 else 0x89abcdef)&((1<<(width*8))-1)
  def write(cpu,port,width,value,user):events.append(('out',port,width,value))
  c.hook_add(UC_HOOK_INSN,read,None,1,0,UC_X86_INS_IN);c.hook_add(UC_HOOK_INSN,write,None,1,0,UC_X86_INS_OUT)
  def unavailable(cpu,pc,size,user):
   sp=c.reg_read(UC_X86_REG_ESP);c.reg_write(UC_X86_REG_EAX,0);c.reg_write(UC_X86_REG_EIP,int.from_bytes(c.mem_read(sp,4),'little'));c.reg_write(UC_X86_REG_ESP,sp+4)
  for pc in [address(0x2024e00),address(0x20252c0)]:c.hook_add(UC_HOOK_CODE,unavailable,begin=pc,end=pc)
  cases=[]
  for kind in ['read','write','pci-read','pci-write']:
   for width in [0,1,2,4,8]:
    for offset in [0,1,2,0xfc]:
     c.mem_write(0x3000000,b'\xa5'*32);events.clear();out=0x3000008
     args=(2,3,4,offset,width,out if kind=='pci-read'else 0xabcdef12)if kind.startswith('pci-')else(0x1f0+offset,width,out if kind=='read'else 0xabcdef12)
     result=lib.call(kind,*args,result_bits=8);cases.append((kind,width,offset,result,list(events),bytes(c.mem_read(0x3000000,32))))
  rows.append(cases)
 assert rows[0]==rows[1],[(i,a,b)for i,(a,b)in enumerate(zip(*rows))if a!=b][:3]
 print('IA32 port I/O:',len(rows[0]),'native/C byte, word, dword, PCI select/restore and invalid-width workflows passed.')
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('reference',type=Path);p.add_argument('source',type=Path);p.add_argument('--map',type=Path,required=True);a=p.parse_args();exercise(a.reference,a.source,a.map)
