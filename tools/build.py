#!/usr/bin/env python3
"""Build Permafrost 1.1 images and the macOS 15 SDK from C/C++ sources.

Pooka's Free Software License. Normal builds verify the checked-in
non-program resources against their individual hashes. Auxiliary MCU products link the PicoFrost sources.
"""
import argparse
import concurrent.futures
import hashlib
import json
import shutil
from pathlib import Path
import struct
import subprocess
import sys

from fat import make_fat32_tree
from firmware import build_bios
from macho import universal
from pfs import Image, Node, build
from pfz import pack, unpack
from sdk import build_sdk
from tayga_cc import build_program

ROOT = Path('.')
MANIFEST = Path('recovery/build-manifest.json')
ARCHS = ('i386', 'x86_64', 'armv7', 'arm64')
EFI_NAMES = dict(zip(ARCHS, ('BOOTIA32.EFI', 'BOOTX64.EFI', 'BOOTARM.EFI', 'BOOTAA64.EFI')))


def digest(data):
    return hashlib.sha256(data).hexdigest()


def profiles(group):
    for path in sorted((ROOT/group).glob('*/*/profile.json')):
        yield path.parent, json.loads(path.read_text())


def products(output):
    """Map each guest program to its C source and expected compiler product."""
    result = {}
    applications = json.loads(MANIFEST.read_text())['applications']
    for group in ('libraries', 'drivers', 'modules', 'applications'):
        for source, profile in profiles(group):
            name, arch, module = source.parent.name, profile['architecture'], profile['module']
            if group == 'libraries':
                path = 'Library/Native/'+module+'.dylib'
            elif group == 'applications':
                path = applications[name]
            else:
                path = profile['install_name'].lstrip('/')
            result.setdefault(path, {})[arch] = output/group/name/arch/module
    kernels = {a: output/'kernel'/a/'Permafrost' for a in ARCHS}
    for name in ('Permafrost', 'UEFI'):
        result['Kernel/'+name+'.kernel'] = kernels
    result['Kernel/Permafrost-efi.kernel'] = {'arm64': kernels['arm64']}
    for folder, path, module in (
        ('Zastruga Engine', 'Applications/Zastruga.app/Contents/Permafrost/Zastruga', 'Zastruga'),
        ('Sleet', 'Applications/Sleet.app/Contents/Permafrost/SleetMisskey', 'SleetMisskey'),
        ('Amur', 'Binary/Amur', 'Amur'),
    ):
        result[path] = {a: Path('..')/folder/'build/source-1.1'/a/module for a in ARCHS}
    for language in ('c', 'cpp'):
        result['Home/SDK-'+language.upper()] = {
            a: output/'sdk-examples'/a/language for a in ARCHS}
    result['Kernel/PicoFrost.kernel'] = {
        'armv7': Path('../PicoFrost/build/source-1.1/armv7/PicoFrost')}
    result['Drivers/Pico~SX126X.kext'] = {
        'armv7': Path('../PicoFrost/build/source-1.1/armv7/SX126X')}
    return result


