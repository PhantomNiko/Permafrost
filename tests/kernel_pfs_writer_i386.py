#!/usr/bin/env python3
"""Compare IA32 allocation-entry writes, sentinel validation and callback status.

Pooka's Free Software License. Block callbacks use isolated scratch buffers.
"""
import argparse, json, struct, hashlib
from pathlib import Path
from kernel_scalars import Kernel
from unicorn import UC_HOOK_CODE
from unicorn.x86_const import UC_X86_REG_ECX, UC_X86_REG_EDX, UC_X86_REG_ESP, UC_X86_REG_EIP


def exercise(reference, source, mapping):
    symbols=json.loads(mapping.read_text());mask=(1<<64)-1;magic=0x4b4e494c54414650;cases=[]
    for current,total in [(0,2134),(1,2134),(2133,2134),(2134,2134),(0xffffffff,0x100000001),(0x100000000,0x100000001)]:
        for link in [0,1,current,total-1,total,*range(mask-10,mask+1)]:
            for first in [0,1,current,magic]:cases.append((current,total,first,link))
    outputs=[]
    for native,path in [(True,reference),(False,source)]:
        lib=Kernel(path.read_bytes(),{'entry':0x204c9b0 if native else symbols['recovered_204c9b0'],'_ws_errorf':0x4fe0000});c=lib.cpu;events=[];status=[0]
        def leave(value):
            sp=c.reg_read(UC_X86_REG_ESP);c.reg_write(UC_X86_REG_EIP,int.from_bytes(c.mem_read(sp,4),'little'));c.reg_write(UC_X86_REG_ESP,sp+4);c.reg_write(lib.result,value)
        def location(cpu,pc,size,user):
            sp=c.reg_read(UC_X86_REG_ESP);args=([c.reg_read(UC_X86_REG_ECX),c.reg_read(UC_X86_REG_EDX)]+list(struct.unpack('<3I',c.mem_read(sp+4,12))))if native else list(struct.unpack('<5I',c.mem_read(sp+4,20)))
            c.mem_write(args[4],bytes(8));leave(0)
        def io(cpu,pc,size,user):
            sp=c.reg_read(UC_X86_REG_ESP);args=struct.unpack('<4I',c.mem_read(sp+4,16));events.append((user,args));c.reg_write(lib.result,status[0])
        target=0x204b660 if native else symbols['recovered_204b660'];c.hook_add(UC_HOOK_CODE,location,begin=target,end=target)
        for pc,kind in [(0x3011000,'read'),(0x3012000,'write')]:c.mem_write(pc,b'\xc3');c.hook_add(UC_HOOK_CODE,io,kind,begin=pc,end=pc)
        rows=[]
        for value in [0,3,9]:
            status[0]=value
            for current,total,first,link in cases:
                reader=[0]*14;reader[0]=0x3004000;reader[1]=0x3011000;reader[2]=total&0xffffffff;reader[3]=total>>32;reader[12]=0x3005000;reader[13]=0x3012000
                c.mem_write(0x3000000,struct.pack('<14I',*reader));c.mem_write(0x3001000,struct.pack('<QQ',first,link));c.mem_write(0x3020000,b'\xa5'*0x20000);events.clear()
                result=lib.call('entry',0x3000000,current&0xffffffff,current>>32,0x3001000,0x3020000,result_bits=32)
                rows.append((result,events.copy(),hashlib.sha256(c.mem_read(0x3020000,0x20000)).digest()))
        outputs.append(rows)
    assert outputs[0]==outputs[1],next((i,n[:2],s[:2])for i,(n,s)in enumerate(zip(*outputs))if n!=s)
    print('IA32 PFS allocation writer:',len(outputs[0]),'native/C sentinel, bounds, scratch-byte and full-status comparisons passed.')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('reference',type=Path);p.add_argument('source',type=Path);p.add_argument('--map',type=Path,required=True);a=p.parse_args();exercise(a.reference,a.source,a.map)
