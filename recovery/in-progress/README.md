# Permafrost 1.1 source recovery

This is an incomplete recovery checkpoint, not a second release build target.
The completed 1.0 milestone remains tagged. The active migration is to 1.1;
the normal image and SDK builders have not yet been promoted to these sources.
Embedded Mach distributions remain excluded from recovery.

The candidate shared EFI loader builds for all four CPUs with the existing
`tools/uefi_portable.py --source` recovery interface. Its `build.json` selects
the freestanding PolynyaFS and PFZ1 C modules. The loader uses WFE context
version 11. Its legacy bridge requests the kernel's supported firmware
retention policy; a complete native processor/firmware handoff is still being
recovered. Booting with original OS payloads is a differential test, not a
source-built release.

The retained-service test path reaches the desktop on x64, ARM32 and ARM64.
x64 and ARM32 pass a pointer-driven desktop exit and shell `1+1` input check.
ARM64 opens the menu, but the subsequent selection/input check remains
unresolved. These checks still use the original kernel and applications.

The kernel folders contain candidate C, initialized data, ABI metadata and
manual replacements. `recovery.json` records translation settings and reviewed
exclusive-store expectations. Complete C translations for all four architectures compile to
objects; x64, ARM32 and ARM64 also link with the recovered 1.1 image codec.
The x64 text-output and firmware flush ABI corrections pass direct comparisons.
The x64 diagnostic advances through PFS admission, module metadata and dynamic
loading into WinterShell. Known allocator return values, module initialization
descriptors, stack-origin alignment and forwarded script paths have been
recovered. Full startup and VM parity remain unfinished. ARM64 timer, peripheral and spurious
IRQ comparisons preserve integer, SIMD and system state; geometry aggregate
returns match 260 finite and exceptional input pairs.
ARM64 analysis expands machine-outliner blocks before decompilation. ARM32
exclusive operations now use explicit hardware primitives and retain native
retry paths; primitive and native/source heap-lock comparisons pass.

Image codecs for all four architectures link from recovered C. Fourteen
native/source PNG decode cases pass on every architecture. The scalar 32-bit
DEFLATE reconstruction also passes 87 stream, size-limit and malformed-input
comparisons on i386 and ARM32. All four writers pass cross-decoding and
invalid-dimension checks on every architecture. The small XCF fixture matches
the native bytes. Broader encoder and VM checks remain in progress. The
1.1 codec exports BMP, PNG, TGA and XCF writers; its exports do not include the
older REI and JPEG writers. The source-kernel VM is still a differential test
with reference application payloads.

These files do not establish VM equivalence. Promotion, complete source builds
for the kernel and all installed modules/applications, portable SDK validation,
VM keyboard/storage/graphics comparisons and the 1.1 milestone tag remain
outstanding. See the reconstruction progress record for completed component
checks. Pooka's Free Software License applies throughout this checkpoint.

The kernel PFZ1 Mach-O wrapper shares the firmware token/checksum decoder,
with the native size policy and output validation. Fourteen native/source
cases preserve output, error strings and allocation/free behavior. The shared
firmware decoder also passes bounds and malformed-stream checks on all four
CPUs. Temporary VM tracing remains in ignored build output.

The desktop candidate now has C source checkpoints for every CPU. Its typed
16-point font services, configuration string returns and path comparisons pass
native/source fixtures on all four CPUs. ARM32 wallpaper scaling preserves full
32-bit image dimensions, including heights above 255; nine guarded crop and
scaling rasters match. The x64 desktop launches and interacts with the source
UI guest in the VM. ARM32 now starts and launches the source UI guest after restoring the owned-file
service arguments and result. ARM64 full-width geometry, theme roles and signed
script-setting conversion pass direct comparisons; the VM renders the source
UI guest and its colour-change callback. Broader input, time and BIOS checks
still need compatibility work. These desktop sources do not complete recovery
of the other installed applications.

IA32 desktop text drawing now retains its native ECX/EDX coordinates through
image blitting. Four guarded TrueType call/clipping comparisons pass and VM
menu and desktop labels are visible. The extended owned-file service passes
argument, result and guard comparisons on every CPU; the IA32, x64 and ARM32
kernel wrappers explicitly return the native result. The later IA32 command-pointer repair below resolves the BIOS calculation check.

The candidate SDK header exposes the 608-byte 1.1 wire table, retaining its
five unassigned slots and the original fixed-width service addresses. The
reviewed owned-file and script-run wrappers pass C and C++ argument, result
and unavailable-service checks on every CPU. The SDK bundle is not promoted.

The Cancer terminal now has C source checkpoints for every CPU. Native/source
comparisons cover empty startup, wide windows, command workers, worker failure,
custom menus, partial presentation, extended pointer state and terminal output
draining. The recovered x64 lane shifts pass 1,806 comparisons against SSE2.
Scrollbar snapshots pass seven guarded capture/restore cases per CPU, including
resizing and release. The candidate SDK declares the matching snapshot layout.
Pigeon shares the Cancer implementation: its native code and initialized runtime
sections are identical; ARM64 differs only in a name in the link-edit segment.
Both applications build from the checked-in C sources on every CPU.

Terminal VM checks now accept and display a calculation on all four CPUs.
Full VM parity and the 1.1 source inventory remain incomplete.

The cube candidate is common C source for all four CPUs. The 1.1 theme colours,
frame lifecycle and timeout arguments pass native comparisons: eleven lifecycle
modes, sixteen timeout cases and twelve CPU raster cases per CPU. Historical
1.0 sources remain outside this candidate until the release target is promoted.

The x64 desktop now preserves full-width dirty rectangles. Ten guarded native
client rasters cover full and partial presentation, including coordinates above
255. The x64 VM terminal retains its command and result after this repair.
ARM32 and ARM64 terminals also accept and display a calculation. The BIOS IA32 calculation also passes after the command-pointer repair. VM
parity and the remaining source inventory are not complete.

Diagnostics has recovered C checkpoints for IA32, x64 and ARM64, matching the
reference slice coverage. Nine native comparisons per CPU cover fallback UI,
populated records, all five power-policy controls, zero services and counts at
and above the 72-record limit. ARM64 telemetry retains its dynamic format stack
arguments. The x64 and ARM64 VMs display live hardware and service rows. The reference has no ARM32 diagnostics slice.

The candidate SDK now defaults to the native 1.1 x86 table at 0x280800. Its
terminal, script-variable and damaged-rectangle wrappers pass 63 availability,
argument and result cases per CPU in both C and C++. Candidate runtime archives
build from C/C++ and dispatch allocation through the 1.1 table on every CPU.
The inherited runtime still needs complete 1.1 equivalence and VM validation.

ARM64 window creation and the menu centering action now preserve signed
coordinates when a window exceeds the display height. Ten native placement
records cover both paths. The repaired VM displays the diagnostics window.
Three failed-window paths per CPU also compare native cleanup and window IDs;
the IA32, x64 and ARM32 close forwarders now retain their native arguments.

The SDK exposes the recovered scrollbar drawing entry point. Thirty-six native
raster comparisons per CPU cover both orientations, clipping, coordinate
offsets, row padding and buffer guards.

