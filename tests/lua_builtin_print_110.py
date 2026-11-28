#!/usr/bin/env python3
"""Execute Lua print through the interpreter and native callback vtable.
Pooka's Free Software License. Kernel line output is the only extra oracle.
"""
import argparse,struct
from pathlib import Path
from vm_library import evaluate
from unicorn import UC_HOOK_CODE
from unicorn import x86_const as x,arm_const as a,arm64_const as b


def execute(path,code,api):
    events=[]
    def setup(lib):
        cpu=lib.cpu
        if lib.cpu_type in(7,0x1000007):
            initial=lib.api_tables[0]
            for alias in(0x6800,0x280800):
                if alias not in lib.api_tables:
                    cpu.mem_write(alias,bytes(cpu.mem_read(initial,0x260)));lib.api_tables.append(alias)
        def output(c,address,size,user):
            pointer=(int.from_bytes(c.mem_read(c.reg_read(x.UC_X86_REG_ESP)+4,4),'little')if lib.cpu_type==7 else
                     c.reg_read(a.UC_ARM_REG_R0 if lib.cpu_type==12 else b.UC_ARM64_REG_X0 if lib.cpu_type==0x100000c else x.UC_X86_REG_RDI))
            text=bytearray()
            for i in range(1024):
                value=c.mem_read(pointer+i,1)[0]
                if not value:break
                text.append(value)
            else:raise AssertionError('unbounded console text')
            events.append(bytes(text));c.reg_write(lib.result,1)
        opcode=struct.pack('<I',0xe12fff1e if lib.cpu_type==12 else 0xd65f03c0)if lib.cpu_type in(12,0x100000c)else b'\xc3'
        cpu.mem_write(0x23000,opcode);cpu.hook_add(UC_HOOK_CODE,output,begin=0x23000,end=0x23000)
        for table in lib.api_tables:cpu.mem_write(table+0x40,struct.pack('<I',0x23000))
    return evaluate(path,'lua',code,api,setup),events


def exercise(reference,source,api):
    cases=[('answer=42;print(answer)',[b'42']),('answer=-12;print(answer)',[b'-12']),
           ('answer=2.5;print(answer)',[b'2.500000']),('answer=7;print("permafrost")',[b'permafrost']),
           ('answer=6;print(true);print(false)',[b'true',b'false']),
           ('answer=0;for i=1,3 do answer=answer+i;print(answer) end',[b'1',b'3',b'6'])]
    for code,expected in cases:
        print('Native script:',code,flush=True);native=execute(reference,code,api)
        print('C script:',code,flush=True);actual=execute(source,code,api)
        assert native[1]==expected,(code,native)
        assert actual==native,(code,native,actual)
        print('Lua interpreter/callback:',code,'passed.',flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('reference',type=Path);p.add_argument('source',type=Path);p.add_argument('--api-base',type=lambda v:int(v,0),required=True);args=p.parse_args();exercise(args.reference,args.source,args.api_base)
