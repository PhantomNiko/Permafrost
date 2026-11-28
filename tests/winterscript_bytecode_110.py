#!/usr/bin/env python3
"""Compare complete standalone WinterScript bytecode serialization.
Pooka's Free Software License. Compiler and serializer execute without oracles.
"""
import argparse,struct
from pathlib import Path
from dll import DLL
from vm_fixtures import fixtures
from unicorn.arm64_const import UC_ARM64_REG_X8


def compile_script(path,code,api):
    lib=DLL(path,instruction_limit=200000000,poison_allocations=True,poison_stack=True,api_base=api)
    if lib.cpu_type in(7,0x1000007):
        for alias in(0x6800,0x280800):
            if alias not in lib.api_tables:lib.cpu.mem_write(alias,bytes(lib.cpu.mem_read(lib.api_tables[0],0x260)));lib.api_tables.append(alias)
    for address,text in((0x3001000,code.encode()),(0x3001100,b'[fixture]')):
        lib.cpu.mem_write(address-0x1000,text+b'\0')
        lib.cpu.mem_write(address,struct.pack('<3Q'if lib.wide else'<3I',address-0x1000,len(text),len(text)))
    vm,program,output=0x3100000,0x3130000,0x3120008
    lib.cpu.mem_write(vm,b'\xa5'*65536);lib.cpu.mem_write(output-8,b'BEFORE!!'+bytes(24 if lib.wide else 12)+b'AFTER!!!')
    lib.call('__ZN12WinterScriptC1Ev',vm)
    arguments=(vm,0x3001000,0x3001100)
    lib.cpu.mem_write(program-8,b'BEFORE!!'+bytes(4096)+b'AFTER!!!')
    if lib.cpu_type==0x100000c:lib.cpu.reg_write(UC_ARM64_REG_X8,program)
    else:arguments=(program,)+arguments
    lib.call('__ZN12WinterScript17compileToBytecodeERKN2wm6stringES3_',*arguments)
    assert bytes(lib.cpu.mem_read(program-8,8))==b'BEFORE!!'and bytes(lib.cpu.mem_read(program+4096,8))==b'AFTER!!!'

    arguments=(vm,program)
    if lib.cpu_type==0x100000c:lib.cpu.reg_write(UC_ARM64_REG_X8,output)
    else:arguments=(output,)+arguments
    lib.call('__ZNK12WinterScript17serialiseBytecodeERK15BytecodeProgram',*arguments)
    size=24 if lib.wide else 12
    assert bytes(lib.cpu.mem_read(output-8,8))==b'BEFORE!!'and bytes(lib.cpu.mem_read(output+size,8))==b'AFTER!!!'
    pointer,count,capacity=struct.unpack('<3Q'if lib.wide else'<3I',bytes(lib.cpu.mem_read(output,size)))
    assert 8<=count<=capacity<=0x1000000,(path,count,capacity)
    bytecode=bytes(lib.cpu.mem_read(pointer,count));assert bytecode[:4]==b'WSBC'
    # A complete deserialize/serialize cycle exercises the reader capture
    # tuples and cursor increments, not just writer output.
    loaded=0x3150000;roundtrip=0x3160000
    lib.cpu.mem_write(loaded,bytes(4096));lib.cpu.mem_write(roundtrip,bytes(size))
    arguments=(vm,output,0x3001100)
    if lib.cpu_type==0x100000c:lib.cpu.reg_write(UC_ARM64_REG_X8,loaded)
    else:arguments=(loaded,)+arguments
    lib.call('__ZN12WinterScript19deserialiseBytecodeERKN2wm6vectorIhEERKNS0_6stringE',*arguments)
    arguments=(vm,loaded)
    if lib.cpu_type==0x100000c:lib.cpu.reg_write(UC_ARM64_REG_X8,roundtrip)
    else:arguments=(roundtrip,)+arguments
    lib.call('__ZNK12WinterScript17serialiseBytecodeERK15BytecodeProgram',*arguments)
    data,length,capacity=struct.unpack('<3Q'if lib.wide else'<3I',bytes(lib.cpu.mem_read(roundtrip,size)))
    assert length==len(bytecode)and length<=capacity<=0x1000000
    assert bytes(lib.cpu.mem_read(data,length))==bytecode,'bytecode round trip differs'
    return bytecode


def exercise(reference,source,api):
    cases=[code for code,_ in fixtures('winterscript')]+['answer=6*7\nprint(answer)\nprint(2.5)\nprint("permafrost")\n']
    for index,code in enumerate(cases):
        native=compile_script(reference,code,api);actual=compile_script(source,code,api)
        assert native==actual,(index,len(native),len(actual),[(i,n,c)for i,(n,c)in enumerate(zip(native,actual))if n!=c][:20])
        print('WinterScript bytecode',index,'native/source serialization and round trip passed:',len(actual),'bytes',flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('reference',type=Path);p.add_argument('source',type=Path);p.add_argument('--api-base',type=lambda v:int(v,0),required=True);args=p.parse_args();exercise(args.reference,args.source,args.api_base)
