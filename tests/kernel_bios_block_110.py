#!/usr/bin/env python3
"""Compare native/C BIOS block-descriptor writability and media guards.

Pooka's Free Software License. The descriptor mirrors the source BIOS firmware.
"""
import argparse, json, struct
from pathlib import Path
from kernel_scalars import Kernel


def exercise(reference, source, mapping):
    symbols = json.loads(mapping.read_text())
    results = []
    for native, path in [(True, reference), (False, source)]:
        entry = 0x201ac10 if native else symbols['recovered_201ac10']
        lib = Kernel(path.read_bytes(), {'entry': entry, '_ws_errorf': 0x4fe0000})
        cpu = lib.cpu
        def word(address, value):cpu.mem_write(address, struct.pack('<I', value))
        for address in (0x211e004, 0x211e00c, 0x241e90d, 0x242c275):word(address, 0)
        word(0x211e000, 0x3000000)
        cpu.mem_write(0x21749c8, struct.pack('<III', 0x33454657, 11, 0x2540))
        word(0x2174bf8, 0x1001); word(0x2175ef8, 1)
        word(0x3001538, 0x47000); word(0x3001d38, 65536)
        cases = []
        for present in (0, 1):
            for readonly in (0, 1):
                for sector_size in (512, 4096):
                    for media_pointer in (0, 0x47100):
                        for callback in (0, 0x18000):
                            cpu.mem_write(0x47000, bytes(32)); word(0x47008, media_pointer); word(0x47014, callback)
                            cpu.mem_write(0x47100, struct.pack('<I8BIIQ', 0, 0, present, 0, readonly, 0, 0, 0, 0, sector_size, 0, 65535))
                            value = lib.call('entry', 0x80, result_bits=8)
                            expected = int(bool(present and not readonly and sector_size == 512 and media_pointer and callback))
                            assert value == expected, (native, present, readonly, sector_size, media_pointer, callback, value, expected)
                            cases.append(value)
        results.append(cases)
    assert results[0] == results[1]
    print('BIOS block inventory: 32 native/C descriptor, media, sector-size and write-callback cases passed.')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__); p.add_argument('reference', type=Path); p.add_argument('source', type=Path); p.add_argument('--map', type=Path, required=True); a = p.parse_args()
    exercise(a.reference, a.source, a.map)
