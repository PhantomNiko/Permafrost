#!/usr/bin/env python3
"""Compare architectural IRQ entries against native register and frame behavior.

Pooka's Free Software License. IRET is observed before consuming the hardware
frame; the dispatcher deliberately overwrites every caller-saved register.
"""
import argparse
import json
from pathlib import Path
import random
import struct
from kernel_scalars import Kernel
from unicorn import UC_HOOK_CODE
from unicorn import x86_const as x


def exercise(reference, source, mapping):
    symbols = json.loads(mapping.read_text())
    names = 'RAX RCX RDX RBX RBP RSI RDI R8 R9 R10 R11 R12 R13 R14 R15'.split()
    registers = [getattr(x, 'UC_X86_REG_'+name) for name in names]
    caller = [getattr(x, 'UC_X86_REG_'+name) for name in
              'RAX RCX RDX RSI RDI R8 R9 R10 R11'.split()]
    rng = random.Random(110)
    fixtures = [(alignment, direction, [rng.getrandbits(64) for _ in names])
                for alignment in range(0, 32, 8) for direction in (0, 1)
                for _ in range(8)]
    results = []
    for native, path in ((True, reference), (False, source)):
        address = lambda value: value if native else symbols['recovered_%x' % value]
        kernel = Kernel(path.read_bytes(), {'_ws_errorf': 0x4fe0000}, native)
        cpu = kernel.cpu
        observations = []
        state = {}

        def dispatch(cpu, pc, size, user):
            sp = cpu.reg_read(x.UC_X86_REG_RSP)
            assert sp % 16 == 8
            assert not cpu.reg_read(x.UC_X86_REG_EFLAGS) & 0x400
            state['calls'].append((user, tuple(cpu.reg_read(r) for r in
                                                (x.UC_X86_REG_RDI, x.UC_X86_REG_RSI,
                                                 x.UC_X86_REG_RDX))))
            for index, reg in enumerate(caller):
                cpu.reg_write(reg, 0xabcdef0000000000+index)
            cpu.reg_write(x.UC_X86_REG_RSP, sp+8)
            cpu.reg_write(x.UC_X86_REG_RIP, int.from_bytes(cpu.mem_read(sp, 8), 'little'))

        for dispatcher in (0x200a5b0, 0x200a9c0, 0x200aa20):
            cpu.hook_add(UC_HOOK_CODE, dispatch, dispatcher,
                         begin=address(dispatcher), end=address(dispatcher))

        def boundary(cpu, pc, size, user):
            if bytes(cpu.mem_read(pc, size)) == b'\x48\xcf':
                state['return'] = (cpu.reg_read(x.UC_X86_REG_RSP),
                                   tuple(cpu.reg_read(r) for r in registers))
                cpu.emu_stop()
        cpu.hook_add(UC_HOOK_CODE, boundary)
        for entry, dispatcher in ((0x200af40, 0x200a5b0),
                                  (0x200af90, 0x200a9c0), (0x200afe0, 0x200aa20)):
            for alignment, direction, values in fixtures:
                sp = 0x4fc0000+alignment
                frame = struct.pack('<5Q', 0x4ff0000, 8, 0x202 | direction*0x400,
                                    sp+0x400, 16)
                cpu.mem_write(sp-512, b'\xa5'*512+frame+b'\x5a'*32)
                for register, value in zip(registers, values):
                    cpu.reg_write(register, value)
                cpu.reg_write(x.UC_X86_REG_RSP, sp)
                cpu.reg_write(x.UC_X86_REG_EFLAGS, 2 | direction*0x400)
                state.clear()
                state['calls'] = []
                cpu.emu_start(address(entry), kernel.stop, count=1000)
                assert state.get('return') == (sp, tuple(values)), (native, entry, state)
                assert state['calls'] == [(dispatcher, (values[6], values[5], values[2]))]
                assert bytes(cpu.mem_read(sp, len(frame)+32)) == frame+b'\x5a'*32
                assert bytes(cpu.mem_read(sp-512, 256)) == b'\xa5'*256
                observations.append((state['return'], state['calls']))
        results.append(observations)
    assert results[0] == results[1]
    print('x64 IRQ entries: 192 native/C register, dispatcher, alignment, direction-flag '
          'and intact interrupt-frame workflows passed.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('reference', type=Path)
    parser.add_argument('source', type=Path)
    parser.add_argument('--map', type=Path, required=True)
    args = parser.parse_args()
    exercise(args.reference, args.source, args.map)
