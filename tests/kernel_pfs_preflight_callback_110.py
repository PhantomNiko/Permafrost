#!/usr/bin/env python3
"""Compare directory preflight callback's argument and full status result.

Pooka's Free Software License. No guest storage is modified.
"""
import argparse, itertools, json
from pathlib import Path
from kernel_scalars import Kernel
from native import inspect


def exercise(reference, source, mapping):
    symbols = json.loads(mapping.read_text())
    cpu = inspect(reference.read_bytes())[0]['cpu']
    original = {7:0x20ce4d0,0x1000007:0x20df760,12:0x404ddb68,0x100000c:0x82475db8}[cpu]
    prefix = '_' if cpu in (12,0x100000c) else ''
    libs = [Kernel(path.read_bytes(), {'entry': entry, '_ws_errorf': 0x4fe0000}) for path, entry in
            [(reference, original), (source, symbols[prefix+'recovered_%x'%original])]]
    count = 0
    for values in itertools.product((0, 0x3000000), repeat=4):
        for poison in (0, 0xdeadbe00, 0xffffffff):
            outputs = []
            for lib in libs:
                lib.cpu.reg_write(lib.result, poison)
                outputs.append(lib.call('entry', *values, result_bits=32))
            assert outputs == [int(values[3] == 0)] * 2, (values, hex(poison), outputs)
            count += 1
    print('PFS preflight callback:', count, 'native/C four-argument and canonical 32-bit status comparisons passed.')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__); p.add_argument('reference', type=Path); p.add_argument('source', type=Path); p.add_argument('--map', type=Path, required=True); a = p.parse_args()
    exercise(a.reference, a.source, a.map)
