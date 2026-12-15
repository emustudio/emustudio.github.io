---
layout: default
title: Instruction decoder
nav_order: 4
parent: Writing a CPU
permalink: /cpu/disassembler
---

{% include analytics.html category="developer" %}

# Instruction decoder

The debugger calls the decoder to display the mnemonic, encoding, and occupied cells at an address. The decoder
interprets the bytes at that address for display. It can run while the CPU is stopped or while the debugger lists
instructions that have never executed.

Implement [Decoder][decoder]{:target="_blank"} by hand for a simple or symbolic instruction format. For example,
the [RAM decoder][decoder-ram]{:target="_blank"} builds the listing from a stored instruction object. For a byte
instruction set, use [Edigen][edigen]{:target="_blank"} to describe the encoding and generate the Java decoder.

The following Edigen specification covers two 8080 instructions. The `ADI` rule matches the same encoding used in
the [engine walkthrough]({{ site.baseurl }}/cpu/engine#walk-through-an-8080-addition).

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

## Decoded instruction

Return the decoder from `CPU.getDecoder()`. Build each [DecodedInstruction][decoded]{:target="_blank"} from the
decoded address, the length in addressable cells, the mnemonic, and the encoding. `C6 01` occupies two byte cells.
A symbolic instruction stored as one object occupies one cell even if the object holds several fields.

Read through the same address mapping the CPU uses, including active banks or segment translation when applicable.
Use [`MemoryContext.peek()`]({{ site.baseurl }}/memory/#cell-type-size-and-annotations) for inspection if ordinary
reads have side effects. If a generated decoder calls `read()`, pass it a memory view that implements those reads
with `peek()`. The [8080 initializer][initializer-8080]{:target="_blank"} gives the decoder that inspection view
while the engine receives the execution memory. A memory plugin with side-effecting reads must implement `peek()`
so inspection can read independently of guest execution.

Test a valid encoding, an unsupported opcode, and a truncated instruction. Also check the last address in a bank
or the address space if the CPU can fetch operands across that boundary. Where the CPU wraps the address, provide
a decoder memory view that resolves each cell the same way. Keep encoding and length consistent with the bytes
the decoder actually matched.

## Observed instruction flow

The decoder describes the instruction at an address. For example, it can read a branch target from the encoding.
The debugger can learn whether the branch was taken by receiving the resulting PC from the engine. See
[Runtime instruction flow]({{ site.baseurl }}/cpu/debugging#runtime-instruction-flow).

## Decoder section

Put the bit patterns above `%%`. List the entry rules in `root` in the order you want Edigen to try them. The
example uses a single entry rule. Its `adi` variant matches eight fixed opcode bits followed by the eight-bit
`immediate` field. Bit fields can also refer to other rules. For example, the full
[8080 specification][eds-8080]{:target="_blank"} uses `alui(3)` to select among immediate arithmetic operations
such as `ADI` and `ACI`.

For a listing that should display unknown bytes as data, declare a final root rule that consumes a byte and formats
it as data. Keep the engine's behavior for that encoding independent of the listing fallback.

## Disassembler section

Put output formats below `%%`. The right side names the fields each format needs. For `C6 01`, the `instruction`
field provides `adi` and `immediate` provides `1`. The matching format displays `adi 1h`. For byte `00`, the
`instruction` field alone selects the format that displays `nop`.

Use the [EDS language reference][eds-language]{:target="_blank"} for rule syntax, format specifiers, and operand
transforms such as byte-order reversal.

## Gradle integration

Use `edigen-gradle-plugin` to generate the decoder as part of Java compilation. This example uses a released
plugin version.

{:.code-example}
```groovy
plugins {
    id 'net.emustudio.edigen-gradle-plugin' version '1.6.0'
}

edigen {
    decoderName = 'example.cpu.DecoderImpl'
}
```

Put the specification in `src/main/edigen/cpu.eds`, or set `specification` in the `edigen` block. `generateSources`
writes the decoder Java file under `build/generated-sources/edigen/` by default and registers that directory with the Java
source set. A separate `compileJava.dependsOn` declaration is unnecessary.

Construct `example.cpu.DecoderImpl` with the byte-memory inspection view in the CPU's `initialize()` method.
Keep generated output separate from handwritten sources. See the [Gradle plugin guide][edigen-gradle]{:target="_blank"}
for generation options.

## Formatting in rule names

With the default decoder template, you can put format specifiers inside a variant name. For example,
`"jr %s, %X"` can use the next matched fields as a condition name and a hexadecimal offset. Use `%%` to display a
literal percent sign. See the [EDS language reference][eds-language]{:target="_blank"} for the formatting rules.

[edigen]: https://github.com/emustudio/edigen
[eds-language]: https://github.com/emustudio/edigen/blob/1.6.0/docs/_eds-language.adoc
[edigen-gradle]: https://github.com/emustudio/edigen-gradle-plugin
[decoder]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/cpu/Decoder.html
[decoded]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/cpu/DecodedInstruction.html
[initializer-8080]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/8080-cpu/src/main/java/net/emustudio/plugins/cpu/intel8080/api/DefaultInitializer.java
[eds-8080]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/8080-cpu/src/main/edigen/cpu.eds
[decoder-ram]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/ram-cpu/src/main/java/net/emustudio/plugins/cpu/ram/gui/RamDecoder.java
