---
layout: default
title: Instruction decoder
nav_order: 4
parent: Writing a CPU
permalink: /cpu/disassembler
---

{% include analytics.html category="developer" %}

# Instruction decoder

`CPU.getDecoder()` exposes the CPU's [Decoder][decoder]{:target="_blank"}. The debugger uses it to list
instructions by address, including instructions that have never executed. This page defines the decoder contract
and shows how an Edigen specification supplies it for a byte-oriented CPU.

## Decoded instruction

`Decoder.decode(int address)` accepts the logical address of an instruction's first cell. A successful call
returns an immutable [DecodedInstruction][decoded]{:target="_blank"} with four values.

| Method | Value |
|---|---|
| `address()` | The logical start address in the CPU's address units. |
| `length()` | A positive count of occupied addressable cells. |
| `mnemonic()` | The mnemonic and any operands, rendered as text. |
| `encoding()` | The captured instruction encoding, rendered as text. |

The encoding and length describe the same cells. `C6 01` occupies two byte cells. The handwritten
[RAM decoder][decoder-ram]{:target="_blank"} reports a length of one for an instruction stored as a single object.
Returning a result captures the values at decode time. Later changes to memory leave the result intact.

`decode` throws `InvalidInstructionException` when it cannot decode an instruction, for example when no rule
matches an unsupported opcode. It throws `IndexOutOfBoundsException` when required cells are unavailable, such as
when an instruction is cut short at the end of memory. Callers must serialize access unless the decoder documents
concurrent use.

### Memory inspection

Each instruction cell uses the same address mapping as an execution fetch, including active banks, segment
translation, and address wrapping where applicable. Decoding must leave guest state intact. Memory plugins with
side-effecting reads must provide side-effect-free inspection through
[`MemoryContext.peek()`]({{ site.baseurl }}/memory/#cell-type-size-and-annotations).

A decoder that calls `read()` needs an inspection view when ordinary reads have side effects. The
[8080 initializer][initializer-8080]{:target="_blank"} gives the decoder that view and gives the engine execution memory.

## Observed instruction flow

A decoder can obtain a branch operand from the encoding. The engine reports the resulting program counter when
the instruction executes. See [Runtime instruction flow]({{ site.baseurl }}/cpu/debugging#runtime-instruction-flow).

## Edigen specification

[Edigen][edigen]{:target="_blank"} generates a Java decoder for byte-addressed memory from an `.eds` file. The
`%%` separator divides the bit patterns from the text formats. The
[EDS language reference][eds-language]{:target="_blank"} defines the full syntax and operand transforms.

### Decoder section

Above `%%`, `root` lists the entry rules in matching order. Each variant specifies fixed bits and may capture
fields of a given width. A field can also select a variant of another rule. The full
[8080 specification][eds-8080]{:target="_blank"} uses `alui(3)` to select among immediate arithmetic operations
such as `ADI` and `ACI`.

A specification may include a final root rule that consumes one byte and renders it as data when the earlier
rules fail to match. The CPU engine defines execution behavior for that byte independently.

### Disassembler section

Below `%%`, each format pairs a string with a list of field names. The format applies when its field names
exactly match the set of fields the decoder captured. The listed order supplies the arguments to the format string.

### Formatting in rule names

The default template also supports format specifiers in quoted variant names. For example, `"jr %s, %X"` can
render a captured condition and offset. `%%` represents a literal percent sign in a format string.

### 8080 example

This specification covers `NOP` and the `ADI` encoding used in the
[engine walkthrough]({{ site.baseurl }}/cpu/engine#walk-through-an-8080-addition).

{:.code-example}
```text
root instruction;

instruction =
    "nop": 00000000 |
    "adi": 11000110 immediate(8);

%%

"%s %Xh" = instruction immediate;
"%s"     = instruction;
```

| Input | Captured fields | Mnemonic | Length in cells |
|---|---|---|---|
| `00` | `instruction = nop` | `nop` | 1 |
| `C6 01` | `instruction = adi`, `immediate = 1` | `adi 1h` | 2 |

## Gradle integration

In a Gradle CPU project, apply the [Edigen Gradle plugin][edigen-gradle]{:target="_blank"} and set the generated
class name.

{:.code-example}
```groovy
plugins {
    id 'net.emustudio.edigen-gradle-plugin' version '1.6.0'
}

edigen {
    decoderName = 'example.cpu.DecoderImpl'
}
```

The default input is `src/main/edigen/cpu.eds`. The `generateSources` task writes Java sources under
`build/generated-sources/edigen/` by default and supplies them to Java compilation.
Construct `example.cpu.DecoderImpl` with the byte-memory inspection view during CPU initialization.

[edigen]: https://github.com/emustudio/edigen
[eds-language]: https://github.com/emustudio/edigen/blob/1.6.0/docs/_eds-language.adoc
[edigen-gradle]: https://github.com/emustudio/edigen-gradle-plugin
[decoder]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/cpu/Decoder.html
[decoded]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/cpu/DecodedInstruction.html
[initializer-8080]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/8080-cpu/src/main/java/net/emustudio/plugins/cpu/intel8080/api/DefaultInitializer.java
[eds-8080]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/8080-cpu/src/main/edigen/cpu.eds
[decoder-ram]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/ram-cpu/src/main/java/net/emustudio/plugins/cpu/ram/gui/RamDecoder.java