Activity Monitor builds from its recovered C checkpoint on all four CPUs. Seven
native comparisons per CPU cover populated and unavailable process data, text
alpha and the five graph tabs. The x64 and ARM64 VMs display live process
rows and graphs. Broader VM integration checks are still in progress.

The IA32 shell request now retains its command pointer from the native ECX
argument. Ninety native request/output/status comparisons pass. A clean C
kernel build evaluates `1+1` to `2` in the BIOS terminal. Script-variable
queries still produce stray PicoFrost menu rows; broader integration remains open.

The font library carries forward the recovered C backend after native 1.1
checks, with the new metrics export implemented in common C. Every CPU passes
twelve generated-font rasters, thirty-nine invalid-font/alpha/missing-glyph
cases, and 140 resize and text-metrics records. These isolated comparisons do
not establish complete release compatibility.

Hex Editor has reviewed C checkpoints on all four CPUs. Six native workflows
per CPU cover fallback UI, text alpha and resizing, byte editing, file loading,
actual file saves and extended clipboard round trips. ARM byte rendering now
retains unsigned printable-range checks. The ARM64 ordinary save path uses its
native shared tail helper; IA32 retains file-path register arguments. These
application comparisons do not establish release-wide VM parity.

Text Editor has C checkpoints for every CPU. Five native workflows per CPU
cover empty documents, multiline keyboard input, binary-to-text file filtering,
actual menu saves and clipboard round trips. The x64 and ARM32 window-spec
copies retain all fields; ARM64 preserves unsigned text-range tests and status
message arguments. The source checkpoints reproduce the tested binaries.
Release-wide VM compatibility remains incomplete.

Steward builds from recovered C on all four CPUs. Each CPU passes 484 native
console, shell-variable, CSV and guarded-output cases, plus saved-register and
nonlocal-context comparisons. The candidate SDK exposes the recovered C
interface, and C/C++ callers link on every CPU. The reference's bundled headers
confirm unsigned-integer results for the console and shell operations. A
symbol-bounded analysis helper restores an ARM32 entry removed by speculative
flow analysis. These checks do not complete release-wide VM compatibility.

WinterScript native-function registration now carries both arguments explicitly
through the x64, ARM32 and ARM64 provider forwarders. Thirty-six native callback
argument/result records pass per CPU, including IA32. The previous x64 machine
code happened to retain register arguments, so this source repair alone does
not establish the cause of the remaining VM menu mismatch. Direct x64 variable
queries also match 160 capture-ownership, CPU-slot and provider records.

Component work stays in sibling repositories. Amur checkpoint `fc368ce` builds
IA32, x64, ARM32 and ARM64 compiler hosts from C and matches ten native workflows per host,
including byte-identical constant-return compilation for all four CPUs. Sleet
checkpoint `736e134` builds its client from C on all four CPUs and matches fallback UI pixels,
69 service calls and 113 guarded HTTP decoding cases. Those limited checkpoints
are not full component releases. Broader compiler language and
network coverage, remaining components and release VM parity are still pending.

The x64 kernel menu store and complete window-query wire records match 45
native cases, including title/menu strings, multiple windows, truncation and
guards. An initialized reference WinterShell module also runs seven statement
workflows against native and C kernel host services with matching assignments,
nested values and console output. Both compatibility entries and direct C host
callback targets are intercepted in that differential fixture. These checks
narrow, but do not resolve, the remaining live desktop integration differences.

Private module host callbacks now have a separate analysis helper. It follows
casted loads through a host-table global and recovers call-site signatures
without changing the fixed-width public WMAP table. The current WinterShell
analysis resolves 1,596 such calls; its source recovery remains in progress.

The WinterShell modules for all four CPUs now have C checkpoints. Twenty-eight statement
workflows and 331 direct lexer cases per CPU match the reference; seven additional
x64 public dispatch records match the
reference module against a reference kernel host. Repairs retain the native
public three-argument boundary, boolean string-builder results, integer prefix
contents, operator grouping and floating-point host call types. Boolean and
float-literal fixtures and full C-kernel VM integration
remain gates. Source-built Sleet renders in diagnostic VMs on all four CPUs. The IA32
BIOS run uses relative PS/2 input. ARM32 live window records confirm the
1040-by-680 surface and menu strings before its delayed first visible frame;
the reference-kernel control renders earlier. Other reference payloads remain
in these images. Launch timing and release parity remain gates; no tag is claimed.

The Stage4 modules for all four CPUs also build from recovered C. Initialization and 68
monitor command workflows per CPU match the reference, including actual stored-variable
output, conditional/loop execution, save/load and interface return values.
Private aggregate printing is expressed through C object pointers; public
module dispatch remains unchanged. Module lifecycle and kernel integration remain
in progress.

The extended monitor matrix also covers signed floor division and modulo,
larger integer values, monitor views, command repeat and missing input files.

Amur additionally passes twenty expression workflows per compiler host, including
execution of the emitted programs on every target CPU. Constant folding differs
for some expressions: runtime arithmetic produces the same tested results. The
comparison also retains the reference rejection of integer division in that
fixture. Broader language and compiler VM integration remain gates.

Private host analysis can resolve constant format pointers through bounded
ARM32 literal pools and can target selected functions with a longer decompiler
timeout. Current ARM32 WinterShell analysis resolves 106 constant-format calls;
its large builtin dispatcher is included in the ARM32 C checkpoint.

ARM64 WinterShell provider cleanup now matches native ownership for launch
arguments, scopes and frames. A C aggregate-return wrapper preserves the
provider null-value ABI. The C-kernel diagnostic with C WinterShell and Stage4
reaches Sleet's window and event loop; other reference payloads remain. Multiline
expression collection also retains token insertion results and passes two
controlled theme-file workflows. These checks do not establish release parity.

ARM32 WinterShell additionally matches two multiline theme-file workflows and
strict constructor, launch-vector and frame ownership checks. Float arithmetic
and formatting use typed C host callbacks; integer remainder is recovered in C.
The file fixture starts before deliberate error cases so existing reference
console errors cannot contaminate its success result. Integrated VM validation
and broader language coverage remain release gates.

The ARM32 C-kernel diagnostic now starts the desktop and Sleet with C WinterShell
and Stage4. Eight cached PC-relative host expressions were corrected after a
driver-package loading fault; the reference host global is selected from its
proved literal/PC pair rather than a temporary reused in another branch.

Expanded WinterShell checks cover boolean and theme assignments on every CPU.
The x64 suite now uses public dispatch for statements and also verifies owned
frames and multiline files. Scoped assignment and token insertion forward their
native boolean results in C, eliminating false allocation errors. The x64 suite
passes 36 commands, two files, 331 lexer cases and seven dispatch boundary cases.
VM integration checks and the remaining source inventory are still in progress.

IA32 WinterShell now also passes two multiline files and strict constructor,
launch-vector and local/decay-frame ownership checks. Its token insertion
forwards the reference boolean result in C. All four module suites include 36
statement workflows; the full release VM gates remain open.

All four diagnostic VMs reach Sleet with the C kernel and C WinterShell/Stage4
modules, including the IA32 BIOS/PS2 run. These are integration checkpoints,
not source-only release images; other native payloads remain in the diagnostics.

