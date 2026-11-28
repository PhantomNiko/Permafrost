#!/usr/bin/env python3
"""Compare xHCI completion codes and 24-bit residual lengths.

Pooka's Free Software License. The hardware event reader is intercepted.
"""
import argparse,json,struct,itertools
from pathlib import Path
from kernel_scalars import Kernel
from unicorn import UC_HOOK_CODE
from unicorn.arm_const import *
from unicorn.x86_const import *
from unicorn.arm64_const import *
from native import inspect

def exercise(reference,source,mapping):
 symbols=json.loads(mapping.read_text());rows=[]
 cpu=inspect(reference.read_bytes())[0]['cpu'];arm=cpu==12;arm64=cpu==0x100000c;wide=cpu in(0x1000007,0x100000c)
 cache,wait,read=(0x824190a0,0x82420f24,0x82418ef0)if arm64 else(0x4042a47c,0x4043856c,0x4042a140)if arm else(0x2035ae0,0x20433d0,0x2035680)if wide else(0x2030c90,0x203c8f0,0x2030a40)
 base=0x3100000 if arm or wide else 0x2124000
 present,queued,slot,endpoint,target_at,cached_status=(0x671,0x674,0x6ae,0x6b3,0x6e0,0x6f4)if wide else(0x669,0x66c,0x692,0x697,0x6c0,0x6d4)
 for native,path in [(True,reference),(False,source)]:
  address=lambda a:a if native else symbols[('_'if arm or arm64 else'')+'recovered_%x'%a]
  lib=Kernel(path.read_bytes(),{'cache':address(cache),'wait':address(wait),'_ws_errorf':0x4fe0000},native);c=lib.cpu;record=[bytes(16)];reads=[0]
  def reader(cpu,pc,size,user):
   reads[0]+=1
   out=c.reg_read(UC_ARM64_REG_X0)if arm64 else c.reg_read(UC_ARM_REG_R0)if arm else c.reg_read(UC_X86_REG_RDI)if wide else c.reg_read(UC_X86_REG_ECX)if native else int.from_bytes(c.mem_read(c.reg_read(UC_X86_REG_ESP)+4,4),'little')
   c.mem_write(out,record[0]);c.reg_write(lib.result,1 if reads[0]==1 else 0)
   if arm64:c.reg_write(UC_ARM64_REG_X1,0);c.reg_write(lib.pc,c.reg_read(UC_ARM64_REG_LR))
   elif arm:c.reg_write(UC_ARM_REG_R1,0);c.reg_write(lib.pc,c.reg_read(UC_ARM_REG_LR))
   else:
    spreg=UC_X86_REG_RSP if wide else UC_X86_REG_ESP;word=8 if wide else 4;sp=c.reg_read(spreg);c.reg_write(lib.pc,int.from_bytes(c.mem_read(sp,word),'little'));c.reg_write(spreg,sp+word)
  pc=address(read);c.hook_add(UC_HOOK_CODE,reader,begin=pc,end=pc)
  cases=[];controller=base;target=0x12345678
  for completion,remaining in itertools.product([1,13,2,6,255],[0,1,3,8,255,256,65535,65536,0xffffff]):
   event=struct.pack('<4I',target,0,completion<<24|remaining,2<<24|3<<16|32<<10|1);record[0]=event;c.mem_write(0x3000000,event)
   for mode in ['direct','cached']:
    c.mem_write(controller,bytes(0x10000));
    if arm64:c.mem_write(0x824a9760,struct.pack('<Q',controller))
    elif arm:c.mem_write(0x40532d58,struct.pack('<I',controller))
    elif wide:c.mem_write(0x2132f20,struct.pack('<Q',controller))
    c.mem_write(controller+present,b'\1');c.mem_write(controller+queued,b'\1');c.mem_write(controller+slot,b'\2');c.mem_write(controller+endpoint,b'\3');c.mem_write(controller+target_at,struct.pack('<II',target,0));c.mem_write(0x3001000,bytes([0xa5])*32)
    if mode=='cached':
     result=lib.call('cache',0x3000000,result_bits=8);assert result==1,(native,completion,remaining,result)
     assert bytes(c.mem_read(controller+cached_status,8))==struct.pack('<II',completion,remaining),(native,completion,remaining,c.mem_read(controller+cached_status,8))
    reads[0]=0;args=[2,3,target,0,0x3001004,0x3001008]if wide else[2,3,target,0,0,0x3001004,0x3001008];result=lib.call('wait',*args,result_bits=8);output=bytes(c.mem_read(0x3001000,32))
    assert result==1 and output==b'\xa5'*4+struct.pack('<II',completion,remaining)+b'\xa5'*20,(native,mode,completion,remaining,result,output)
    assert reads[0]==(0 if mode=='cached'else 1),(native,mode,reads)
    cases.append((result,output,reads[0]))
  rows.append(cases)
 assert rows[0]==rows[1]
 print('xHCI CPU',cpu,':',len(rows[0]),'native/C direct and cached completion codes, 24-bit residuals and output canaries passed.')
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('reference',type=Path);p.add_argument('source',type=Path);p.add_argument('--map',type=Path,required=True);a=p.parse_args();exercise(a.reference,a.source,a.map)
