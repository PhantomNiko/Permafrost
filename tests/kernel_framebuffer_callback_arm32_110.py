#!/usr/bin/env python3
"""Compare ARM32 framebuffer callback rectangles and ownership guards.

Pooka's Free Software License. Hardware presentation is intercepted.
"""
import argparse,json,struct
from pathlib import Path
from kernel_scalars import Kernel
from unicorn import UC_HOOK_CODE
from unicorn.arm_const import UC_ARM_REG_R0,UC_ARM_REG_R1,UC_ARM_REG_R2,UC_ARM_REG_R3,UC_ARM_REG_PC,UC_ARM_REG_LR

def exercise(reference,source,mapping):
 symbols=json.loads(mapping.read_text());rows=[]
 for native,path in [(True,reference),(False,source)]:
  address=lambda a:a if native else symbols['_recovered_%x'%a]
  lib=Kernel(path.read_bytes(),{'present':address(0x404b6418),'_ws_errorf':0x4fe0000});c=lib.cpu;events=[];allowed=[1]
  registers=[UC_ARM_REG_R0,UC_ARM_REG_R1,UC_ARM_REG_R2,UC_ARM_REG_R3]
  def args():return tuple(c.reg_read(r)for r in registers)
  def hook(kind):
   def callback(cpu,pc,size,user):
    if kind in ['provider','platform']:events.append((kind,args()))
    if kind=='scope':events.append(('scope',args()[1:3]))
    if kind=='release':events.append(('release',))
    c.reg_write(UC_ARM_REG_R0,allowed[0]if kind=='scope'else 0);c.reg_write(UC_ARM_REG_PC,c.reg_read(UC_ARM_REG_LR))
   return callback
  for pc,kind in [(0x18000,'provider'),(address(0x40423c14),'framebuffer'),(address(0x40407ea8),'platform'),(address(0x404a84f8),'scope'),(address(0x404a87b8),'release')]:
   c.mem_write(pc,bytes.fromhex('1eff2fe1'));c.hook_add(UC_HOOK_CODE,hook(kind),begin=pc,end=pc)
  cases=[]
  for rect in [(0,0,1280,800),(7,13,241,37),(0,0,0,32),(1,1,32,0)]:
   for owner in [0,1]:
    for permission in [0,1]:
     for suppressed in [0,1]:
      c.mem_write(0x40688b2c,bytes([suppressed]));c.mem_write(0x406920ac,b'\1');c.mem_write(0x406920b0,struct.pack('<II',0x18000,owner)+bytes(248));c.mem_write(0x4066cf9c,bytes(4));allowed[0]=permission;events.clear();lib.call('present',*rect,result_bits=32);cases.append(list(events))
      providers=[event[1]for event in events if event[0]=='provider'];expected=bool(rect[2]and rect[3]and not suppressed and(not owner or permission));assert providers==([rect]if expected else[]),(native,rect,owner,permission,suppressed,events)
  rows.append(cases)
 assert rows[0]==rows[1]
 print('ARM32 framebuffer:',len(rows[0]),'native/C rectangles, empty updates, ownership, permission and suppression workflows passed.')
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('reference',type=Path);p.add_argument('source',type=Path);p.add_argument('--map',type=Path,required=True);a=p.parse_args();exercise(a.reference,a.source,a.map)
