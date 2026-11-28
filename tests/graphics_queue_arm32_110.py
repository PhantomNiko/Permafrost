#!/usr/bin/env python3
"""Compare ARM32 virtio GPU submission across byte and ring-index wraps.

Pooka's Free Software License. DMA and device completions are intercepted.
"""
import argparse,json,struct
from pathlib import Path
from dll import DLL
from native import inspect
from unicorn import UC_HOOK_CODE
from unicorn.arm_const import UC_ARM_REG_R0,UC_ARM_REG_R1,UC_ARM_REG_R2,UC_ARM_REG_R3,UC_ARM_REG_SP


def exercise(reference,source,profile_path,dma_high=0):
    profile=json.loads(profile_path.read_text());layout=json.loads(profile_path.with_name('recovery-layout.json').read_text());results=[]
    for native,path in [(True,reference),(False,source)]:
        lib=DLL(path);c=lib.cpu;m,_=inspect(path.read_bytes());symbols={n:lib.base+a-m['base']for a,n in m['symbols']+m['data_symbols']}
        anchor=0 if native else symbols['_pf_module_state']
        def data(offset):return lib.base+offset if native else anchor+0x10000000+offset-layout['translation']['state_base']
        lib.exports['submit']=symbols['_qemu_graphics_queue_submit'if native else '_recovered_10006be0']
        api=0x2e0000;c.mem_write(api,struct.pack('<3I',0x54584b57,1100000,248)+bytes(248))
        events=[]
        def args():return[c.reg_read(r)for r in (UC_ARM_REG_R0,UC_ARM_REG_R1,UC_ARM_REG_R2,UC_ARM_REG_R3)]+list(struct.unpack('<I',c.mem_read(c.reg_read(UC_ARM_REG_SP),4)))
        def dma(c,pc,size,user):
            requester,pointer,count,low,high=args();physical=0x210000 if pointer==data(0x8800)else 0x220000;assert pointer in [data(0x8800),data(0x8600)]
            c.mem_write(low,struct.pack('<I',physical));c.mem_write(high,struct.pack('<I',dma_high));c.reg_write(lib.result,1)
        def notify(c,pc,size,user):
            address,width,value,*_=args();assert (address,width,value)==(0x120000,2,0)
            old=struct.unpack('<H',c.mem_read(data(0x81ce),2))[0];new=(old+1)&65535
            c.mem_write(data(0x8502),struct.pack('<H',new));c.mem_write(data(0x8504)+(old&7)*8,struct.pack('<II',0,24));c.mem_write(data(0x8600),struct.pack('<I',0x1100))
            events.append(struct.unpack('<H',c.mem_read(data(0x8402),2))[0]);c.reg_write(lib.result,1)
        def okay(c,pc,size,user):c.reg_write(lib.result,1)
        for slot,callback in [(28,dma),(29,okay),(30,okay),(48,notify)]:
            pc=0x18000+16*slot;c.mem_write(pc,struct.pack('<I',0xe12fff1e));c.hook_add(UC_HOOK_CODE,callback,begin=pc,end=pc);c.mem_write(api+slot*4,struct.pack('<I',pc))
        c.mem_write(data(0x8100),struct.pack('<I',api));c.mem_write(data(0x8160),struct.pack('<I',0x120000));c.mem_write(data(0x8200),struct.pack('<I',3))
        values=[]
        for index in (0,7,254,255,256,257,511,512,65534,65535):
            c.mem_write(data(0x81cc),struct.pack('<HHI',index,index,1));c.mem_write(data(0x8204),bytes(4));c.mem_write(0x2f0000,bytes(4));events.clear()
            status=lib.call('submit',40,24,0x2f0000,result_bits=32);new=(index+1)&65535
            values.append((status,events.copy(),bytes(c.mem_read(0x2f0000,4)),bytes(c.mem_read(data(0x8300),32))))
            assert status==1 and events==[new],(native,index,status,events,new)
        results.append(values)
    assert results[0]==results[1],[(i,a,b)for i,(a,b)in enumerate(zip(*results))if a!=b]
    print('ARM32 GPU queues: ten native/source submissions preserve DMA descriptors and 16-bit indices across 255, 511 and 65535.')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('reference',type=Path);p.add_argument('source',type=Path);p.add_argument('--profile',type=Path,required=True);a=p.parse_args();exercise(a.reference,a.source,a.profile);exercise(a.reference,a.source,a.profile,1)