Zastruga Engine checkpoint `82d2ca6` builds 3,058 recovered x64 functions from C
in its sibling repository. Its guarded fixture matches 138 captured-object
payloads and all associated vtable targets. Clone pointer results and explicit
object receivers are preserved. Full startup, exception handling, rendering and
the other CPUs remain recovery gates. A bounded switch-analysis helper exposes
reviewed signed relative targets without copying executable code into C data.
Selected translation retains the full declaration map while updating only
requested units, so dependency functions remain code references.

The x64 and ARM64 C-kernel/module diagnostics also accept keyboard `1+1` and
display `2` in the C terminal. Further CPU runs and broader VM checks continue.

ARM32 also accepts `1+1` and displays `2` in the C terminal with both C
modules. The integrated IA32 keyboard run is still being checked. Its startup
fixture exposed eleven unadjusted call/pop PIC data anchors and lost builtin
boolean results. Restoring those contracts matches 42 commands, including a
protected driver-package call with two assigned results, plus the existing file,
ownership and lexer checks.

Array-valued null comparisons now read the recorded bits instead of a C array
address. Executable checks cover zero, nonzero and high-bit values on both word
sizes and retain pointer-based array stores. Packed-vector regression checks
also pass. These are recovery-tool repairs; full release parity is pending.

The updated IA32 BIOS integration also accepts typed `1+1` and displays `2`.
This completes the four-CPU terminal input checkpoint with C kernel and both
C modules. The release source inventory and complete VM parity remain open.

ARM64 analysis can retain independently typed scalar fields in merged globals.
Typed atomic counters preserve both increment and decrement, including unsigned
wraparound and concurrent updates; the acquisition regression also passes.

The engine now has C build checkpoints for all four CPUs. Basic interpreter
entry comparisons pass on each CPU; x64 with the reference kernel renders the
complete animated No Game scene. All four C engine builds now pass 27 extended interpreter workflows. The x64 C kernel preserves device volume names during validation:
204 parser/lookup/output cases pass and the startup script opens in QEMU.
The x64 Type1 font virtual ABI and floating context views now match 144 font
rasters and 72 metric records. The combined C kernel and C engine draw the
complete animated startup scene. ARM application startup and full release VM
parity remain incomplete.

The decimal parser preserves native double constants, sign bits and byte
whitespace comparisons; 35 values and end-pointer cases match. Type1 operand
decoding matches 246 native encodings. Font cache rotation, teardown and heap
guards pass alongside the Type1 and TrueType pixel comparisons. The optional
`tests/kernel_font.py --type1-image` fixture reads the reference font directly
from the supplied image, without retaining a bundled font copy.

The Type1 font matrix now passes 144 RGBA and 72 metric comparisons on every
CPU. ARM64 retains raw integer loader records, hidden glyph output and double
interpreter fields. IA32 decimal parsing preserves floating constants and byte
whitespace checks. The combined ARM64 C kernel and C engine now draw the complete
animated startup scene, alongside the existing x64 result. ARM32 font loading,
bitmap wrapping and title blitting reach the visible framebuffer; sustained
particle motion remains under test. These are diagnostic images with other
reference payloads, not complete source-only releases.

Engine checkpoint `58ae462` also restores IA32 file-stat outputs, numeric integer
arguments and owned-image registration. Four file sizes, 23 numeric arguments
and six image/pixel cases match the reference. ARM32 closure-cache initialization
is typed C data and matches three particle-table workflows. The IA32 black
graphics window, remaining payload inventory and complete VM equivalence remain
release gates. The normal builder is still awaiting the completed 1.1 migration.

Engine checkpoint `fe8b8fc` now draws the complete animated startup scene with
the C kernel on all four CPUs. ARM32 table arithmetic retains raw integer
payloads, matching 66 guarded operations and three particle-update workflows.
IA32 preserves native x87 storage and image field types; 160 scalar-math,
23 numeric-argument, 12 blit and 28 conditional workflows match. Its C kernel
also preserves volume labels during prefix validation, matching 204 guarded
lookup/output cases. Sustained scene runs show title text, scrolling mountain
layers and drifting particles. Other reference payloads remain in these
diagnostic images. Remaining libraries, payload recovery, release packaging and
complete source-only VM compatibility still gate the 1.1 tag.

Browser scripting, TLS and audio now have complete C source checkpoints for all
four CPUs. Browser execution, events and buffers match 100 cases per CPU. TLS
matches 85 primitive and 27 initialization/entropy cases, then completes TLS 1.3
handshakes, certificate verification outcomes and encrypted HTTP with an
independent peer. Audio matches 52 generation, mixing and transform cases and
WAV decoding, encoding and file callback checks. Each library also matches
12 heap workflows and 117 allocator forwarding/boundary cases per CPU. These
component checks do not establish complete release VM parity. Piet, the remaining
language runtimes, firmware, image assembly and final SDK validation continue.

Piet now compiles from C on all four CPUs and matches 115 native/source value,
variable and engine-state comparisons per CPU, plus the heap and allocator
matrices above. The recovered holder interface preserves virtual destructor,
clone and invocation operands. IA32 direction tables use typed C constants;
ARM32 retains inline data and its integer-print boundary. Direct state tests use
host oracles for imported stdio/division; complete console behavior remains a
VM release check. The 1.1 string parameter namespace changes on IA32 and x64
are represented by their native exported names.

The fresh ARM64 Lua recovery now builds from C and matches 13 core execution
fixtures, 20 standard-library comparisons, 12 heap workflows and 117 allocator
forwarding cases. It preserves the native structor returns, local-environment
lookup, floating argument registers and iterator register selection. The other
three Lua backends and complete VM error-path compatibility remain unfinished;
this is a component checkpoint and does not promote the release build target.

The fresh x86-64 Lua C backend now passes the same 13 core execution, 20 standard-library, 12 heap and 117 allocator-forwarding cases as ARM64. Recovered floating storage views preserve boxed integer payloads, numeric results and comparison dispatch. The 32-bit runtimes and release-wide VM parity remain incomplete.

The fresh ARM32 Lua C backend also matches 13 core execution fixtures, 20 standard-library cases, 12 heap workflows and 117 allocator-forwarding cases. Source recovery distinguishes C++ floating returns from runtime soft-float helpers and restores callback stack arguments. i386 recovery, exported numeric helper ABI review and complete VM error-path compatibility remain open.

Glacier now compiles from recovered C on i386, x86-64, ARM32 and ARM64, using
the recovered TerrorUI and TLS libraries. Each backend matches 11 native HTTP
URL cases across the complete output buffer; ARM64 also matches eight separate
percent-decoder cases. The other reference builds inline that decoder. Browser
rendering, scripting and encrypted navigation remain VM compatibility gates.

The saved Glacier checkpoints rebuild through the source-only application builder
on all four CPUs. Its x86-64 packed shifts, unsigned saturated subtraction and
minimum-double helpers match 2,048 SSE2 instruction comparisons, including NaNs
and signed zeros. ARM32 Lua additionally matches 18 public numeric constructor
and floating-getter ABI cases. Complete guest rendering and VM parity remain open.

Browser framebuffer checks now match 240 pixel-blending and 260 rectangle-fill
cases per architecture. These cover transparent and opaque colors, offscreen
bounds, zero and negative extents, and clip rectangles. The ARM64 fix preserves
the signed packed-coordinate comparison for translucent fills; i386 now passes
the native raster arguments explicitly. Full page layout and VM interaction
remain pending.

