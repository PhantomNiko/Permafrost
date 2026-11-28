# Source recovery

The current target is Permafrost 1.1, recovered from the supplied 1.1r344 Beta.
Normal builds consume the following source trees:

| Directory | Contents |
| --- | --- |
| `kernel/ARCH` | Architecture-specific kernels and initialized state |
| `kernel` | Shared freestanding compiler, formatting and memory support |
| `firmware/bios` | C BIOS boot sector and PolynyaFS loader |
| `firmware/uefi/common` | Shared EFI loader and service contexts |
| `libraries/NAME/ARCH` | Thirteen recovered native libraries |
| `drivers/NAME/ARCH` | Source hardware drivers |
| `modules/NAME/ARCH` | Stage4 and WinterShell |
| `applications` | Desktop, terminal, tools and language runtimes |
| `sdk` | Public headers, C/C++ runtime sources and examples |
| `assets/disk/files` | Individually hash-checked non-program resources |

Sibling source repositories supply Zastruga, PicoFrost, Sleet and Amur; see
`DEPENDENCIES.md`. The default build consumes `recovery/build-manifest.json`
and never opens the reference image. Previous milestones remain in Git history.

Recovered entry identifiers map to original functions in architecture ABI and
profile metadata. Initialized state is represented as C data. Builders
reconstruct Mach-O containers, relocations, exports and compatibility entries
from source and metadata. Small inline instruction sequences implement hardware
access, context switching and architectural boundaries that C cannot express.

Reference executables are optional inputs for native/source comparison fixtures
under `tests`, excluded from normal builds. Release provenance records every
installed source-built program and hashed resource. Embedded Mach is deliberately
outside this recovery effort and is absent from the current reference.
