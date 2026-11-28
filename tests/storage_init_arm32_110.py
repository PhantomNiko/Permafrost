#!/usr/bin/env python3
"""Compare complete ARM32 virtio storage startup and hardware failure rollback.

Pooka's Free Software License. PCI, MMIO and DMA use synthetic devices.
"""
from pathlib import Path
import sys,struct,json
sys.path[:0]=[str(Path(__file__).resolve().parent),str(Path(__file__).resolve().parents[1]/'tools')]
from dll import DLL
from native import inspect
from unicorn import UC_HOOK_CODE
from unicorn.arm_const import *

def run(path,readonly,fail_write=None,fail_dma=None):
 lib=DLL(path);c=lib.cpu;m,_=inspect(path.read_bytes());symbols={n:lib.base+a for a,n in m['symbols']};native='_qemu_block_visit_pci'in symbols;lib.exports['visit']=symbols['_qemu_block_visit_pci'if native else'_recovered_10003c94']
 api,record=0x2e0000,0x2e1000;cfg=bytearray(256);struct.pack_into('<I',cfg,0,0x10421af4);struct.pack_into('<I',cfg,0x10,0x10008000);cfg[0x34]=0x40
 for at,next,type,offset,length in [(0x40,0x50,1,0,56),(0x50,0x68,2,0x1000,4),(0x68,0x78,3,0x2000,1),(0x78,0,4,0x3000,8)]:
  cfg[at:at+5]=bytes([9,next,20 if type==2 else 16,type,0]);struct.pack_into('<II',cfg,at+8,offset,length)
 struct.pack_into('<I',cfg,0x60,4)
 dev=bytearray(44);dev[:3]=bytes([0,3,0]);struct.pack_into('<HH',dev,4,0x1af4,0x1042);dev[8]=1;struct.pack_into('<I',dev,20,0x10008000);c.mem_write(record,bytes(dev));c.mem_write(api,struct.pack('<III',0x54584b57,1100000,248)+bytes(248))
 reads=[];writes=[];maps=[];selected=[0];status=[0];qsize=[8];qenabled=[0];write_count=[0]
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
    values={4:(readonly if selected[0]==0 else 1),0x14:status[0],0x12:2,0x15:0,0x18:qsize[0],0x1c:qenabled[0],0x1e:0,0x3000:65536,0x3004:0}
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
 result=lib.call('visit',api,record,result_bits=32)
 return result,reads,writes,maps
if __name__=='__main__':
 import argparse
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('reference',type=Path);p.add_argument('source',type=Path);a=p.parse_args();count=0
 for readonly in [0,512]:
  for fail_write,fail_dma in [(None,None)]+[(i,None)for i in range(21)]+[(None,i)for i in range(3)]:
   ref=run(a.reference,readonly,fail_write,fail_dma);src=run(a.source,readonly,fail_write,fail_dma)
   assert ref==src,(readonly,fail_write,fail_dma,ref,src)
   assert ref[0]==int(fail_write is None and fail_dma is None),(readonly,fail_write,fail_dma,ref[0])
   count+=1
 print('ARM32 modern storage:',count,'native/C PCI, MMIO negotiation, DMA, queue-address, admission and rollback workflows passed.')
