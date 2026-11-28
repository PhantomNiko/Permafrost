#!/usr/bin/env python3
"""Compare real module argument parsing, CSV flattening and ownership.

Pooka's Free Software License. Only allocation and host console I/O are oracles;
tokenization, expressions, table conversion and the provider parser execute.
"""
import argparse
from pathlib import Path
import struct
import sys
sys.path[:0]=[str(Path(__file__).resolve().parent),str(Path(__file__).resolve().parents[1]/'tools')]
from dll import DLL
from kernel_scalars import Kernel
from native import inspect
from unicorn import UC_HOOK_CODE
from unicorn import x86_const as x,arm_const as a,arm64_const as b

CASES=[b'{}',b'{"snow"}',b'{"snow","fall",42,false}',
       b'{Script="hello.lua",Monitor=false}',
       b'{Input="input",Output="output",Operation="Compress"}',
       b'{Field={"one","two"}}',b'{Field={A=1,B=2}}',
       b'{Field="snow,fall"}',b'{Field={"snow,fall","rain"}}']
CASES += [b'{Field=""}',b'{Field=null}',b'{Field=true}',b'{Field=-19}',
          b'{Field=2.5}',b'{Field=2+3*4}',b'{Field="snow fall.lua"}',
          b'{Script="\\Home\\snow.lua",Monitor=false}',
          b'{Field="say '+bytes([92,34])+b'snow'+bytes([92,34])+b'"}',b'{Field={}}',b'{Field={""}}',
          b'{Field={"a,b","c,d"}}',b'{Field={A="a,b",B="c,d"}}',
          b'{"a,b",{"one","two"},false}',b'{Field={A={1,2},B={3,4}}}',
          b'{Field="'+b'snow'*256+b'"}']



