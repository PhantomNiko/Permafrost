# Permafrost 1.1 WinterShell module recovery

The IA32, x64 and ARM64 checkpoints build from C and initialized, non-executable module data:

```sh
python3 tools/library_native.py modules/wintershell/x86_64 build/wintershell-110/x86_64
```

`tests/wintershell_module_110.py` accepts a reference x64 kernel, reference
module and source-built module. It compares 28 statement workflows, 331 lexer
cases and seven public dispatch records. Cases cover unspaced arithmetic,
precedence, comparisons, integer division, exponentiation, strings, nested
values, assignments and error behavior. All use a reference kernel host.

The source retains the native three-argument public dispatch boundary and
explicit variadic error formatting. Reviewed repairs preserve string-builder
return values, integer-prefix buffer contents, operator-pair grouping and
float bit views. Float-valued host calls use typed function pointers.

Boolean expressions, float literals, broader statements and module lifecycle,
the remaining CPUs and integration with the C kernel still require recovery
or validation. This checkpoint does not establish complete VM parity.
Pooka's Free Software License applies.

The IA32 checkpoint matches 28 public dispatch workflows and 331 direct lexer
cases against a reference IA32 kernel host. Explicit private register/stack
contracts preserve variable setters, root lookups and value formatting. Typed
floating-point callbacks retain power-function results. Constant host format
strings restore variadic arguments; callback pointer casts omit parameter names
to avoid collisions with recovered stack macros.

ARM64 matches 28 public dispatch workflows and 331 lexer cases. Explicit
aggregate result contracts retain the native indirect-result register during
analysis and become ordinary output pointers in C. Variadic error and value
formatting preserve native argument types and floating-point callback returns.
`tests/wintershell_module_arm64_110.py` accepts a kernel and two module files.
ARM32 and broader module behavior remain in progress.

The ARM64 provider's null-value callback returns a native aggregate from C.
Internal constructors keep their explicit output pointer, while the exported
provider slot uses the compiler's aggregate-return ABI. Its differential test
reads and calls the actual relocated provider slot, retaining the native result
register contract. Launch, scope and frame cleanup retain explicit backing-array releases;
the tests reject invalid frees and compare native ownership. The ARM64 VM now
reaches the Sleet window and event loop with C WinterShell, C Stage4 and the C
kernel. Multiline theme loading additionally retains token insertion success
and passes two script-file comparisons. A refreshed VM check and broader
lifecycle behavior remain release gates.

The current provider parser matches 25 native launch-table workflows on each
CPU, including argument arrays, nested CSV, quoting, floating values, long
strings and rejection. Successful workflows release all temporary values and
argument storage, with output guards intact. Reviewed contracts retain the
IA32/ARM32 value/output pointers, ARM32 recursive CSV ownership and floating
parse result, ARM64 string length input, and the three-pointer x64 provider ABI.
