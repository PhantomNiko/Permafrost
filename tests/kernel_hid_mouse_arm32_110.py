#!/usr/bin/env python3
"""Compare ARM32 relative HID reports and signed QADD arithmetic with native code.

Pooka's Free Software License. No USB hardware is needed for report decoding.
"""
import argparse,json,struct,itertools,random
from pathlib import Path
from kernel_scalars import Kernel
from unicorn.arm_const import *

def exercise(reference,source,mapping):
 symbols=json.loads(mapping.read_text());rows=[];nativelib=None
 for native,path in [(True,reference),(False,source)]:
  lib=Kernel(path.read_bytes(),{'decode':0x4043cf04 if native else symbols['_recovered_4043cf04'],'_ws_errorf':0x4fe0000});c=lib.cpu;ctrl=0x3100000;c.mem_write(0x40532d58,struct.pack('<I',ctrl));c.mem_write(ctrl,bytes(0x30000));cases=[]
  if native:nativelib=lib
  for buttons,x,y,length in itertools.product(range(8),[-128,-33,-32,-1,0,1,31,32,127],[-128,-32,-1,0,1,32,127],[2,3,4]):
   c.mem_write(ctrl+0x28200,bytes([buttons,x&255,y&255,0]));c.mem_write(0x3000000,b'\xa5'*48);result=lib.call('decode',0x3000008,length,result_bits=32);out=bytes(c.mem_read(0x3000000,48));assert out[:8]==b'\xa5'*8 and out[40:]==b'\xa5'*8
   expected=struct.pack('<8I',2,buttons,0,0,max(-32,min(32,x))&0xffffffff,max(-32,min(32,y))&0xffffffff,0,0)
   assert result==(length>=3)and out[8:40]==(expected if length>=3 else b'\xa5'*32),(native,buttons,x,y,length,result,out)
   cases.append((result,out))
  rows.append(cases)
 assert rows[0]==rows[1]
 # Compare the reference QADD instruction itself with the C register-operand
 # adapter, including positive/negative overflow that HID clamping cannot reach.
 source_lib=lib;source_lib.exports['qadd']=symbols['_pf_arm_qadd32'];nc=nativelib.cpu
 values=[0,1,0x7fffffff,0x80000000,0xffffffff,0x7fffffe0,0x80000020]
 pairs=list(itertools.product(values,values));rng=random.Random(110);pairs += [(rng.getrandbits(32),rng.getrandbits(32))for _ in range(256)]
 for left,right in pairs:
  nc.reg_write(UC_ARM_REG_R5,left);nc.reg_write(UC_ARM_REG_R3,right);nc.emu_start(0x4043d0a8,0x4043d0ac,count=1);expected=nc.reg_read(UC_ARM_REG_R3);actual=source_lib.call('qadd',left,right,result_bits=32);assert actual==expected,(left,right,expected,actual)
 print('ARM32 HID:',len(rows[0]),'native/C signed relative reports and guards;',len(pairs),'native QADD/C overflow and operand comparisons passed.')
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('reference',type=Path);p.add_argument('source',type=Path);p.add_argument('--map',type=Path,required=True);a=p.parse_args();exercise(a.reference,a.source,a.map)
