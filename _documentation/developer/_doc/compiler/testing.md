---
layout: default
title: Test and package the compiler
parent: Writing a compiler
nav_order: 7
permalink: /compiler/testing/
---

{% include analytics.html category="developer_compiler" %}

# Test and package the compiler

Use small source files to check encoding and diagnostics, then exercise the packaged compiler from the
command line and the emuStudio editor.

## Test compilation

Use the public `compile(Path, Optional<Path>)` entry point to cover file naming, errors, and output
publication. Keep input and output in a temporary directory.

| Case | Expected result |
| --- | --- |
| Default and explicit output paths | The first output type supplies the default extension. An explicit path is used as given when supported. |
| Forward reference and nonzero origin | The [sample program]({{ site.baseurl }}/compiler/pipeline/#assign-addresses-and-emit-bytes) emits `18 01 00 76` at `0100h`. |
| Invalid operand or missing include | Compilation throws `CompileException`, reports the source position, and publishes no program. Test a failed build after a successful one to check that the previous result is cleared. |
| Include with a source mapping | The build contains the included file's exact text, and the mapped address resolves to that file and line. |
| Editor input with a tab or supplementary Unicode character | Highlighting and include links use UTF-16 offsets. Diagnostics use code-point columns and mappings use the compiler's declared unit. |

See the [Z80 end-to-end tests][z80-tests]{:target="_blank"} for examples that compare output bytes and check
failures.

## Check each MiniZ80 stage

Use different inputs for lexer, parser, and assembly tests so a failure tells you which stage to inspect.
Start with `SourceParser.parse(path, text)` for the AST and pass its result to `MiniAssembler.assemble(program)`
for code generation.

| Input | Check |
| --- | --- |
| `JR loop_name ; comment` | Lexer produces `JR` and `ID` on the default channel and `COMMENT` on the hidden channel. |
| `START: JR Done` | The visitor creates a line with label `start` and a jump referring to `done` at line 1, column 10. |
| `HALT 1` | Parsing throws at the extra operand. |
| `JR missing` | Parsing succeeds. Assembly throws at line 1, column 3 with an undefined label. |
| `DB 256` | Assembly throws at the number because it exceeds one byte. |
| `ORG 0100h`, `JR far`, `ORG 0200h`, then `far: HALT` on four lines | Assembly rejects the out-of-range relative jump. |

After these checks pass, add an instruction such as `NOP`. Add its keyword token and statement alternative,
create its AST node in the visitor, and emit `00` from the encoder. Check that the added byte advances the
address of the next label.

## Run from the command line

For a standalone tool, attach a compiler listener that prints diagnostics. Call `compile(Path, Optional<Path>)`
with `Optional.empty()` for the default output path. Return a nonzero exit status on `CompileException`.
The [Z80 launcher][z80-launcher]{:target="_blank"} uses the same compiler root as the editor.

From the emuStudio distribution directory, run the bundled Z80 tool on the sample. This example assumes
`demo.asm` is in the current directory.

```bash
bin/as-z80 -o demo.hex demo.asm
```

Expect a successful build that reports `0x0100` as its start address. Replace `done` in the `jr` instruction
with an undefined label and run again to check the diagnostic and exit status.

## Verify the packaged plugin in emuStudio

Follow [Incorporating a plugin in emuStudio]({{ site.baseurl }}/plugin_basics/#incorporating-a-plugin-in-emustudio)
to include the JAR and, if supplied, a command-line launcher. To check the installed JAR, select the compiler
in a virtual computer with a compatible CPU and memory.

1. Open a sample source file. Check highlighting, then select **Compile** and confirm the expected file
   appears. For a compiler with a connected load target, check that the build offers the corresponding
   **Load to** action.
2. Select **Load to memory** if the connected memory provides it. Check the bytes at the expected origin
   and confirm the debugger can step to the mapped source.
3. Introduce a source error and compile again. Open the reported error location and check that the result
   offers no new load action. The loaded program is still available for inspection.

[z80-tests]: https://github.com/emustudio/emuStudio/tree/develop/plugins/compiler/as-z80/src/test/java/net/emustudio/plugins/compiler/asZ80/e2e
[z80-launcher]: https://github.com/emustudio/emuStudio/blob/develop/plugins/compiler/as-z80/src/main/java/net/emustudio/plugins/compiler/asZ80/Runner.java
