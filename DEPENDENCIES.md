# Source dependencies

Permafrost 1.1 reconstructs the supplied 1.1r344 Beta for i386, x86-64, ARM32
and ARM64. Builds require Python 3 and Apple Clang/Clang++ on macOS 15. No
reference disk, decompiler, NASM or external firmware checkout is required.

The normal build compiles the following sibling source repositories:

| Checkout | Installed components |
| --- | --- |
| `../Zastruga Engine` | Zastruga application and engine |
| `../PicoFrost` | Cortex-M PicoFrost kernel and SX126X driver |
| `../Sleet` | Sleet application |
| `../Amur` | Amur executable |

Each checkout's `tools/build.py` builds the recovered C/C++ implementation.
PicoFrost's Cortex-M products are auxiliary payloads, not a fifth desktop build
architecture. Future `bobsfrost.bin` recovery also belongs in PicoFrost.

The current release uses in-house firmware and Lua. Historical OpenBIOS uses
[PhantomNiko/openbios](https://github.com/PhantomNiko/openbios) in `../openbios`;
historical external Lua uses
[PhantomNiko/lua](https://github.com/PhantomNiko/lua/tree/Permafrost) in `../lua`.
Their notices remain in the corresponding Git milestones. They are not current
build dependencies.

Embedded Mach is excluded from recovery at the user's request. It is absent
from this reference. Third-party font notices are retained with the resources
and in `licenses/EBGaramond08-OFL.txt`.
