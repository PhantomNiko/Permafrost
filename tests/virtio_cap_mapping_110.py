#!/usr/bin/env python3
"""Compare ARM64 virtio capability mapping arguments with native drivers.

Pooka's Free Software License. Reference binaries are test inputs only.
"""
import argparse, struct
from pathlib import Path
from dll import DLL
from native import inspect
from unicorn import UC_HOOK_CODE
from unicorn.arm64_const import UC_ARM64_REG_X0, UC_ARM64_REG_X1, UC_ARM64_REG_X2, UC_ARM64_REG_X3, UC_ARM64_REG_X4, UC_ARM64_REG_X5


def run(path, address, modern, high, offset, span, fail):
    lib = DLL(path); cpu = lib.cpu
    metadata, _ = inspect(path.read_bytes())
    symbols = {name: value for value, name in metadata['symbols']}
    entry = symbols.get('_qemu_kext_map_virtio_modern_cap', symbols.get('_recovered_%x' % (0x10000000 + address)))
    lib.exports['cap'] = lib.base + entry
    api, device, output = 0x2e0000, 0x2e1000, 0x2e2008
    cpu.mem_write(api, struct.pack('<3I', 0x54584b57, 1100000, 248) + bytes(244))
    record = bytearray(64); record[:3] = bytes([2, 3, 4])
    struct.pack_into('<II', record, 20, 0x10008004, high)
    cpu.mem_write(device, bytes(record)); cpu.mem_write(output - 8, b'\xa5' * 32)
    events = []
    registers = [UC_ARM64_REG_X0, UC_ARM64_REG_X1, UC_ARM64_REG_X2, UC_ARM64_REG_X3, UC_ARM64_REG_X4, UC_ARM64_REG_X5]
    def callback(slot):
        def hook(c, pc, size, user):
            args = [c.reg_read(r) for r in registers]
            if slot == 23:
                events.append((slot, tuple(args[:5])))
                c.mem_write(args[5], struct.pack('<I', 0x20009004 if args[3] == 16 else high))
            else:
                events.append((slot, tuple(args[:3])))
                c.mem_write(args[3], struct.pack('<Q' if slot == 46 else '<I', 0x123000))
            c.reg_write(lib.result, 0 if fail and slot != 23 else 1)
        return hook
    for slot in [23, 25, 46]:
        target = 0x18000 + slot * 16
        cpu.mem_write(target, struct.pack('<I', 0xd65f03c0))
        cpu.hook_add(UC_HOOK_CODE, callback(slot), begin=target, end=target)
        if slot != 46 or modern:
            cpu.mem_write(api + slot * 4, struct.pack('<I', target))
    result = lib.call('cap', api, device, 0, offset, span, output, result_bits=32)
    return result, bytes(cpu.mem_read(output - 8, 32)), events


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__); p.add_argument('reference', type=Path); p.add_argument('source', type=Path); a = p.parse_args()
    metadata, _ = inspect(a.reference.read_bytes())
    address = next(value for value, name in metadata['symbols'] if name == '_qemu_kext_map_virtio_modern_cap')
    count = 0
    for modern in [False, True]:
        for high in [0, 1]:
            for offset, span in [(0, 56), (0x1000, 0x200), (0xfffffff0, 32), (4, 0)]:
                for fail in [False, True]:
                    args = modern, high, offset, span, fail
                    expected, actual = run(a.reference, address, *args), run(a.source, address, *args)
                    assert expected == actual, (args, expected, actual)
                    count += 1
    print('Virtio capability mapping:', count, 'native/source BAR reread, address, span, output and failure comparisons passed.')
