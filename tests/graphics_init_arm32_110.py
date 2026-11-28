#!/usr/bin/env python3
"""Compare ARM32 virtio graphics startup and hardware failure rollback.

Pooka's Free Software License. PCI, MMIO and DMA use synthetic devices.
GPU command submission is intercepted; ring submission is tested separately.
"""
from pathlib import Path
import sys,struct,json
sys.path[:0]=[str(Path(__file__).resolve().parent),str(Path(__file__).resolve().parents[1]/'tools')]
from dll import DLL
from native import inspect
from unicorn import UC_HOOK_CODE
from unicorn.arm_const import *

def run(path,readonly,fail_write=None,fail_dma=None):
 lib=DLL(path);c=lib.cpu;m,_=inspect(path.read_bytes());symbols={n:lib.base+a for a,n in m['symbols']+m['data_symbols']};native='_qemu_graphics_visit_pci'in symbols;lib.exports['visit']=symbols['_qemu_graphics_visit_pci'if native else'_recovered_1000494c'];anchor=lib.base+0x7db4 if native else symbols['_pf_module_state'];data=lambda off:anchor+off;c.mem_write(data(0x34c),struct.pack('<I',0x2e0000))
 api,record=0x2e0000,0x2e1000;cfg=bytearray(256);struct.pack_into('<I',cfg,0,0x10501af4);struct.pack_into('<I',cfg,0x10,0x10008000);cfg[0x34]=0x40
 for at,next,type,offset,length in [(0x40,0x50,1,0,56),(0x50,0x68,2,0x1000,4),(0x68,0x78,3,0x2000,1),(0x78,0,4,0x3000,8)]:
  cfg[at:at+5]=bytes([9,next,20 if type==2 else 16,type,0]);struct.pack_into('<II',cfg,at+8,offset,length)
 struct.pack_into('<I',cfg,0x60,4)
 dev=bytearray(44);dev[:3]=bytes([0,3,0]);struct.pack_into('<HH',dev,4,0x1af4,0x1050);dev[8]=1;struct.pack_into('<I',dev,20,0x10008000);c.mem_write(record,bytes(dev));c.mem_write(api,struct.pack('<III',0x54584b57,1100000,248)+bytes(248))
 commands=[];reads=[];writes=[];maps=[];selected=[0];status=[0];qsize=[8];qenabled=[0];write_count=[0]
 def args(n):
  values=[c.reg_read(r)for r in [UC_ARM_REG_R0,UC_ARM_REG_R1,UC_ARM_REG_R2,UC_ARM_REG_R3][:n]]
  if n>4:values+=list(struct.unpack('<'+'I'*(n-4),c.mem_read(c.reg_read(UC_ARM_REG_SP),4*(n-4))))
  return values
 def hook(slot):
  def call(cpu,pc,size,user):
   value=1
   if slot==23:
    bus,device,fn,offset,width,out=args(6);v=int.from_bytes(cfg[offset:offset+width],'little');c.mem_write(out,struct.pack('<I',v));reads.append((offset,width))
   elif slot==24:
    bus,device,fn,offset,width,v=args(6);cfg[offset:offset+width]=v.to_bytes(4,'little')[:width]
   elif slot in [25,46]:
    low,high,span,out=args(4);assert(low,high)==(0x10008000,0),(native,low,high);c.mem_write(out,struct.pack('<I',0x120000))
   elif slot in [26,47]:
    address,width,out=args(3);offset=address-0x120000
    values={4:(0 if selected[0]==0 else 1|readonly),0x14:status[0],0x12:2,0x15:0,0x18:qsize[0],0x1c:qenabled[0],0x1e:0,0x3000:65536,0x3004:0}
    assert offset in values,(native,'read',hex(address),width);c.mem_write(out,struct.pack('<I',values[offset]))
   elif slot in [27,48]:
    address,width,v=args(3);offset=address-0x120000;assert 0<=offset<0x4000,(native,'write',hex(address),width,v);value=int(write_count[0]!=fail_write);write_count[0]+=1;writes.append((offset,width,v,value))
    if not value:c.reg_write(lib.result,0);return
    if offset==0:selected[0]=v
    if offset==0x14:status[0]=v
    if offset==0x18:qsize[0]=v
    if offset==0x1c:qenabled[0]=v
   elif slot==28:
    requester,pointer,length,low,high=args(5);physical=0x200000+len(maps)*0x1000;value=int(len(maps)!=fail_dma);maps.append(length)
    if value:c.mem_write(low,struct.pack('<I',physical));c.mem_write(high,bytes(4))
   c.reg_write(lib.result,value)
  return call
 for slot in [23,24,25,26,27,28,29,30,46,47,48]:
  pc=0x18000+slot*16;c.mem_write(pc,bytes.fromhex('1eff2fe1'));c.hook_add(UC_HOOK_CODE,hook(slot),begin=pc,end=pc);c.mem_write(api+slot*4,struct.pack('<I',pc))
 def submit(cpu,pc,size,user):
  request,length,out=args(3);commands.append((request,length));c.mem_write(out,struct.pack('<I',0x1101));c.mem_write(data(0x84c)+24,struct.pack('<6I',0,0,1280,800,1,0));c.reg_write(lib.result,1);c.reg_write(UC_ARM_REG_PC,c.reg_read(UC_ARM_REG_LR))
 target=symbols['_qemu_graphics_queue_submit'if native else'_recovered_10006be0'];c.hook_add(UC_HOOK_CODE,submit,begin=target,end=target)
 lib.call('visit',api,record,result_bits=32)
 return struct.unpack('<I',c.mem_read(data(0x41c),4))[0],reads,writes,maps,commands
if __name__=='__main__':
 import argparse
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('reference',type=Path);p.add_argument('source',type=Path);a=p.parse_args();count=0
 for feature in [0,2]:
  for fail_write,fail_dma in [(None,None)]+[(i,None)for i in range(21)]+[(None,i)for i in range(3)]:
   ref=run(a.reference,feature,fail_write,fail_dma);src=run(a.source,feature,fail_write,fail_dma)
   assert ref==src,(feature,fail_write,fail_dma,ref,src)
   assert ref[0]==int(fail_write is None and fail_dma is None),(feature,fail_write,fail_dma,ref[0])
   count+=1
 print('ARM32 GPU startup:',count,'native/C PCI, negotiation, DMA, queue-address and failure rollback workflows passed.')