Fresh Lua C backends are now saved for all four architectures. i386 matches the same 13 core, 20 standard-library, 12 heap and 117 allocator-forwarding cases. Its recovery restores private register arguments, bounded conversion/parser branches, native callback arguments and immutable PC-relative data references. Complete VM callback and error-path compatibility remain release gates.

Recovery layouts can share identical ordered replacement tables through named
`source_replacement_groups`. The compaction tool preserves every function's
replacement sequence exactly; the four browser layouts shrink from about
133 MB to 25 MB without changing generated code or requiring reference binaries
for normal source builds.

ARM64 Glacier now matches eight native HTML preparation/layout workflows:
paragraphs, headings, inline emphasis, lists, Unicode/entities, inline styles,
tables and form controls. Comparisons include text buffers, layout counters and
ordering arrays. Image cleanup also covers null, empty, owned and repeated
cleanup through imported function pointers. Recovery preserves boxed JavaScript
returns, font cursor initialization and native variadic stack arguments. Full
page rendering, navigation and scripting in a booted VM remain release gates.

The fresh ARM64 Rwby backend builds from recovered C and matches all 20 core
execution fixtures, 20 serialized-bytecode comparisons, 12 heap workflows and
117 allocator-forwarding checks. Constructor state and allocation counts also
match under poisoned memory. Recovery restores map/string owner returns and
the unsigned token range used by indexed assignment. Other architectures,
full callback/exception behavior and booted VM integration remain unfinished.

The fresh x64 Rwby backend builds from recovered C and matches all 20 core
execution fixtures, 20 serialized-bytecode comparisons, 12 heap workflows and
117 allocator-forwarding checks. Recovery restores instruction/argument byte
offsets, floating storage and the finite-classifier register contract. Its
UTF-8 callback matches 238 native boundary and malformed-byte cases. The two
remaining architectures, full callback/exception behavior and booted VM
integration remain unfinished.

The fresh ARM64 standalone WinterScript runtime builds from recovered C and
matches 18 execution fixtures, 12 heap workflows and 117 allocator checks.
Recovery restores structor/string-search returns, preserves the token-vector
base while iterating, and reconnects outlined expression-cursor updates. The
other three architectures, complete callback/exception behavior and booted VM
integration remain release gates.

The fresh ARM32 Rwby backend builds from recovered C and matches all 20 core
execution fixtures, 20 serialized-bytecode comparisons, 12 heap workflows and
117 allocator-forwarding checks. Constructor state and allocation counts also
match under poisoned memory. Recovery restores map/string owner returns and
the unsigned token range used by indexed assignment. Its UTF-8 length callback matches 238 native boundary and malformed-byte cases.
The remaining i386 architecture, full callback/exception behavior and booted VM integration remain unfinished.

The x64 standalone WinterScript backend now builds from recovered C and matches
18 execution fixtures, 12 heap workflows and 117 allocator forwarding cases.
Recovery restores bounded variant dispatch, preserves release-owner arguments,
keeps the operator classifier's full enum return, and passes float literal bits
through the optimized parser helper ABI. ARM32/i386 recovery, complete exception
and callback compatibility, and booted VM integration remain release gates.

The i386 Rwby backend now builds from C and matches 20 execution fixtures,
20 exact bytecode comparisons, 238 UTF-8 cases, 12 heap workflows and 117
allocator forwarding checks. Recovery restores private register arguments,
bounded compiler/interpreter variant dispatch, integer payload bits, x87
division guards and explicit callback invocation arguments. Rwby now has C
checkpoints on all four architectures; full external callback/exception ABI
compatibility and booted VM integration remain release gates.

The ARM32 standalone WinterScript backend now builds from C and matches all 18
execution fixtures, 32 scalar conversion cases, 12 heap workflows and 117
allocator forwarding cases. Recovery restores operator and parser node-index
returns, decimal conversion words, the parser's hard-float S0 argument, and
scalar payload bit views. The i386 backend, complete exception/callback
compatibility and booted VM integration remain unfinished.

The x64 Lua command wrapper now builds from recovered C and links the recovered
Lua library. Eight native/source cases cover argument guards, case-insensitive
flags, repeated-flag precedence, unknown arguments and a long option value.
Script-file execution, the REPL, other architectures and VM integration remain
unverified; this checkpoint does not establish release compatibility.

Lua command argument parsing now has recovered C checkpoints on all four
architectures. Each backend matches eight guarded native argument cases. ARM32
restores PC-relative literal views; ARM64 restores hidden-result register
contracts and the string-find/allocation return values. Script-file execution,
REPL behavior, full import ABI compatibility and booted VM integration remain
unverified and are required before release promotion.

The ARM64 Lua command uses C aggregate-return adapters for the native X8
result convention. Five workflows compare script execution and numeric string
conversion with the native Lua library, guarding all 80 result bytes and all
24 string bytes. Exception-driven Lua returns need booted VM comparison: both native and source
libraries fail those paths in isolated execution. Full command/VM behavior
remains a release gate.

The i386 standalone WinterScript backend now builds from recovered C and matches
18 execution fixtures, 12 heap workflows and 117 allocator forwarding cases.
Recovery restores parser node-index returns, raw stack-word views, bounded
interpreter/result dispatch and native VM parameter spills. All four standalone
runtime backends now have core execution checkpoints. Full callback/exception
compatibility and booted VM behavior remain incomplete release gates.

The i386 Lua formatter now preserves the native signed 64-bit numeric
conversion before unsigned compensation, fixing the observed 2.5 to 3.500000
mismatch. The rebuilt source library retains its 13 execution and 20 standard
library comparisons and matches five guarded command result workflows.

Lua command result adapters now cover i386's aggregate callee cleanup as well
as ARM64's X8 convention. Both match five guarded native result workflows.
All four saved commands also match four missing-file/empty-script workflows.
The option tests now use the reference's actual Monitor option; interactive
startup, positive file execution and complete exception behavior remain gates.

Expanded ARM64 Lua command recovery retains reviewed import ABIs while restoring
48 calls to nine compiler-outlined sequences inside their original callers.
Six native/source Monitor workflows cover startup, help, input, variable
assignment, printing 42, quit, and disabled/overridden Monitor options. Positive
file execution, error paths and booted VM integration remain unverified.

Lua callback pointers now retain native aggregate-result entry adapters on
i386 and ARM64. Seven guarded native/source vtable calls on each architecture
check nil, integer, float, boolean, string, multiple and empty arguments plus the
hidden-result convention. Core execution and standard-library checks still
pass. These callback entry checks do not establish complete plugin or VM parity.

The six Monitor workflows now match native execution on all four architectures,
including the i386 printing path after its callback arguments and result ABI
were recovered. These are controlled kernel-service comparisons; complete
booted VM parity and the remaining release components are still outstanding.

Rwby and standalone WinterScript commands now have C source checkpoints for all
four architectures. Each command matches six Monitor startup, help, input,
execution and exit workflows, plus five decimal, negative, large-integer and
string output workflows. Saved checkpoints build using C sources and declared
library interfaces. ARM32 unsigned-to-double helpers additionally match 561
native word-ABI cases, including the reference accumulation order. Positive
script files, full exception/callback interoperability and booted VM parity
remain release gates.