def compile_release(output, jobs, siblings=True, applications_only=False):
    logs = output/'logs'
    logs.mkdir(parents=True, exist_ok=True)

    def batch(items):
        def run(item):
            label, command = item
            with (logs/(label+'.log')).open('w') as log:
                done = subprocess.run(command, stdout=log, stderr=log)
            if done.returncode:
                raise RuntimeError('Build failed: '+label+'; see its build log')
            print('Built '+label, flush=True)
        with concurrent.futures.ThreadPoolExecutor(max_workers=jobs) as pool:
            list(pool.map(run, items))

    queue = []
    for arch in ARCHS:
        source, target = ROOT/'kernel'/arch, output/'kernel'/arch
        if arch.startswith('arm'):
            command = [sys.executable, 'tools/arm_kernel.py', str(source), str(target)]
        else:
            command = [sys.executable, 'tools/kernel_native.py', '--arch', arch,
                       '--profile', str(source/'build-profile.json'), '--output', str(target)]
        queue.append(('kernel-'+arch, command))
        queue.append(('firmware-'+arch, [sys.executable, 'tools/uefi_portable.py', '--arch', arch,
                      '--source', str(ROOT/'firmware/uefi/common'), '--out', str(output/'firmware'/arch)]))
        queue.append(('runtime-'+arch, [sys.executable, 'tools/sdk_runtime.py', '--source',
                      str(ROOT/'sdk/runtime'), '--arch', arch, '--output', str(output/'sdk-runtime'/arch)]))
    for group in ('libraries', 'drivers', 'modules'):
        for source, profile in profiles(group):
            name, arch = source.parent.name, profile['architecture']
            queue.append((group+'-'+name+'-'+arch, [sys.executable, 'tools/library_native.py',
                         str(source), str(output/group/name/arch)]))
    if not applications_only:
        batch(queue)
    queue = []
    dependencies = json.loads(MANIFEST.read_text())['application_libraries']
    for source, profile in profiles('applications'):
        name, arch = source.parent.name, profile['architecture']
        command = [sys.executable, 'tools/application_native.py', str(source),
                   str(output/'applications'/name/arch), '--headers', str(ROOT/'sdk/include')]
        available = {lib['module']+'.dylib': (library, lib)
                     for library, lib in profiles('libraries') if lib['architecture'] == arch}
        for install_name in dependencies[name][arch]:
            library, lib = available[Path(install_name).name]
            command += ['--library', install_name+'='+str(output/'libraries'/library.parent.name/arch/lib['module'])]
        queue.append(('application-'+name+'-'+arch, command))
    if siblings:
        queue.append(('picofrost', [sys.executable, '../PicoFrost/tools/build.py']))
        for name in ('Zastruga Engine', 'Sleet', 'Amur'):
            for arch in ARCHS:
                queue.append((name.lower().replace(' ', '-')+'-'+arch,
                              [sys.executable, str(Path('..')/name/'tools/build.py'), '--arch', arch]))
    batch(queue)
    build_bios(output/'firmware/bios', source=ROOT/'firmware/bios')


