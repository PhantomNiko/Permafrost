# Permafrost 1.1

Permafrost 1.1 recovers the supplied 1.1r344 Beta for i386, x86-64, ARM32 and
ARM64. Earlier releases remain milestones in Git history. Only 1.1 is an active
build target.

The kernels, BIOS/UEFI firmware, thirteen native libraries, drivers, modules,
applications, language runtimes and SDK build from C/C++ source. Zastruga Engine,
PicoFrost, Sleet and Amur link from their sibling source repositories. Normal
builds require no reference disk or decompiler. Embedded Mach is excluded from
source recovery; this reference does not contain it.

Build on macOS 15 with Python 3, Apple Command Line Tools, and the sibling
checkouts listed in [dependencies](DEPENDENCIES.md):

```sh
python3 tools/build.py
```

The build produces:

- `build/Permafrost-1.1.img` and `build/Permafrost-1.1-UEFI.img`: identical hybrid
  BIOS/EFI disks with four-architecture payloads and EFI loaders.
- `build/Permafrost1.1.sdk` and its ZIP archive: relocatable development SDK.
- `build/release.json` and `build/image-provenance.json`: hashes and code origin.

Use `--out` to change the output directory and `--jobs` to set compiler
parallelism. `make sdk` builds the SDK independently. The normal build always
verifies the checked-in non-program resources against their manifest hashes.

The [SDK guide](docs/sdk.md) covers C/C++ programs and native interfaces.
[Recovery notes](docs/recovery.md) describe the source layout and
[release findings](docs/release.md) record validation. See
[license scope](LICENSES.md) before redistributing the images or SDK.