The standalone monitor now has C source checkpoints on all four architectures.
Each matches 140 guarded hexadecimal-parser cases and nine console workflows
covering invalid input, memory ranges, byte storage, backspace, Escape, and
returning from guest code. Native transcripts normalize the requested Permafrost
display-name change. These controlled kernel-service checks do not establish
full booted release parity.

PFZ1 now has independently built C command checkpoints for all four architectures.
Each matches 15 guarded argument workflows and 17 file workflows covering exact
archive bytes, extraction, empty files, missing inputs, existing destinations,
corrupt checksums and truncated formats. The separately callable codec also
matches 37 guarded cases on i386, x64 and ARM32; ARM64's inlined codec is exercised
through the command. Directory traversal, alternate filesystem services, remaining
allocation failures and booted VM integration remain unverified.

Fontgen now has independently built C command checkpoints on all four
architectures. Native comparisons cover 47 numeric inputs, 84 geometry cases,
16 pixel/buffer workflows, 40 guarded output-path cases and eight interactive
workflows. Interactive tests compare WBF bytes and console output through
controlled PNG and filesystem services, including cancellation, invalid input,
decode failures and write failures. Complete service-error coverage and booted
PNG/filesystem integration remain release gates.

SSH has an independently built x64 C command checkpoint. Thirty-nine guarded
comparisons cover HMAC-SHA256, HMAC-SHA512, ChaCha20, X25519 and packet checksums.
Three controlled host workflows match native host-key fingerprints, unavailable
adapters, startup and Escape shutdown. Timestamp inputs are held equal for key
comparisons. Other architecture checkpoints, authenticated sessions, complete
configuration/key-file workflows and booted VM integration remain incomplete.

SSH checkpoints now cover independently built C sources on all four CPUs. Each
passes 42 HMAC, ChaCha20, X25519 and checksum comparisons, 50 guarded field and
Edwards comparisons, and three host startup/shutdown workflows. Host comparisons
include deterministic fingerprints, missing adapters, console output, exact
startup DHCP frames and Escape shutdown. ARM32 and i386 field arithmetic uses
explicit C convolution, carries and the recovered clamped ladder. Numeric curve
constants remain numeric during relocation; the native test fixture restricts
its vtable adjustment to the C++ VM commands. Saved PFZ1 and fontgen checks still
pass on every CPU. Authenticated sessions, complete configuration/key-file
handling and booted SSH integration remain release gates.

The 1.1 virtio GPU driver now has independently built C checkpoints on all four
architectures. Each matches the descriptor and seven guarded API cases, eight
PCI record cases, and 50 BAR mapping workflows, including configuration rereads,
64-bit BARs, unavailable mapping services, and untouched output guards. ARM64
also matches 216 MMIO, DMA, barrier, and unavailable-service cases. Queue setup,
GPU commands, presentation, and booted rendering remain incomplete.

The four GPU C checkpoints also match 17 guarded software-provider command and
raster workflows each, covering clear, clipped rectangles, triangles, degenerate
geometry, and invalid surfaces. The i386 surface, pixel, and edge helpers now
carry their recovered register arguments explicitly in C. These callback tests
do not establish device initialization or booted presentation parity.

The 1.1 virtio input driver now has independently built C checkpoints on all
four architectures. Each matches its descriptor and seven guarded API cases,
eight PCI-record workflows, 72 absolute-axis decoder cases, and 290 keyboard,
modifier, queue, and pointer comparisons. Event coverage includes key codes
1–128, Shift and other modifier transitions, a saturated key queue, three
pointer buttons, relative motion, and signed absolute-axis boundaries. Numeric
button tables embedded in executable sections are represented as C constants.
Callback integer returns and i386 register arguments are explicit. Hardware
queue setup, DMA services, and booted keyboard/pointer integration remain gates.

The 1.1 virtio storage driver now has independently built C checkpoints on all
four architectures. Each matches eight API/descriptor cases, eight PCI-record
cases, 50 BAR mappings, 32 ATA sector workflows, and 54 virtio queue workflows.
ATA comparisons cover sector bytes, LBA limits, port/MMIO register operations,
and service failures. Queue comparisons cover both DMA address outputs,
descriptor bytes, reads, writes, flushes, and malformed completions. Native
callbacks retain their complete arguments and integer returns. Diagnostic
images replacing the GPU, input, and storage drivers reach the desktop and
open Sleet on x64, ARM32, and ARM64; other reference payloads remain in these
images. Full hardware initialization, provider/filesystem integration, and
release-wide VM parity remain incomplete.

The 1.1 virtio Ethernet driver now has independently built C checkpoints on all
four CPUs. Each matches eight descriptor/API cases, eight PCI-record cases, and
20 guarded receive/transmit workflows. Frame comparisons include payload bytes,
10/12-byte headers, buffer capacity, descriptor encoding, DMA forwarding,
notifications, and malformed completion/error paths. Full PCI capability
initialization, hardware DMA, network-provider integration, and booted protocol
interoperability remain unverified.

The x86, x64, Cortex-A15, and QEMU ARM64 CPU host drivers now build independently
from recovered C. Each matches its descriptor and seven guarded API cases plus
32 CPU-description and platform-registration workflows, including topology
counts, brand text, and service failures. I386 string helpers retain their
register arguments; ARM64 outlined text helpers are restored. Booted platform
provider integration and release-wide VM parity remain incomplete.

The 1.1 virtio entropy driver now builds independently from C on all four
architectures. Each checkpoint matches eight descriptor/API cases, eight PCI
records, and 60 entropy queue workflows. Successful fixtures verify returned
bytes and nonzero high DMA address words; other cases cover size limits,
port/MMIO notification, failed DMA, invalid IDs, and short/oversized completions.
The ARM32 high address output is an explicit local rather than an unresolved
stack reference. PCI capability setup and booted entropy integration remain
release gates.

The 1.1 virtio console driver now has independently built C checkpoints on all
four CPUs. Each matches eight descriptor/API cases, eight PCI-record cases, and
42 complete enumeration workflows. Comparisons include parent/child device
registration strings, legacy and modern console IDs, multifunction devices,
identity rejection, and configuration-read failures. ARM32 record fields retain
their actual stack outputs. Booted discovery integration remains a release gate.

The USB controller probe now has independently built C checkpoints on all four
architectures. Each matches eight descriptor/API cases, eight PCI records, and
40 controller-enumeration workflows covering UHCI, OHCI, EHCI, XHCI, unknown
interfaces, multifunction devices, and service failures. The x86 and x64 PS/2
drivers also build independently and match eight descriptor/API cases and 198
input workflows each. PS/2 coverage includes scan codes, modifiers, extended
keys, mouse packets, mixed keyboard/mouse bytes, and controller errors. Full
controller initialization, platform registration, and booted input integration
remain release gates.

The remaining 39 non-MCU driver targets now have independently rebuilt C
checkpoints and pass eight guarded descriptor/API cases each. Together with
the drivers above, all 73 normal driver slices for the four VM architectures
compile from saved C. The raw Pico SX126X firmware is separate. These additional
checkpoints cover AHCI, E1000, NVMe, SD controllers, audio, and platform-specific
Yoga/Snapdragon devices. Their complete device protocols remain unverified;
compilation and API validation do not establish hardware or release parity.