def package_release(output):
    manifest = json.loads(MANIFEST.read_text())
    resource_manifest = json.loads(Path('assets/disk/manifest.json').read_text())
    if resource_manifest['resources'] != manifest['resources']:
        raise ValueError('resource inventories differ')
    nodes = {}
    for item in manifest['resources']:
        resource = Path('assets/disk/files')/item['path']
        data = b'' if item['kind'] == 2 else resource.read_bytes()
        if digest(data) != item['sha256']:
            raise ValueError('resource mismatch: '+item['path'])
        nodes[item['path']] = Node(item['kind'], data, item['flags'])
    sdk = build_sdk(output, products=output, source_root=ROOT, version='1.1')
    for arch in ARCHS:
        for language in ('c', 'cpp'):
            build_program([sdk/'Examples'/('runtime.'+language)],
                          output/'sdk-examples'/arch/language, arch, sdk)
    cache = output/'packed'
    cache.mkdir(exist_ok=True)

    def compressed(binary):
        cached = cache/(digest(binary)+'.pfz')
        if cached.is_file():
            data = cached.read_bytes()
            if unpack(data) != binary:
                raise ValueError('corrupt compressed product cache')
            return data
        data = pack(binary)
        cached.write_bytes(data)
        return data

    provenance = []
    for path, slices in products(output).items():
        architectures = [a for a in ARCHS if a in slices]
        # The C BIOS loader streams Mach-O segments directly from disk. Its
        # i386 kernel slice remains uncompressed; EFI supports PFZ1 slices.
        data = universal([
            slices[a].read_bytes() if a=='i386' and path.startswith('Kernel/') and path.endswith('.kernel')
            else compressed(slices[a].read_bytes()) for a in architectures], architectures)
        nodes[path] = Node(1, data)
        provenance.append(dict(path=path, architectures=architectures, sha256=digest(data), source='C/C++'))
        print('Packed '+path, flush=True)
    for name in ('LICENSE.TXT', 'LICENSES.md', 'DEPENDENCIES.md'):
        nodes[name] = Node(data=Path(name).read_bytes())
    volume = build(nodes, label='Permafrost 1.1', spare_blocks=128)
    checked = Image(volume)
    assert {p:(e.kind,e.flags, b'' if e.kind==2 else checked.read(e.first,e.size)) for p,e in checked.entries()} == {
        p:(n.kind,n.flags,n.data) for p,n in nodes.items()}
    boot = (output/'firmware/bios/boot.bin').read_bytes()
    loader = (output/'firmware/bios/loader.bin').read_bytes()
    efi_files = {'EFI/BOOT/'+EFI_NAMES[a]:(output/'firmware'/a/EFI_NAMES[a]).read_bytes() for a in ARCHS}
    # PolynyaFS boot requires native storage drivers before the system volume
    # can be mounted. The EFI volume supplies the same source-built products.
    for path, node in nodes.items():
        if path.startswith('Drivers/storage~') and path.endswith('.kext'):
            efi_files[path] = node.data
    esp = make_fat32_tree(efi_files, 69632)
    first, volume_start = 1, 257
    partition_sectors = volume_start-first+len(volume)//512
    esp_start = ((volume_start+len(volume)//512+2047)//2048)*2048
    disk = bytearray(esp_start*512+len(esp))
    disk[:512] = boot
    # Native storage boot discovers the EFI partition through this PLYT marker.
    # The BIOS bootstrap reserves this area; its DAP lives at 416.
    struct.pack_into('<4sHH', disk, 40, b'PLYT', 1, 9)
    disk[48:72] = b'Permafrost 1.1'.ljust(24, b'\0')
    disk[512:512+len(loader)] = loader
    for i, (kind, start, count) in enumerate(((0x7f, first, partition_sectors), (0xef, esp_start, len(esp)//512))):
        struct.pack_into('<B3sB3sII', disk, 446+i*16, 0x80 if i==0 else 0, b'\xfe\xff\xff',
                         kind, b'\xfe\xff\xff', start, count)
    disk[volume_start*512:volume_start*512+len(volume)] = volume
    disk[esp_start*512:] = esp
    path = output/'Permafrost-1.1.img'
    path.write_bytes(disk)
    # Both names contain the same hybrid BIOS/EFI disk, usable on all four CPUs.
    efi_path = output/'Permafrost-1.1-UEFI.img'
    shutil.copyfile(path, efi_path)
    status = dict(version='1.1', architectures=list(ARCHS),
                  images=[dict(file=p.name, bytes=p.stat().st_size, sha256=digest(p.read_bytes()))
                          for p in (path, efi_path)],
                  sdk=dict(directory=sdk.name, archive=sdk.with_suffix('.sdk.zip').name,
                           sha256=digest(sdk.with_suffix('.sdk.zip').read_bytes())),
                  omitted=manifest['omitted'])
    (output/'release.json').write_text(json.dumps(status, indent=2)+'\n')
    (output/'image-provenance.json').write_text(json.dumps(dict(
        version='1.1', programs=provenance, resources=manifest['resources'],
        embedded_mach='excluded; absent from this reference'), indent=2)+'\n')
    print('Built Permafrost 1.1 hybrid BIOS/EFI images and SDK.', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=Path('build'))
    parser.add_argument('--jobs', type=int, default=4)
    parser.add_argument('--stage', choices=('compile', 'applications', 'package', 'all'), default='all')
    parser.add_argument('--skip-sibling-builds', action='store_true')
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error('--jobs must be positive')
    args.out.mkdir(parents=True, exist_ok=True)
    if args.stage != 'package':
        compile_release(args.out, args.jobs, not args.skip_sibling_builds, args.stage=='applications')
    if args.stage in ('package', 'all'):
        package_release(args.out)


if __name__ == '__main__':
    main()
