#!/usr/bin/env python3
"""Compare ARM32 vector routing, guarded fault returns and IRQ register state.

Pooka's Free Software License. The IRQ C dispatcher is a test boundary.
"""
import argparse, json, struct
from pathlib import Path
from kernel_scalars import Kernel
from unicorn import UC_HOOK_CODE
from unicorn.arm_const import *


def exercise(reference, source, mapping):
    symbols=json.loads(mapping.read_text());routes=[0x404455e4,0x404455f4,0x404455e4,0x40445664,0x4044562c,0x404455e4,0x4044566c,0x404455e4];all_results=[]
    for native,path in [(True,reference),(False,source)]:
        lib=Kernel(path.read_bytes(),{'_ws_errorf':0x4fe0000});c=lib.cpu
        address=lambda original:original if native else symbols['_recovered_%x'%original]
        seen=[]
        def route(cpu,pc,size,user):seen.append(user);c.emu_stop()
        hooks=[]
        for target in set(routes):hooks.append(c.hook_add(UC_HOOK_CODE,route,target,begin=address(target),end=address(target)))
        for slot,target in enumerate(routes):
            seen.clear();c.emu_start(0x404455a0+slot*4,lib.stop,count=8);assert seen==[target],(native,slot,seen)
        for hook in hooks:c.hook_del(hook)
        lib.exports['install']=address(0x404463a8)
        assert lib.call('install',result_bits=8)==1,(native,'VBAR installation verification')
        records=[]
        for target,mode,guard,adjust in [(0x404455f4,0x1b,1,0),(0x4044562c,0x17,2,4)]:
            for accepted in (False,True):
                c.reg_write(UC_ARM_REG_CPSR,mode|0xc0);c.reg_write(UC_ARM_REG_SP,0x4fdffc0);c.reg_write(UC_ARM_REG_LR,lib.stop+adjust);c.reg_write(UC_ARM_REG_SPSR,0x13|0xc0)
                for i,reg in enumerate([UC_ARM_REG_R0,UC_ARM_REG_R1,UC_ARM_REG_R2]):c.reg_write(reg,0xabc00000+i)
                c.mem_write(0x40533014,struct.pack('<II',guard if accepted else 0,0));seen.clear()
                hook=c.hook_add(UC_HOOK_CODE,route,'fatal',begin=address(0x404455e4),end=address(0x404455e4))
                c.emu_start(address(target),lib.stop,count=64);c.hook_del(hook)
                assert seen==([]if accepted else['fatal']),(native,target,accepted,seen)
                if accepted:
                    assert c.reg_read(UC_ARM_REG_PC)==lib.stop and c.reg_read(UC_ARM_REG_CPSR)&31==0x13
                    assert [c.reg_read(r)for r in [UC_ARM_REG_R0,UC_ARM_REG_R1,UC_ARM_REG_R2]]==[0xabc00000+i for i in range(3)]
                    assert bytes(c.mem_read(0x40533018,4))==struct.pack('<I',1)
                records.append((accepted,seen.copy()))
        # SRS saves the interrupted PC/CPSR on the supervisor stack. The IRQ
        # wrapper must preserve all integer and VFP registers around C dispatch.
        c.reg_write(UC_ARM_REG_CPSR,0x13|0xc0);c.reg_write(UC_ARM_REG_SP,0x4fdffc0);c.reg_write(UC_ARM_REG_LR,0x12345678)
        regs=[UC_ARM_REG_R0+i for i in range(13)]
        for i,reg in enumerate(regs):c.reg_write(reg,0xabcd0000+i)
        for i in range(32):c.reg_write(UC_ARM_REG_D0+i,0x1122334400000000+i)
        c.reg_write(UC_ARM_REG_FPSCR,0x01000000);c.reg_write(UC_ARM_REG_FPEXC,0x40000000)
        c.reg_write(UC_ARM_REG_CPSR,0x12|0xc0);c.reg_write(UC_ARM_REG_SP,0x4fcffc0);c.reg_write(UC_ARM_REG_LR,lib.stop+4);c.reg_write(UC_ARM_REG_SPSR,0x13|0xc0)
        calls=[]
        def dispatch(cpu,pc,size,user):
            calls.append(c.reg_read(UC_ARM_REG_R0))
            for reg in regs:c.reg_write(reg,0)
            for i in range(32):c.reg_write(UC_ARM_REG_D0+i,0)
            c.reg_write(UC_ARM_REG_FPSCR,0);c.reg_write(UC_ARM_REG_PC,c.reg_read(UC_ARM_REG_LR))
        pc=address(0x40445714);hook=c.hook_add(UC_HOOK_CODE,dispatch,begin=pc,end=pc);c.emu_start(address(0x4044566c),lib.stop,count=128);c.hook_del(hook)
        result=([c.reg_read(r)for r in regs],[c.reg_read(UC_ARM_REG_D0+i)for i in range(32)],c.reg_read(UC_ARM_REG_SP),c.reg_read(UC_ARM_REG_LR),c.reg_read(UC_ARM_REG_CPSR),c.reg_read(UC_ARM_REG_FPSCR),c.reg_read(UC_ARM_REG_FPEXC),calls)
        assert c.reg_read(UC_ARM_REG_PC)==lib.stop,(native,'IRQ did not return')
        all_results.append((records,result))
    assert all_results[0]==all_results[1],'exception return or IRQ state differs'
    print('ARM32 exceptions: eight vector routes, four guarded fault paths and full integer/VFP IRQ state match native.')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('reference',type=Path);p.add_argument('source',type=Path);p.add_argument('--map',type=Path,required=True);a=p.parse_args();exercise(a.reference,a.source,a.map)
