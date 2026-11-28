#!/usr/bin/env python3
"""Compare storage callback arguments and owner leases with the native kernel.

Pooka's Free Software License. Callbacks and lease admission are controlled fixtures.
"""
import argparse
import itertools
import json
from pathlib import Path
import struct
from kernel_scalars import Kernel
from unicorn import UC_HOOK_CODE
from unicorn.x86_const import UC_X86_REG_RDI, UC_X86_REG_RSI, UC_X86_REG_RDX, UC_X86_REG_RCX, UC_X86_REG_ECX, UC_X86_REG_EDX, UC_X86_REG_ESP, UC_X86_REG_RSP
from unicorn.arm_const import UC_ARM_REG_R0, UC_ARM_REG_R1, UC_ARM_REG_R2, UC_ARM_REG_R3, UC_ARM_REG_LR
from unicorn.arm64_const import UC_ARM64_REG_X0, UC_ARM64_REG_X1, UC_ARM64_REG_X2, UC_ARM64_REG_X3, UC_ARM64_REG_LR


def exercise(architecture,reference,source,mapping):
    settings={
        'i386':(0x20cc270,0x20cc1f0,0x209c330,0x209c560),
        'x86_64':(0x20dd5d0,0x20dd540,0x20ae7c0,0x20aea20),
        'armv7':(0x404db6e8,0x404db644,0x404a84f8,0x404a87b8),
        'arm64':(0x82474a54,0x824749f0,0x8245b25c,0x8245b3d8)}
    read,write,enter,leave=settings[architecture]
    read_bytes,write_bytes={'i386':(0x20e40c0,0x20cc050),'x86_64':(0x20f71e0,0x20dd390),'armv7':(0x404f7a70,0x404db450),'arm64':(0x824826dc,0x824748c8)}[architecture]
    symbols=json.loads(mapping.read_text());wide=architecture in ['x86_64','arm64'];word=8 if wide else 4
    results=[]
    for native,path in [(True,reference),(False,source)]:
        address=lambda a:a if native else symbols[('_'if architecture.startswith('arm')else'')+'recovered_%x'%a]
        lib=Kernel(path.read_bytes(),{'read':address(read),'write':address(write),'read_bytes':address(read_bytes),'write_bytes':address(write_bytes),'_ws_errorf':0x4fe0000},native)
        cpu=lib.cpu;events=[];state={'allow':1,'context':None,'bytes':False,'disk':bytearray()}
        def arguments(count,private=False):
            if architecture=='i386':
                sp=cpu.reg_read(UC_X86_REG_ESP)
                stack=lambda n:list(struct.unpack('<'+'I'*n,bytes(cpu.mem_read(sp+4,4*n))))
                if native and private:
                    return [cpu.reg_read(UC_X86_REG_ECX),cpu.reg_read(UC_X86_REG_EDX)][:count]+stack(max(0,count-2))
                return stack(count)
            regs={'x86_64':[UC_X86_REG_RDI,UC_X86_REG_RSI,UC_X86_REG_RDX,UC_X86_REG_RCX],
                  'armv7':[UC_ARM_REG_R0,UC_ARM_REG_R1,UC_ARM_REG_R2,UC_ARM_REG_R3],
                  'arm64':[UC_ARM64_REG_X0,UC_ARM64_REG_X1,UC_ARM64_REG_X2,UC_ARM64_REG_X3]}[architecture]
            return [cpu.reg_read(reg) for reg in regs[:count]]
        def finish(value):
            cpu.reg_write(lib.result,value)
            if architecture.startswith('arm'):
                cpu.reg_write(lib.pc,cpu.reg_read(UC_ARM64_REG_LR if wide else UC_ARM_REG_LR))
            else:
                reg=UC_X86_REG_RSP if wide else UC_X86_REG_ESP;sp=cpu.reg_read(reg)
                cpu.reg_write(lib.pc,int.from_bytes(cpu.mem_read(sp,word),'little'));cpu.reg_write(reg,sp+word)
        def lease(cpu,pc,size,user):
            owner,permission,callback,context=arguments(4,True)
            assert 0x4f00000<context<0x4ff0000
            events.append(('enter',owner,permission,callback));state['context']=context
            cpu.mem_write(context,b'\x5a'*8);finish(state['allow'])
        def release(cpu,pc,size,user):
            context=arguments(1,True)[0];assert context==state['context']
            assert bytes(cpu.mem_read(context,8))==b'\x5a'*8
            events.append(('leave',));finish(0)
        def callback(cpu,pc,size,user):
            index,lba,buffer,count=arguments(4)
            if state['bytes']:
                assert 0<=lba<8 and 0<count<=8,(architecture,native,state.get('case'),index,lba,hex(buffer),count)
                offset=lba*512;length=count*512
                if user=='write':state['disk'][offset:offset+length]=bytes(cpu.mem_read(buffer,length))
                else:cpu.mem_write(buffer,bytes(state['disk'][offset:offset+length]))
                events.append((user,index,lba,'scratch'if 0x4f00000<buffer<0x4ff0000 else buffer,count))
            else:events.append(('callback',index,lba,buffer,count))
            finish(0x11223301)
        ret=struct.pack('<I',0xe12fff1e if architecture=='armv7'else 0xd65f03c0)if architecture.startswith('arm')else b'\xc3'
        cpu.mem_write(0x18000,ret);cpu.mem_write(0x18100,ret)
        for pc,hook,user in [(address(enter),lease,None),(address(leave),release,None),(0x18000,callback,'read'),(0x18100,callback,'write')]:
            cpu.hook_add(UC_HOOK_CODE,hook,user,begin=pc,end=pc)
        rows=[]
        for operation,present,owned,allowed,lba,count in itertools.product(['read','write'],[0,1],[0,1],[0,1],[0,123,0xffffffff],[0,1,128]):
            record=bytearray(0x180);struct.pack_into('<I',record,0x44,0xabcdef12)
            slot=(0x50 if operation=='read'else 0x58)if wide else(0x4c if operation=='read'else 0x50)
            struct.pack_into('<Q'if wide else'<I',record,slot,0x18000 if present else 0)
            struct.pack_into('<Q'if wide else'<I',record,0x68 if wide else 0x58,owned)
            cpu.mem_write(0x3000000,bytes(record));events.clear();state.update(allow=allowed,context=None)
            status=lib.call(operation,0x3000000,lba,0x3001000,count,result_bits=8)
            called=bool(present and (not owned or allowed))
            assert status==int(called)
            callbacks=[event for event in events if event[0]=='callback']
            assert callbacks==([('callback',0xabcdef12,lba,0x3001000,count)]if called else [])
            rows.append((status,tuple(events)))
        for operation,owned,lba,length in itertools.product(['read_bytes','write_bytes'],[0,1],[0,1],[1,7,511,512,513,1025]):
            record=bytearray(0x180);record[0x40]=1;struct.pack_into('<II',record,0x44,0xabcdef12,8)
            struct.pack_into('<QQ'if wide else'<II',record,0x50 if wide else 0x4c,0x18000,0x18100)
            struct.pack_into('<Q'if wide else'<I',record,0x68 if wide else 0x58,owned)
            cpu.mem_write(0x3000000,bytes(record));cpu.mem_write(0x3001000,b'\xa5'*8+bytes((n*17)&255 for n in range(length))+b'\xa5'*8)
            state.update(allow=1,context=None,bytes=True,disk=bytearray((n*7)&255 for n in range(4096)))
            state['case']=(operation,owned,lba,length);events.clear();status=lib.call(operation,0x3000000,lba,0x3001008,length,0,result_bits=8)
            output=bytes(cpu.mem_read(0x3001000,length+16));assert output[:8]==b'\xa5'*8 and output[-8:]==b'\xa5'*8
            assert status==1,(architecture,native,operation,owned,lba,length)
            payload=bytes((n*17)&255 for n in range(length))
            if operation=='read_bytes':assert output[8:-8]==bytes(((lba*512+n)*7)&255 for n in range(length))
            else:assert bytes(state['disk'][lba*512:lba*512+length])==payload
            rows.append((status,tuple(events),output,bytes(state['disk'])))
        results.append(rows)
    differences=[(i,n,s) for i,(n,s) in enumerate(zip(*results)) if n!=s]
    assert not differences,differences[:3]
    assert any(len(events)==3 and events[0][0]=='enter' and events[-1][0]=='leave' for status,events in results[0][:144])
    print(architecture+': '+str(len(results[0]))+' native/C callback, lease and partial-sector read/write workflows match.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('architecture',choices=['i386','x86_64','armv7','arm64'])
    parser.add_argument('reference',type=Path);parser.add_argument('source',type=Path)
    parser.add_argument('--map',type=Path,required=True)
    args=parser.parse_args();exercise(args.architecture,args.reference,args.source,args.map)
