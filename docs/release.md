# Permafrost 1.1 validation

The current target recovers the supplied 1.1r344 Beta for i386, x86-64, ARM32
and ARM64. `recovery/reference.json` identifies the input. Earlier milestones
remain in Git history. Release validation is still in progress; no 1.1 tag has
been created.

The normal build compiles the kernels, BIOS/UEFI firmware, thirteen native
libraries, drivers, applications, Stage4, WinterShell and C/C++ SDK. Sibling
source repositories supply Zastruga, PicoFrost, Sleet and Amur. The image contains
72 source-built program groups. The six other reference CPU families and the
CI20-specific input/storage drivers are outside the requested four-CPU scope.
Embedded Mach is excluded and is absent from this reference.

The two disk filenames contain the same hybrid layout: a C BIOS bootstrap,
writable PolynyaFS system volume, and FAT32 EFI partition with all four loaders
and the same five source-built storage drivers. Normal builds use individually
hash-checked resources; original executable bytes are diagnostic inputs only.

VM checks use BIOS/VBE and PS/2 input on i386, UEFI with native USB keyboard and
relative mouse on x64, and UEFI `virt` with GICv3 and `virtio-ramfb` on ARM32 and
ARM64. The source desktop opens the source TerrorUI fixture on all four CPUs;
button actions and keyboard closure persist to disk. SDK probes receive keys
and pointer events, report 1280x800x32 graphics, and persist their results. The
x64 native USB checks also match a reference-kernel control with four vCPUs and
preemption enabled. Allocation, constructors, stdio and file round trips execute
in the VMs on all four architectures.

Native/source fixtures cover language runtimes, image/font rendering, GUI
pixels and events, filesystem mutation, storage and PCI callbacks, USB input,
APIC activation, interrupt returns and the SDK. Cortex-M fixtures additionally
cover startup RAM expansion, BOOTSEL, flash ROM transactions, arithmetic,
byte-width memory operations, SX126X callback registration, pin validation,
GPIO/SPI transactions and radio configuration.

SDK checks execute 24 C/C++ workflows in CPU emulation. The portability fixture
moves the bundle outside the repository, rebuilds its ARM64 runtime and compiles
C/C++ examples for all four CPUs using only bundle headers. Archives and ZIP
entries have normalized metadata. Final image/application checks remain open.

Small architecture boundary instruction sequences live in C translation units.
Historical ABI names remain where required for compatibility; visible OS
branding is Permafrost. These checks establish the exercised behavior rather
than a proof of equivalence for every possible program and virtual device.
