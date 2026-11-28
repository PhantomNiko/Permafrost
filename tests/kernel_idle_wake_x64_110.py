#!/usr/bin/env python3
"""Compare scheduler idle accounting and interrupt wake return with native code.

Pooka's Free Software License. HLT is resumed by a controlled interrupt model.
"""
import argparse
import itertools
import json
from pathlib import Path
import struct
from kernel_scalars import Kernel
from unicorn import UC_HOOK_CODE
from unicorn.x86_const import UC_X86_REG_RDI, UC_X86_REG_RSP, UC_X86_REG_EFLAGS


def exercise(reference,source,mapping):
    symbols=json.loads(mapping.read_text());results=[]
    for native,path in [(True,reference),(False,source)]:
        address=lambda a:a if native else symbols['recovered_%x'%a]
        lib=Kernel(path.read_bytes(),{'entry':address(0x20f5780),'_ws_errorf':0x4fe0000},native)
        cpu=lib.cpu;events=[];state={}
        def finish(value):
            sp=cpu.reg_read(UC_X86_REG_RSP);cpu.reg_write(UC_X86_REG_RSP,sp+8)
            cpu.reg_write(lib.pc,int.from_bytes(cpu.mem_read(sp,8),'little'));cpu.reg_write(lib.result,value)
        def checkpoint(cpu,pc,size,user):finish(0)
        def clock(cpu,pc,size,user):
            ready=state['ready'] if not state['woke'] else 1-state['ready']
            value=1000+state['delta'] if not state['woke'] else 123456789
            if ready:cpu.mem_write(cpu.reg_read(UC_X86_REG_RDI),struct.pack('<Q',value))
            events.append(('clock',ready,value if ready else 0));finish(ready)
        def ticks(cpu,pc,size,user):
            value=0x20 if state['woke'] else 0x10
            events.append(('ticks',value));finish(value)
        for target,hook in [(0x200d150,checkpoint),(0x20253e0,clock),(0x2010490,ticks)]:
            cpu.hook_add(UC_HOOK_CODE,hook,begin=address(target),end=address(target))
        def instruction(cpu,pc,size,user):
            if bytes(cpu.mem_read(pc,1))!=b'\xf4':return
            assert cpu.reg_read(UC_X86_REG_EFLAGS)&0x200
            events.append(('halt','wake'));state['woke']=True
            if state['cache']:cpu.mem_write(0x3000008,b'\1')
            cpu.reg_write(lib.pc,pc+1)
        cpu.hook_add(UC_HOOK_CODE,instruction)
        rows=[]
        cases=list(itertools.product([0,1],[0,1],[0,1],[0,1],[-1,0,1,54945,0x100000010],[0,1],[0,54944,0xffffffff]))
        for active,monotonic,interrupts,ready,delta,cache,fraction in cases:
            record=bytearray(0xc8);record[:8]=b'\xa5'*8;record[-8:]=b'\xa5'*8
            record[8]=active;record[9]=monotonic;record[8+0xb0]=1
            struct.pack_into('<Q',record,16,1000)
            struct.pack_into('<III',record,24,0xfffffff0,fraction,0xfffffff0)
            cpu.mem_write(0x3000000,bytes(record));cpu.reg_write(UC_X86_REG_EFLAGS,2|interrupts*0x200)
            state.update(woke=False,ready=ready,delta=delta,cache=cache);events.clear()
            lib.call('entry',0x3000008)
            output=bytes(cpu.mem_read(0x3000000,len(record)))
            assert output[:8]==output[-8:]==b'\xa5'*8
            assert events.count(('halt','wake'))==1
            assert bool(cpu.reg_read(UC_X86_REG_EFLAGS)&0x200)==bool(interrupts)
            rows.append((tuple(events),output))
        for mode in ['null','task','unarmed']:
            record=bytearray(0xc8);record[:8]=record[-8:]=b'\xa5'*8
            if mode=='task':struct.pack_into('<Q',record,8+0x20,1)
            record[8+0xb0]=int(mode!='unarmed');cpu.mem_write(0x3000000,bytes(record));events.clear()
            lib.call('entry',0 if mode=='null'else 0x3000008)
            assert not events and bytes(cpu.mem_read(0x3000000,len(record)))==bytes(record)
            rows.append((tuple(events),bytes(record)))
        results.append(rows)
    differences=[(i,n,s)for i,(n,s)in enumerate(zip(*results))if n!=s]
    assert not differences,differences[:2]
    print('x64 idle/wake: '+str(len(results[0]))+' native/C accounting, HLT return, interrupt-mask, cached wake and guard workflows match.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('reference',type=Path);parser.add_argument('source',type=Path)
    parser.add_argument('--map',type=Path,required=True)
    args=parser.parse_args();exercise(args.reference,args.source,args.map)
