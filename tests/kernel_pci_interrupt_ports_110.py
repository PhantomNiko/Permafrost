#!/usr/bin/env python3
"""Compare private PCI interrupt config ports and ECAM against native code.

Pooka's Free Software License. Hardware values and configuration records are synthetic.
"""
import argparse
import itertools
import json
from pathlib import Path
import struct
from kernel_scalars import Kernel
from unicorn import UC_HOOK_INSN
from unicorn.x86_const import UC_X86_INS_IN, UC_X86_INS_OUT


def exercise(architecture, reference, source, mapping):
    symbols = json.loads(mapping.read_text())
    wide = architecture=='x86_64'
    read, write, quiesce = (0x202e2e0,0x202e410,0x202e000) if wide else (0x202a180,0x202a2b0,0x2029e50)
    results = []
    for native,path in [(True,reference),(False,source)]:
        address = lambda a:a if native else symbols['recovered_%x'%a]
        lib = Kernel(path.read_bytes(),{'read':address(read),'write':address(write),
                                      'quiesce':address(quiesce),'_ws_errorf':0x4fe0000},native)
        cpu = lib.cpu
        events = []
        config = bytearray()
        selector = [0]
        def port_read(cpu,port,width,user):
            events.append(('in',port,width))
            if config and 0xcfc<=port<=0xcff:
                offset=(selector[0]&0xfc)+(port-0xcfc)
                return int.from_bytes(config[offset:offset+width],'little')
            return 0xa1b2c3d4 & ((1<<(width*8))-1)
        def port_write(cpu,port,width,value,user):
            events.append(('out',port,width,value))
            if port==0xcf8 and width==4:selector[0]=value
            elif config and 0xcfc<=port<=0xcff:
                offset=(selector[0]&0xfc)+(port-0xcfc)
                config[offset:offset+width]=value.to_bytes(width,'little')
        cpu.hook_add(UC_HOOK_INSN,port_read,None,1,0,UC_X86_INS_IN)
        cpu.hook_add(UC_HOOK_INSN,port_write,None,1,0,UC_X86_INS_OUT)
        rows = []
        for kind,offset,width,present in itertools.product([0,1,2],
                [0,1,2,3,4,0xfc,0xfd,0xfe,0xff,0x100], [0,1,2,3,4,8],[0,1]):
            descriptor = bytearray(16)
            descriptor[:4] = bytes([kind,3,7,2])
            struct.pack_into('<Q' if wide else '<I',descriptor,8 if wide else 4,
                             0x3002000 if kind==2 else 0)
            cpu.mem_write(0x3000000,bytes(descriptor))
            cpu.mem_write(0x3002000,bytes(range(256))+b'\xa5'*16)
            cpu.mem_write(0x3001000,b'\xa5'*32)
            events.clear()
            status = lib.call('read',0x3000000,offset,width,
                              0x3001008 if present else 0,result_bits=8)
            rows.append((status,tuple(events),bytes(cpu.mem_read(0x3001000,32))))
        for kind,offset,value in itertools.product([0,1,2],
                [0,1,2,3,4,0xfc,0xfd,0xfe,0xff,0x100], [0,0x1234,0xffff]):
            descriptor = bytearray(16)
            descriptor[:4] = bytes([kind,3,7,2])
            struct.pack_into('<Q' if wide else '<I',descriptor,8 if wide else 4,
                             0x3002000 if kind==2 else 0)
            cpu.mem_write(0x3000000,bytes(descriptor))
            cpu.mem_write(0x3002000,bytes(range(256))+b'\xa5'*16)
            events.clear()
            status = lib.call('write',0x3000000,offset,value,0,result_bits=8)
            rows.append((status,tuple(events),bytes(cpu.mem_read(0x3002000,272))))
        for kind,header,capability in itertools.product([1,2],[0,1,2,3],['absent','none','msi','msix','other']):
            config = bytearray(256)
            struct.pack_into('<I',config,0,0xffffffff if capability=='absent' else 0x56781234)
            struct.pack_into('<I',config,4,0 if capability=='none' else 0x100000)
            config[0xe]=header
            config[0x14 if header==2 else 0x34]=0x40
            config[0x40]={'msi':5,'msix':0x11}.get(capability,1)
            struct.pack_into('<H',config,0x42,0x8001)
            descriptor=bytearray(16);descriptor[:4]=bytes([kind,3,7,2])
            struct.pack_into('<Q'if wide else'<I',descriptor,8 if wide else 4,0x3002000)
            cpu.mem_write(0x3000000,bytes(descriptor));cpu.mem_write(0x3002000,bytes(config)+b'\xa5'*16)
            events.clear()
            status=lib.call('quiesce',0x3000000,result_bits=8)
            data=bytes(config) if kind==1 else bytes(cpu.mem_read(0x3002000,272))
            rows.append((status,tuple(events),data))
        results.append(rows)
    differences = [(i,n,s) for i,(n,s) in enumerate(zip(*results)) if n!=s]
    assert not differences, differences[:3]
    assert any(('in',0xcfc,4) in events for status,events,data in results[0])
    assert any(any(event[:3]==('out',0xcfc,2) for event in events)
               for status,events,data in results[0])
    print(architecture+': '+str(len(results[0]))+' native/C private PCI port and ECAM read/write workflows passed.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('architecture',choices=['i386','x86_64'])
    parser.add_argument('reference',type=Path)
    parser.add_argument('source',type=Path)
    parser.add_argument('--map',type=Path,required=True)
    args=parser.parse_args()
    exercise(args.architecture,args.reference,args.source,args.map)
