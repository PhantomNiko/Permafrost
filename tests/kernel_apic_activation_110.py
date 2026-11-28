#!/usr/bin/env python3
"""Compare BSP APIC activation, register widths and IDT gates with native code.

Pooka's Free Software License. The xAPIC model accepts only aligned dword reads.
"""
import argparse
import itertools
import json
from pathlib import Path
import struct
from kernel_scalars import Kernel
from unicorn import UC_HOOK_CODE, UC_HOOK_MEM_READ, UC_HOOK_MEM_WRITE, UC_MEM_READ, UC_MEM_WRITE
from unicorn.x86_const import UC_X86_REG_IDTR, UC_X86_REG_RDX, UC_X86_REG_RSP, UC_X86_REG_ESP, UC_X86_REG_ECX, UC_X86_REG_EAX, UC_X86_REG_EDX


def exercise(architecture, reference, source, mapping):
    wide=architecture=='x86_64'
    entry,mapper=(0x202d5e0,0x2009040)if wide else(0x20291d0,0x2006bd0)
    mode,base,saved,physical,ready,vendor,records=(0x227eab0,0x227eab8,0x2525030,0x2525890,0x2525898,0x2525074,0x2138cb0)if wide else(0x2197828,0x219782c,0x241e030,0x241e810,0x241e818,0x241e074,0x2121c94)
    symbols=json.loads(mapping.read_text())
    inverse={address:int(name.removeprefix('recovered_'),16)
             for name,address in symbols.items() if name.startswith('recovered_')}
    results=[]
    for native,path in [(True,reference),(False,source)]:
        address=lambda a:a if native else symbols['recovered_%x'%a]
        lib=Kernel(path.read_bytes(),{'entry':address(entry),'_ws_errorf':0x4fe0000},native)
        cpu=lib.cpu
        events=[]
        msrs={}
        def mapped(cpu,pc,size,user):
            spreg=UC_X86_REG_RSP if wide else UC_X86_REG_ESP
            sp=cpu.reg_read(spreg)
            dest=cpu.reg_read(UC_X86_REG_RDX)if wide else int.from_bytes(cpu.mem_read(sp+(12 if native else 20),4),'little')
            cpu.mem_write(dest,struct.pack('<I',0x3003000))
            word=8 if wide else 4
            cpu.reg_write(spreg,sp+word)
            cpu.reg_write(lib.pc,int.from_bytes(cpu.mem_read(sp,word),'little'))
            cpu.reg_write(lib.result,1)
        cpu.hook_add(UC_HOOK_CODE,mapped,begin=address(mapper),end=address(mapper))
        def mmio(cpu,access,location,size,value,user):
            events.append((access,location-0x3003000,size,value if access==UC_MEM_WRITE else None))
            assert size==4 and location%16==0,('invalid APIC register access',hex(location),size)
            if access==UC_MEM_READ and location==0x30030a0:
                cpu.mem_write(location,bytes(cpu.mem_read(0x3003080,4)))
        cpu.hook_add(UC_HOOK_MEM_READ|UC_HOOK_MEM_WRITE,mmio,begin=0x3003000,end=0x3003fff)
        def msr_instruction(cpu,pc,size,user):
            opcode=bytes(cpu.mem_read(pc,2))
            if opcode not in (b'\x0f\x32',b'\x0f\x30'):return
            register=cpu.reg_read(UC_X86_REG_ECX)
            if opcode==b'\x0f\x32':
                value=msrs.get(register,0)
                if register==0x80a:value=msrs.get(0x808,0)
                events.append(('rdmsr',register,value))
                cpu.reg_write(UC_X86_REG_EAX,value&0xffffffff)
                cpu.reg_write(UC_X86_REG_EDX,value>>32)
            else:
                value=cpu.reg_read(UC_X86_REG_EAX)|(cpu.reg_read(UC_X86_REG_EDX)<<32)
                events.append(('wrmsr',register,value));msrs[register]=value
            cpu.reg_write(lib.pc,pc+2)
        cpu.hook_add(UC_HOOK_CODE,msr_instruction)
        rows=[]
        for x2,lvt,valid,limit,apic_id in itertools.product([0,1],[1,2,3,4,6],[0,1],[0,0xf0e if wide else 0x786,0xfff],[0,7]):
            cpu.reg_write(UC_X86_REG_IDTR,(0,0x3004000,limit,0))
            cpu.mem_write(0x3003000,bytes(4096))
            cpu.mem_write(0x3003020,struct.pack('<I',apic_id<<24))
            cpu.mem_write(0x3003030,struct.pack('<I',lvt<<16|0x14))
            cpu.mem_write(0x3004000,b'\xa5'*4112)
            cpu.mem_write(mode,bytes([x2]))
            cpu.mem_write(base,bytes(8 if wide else 4))
            cpu.mem_write(saved,struct.pack('<Q',0xfee00900))
            cpu.mem_write(physical,struct.pack('<Q',0xfee00000))
            cpu.mem_write(ready,bytes(4))
            cpu.mem_write(vendor,struct.pack('<I',2))
            cpu.mem_write(records,bytes(0x200))
            cpu.mem_write(records,struct.pack('<III',apic_id,0,valid))
            msrs.clear();msrs.update({0x1b:0xfee00900,0x802:apic_id,0x803:lvt<<16|0x14})
            events.clear()
            status=lib.call('entry',result_bits=8)
            gates=bytearray(cpu.mem_read(0x3004000,4112))
            if not native and wide:
                for vector in range(0xf0,0x100):
                    at=vector*16
                    if gates[at:at+16]==b'\xa5'*16:continue
                    low,selector,flags,mid,high,reserved=struct.unpack_from('<4H2I',gates,at)
                    handler=low|(mid<<16)|(high<<32)
                    handler=inverse[handler]
                    struct.pack_into('<4H2I',gates,at,handler&65535,selector,flags,
                                     (handler>>16)&65535,handler>>32,reserved)
            assert gates[4096:]==b'\xa5'*16
            rows.append((status,tuple(events),bytes(cpu.mem_read(0x3003000,4096)),
                         bytes(gates),bytes(cpu.mem_read(ready,4))))
        results.append(rows)
    differences=[(i,n[:2],s[:2]) for i,(n,s) in enumerate(zip(*results)) if n!=s]
    assert not differences,differences[:2]
    assert any(row[0]==1 and row[-1]==b'\1\0\0\0' for row in results[0])
    print(architecture+' BSP APIC: '+str(len(results[0]))+' native/C activation workflows match dword MMIO, masks, IDT gates and guards.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('architecture',choices=['i386','x86_64'])
    parser.add_argument('reference',type=Path)
    parser.add_argument('source',type=Path)
    parser.add_argument('--map',type=Path,required=True)
    args=parser.parse_args()
    exercise(args.architecture,args.reference,args.source,args.map)
