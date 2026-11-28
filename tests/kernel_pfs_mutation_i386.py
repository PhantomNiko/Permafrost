#!/usr/bin/env python3
"""Compare IA32 PFS mutation completion, flush errors and quarantine state.

Pooka's Free Software License. Disk flushes use isolated callbacks.
"""
import argparse, itertools, json, struct
from pathlib import Path
from kernel_scalars import Kernel
from unicorn import UC_HOOK_CODE
from unicorn.x86_const import UC_X86_REG_ESP


def exercise(reference, source, mapping):
    symbols = json.loads(mapping.read_text()); outputs = []
    for native, path in [(True, reference), (False, source)]:
        lib = Kernel(path.read_bytes(), {'entry': 0x205b780 if native else symbols['recovered_205b780'], '_ws_errorf': 0x4fe0000}, native)
        cpu = lib.cpu; events = []; flush_result = [1]
        cpu.mem_write(0x18000, b'\xc3')
        def flush(c, pc, size, user):
            sp = c.reg_read(UC_X86_REG_ESP); events.append(struct.unpack('<I', c.mem_read(sp+4, 4))[0]); c.reg_write(lib.result, flush_result[0])
        cpu.hook_add(UC_HOOK_CODE, flush, begin=0x18000, end=0x18000)
        rows = []
        for active, mounted, partial, status, members, result in itertools.product((0,1),(0,1),(0,1),(0,3,17,0xffffffff),(0,1,2),(0,1,0x100,None)):
            state = bytearray(b'\xa5'*0xd8); struct.pack_into('<II', state, 0, 0x3001000, members); state[0xcc] = mounted; state[0xd3] = active; state[0xd4] = partial
            cpu.mem_write(0x3000000, bytes(state)); cpu.mem_write(0x3001000, bytes(2*0x790))
            for i in range(members):
                cpu.mem_write(0x3001000+i*0x790+0x770, struct.pack('<I', 0x3100000+i))
                cpu.mem_write(0x3001000+i*0x790+0x77c, struct.pack('<I', 0 if result is None else 0x18000))
            flush_result[0] = result or 0; events.clear()
            value = lib.call('entry', 0x3000000, status, result_bits=32)
            rows.append((value, bytes(cpu.mem_read(0x3000000, 0xd8)), events.copy()))
        outputs.append(rows)
    assert outputs[0] == outputs[1], next((i, n[0], c[0], n[2], c[2]) for i,(n,c) in enumerate(zip(*outputs)) if n != c)
    print('IA32 PFS mutation completion:', len(outputs[0]), 'native/C status, flush and quarantine comparisons passed.')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__); p.add_argument('reference', type=Path); p.add_argument('source', type=Path); p.add_argument('--map', type=Path, required=True); a = p.parse_args()
    exercise(a.reference, a.source, a.map)