The integrated candidate is built with `python3 tools/build_candidate.py`. Its
compiler stage uses the saved C/C++ checkpoints and sibling Zastruga Engine,
Sleet, and Amur sources. Packaging reads only explicitly hashed resources from
the reference image, replaces normal program payloads with compiled products,
and omits the separate PicoFrost MCU payloads and unsupported architectures.
The C BIOS loader receives an uncompressed i386 kernel slice. Candidate images
include C and C++ SDK examples in Home. These are diagnostic artifacts, not a
completed release or evidence of functional parity.

The relocatable Permafrost1.1.sdk now packages shared standard headers with the
1.1 public interfaces, all thirteen recovered libraries, and four source-built
runtimes. Its portability check rebuilds the ARM64 runtime outside the checkout
and compiles C and C++ examples for all four CPUs without repository headers
or embedded host paths. Two fallback compiler helpers are weak so the recovered
i386 runtime exports take precedence. Booted example execution remains pending.

Initial combined-image VM checks reach the x64 and ARM64 desktops and launch
Activity Monitor. ARM64 window rendering is incomplete. ARM32 has a boot-time
allocator fault under investigation. Neither these runs nor the source-only
packaging establish release parity, and 1.1 remains untagged.

Generated SDK examples also execute against emulated 1.1 process services on
all four CPUs. Checks verify exact console output, C++ constructors and
containers, allocation cleanup, and process termination. This CPU-emulation
coverage is separate from booted guest execution. The uncompressed i386 kernel
correction reaches the BIOS desktop in the integrated image.

The ARM32 VM failure was narrowed to Activity Monitor device enumeration rather
than boot. Its recovered free helper had lost its pointer argument. Restoring
the helper and its two caller arguments opens the application in the integrated
VM. The equivalent x64 helper is repaired too. Both CPUs pass nine native
device-buffer reuse, growth, replacement, empty-result, and failure workflows.

Native hardware-path testing exposed source-linking defects in the virtio
checkpoints. Twenty-four driver slices now preserve the original state page
offset, keeping embedded DMA queues aligned after linking. ARM64 and x64 block
registration also uses compiled callback addresses. Each passes four native
registration/rollback workflows and 54 queue-transfer workflows. All 24 slices
pass descriptor/API checks. The repaired ARM64 C graphics and block drivers
initialize under the reference kernel in a VM; this control does not establish
complete C-kernel parity.

The C ARM64 kernel now emits all sixteen architectural exception vector slots,
with the IRQ slot retaining its full register-frame handler. Emulated routes
match the reference. A recovered five-way storage-provider callback selector
replaces an unresolved jump into native code; nine native comparisons cover
provider versions and drive counts. In a separate EFI ExitBootServices test,
the C kernel initializes native C graphics and storage and enumerates the boot
disk. USB/platform retirement then refuses handoff. The candidate retains its
previous firmware path while that failure is investigated.

SDK startup now prepares runtime storage even when a standalone application
lacks a legacy Tayga process record. It queries the current device instead of
silently using device zero. Twenty-four emulated executions cover C/C++ startup
and C file round trips with and without that record on all four CPUs. Full
source-image VMs on x64, ARM32, and ARM64 also complete the SDK file example:
write, close, reopen, read, tell, seek, and line read. The payload and a native
API result file persist. The recovered stdio retains its Tayga virtual paths.
The BIOS diagnostic instead reports a WinterShell allocation failure before
its result file appears; that run remains unresolved.

State page offsets are now preserved for all 73 normal driver slices, with
independent rebuilds and guarded API checks. Seven additional AHCI, NVMe,
Realtek SD, and SDHCI slices now link their provider callbacks to C functions.
A source audit finds no remaining original function-address literals in the
normal driver implementations. Full hardware protocol validation remains a
separate requirement.

ARM64 pointer discovery now copies the complete 44-byte PCI record, restoring
subsystem identity and all six BARs lost by decompiled vector assignments.
Single- and multifunction fixtures match native controller discovery. In the
native-handoff VM this maps xHCI successfully with zero controller handoff
failures. Initialization stops later at DMA step 10; that remaining failure
still prevents promotion of the native boot path.

ARM64 xHCI DMA validation now preserves scalar UADDLV zeroing and the native
32-bit alignment mask. This fixes rejection of a valid 64 KiB boundary.
Validators match 1,508 native alignment, crossing, zero, and overflow cases.
The C native-handoff VM proceeds through USB retirement and reaches a 1280x800
desktop. Timer preemption, RTC and input behavior remain incomplete; this is
still an experimental boot path rather than a promoted release.

A separate ARM64 graphics regression read the available queue index through a
byte view. Submission 256 then reset the index to 1, causing QEMU to reject
the virtqueue and lose scanout. The restored 16-bit read passes ten native
queue submission comparisons across 255, 511 and 65535, including DMA records
and responses. The native-handoff desktop continues rendering in the longer
VM run after this fix. Native USB pointer input is still unresolved.

The ARM64 MMIO busy-wait helper now reads a volatile 32-bit register on every
iteration, preserving native hardware polling. A controlled register that
clears on read two previously failed after only one C read. Five changing-bit
scenarios now match the reference. This repairs a real polling defect but does
not yet resolve the VM timer gate refusal.

IA32 WinterShell local-variable binding now preserves the name supplied in
native ECX before selecting a frame. Three callers pass assignment, function
self, and parameter names. Losing that argument could report a binding failure
as an out-of-memory error during runFile. Repeated file calls now match native
behavior alongside command, provider ownership, file and 331 lexer comparisons.
The updated module is being checked in the BIOS image.

ARM64 virtio input, network and RNG capability mapping now supplies all four
arguments to the extended MMIO API. The recovered calls previously omitted
these arguments, preventing input initialization. Three native/C validators
cover 96 total address, span, output, overflow and failure cases. VM traces now
show input queue and event-buffer DMA mappings under both the reference and C
kernels. Interactive input and firmware handoff still require validation.

The BIOS SDK probe reaches CRT startup and main. Its first file close was
rejected because the BIOS firmware advertised an empty block descriptor, so
the kernel mounted PolynyaFS read-only. BIOS-backed read/write/flush callbacks
now populate that descriptor. Thirty-two native/C media and callback guard
comparisons pass. In the VM the volume mounts writable; allocation then reports
an unknown PolynyaFS status, so persistence and the SDK roundtrip remain open.
The current candidate image and SDK were repackaged after the earlier driver
fixes; this BIOS descriptor change is still being validated separately.

Directory-preflight visitors now explicitly accept all four callback arguments
and return canonical 32-bit statuses on IA32, x64 and ARM32, matching the existing
ARM64 repair. All four architectures pass 48 native comparisons each. Before
repair IA32 could return 0xdeadbe01 instead of 1 and test the context argument
instead of the stop pointer. The BIOS write API now reports success, but readback
still fails; persistence has not been established and mutator status propagation
is being investigated.

IA32 allocation writes now resolve the native sentinel jump table through the
shared allocation-entry validator. The old recovery called internal branch
addresses as functions and could re-enter file creation with invalid arguments.
The writer passes 1,152 native comparisons covering markers, bounds, callbacks
and scratch bytes. Mutation completion now returns the real status, flushes
members and preserves partial-write quarantine behavior; 384 comparisons pass.
Four mutators propagate this result instead of a zero placeholder.

