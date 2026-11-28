#!/usr/bin/env python3
"""Verify the source candidate's BIOS/PLYT and EFI storage bootstrap layout.

Pooka's Free Software License.
"""
import argparse
from pathlib import Path
import struct
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'tools'))
from fat import FAT32
from pfs import Image


def check(path):
    raw = path.read_bytes()
    assert raw[510:512] == b'\x55\xaa'
    assert struct.unpack_from('<4sHH', raw, 40) == (b'PLYT', 1, 9)
    assert raw[48:72] == b'Permafrost 1.1'.ljust(24, b'\0')
    # The BIOS EDD packet and saved drive byte must avoid the PLYT record and
    # the partition table, and still load 64 sectors at 0800:0000 from LBA 1.
    assert struct.unpack_from('<BBHHHQ', raw, 416) == (16, 0, 64, 0, 0x800, 1)
    assert raw[432] == 0
    assert b'\xbe\xa0\x7d' in raw[:40]  # mov si, 0x7c00 + 416
    assert b'\x88\x16\xb0\x7d' in raw[:40]  # saved BIOS drive
    volume = Image(raw)
    first, sectors = struct.unpack_from('<II', raw, 470)
    fat = FAT32(raw[first*512:(first+sectors)*512])
    files = {name:fat.read(cluster, size) for name,cluster,size in fat.entries(recursive=True)}
    for name in ['BOOTIA32.EFI', 'BOOTX64.EFI', 'BOOTARM.EFI', 'BOOTAA64.EFI']:
        assert files['EFI/BOOT/'+name][:2] == b'MZ'
    drivers = {name:volume.read(entry.first,entry.size) for name,entry in volume.entries()
               if name.startswith('Drivers/storage~') and name.endswith('.kext')}
    assert len(drivers) == 5
    for name, data in drivers.items():
        assert files[name] == data, name
    print('Verified BIOS packet, PLYT metadata, four EFI loaders and five source storage drivers.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('image', type=Path)
    check(parser.parse_args().image)
