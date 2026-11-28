#!/usr/bin/env python3
"""Compare native x64 boot-progress varargs, platform callback and output guards.

Pooka's Free Software License. Console rendering is intercepted.
"""
import argparse,json,struct
from pathlib import Path
from kernel_scalars import Kernel
from unicorn import UC_HOOK_CODE
from unicorn.x86_const import UC_X86_REG_RSP,UC_X86_REG_RIP,UC_X86_REG_RAX,UC_X86_REG_RDI,UC_X86_REG_RSI,UC_X86_REG_RDX,UC_X86_REG_RCX


def exercise(reference,source,mapping):
 symbols=json.loads(mapping.read_text());results=[]
 formats=[(b'starting driver %s',[0x3006000]),(b'value %08x/%llu',[0xabcdef01,0x1234567889abcdef]),(b'%.3s %d',[0x3006000,0xffffffff]),(b'line\r\n%s\n',[0x3006000]),(b'%s',[0x3007000]),(b'%u/%u/%u/%u/%u/%u/%u/%u',list(range(8)))]
 for native,path in [(True,reference),(False,source)]:
  address=lambda a:a if native else symbols['recovered_%x'%a]
  lib=Kernel(path.read_bytes(),{'boot':address(0x20c2970),'callback':address(0x20c2660),'_ws_errorf':0x4fe0000});c=lib.cpu;events=[];rows=[]
  def hook(kind):
   def call(cpu,pc,size,user):
    pointer=c.reg_read(UC_X86_REG_RDI);count=c.reg_read(UC_X86_REG_RSI)
    assert count<1024,(kind,count)
    if kind=='line':events.append((kind,bytes(c.mem_read(pointer,count)),c.reg_read(UC_X86_REG_RDX),c.reg_read(UC_X86_REG_RCX)))
    else:events.append((kind,count))
    sp=c.reg_read(UC_X86_REG_RSP);c.reg_write(UC_X86_REG_RSP,sp+8);c.reg_write(UC_X86_REG_RIP,int.from_bytes(c.mem_read(sp,8),'little'));c.reg_write(UC_X86_REG_RAX,0)
   return call
  for a,kind in [(0x2101930,'line'),(0x2097680,'render')]:
   pc=address(a);c.hook_add(UC_HOOK_CODE,hook(kind),begin=pc,end=pc)
  c.mem_write(0x3006000,b'storage~fixture.kext\0');c.mem_write(0x3007000,b'A'*600+b'\0')
  for format,values in formats:
   c.mem_write(0x3000000,format+b'\0')
   for disabled in [0,1]:
    events.clear();c.mem_write(0x262c068,bytes([disabled]));lib.call('boot',0x3000000,*values);assert bytes(c.mem_read(0x26139e8,4))==bytes(4);rows.append(tuple(events))
  for message in [0,0x3006000,0x3007000]:
   for disabled in [0,1]:
    events.clear();c.mem_write(0x262c068,bytes([disabled]));lib.call('callback',message);assert bytes(c.mem_read(0x26139e8,4))==bytes(4);rows.append(tuple(events))
  results.append(rows)
 assert results[0]==results[1],[(i,n,s)for i,(n,s)in enumerate(zip(*results))if n!=s]
 print('x64 boot progress:',len(results[0]),'native/C integer-register and stack varargs, platform callbacks, suppression, truncation, multiline output and lock cleanup workflows passed.')


if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('reference',type=Path);p.add_argument('source',type=Path);p.add_argument('--map',type=Path,required=True);a=p.parse_args();exercise(a.reference,a.source,a.map)