The mounted-volume test now creates and looks up a file and verifies its payload
on the resulting disk, matching native disk bytes and 34 I/O operations. With
these fixes and the BIOS block descriptor, the BIOS VM SDK probe completes its
full stdio roundtrip and writes `files-main=0 constructor=7` to the completion
file. This closes the earlier BIOS SDK failure, not the remaining release-wide
graphics and input compatibility gates.

The repackaged candidate now completes the SDK file roundtrip in BIOS i386,
UEFI x64, ARM32 and ARM64 VMs; each completion file reports
`files-main=0 constructor=7`. All 24 CPU-emulated C/C++/stdio executions also
pass with and without legacy process records. SDK portability checks pass.
These checks cover the current firmware-retaining candidate. Separate native
firmware-retirement experiments are still resolving display and input parity;
the milestone remains untagged.

ARM32 exception vectors now emit the native eight LDR-PC entries with compiled
handlers. Guarded undefined/data-abort returns preserve banked state, and IRQ
entry preserves integer, VFP and TLS state around the C dispatcher. Native/C
routing, VBAR installation, guarded fault and IRQ comparisons pass; rebuilding
ARM64 also preserves its sixteen vector routes.

The x64 BSP capture now reads XCR0 inside the native OSXSAVE guard. An eager
synthetic register read had raised an invalid-opcode fault before admission
checks. Three rejected-state comparisons now match without executing XGETBV.

ARM32 modern virtio storage startup now rebases common-register and negotiated
feature globals and propagates MMIO write results, including both halves of
queue addresses. Fifty complete native/C startup and failure rollback workflows
match PCI reads, MMIO writes, DMA requests and returned status. The old global
reference aliased PCI space and wrapped a write to address 0x13 in the VM.

ARM32 virtio graphics now preserves hardware operation statuses and rebases
its remaining startup, resource, cleanup and queue state references. Request
and response descriptors retain both DMA address words, and completion polling
reads live memory. Fifty native/C startup and rollback workflows, twenty ring
submissions across low/high DMA addresses and index wraps, and two complete
framebuffer/resource/presentation workflows pass. The VM now loads the source
GPU driver successfully; startup proceeds to a WinterShell theme-call failure,
so desktop and input parity remain open.

ARM32 WinterShell local binding preserves both name and value arguments and
reads its frame pointer from module state. Keyword-line checks retain all eleven
call-site keywords. Three nested block scanners use tokenizer output rather
than undefined registers. Four script files, repeated runFile calls, a two-argument
function returning 42, nested conditional assignment, 36 keyword comparisons,
69 scanner cases and 331 lexer cases match the native runtime. The VM theme-call
error is gone; full desktop rendering and hardware input remain under test.

ARM32 kernel-owned framebuffer presenters now receive the complete rectangle.
The earlier argument-free call caused the driver to reject updates. Thirty-two
native/C ownership, permission, suppression and rectangle workflows pass. The
VM now displays framebuffer updates, but the source-kernel desktop still differs
from the reference-kernel control, which renders the recovered desktop fully.

X64 driver host-table entries now use integer-argument entry adapters instead
of exposing private synthetic-XMM parameters; 88 forwarding cases pass. PCI
read/write callbacks retain all six native arguments, matching 18 comparisons.
Protected WinterShell auto/storage-package calls also match the native module
with an intercepted host. Native storage ownership in the full VM remains under
test and is not established by these isolated ABI checks.

X64 platform port I/O now retains native byte, word and dword access widths.
The generic byte-only helpers had truncated PCI configuration addresses and
ATA IDENTIFY data. Legacy PCI address save/select/restore uses dwords, while
data reads and writes use the requested width. The kext port-read entry also
retains its port argument. Eighty native/C instruction-level transactions match,
including invalid widths, output canaries and complete PCI select/restore traffic.
The updated VM image is under test.

The x64 kernel now preserves partition-service host arguments (280 combined
host-entry cases) and EFI wait durations with the Microsoft calling convention
(72 wait cases). The tracked C firmware owns its paging tables, reserves native
MMIO storage, maps a separate high framebuffer alias and retires EFI with the
complete boot cache available. The source x64 VM discovers ATA storage, passes
storage/USB handoff and displays the full desktop within 60 seconds at 2 GiB.
Host paging tests cover four/five-level trees and allocation exhaustion; all
four firmware architectures compile.

ARM32 aligned memory copying and filling retain native byte-tail and overlap
semantics in 1,748 comparisons. The rebuilt source VM now renders the complete
desktop within 60 seconds. These observations supersede the earlier partial
rendering result. Mouse/keyboard, application and persistence comparisons remain
open, and 1.1 is not yet a release target or tag.

USB transfer residual fields in the 1.1 ARM32, BIOS and x64 kernels now retain
exactly 24 bits. A four-byte recovery type had included the adjacent completion
code, making successful ARM32 mouse packets appear empty. Native event-ring
snapshots exposed this mismatch. Ninety direct/cached event and output-canary
cases pass on each of the four CPUs; the unchanged ARM64 decoder serves as a
regression check. The earlier ARM32 source fails with residual 0x01000000 for
a successful zero-residual completion, while the corrected source returns zero.

ARM32 input additions now interpret each register operand as signed before
widening and saturating. All sixteen repaired operations across seven helpers
match native QADD instructions. This prevents negative relative motion from
becoming INT32_MAX. A total of 1,512 native/C report cases and 305 direct native
QADD comparisons cover signed deltas, buttons, packet lengths, buffer guards
and positive/negative overflow. Rebuilt VM menu and keyboard checks are pending.

ARM32 relative pointer motion and desktop menu activation now work in the full
source VM with the same relative USB sequence as the native-kernel control.
The Escape-key screenshots leave the same menu open under both kernels; that
comparison does not establish a keyboard regression. The report decoder also
now initializes all six key slots before scanning: its last three native
register values had been absent from the C temporary array. A total of 2,160
native/C press/hold/release/repress workflows pass across providers, key slots,
modifiers and report IDs. End-to-end keyboard behavior is still being traced.

The refreshed SDK file probe persists files-main=0 and constructor=7 in the
BIOS, ARM32 and ARM64 VMs. The source x64 native-handoff probe has not produced
its result within the initial run, so its runtime/storage integration remains
open despite earlier firmware-retaining x64 SDK success.


The default x64 source firmware again retains its writable EFI boot transport.
The sealed WFE context provides a RAM cache, not a verified native writable
binding: its file updates do not reach the disk, including with the reference
kernel. The source retained-service firmware completes the SDK file probe and
persists `files-main=0 constructor=7`. Its EFI binary matches the earlier tested
retained-service build. The paging/retirement recovery remains behind the
`PF_EFI_RETIRE_SERVICES` compile-time switch, disabled by default until writable
native boot binding passes. This supersedes the earlier default-retirement
statement; it does not establish complete VM equivalence.

A separate control using the original complete boot envelope and the source
kernel reaches native ATA mounting but faults while formatting a CPU startup
diagnostic. The reference kernel completes the SDK probe in that envelope.
This additional control failure remains under investigation.


