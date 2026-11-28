#!/usr/bin/env python3
"""Verify native x64 driver host-table entry ABI and private C forwarding.

Pooka's Free Software License. Driver execution is intercepted at C boundaries.
"""
import argparse,json,struct,itertools
from pathlib import Path
from kernel_scalars import Kernel
from native import inspect
from unicorn import UC_HOOK_CODE
from unicorn.x86_const import *
SPECS=[(0xf8,0x210dda0,'pf_driver_load_auto_entry',3),(0x100,0x210a4a0,'pf_driver_load_kext_entry',6),(0x108,0x210e590,'pf_driver_load_package_entry',4)]
SPECS += [(0x358,0x2111c20,'pf_storage_convert_partition_entry',6),(0x368,0x2112af0,'pf_storage_create_partition_entry',6),(0x388,0x21147a0,'pf_storage_delete_partition_entry',6)]
def exercise(reference,source,mapping):
 names=json.loads(mapping.read_text());rm,rb=inspect(reference.read_bytes());sm,sb=inspect(source.read_bytes());lib=Kernel(source.read_bytes(),{'_ws_errorf':0x4fe0000});c=lib.cpu;events=[]
 for slot,original,entry,count in SPECS:
  assert int.from_bytes(rb[0x2132620-rm['base']+slot:0x2132620-rm['base']+slot+8],'little')==original
  target=int.from_bytes(sb[0x2132620-sm['base']+slot:0x2132620-sm['base']+slot+8],'little');assert target==names[entry]
  def callback(cpu,pc,size,user):
   n=user;sp=c.reg_read(UC_X86_REG_RSP);args=[c.reg_read(r)for r in [UC_X86_REG_RDI,UC_X86_REG_RSI,UC_X86_REG_RDX,UC_X86_REG_RCX,UC_X86_REG_R8,UC_X86_REG_R9]]+list(struct.unpack('<'+'Q'*(n+2),c.mem_read(sp+8,8*(n+2))));events.append(tuple(args));c.reg_write(UC_X86_REG_RAX,0x12345678);c.reg_write(UC_X86_REG_RIP,int.from_bytes(c.mem_read(sp,8),'little'));c.reg_write(UC_X86_REG_RSP,sp+8)
  implementation=names['recovered_%x'%original];c.hook_add(UC_HOOK_CODE,callback,count,begin=implementation,end=implementation);lib.exports[entry]=target
  for enabled in itertools.product([False,True],repeat=count):
   args=tuple((0x3000000+i*0x110)if value else 0 for i,value in enumerate(enabled));events.clear();status=lib.call(entry,*args,result_bits=64);assert status==0x12345678 and len(events)==1 and events[0][8:]==args,(entry,args,status,events)
 print('x64 driver entries: 280 native host-table and C forwarding workflows preserve argument registers and return status.')
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('reference',type=Path);p.add_argument('source',type=Path);p.add_argument('--map',type=Path,required=True);a=p.parse_args();exercise(a.reference,a.source,a.map)