def exercise(kernel, reference, source):
    km,_=inspect(kernel.read_bytes());names={n:v for v,n in km['symbols']+km['data_symbols']}
    rm,_=inspect(reference.read_bytes());original={n:v-rm['base'] for v,n in rm['symbols']}
    results=[]
    for native,path in [(True,reference),(False,source)]:
        lib=Kernel(kernel.read_bytes(),{'_ws_errorf':0x4fe0000});cpu=lib.cpu
        wide=lib.wide;word='Q'if wide else'I';width=8 if wide else 4
        arm=lib.cpu_type in(12,0x100000c)
        registers=([a.UC_ARM_REG_R0,a.UC_ARM_REG_R1,a.UC_ARM_REG_R2,a.UC_ARM_REG_R3]if lib.cpu_type==12 else
                   [b.UC_ARM64_REG_X0,b.UC_ARM64_REG_X1,b.UC_ARM64_REG_X2,b.UC_ARM64_REG_X3]if arm else
                   [x.UC_X86_REG_RDI,x.UC_X86_REG_RSI,x.UC_X86_REG_RDX,x.UC_X86_REG_RCX])
        mod=DLL(path,load_base=0x1000000);mm,memory=inspect(path.read_bytes())
        cpu.mem_write(mod.base,bytes(mod.cpu.mem_read(mod.base,len(memory))))
        symbols={n:mod.base+v-mm['base']for v,n in mm['symbols']+mm['data_symbols']}
        allocs={};cursor=0x3100000;events=[]
        def text(pointer):
            if not pointer:return b''
            result=bytearray()
            while len(result)<65536:
                value=cpu.mem_read(pointer+len(result),1)[0]
                if not value:return bytes(result)
                result.append(value)
            raise AssertionError('unbounded text')
        def arg(i):
            if lib.cpu_type==7:
                return int.from_bytes(cpu.mem_read(cpu.reg_read(x.UC_X86_REG_ESP)+4+i*4,4),'little')
            return cpu.reg_read(registers[i])
        def leave(value):
            if arm:target=cpu.reg_read(a.UC_ARM_REG_LR if lib.cpu_type==12 else b.UC_ARM64_REG_LR)
            else:
                reg=x.UC_X86_REG_RSP if wide else x.UC_X86_REG_ESP
                sp=cpu.reg_read(reg);target=int.from_bytes(cpu.mem_read(sp,width),'little');cpu.reg_write(reg,sp+width)
            cpu.reg_write(lib.result,value);cpu.reg_write(lib.pc,target)
        def allocate(size):
            nonlocal cursor
            assert size<0x1000000,size
            pointer=cursor;cursor=(pointer+max(size,1)+15)&-16;allocs[pointer]=size;return pointer
        def malloc(c,v,z,u):leave(allocate(arg(0)))
        def realloc(c,v,z,u):
            old,size=arg(0),arg(1);pointer=allocate(size)
            if old:cpu.mem_write(pointer,bytes(cpu.mem_read(old,min(size,allocs[old]))));allocs.pop(old)
            leave(pointer)
        def free(c,v,z,u):
            pointer=arg(0);assert pointer==0 or pointer in allocs,('invalid free',hex(pointer));allocs.pop(pointer,None);leave(0)
        def zero(c,v,z,u):leave(0)
        def log(c,v,z,u):events.append(text(arg(0)));leave(0)
        def push(c,v,z,u):events.append(bytes(cpu.mem_read(arg(0),arg(1))));leave(0)
        def count(c,v,z,u):
            if lib.cpu_type==12:cpu.reg_write(a.UC_ARM_REG_R1,0)
            leave(len(events))
        hooks={'_malloc':malloc,'_realloc':realloc,'_free':free,'_console_log':log,
               '_console_push_line_n':push,'_console_log_count':count,
               '_scheduler_api_entry_checkpoint':zero,'_scheduler_preempt_checkpoint':zero,
               '_wm_platform_smp_current_cpu_index':zero,'_wm_platform_ticks':zero}
        for name,fn in hooks.items():
            if name in names:
                address=names[name];cpu.hook_add(UC_HOOK_CODE,fn,begin=address,end=address)
        context=bytearray(64 if wide else 40);struct.pack_into('<3I',context,0,0x444f4d4b,1100000,len(context))
        struct.pack_into('<'+word,context,0x38 if wide else 36,0x19000)
        struct.pack_into('<'+word,context,0x18 if wide else 20,0x19010)
        cpu.mem_write(0x3008000,bytes(context))
        cpu.hook_add(UC_HOOK_CODE,lambda c,v,z,u:leave(names['_gWinterShellHost']),begin=0x19000,end=0x19000)
        cpu.hook_add(UC_HOOK_CODE,lambda c,v,z,u:leave(1),begin=0x19010,end=0x19010)
        lib.exports=dict(mod.exports)
        descriptor=lib.call('_winterboot_kmod_descriptor',result_bits=width*8)
        assert lib.call('_winterboot_kmod_init',0x3008000,descriptor,result_bits=32)==1
        def entry(name):return mod.base+original[name]if native else symbols['_recovered_%x'%(0x10000000+original[name])]
        lib.exports['parse']=entry('_ws_parse_launch_arguments');lib.exports['release']=entry('_ws_launch_arguments_free')
        rows=[]
        for case in CASES:
            cpu.mem_write(0x3004000,bytes(512));cpu.mem_write(0x3000000,case+b'\0')
            cpu.mem_write(0x3006000,b'BEFORE!!'+bytes(2*width)+b'AFTER!!!');baseline=set(allocs)
            status=lib.call('parse',0x3004000,0x3000000,0x3006008,result_bits=8)
            count_value,items=struct.unpack('<2'+word,bytes(cpu.mem_read(0x3006008,2*width)))
            assert count_value<100,(path,case,status,count_value)
            values=[text(int.from_bytes(cpu.mem_read(items+i*width,width),'little'))for i in range(count_value)]
            assert bytes(cpu.mem_read(0x3006000,8))==b'BEFORE!!'
            assert bytes(cpu.mem_read(0x3006008+2*width,8))==b'AFTER!!!'
            rows.append((status,values));print(path.name,case,status,values,flush=True)
            lib.call('release',0x3006008,result_bits=32)
            assert bytes(cpu.mem_read(0x3006008,2*width))==bytes(2*width)
            # Failed parses retain parser diagnostics; successful calls release
            # their complete AST, CSV temporaries and argument vector.
            if status:assert set(allocs)==baseline,(path,case,'leaked ownership',set(allocs)-baseline)
        results.append(rows)
    assert results[0]==results[1],[(case,n,s)for case,n,s in zip(CASES,*results)if n!=s]
    assert results[0][3]==(1,[b'Script=hello.lua',b'Monitor=false'])
    print('WinterShell launch arguments: native/C CSV, table, array and ownership workflows match.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ['kernel','reference','source']:parser.add_argument(name,type=Path)
    args=parser.parse_args();exercise(args.kernel,args.reference,args.source)