The x64 boot-progress formatter and its platform callback now expose their
native integer/variadic ABI. The synthetic SIMD parameter prefix had made the
callback read a driver-path stack fragment as a string pointer during native
CPU startup. Eighteen native/C workflows cover register and stack arguments,
callback messages, suppression, truncation, multiline output and lock cleanup.
The original-boot-envelope VM control now passes CPU startup, completes the SDK
file roundtrip and persists `files-main=0 constructor=7` with this correction.

Direct source-SDK VM probes now receive a, b, shifted C and Enter on BIOS i386,
UEFI x64, ARM32 and ARM64, render a framebuffer pattern, and persist their result
files. Absolute USB tablet motion and the left button are also observed on all
four CPUs. These tests do not establish relative mouse, application-wide or
complete VM parity.


The retained-service firmware now takes a QEMU boot mouse's interrupt endpoint
and transports signed relative reports through the existing bridge. Its
bounded queue rejects short/error reports and retains all three button bits.
A host fixture checks all 65,536 signed delta pairs, output guards, endpoint
handoff and queue overflow/wrap. Relative motion and left-button input pass in
the x64, ARM32 and ARM64 source VMs together with typed input and persisted
completion files. Pointer protocol handles are collected after raw HID
subscriptions replace firmware drivers, avoiding stale handles. BIOS USB mouse
input remains unresolved; its PS/2 path is being checked separately.
The source SDK integration probe is retained in `tests/vm_io_probe_110.c`.


The source ARM firmware can configure QEMU RAMFB through the recovered fw_cfg
DMA wire contract when GOP lacks the requested mode. Discovery first uses the
firmware device tree; an exact QEMU virt SMBIOS identity covers ACPI firmware.
Bounded directory reads, feature/signature checks and reserved framebuffer
allocation preserve the writable EFI transport. Host fixtures cover both FDT
property orders, malformed tables, SMBIOS identity/checksum guards, DMA layout,
missing-device/failure paths, dimensions and current-mode queries. All four EFI
architectures compile. The ARM64 VM now presents the reference 1280x800 mode,
renders the framebuffer pattern, accepts relative mouse/left-button/keyboard
input and persists the completion file. This supersedes its earlier 800x600
firmware fallback. The BIOS PS/2 VM also passes pointer, key and persistence
checks; BIOS USB mouse recovery remains open.


IA32 platform port and PCI services now retain native byte/word/dword accesses;
80 instruction-level native/C workflows pass, including PCI save/select/restore,
invalid widths and guarded outputs. The same audit found truncated PM timer
and UHCI accesses in both x86 kernels. Fourteen fixed-width functions per CPU
now match native IN/OUT widths and operation counts. Forty-eight timer cases
per CPU match masked port values, MMIO fallback, unavailable/null outputs and
lock cleanup. The x64 service-port regression checks still pass all 80 cases.
These source fixes are being integrated into the desktop VM comparisons.

The x64 firmware now publishes the PolynyaFS load type when retiring EFI
services. The candidate disk carries the recovered PLYT marker and includes
its five source-built storage kexts in the EFI partition, allowing the kernel
to mount that partition before taking native ownership of the system volume.
The source SDK file probe persists `files-main=0 constructor=7` through this
handoff. The full source desktop also boots through it; CPU preemption is
still unresolved. The candidate BIOS packet and drive byte now live at
416 and 432, and its failure loop at 80, outside the PLYT record. The BIOS
desktop still boots. `candidate_boot_layout_110.py` verifies this layout and
checks the EFI driver copies against the system volume. The default release
build remains 1.0 while the 1.1 parity gates are open.

Desktop pointer-event recovery now preserves the event-buffer argument in
IA32 and x64 and the button register across ARM32 event-buffer clearing.
The native x86 calls pass two arguments; ARM32 stores its saved r8 after
memset. Fourteen complete input frames per affected CPU now match native
coordinates, relative motion, button masks and flags in CPU emulation.
The ARM32 full source desktop also passes its button click, keyboard close
and persisted completion markers. The source x64 native-storage boot still
needs native USB input recovery; that failure is independent of the desktop
ABI fixes. Original binaries remain diagnostic inputs only.

The interrupt-source quiesce path now preserves PCI configuration port widths
on both x86 CPUs. The private read helper selects byte, word or dword input;
its selector write is a dword, and the private command write is a word.
PCI capability traversal and selector save/restore also retain dword accesses,
while PIC masks and header bytes remain byte accesses. For each CPU, 490
native/C workflows cover config ports, ECAM, alignment and size rejection,
output guards, and MSI/MSI-X capability quiescing. The instruction-width audit
now covers mixed widths as well as the earlier fixed-width functions.

The repaired x64 desktop passes its button click, keyboard close and persisted
markers when using the EFI transport. Native-retirement tests are now also
being run with an explicit USB keyboard and relative mouse, separately from
the earlier PS/2 keyboard plus USB tablet configuration.

The x86 APIC paths now use volatile dword register accesses, preventing the
compiler from narrowing ID/version/LVT/TPR reads or removing hardware readback.
Both kernels pass 120 native/C BSP activation cases spanning xAPIC MMIO and
x2APIC MSRs, CPU presence, LVT counts, IDT bounds, installed gates and guards.
The rebuilt x64 VM activates its BSP interrupts and arms its local-APIC timer;
the earlier `0/1 ready` preemption warning is gone. Its source EFI handoff
also reserves an aligned 64 MiB physical-access window before heap discovery,
as required by the recovered native PCI/physical mapping interface.

A source SDK framebuffer/input/file probe, booted after EFI retirement with
an explicit USB keyboard and relative mouse, matches the original kernel:
10 mouse events, a left-button press, and the same six keyboard events
(including shift transitions). Both runs persist their results at 1280x800.
The earlier USB-tablet/PS2-keyboard tests did not exercise this native USB
configuration. Full desktop interaction checks with it remain in progress.

Storage read/write callback recovery now explicitly forwards the provider
index, sector, buffer and sector count in the ownerless x64 and ARM32 paths.
IA32 also restores these helper parameters and the partial-sector callers.
Each of the four CPUs passes 192 native/C workflows covering missing callbacks,
owner leases and rejection, complete argument tuples, and guarded partial-
sector reads and read-modify-writes. The fixtures check actual transferred
bytes as well as native/source parity. ARM64 already preserved these arguments
and passes the same checks without a source change.

The x64 desktop cursor X view now retains its native dword width. The native
relative-motion block adds a dword from this field; the earlier byte view
truncated X above 255, including later cursor rendering and dirty-region
comparisons. Recovery metadata can now specify a reviewed global type without
widening adjacent byte fields. The translation fixture verifies that isolation,
and the complete x64 pointer-event regression still passes. Relative-motion
VM click tests now use steps below the native HID decoder's 32-pixel limit.

The x64 scheduler idle routine now resumes after HLT, restores the saved
interrupt mask, and restarts idle timestamps. The decompiler had treated HLT
as a non-returning loop and omitted the following native instructions. That
became visible once APIC preemption was enabled: the first idle transition
parked the desktop and SDK input loop indefinitely. The recovered C routine
passes 483 native/C accounting and wake cases, including clock failure,
backward time, tick wrap, saturated elapsed time, cached interrupt wake state,
interrupt masks and buffer guards. A source SDK VM now receives and persists
the same six keys, ten mouse events and accumulated (80,40) motion as the
native-kernel control with preemption enabled. Its full desktop again opens
the source TerrorUI test through native USB mouse input.
