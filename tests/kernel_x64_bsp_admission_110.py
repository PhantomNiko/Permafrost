#!/usr/bin/env python3
"""Compare x64 BSP admission before optional XCR0 state can be read.

Pooka's Free Software License. OSXSAVE is disabled like the VM firmware.
"""
import argparse,json,struct
from pathlib import Path
from kernel_scalars import Kernel
from unicorn.x86_const import UC_X86_REG_CR4

if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('reference',type=Path);p.add_argument('source',type=Path);p.add_argument('--map',type=Path,required=True);a=p.parse_args();m=json.loads(a.map.read_text())
 for native,path in [(True,a.reference),(False,a.source)]:
  lib=Kernel(path.read_bytes(),{'entry':0x202c870 if native else m['recovered_202c870'],'_ws_errorf':0x4fe0000});c=lib.cpu;c.reg_write(UC_X86_REG_CR4,0x600)
  for flags,ready in [(0,0),(0,1),(1,0)]:
   c.mem_write(0x28067c,struct.pack('<I',flags));c.mem_write(0x280650,struct.pack('<I',ready));assert lib.call('entry',result_bits=32)==0,(native,flags,ready)
 print('x64 BSP: three native/C early rejection paths avoid XGETBV when OSXSAVE is disabled.')
