#!/usr/bin/env python3
"""Compare x86 PM timer port widths, masks, MMIO fallback and lock cleanup.

Pooka's Free Software License. ACPI discovery and hardware reads are intercepted.
"""
import argparse,json,struct,itertools
from pathlib import Path
from kernel_scalars import Kernel
from unicorn import UC_HOOK_CODE,UC_HOOK_INSN
from unicorn.x86_const import *


def exercise(arch,reference,source,mapping):
 symbols=json.loads(mapping.read_text());wide=arch=='x86_64';word=8 if wide else 4;entry,prepare,mode,mask,port,mmio,lock=(0x202ba20,0x202bae0,0x227eaca,0x227ead0,0x227ead8,0x227eae0,0x227eae8)if wide else(0x20277a0,0x2027850,0x2197836,0x2197838,0x2197840,0x2197848,0x219784c);rows=[]
 for native,path in [(True,reference),(False,source)]:
  address=lambda a:a if native else symbols['recovered_%x'%a]
  lib=Kernel(path.read_bytes(),{'timer':address(entry),'_ws_errorf':0x4fe0000},native);c=lib.cpu;events=[];state={'ready':1,'value':0};spreg=UC_X86_REG_RSP if wide else UC_X86_REG_ESP;pc=UC_X86_REG_RIP if wide else UC_X86_REG_EIP;result=UC_X86_REG_RAX if wide else UC_X86_REG_EAX
  def prepared(cpu,at,size,user):
   events.append(('prepare',));sp=c.reg_read(spreg);c.reg_write(spreg,sp+word);c.reg_write(pc,int.from_bytes(c.mem_read(sp,word),'little'));c.reg_write(result,state['ready'])
  def read(cpu,number,width,user):events.append(('in',number,width));return state['value']&((1<<(width*8))-1)
  c.hook_add(UC_HOOK_CODE,prepared,begin=address(prepare),end=address(prepare));c.hook_add(UC_HOOK_INSN,read,None,1,0,UC_X86_INS_IN);cases=[]
  for ready,io,bits,value,present in itertools.product([0,1],[0,1],[0,0xffffff,0xffffffff],[0x12345678,0xabcdef12],[0,1]):
   state.update(ready=ready,value=value);c.mem_write(mode,bytes([io]));c.mem_write(mask,struct.pack('<I',bits));c.mem_write(port,struct.pack('<H',0x408));c.mem_write(mmio,(0x3002000).to_bytes(word,'little'));c.mem_write(lock,bytes(4));c.mem_write(0x3002000,struct.pack('<I',value));c.mem_write(0x3001000,b'\xa5'*32);events.clear();status=lib.call('timer',0x3001008 if present else 0,result_bits=8);assert bytes(c.mem_read(lock,4))==bytes(4);cases.append((status,tuple(events),bytes(c.mem_read(0x3001000,32))))
  rows.append(cases)
 assert rows[0]==rows[1],[(i,n,s)for i,(n,s)in enumerate(zip(*rows))if n!=s][:3]
 print(arch+': '+str(len(rows[0]))+' native/C PM timer port/MMIO, full-width mask, output guard and lock cleanup workflows passed.')


if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('architecture',choices=['i386','x86_64']);p.add_argument('reference',type=Path);p.add_argument('source',type=Path);p.add_argument('--map',type=Path,required=True);a=p.parse_args();exercise(a.architecture,a.reference,a.source,a.map)
