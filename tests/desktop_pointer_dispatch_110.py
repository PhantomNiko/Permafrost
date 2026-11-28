#!/usr/bin/env python3
"""Compare complete desktop pointer dispatch with native input frames.

Pooka's Free Software License. Window records and host services are synthetic.
"""
import argparse
from pathlib import Path
import struct
import sys
sys.path[:0] = [str(Path(__file__).resolve().parent),
               str(Path(__file__).resolve().parents[1]/'tools')]
from desktop_calendar import load
from native import inspect
from unicorn import UC_HOOK_CODE
from unicorn.x86_const import UC_X86_REG_RDI, UC_X86_REG_RSI, UC_X86_REG_ESP, UC_X86_REG_ECX
from unicorn.arm_const import UC_ARM_REG_R0, UC_ARM_REG_R1
from unicorn.arm64_const import UC_ARM64_REG_X0, UC_ARM64_REG_X1


def exercise(reference, source, library, output):
    original, _ = inspect(reference.read_bytes())
    compiled, _ = inspect(source.read_bytes())
    names = {name:address for address,name in original['symbols']+original['data_symbols']}
    symbols = {name:address for address,name in compiled['symbols']+compiled['data_symbols']}
    end = next(address+size for kind,address,size in original['sections'] if kind=='__text')
    cpu_type = original['cpu']
    assert cpu_type in (7, 0x1000007, 12), 'this fixture covers the three repaired targets'
    wide = cpu_type in (0x1000007, 0x100000c)
    pointer_format = '<Q' if wide else '<I'
    results = []
    for recovered, lib in enumerate(load(reference, source, output, library)):
        cpu = lib.cpu
        if recovered:
            lib.exports['initialize'] = lib.base+symbols['_pf_app_initialize']
            lib.call('initialize')

        def write(name, value, pointer=False):
            address = (lib.base+symbols['_pf_module_state']+names[name]-end
                       if recovered else lib.base+names[name])
            cpu.mem_write(address, struct.pack(pointer_format if pointer else '<I', value))

        record = bytearray(0x8000)
        record[:2] = b'\1\1'
        struct.pack_into('<I', record, 0x10, 6)
        struct.pack_into('<4i', record, 0x5c if wide else 0x50, 416, 266, 446, 270)
        struct.pack_into('<I', record, 0x69c0 if wide else 0x6990, 17)
        struct.pack_into('<2I', record, 0x6a08 if wide else 0x69d0, 440, 240)
        cpu.mem_write(0x3000000, bytes(record))
        cpu.mem_write(0x3010000, struct.pack(pointer_format, 0x3000000))
        cpu.mem_write(0x3020000, bytes(64))
        write('_gWindows', 0x3010000, True)
        write('_gWindowCapacity', 1)
        write('_gZOrder', 0x3020000, True)
        write('_gWindowMenuOrder', 0x3020000, True)
        write('_gDeskWidth', 1280)
        write('_gDeskHeight', 800)
        write('_gActiveWindow', 0)
        for name in ['_gDraggingWindow', '_gResizingWindow', '_gScrollingWindow',
                     '_gAppContentOnlyWindow']:
            write(name, 0xffffffff)
        tables = [0x82010800, 0x40010800] if cpu_type==0x100000c else [0x40010800] if cpu_type==12 else [0x280800, 0x6800]
        for table in tables:
            cpu.mem_write(table, struct.pack('<3I', 0x50414d57, 1, 0x300))
            cpu.mem_write(table+0x22c, struct.pack('<I', 0x18000))
        captured = []

        def event(cpu, address, size, user):
            if cpu_type==7:
                window, pointer = struct.unpack('<II', bytes(cpu.mem_read(cpu.reg_read(UC_X86_REG_ESP)+4, 8)))
            else:
                registers = {0x1000007:(UC_X86_REG_RDI,UC_X86_REG_RSI),
                             12:(UC_ARM_REG_R0,UC_ARM_REG_R1),
                             0x100000c:(UC_ARM64_REG_X0,UC_ARM64_REG_X1)}[cpu_type]
                window, pointer = [cpu.reg_read(reg) for reg in registers]
            assert 0x4f00000<=pointer<0x4ff0000, ('missing stack event buffer',hex(pointer))
            captured.append((window, bytes(cpu.mem_read(pointer,32))))
            cpu.reg_write(lib.result,1)

        code = struct.pack('<I', 0xe12fff1e if cpu_type==12 else 0xd65f03c0)
        cpu.mem_write(0x18000, code if cpu_type in (12,0x100000c) else b'\xc3')
        cpu.hook_add(UC_HOOK_CODE,event,begin=0x18000,end=0x18000)
        target = symbols['_recovered_%x'%(names['_handleInput']+0x10000000-original['base'])] if recovered else names['_handleInput']
        lib.exports['input'] = lib.base+target
        lib.instruction_limit = 100000000
        for active in [1,0]:
            for buttons in [0,1,0,2,3,7,0]:
                frame = bytearray(0x80)
                frame[0x74 if wide else 0x64] = active
                struct.pack_into('<4I',frame,0x5c if wide else 0x4c,640,440,buttons,0x10000)
                struct.pack_into('<2i',frame,0x6c if wide else 0x5c,-7,11)
                cpu.mem_write(0x3030000,bytes(frame))
                if cpu_type==7 and not recovered:
                    cpu.reg_write(UC_X86_REG_ECX,0x3030000)
                lib.call('input',0x3030000)
        results.append(captured)
    assert results[0]==results[1], results
    assert len(results[0])==14
    assert [struct.unpack('<8I',data)[6] for window,data in results[0][:7]]==[0,1,0,2,3,3,0]
    assert all(window==17 for window,data in results[0])
    assert struct.unpack('<8i',results[0][1][1])[:4]==(221,147,-7,11)
    print('Desktop pointer dispatch: 14 native/C full input frames match coordinates, deltas, buttons and flags.')


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('reference',type=Path)
    parser.add_argument('source',type=Path)
    parser.add_argument('--library',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    args = parser.parse_args()
    exercise(args.reference,args.source,args.library,args.output)
