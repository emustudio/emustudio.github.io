---
layout: default
title: Instruction decoder
nav_order: 4
parent: Writing a CPU
permalink: /cpu/disassembler
---

{% include analytics.html category="developer" %}

# Instruction decoder

The debugger uses an instruction decoder to display the mnemonic, encoding, and occupied cells at an address.
Implement [Decoder][decoder]{:target="_blank"} or generate one from an `.eds` file with
[Edigen][edigen]{:target="_blank"}.

Put the rules for matching instruction bits above `%%` and the rules for displaying the matched instruction below it.

{:.code-example}
```
# decoder
root instruction, data;

instruction =
    "add": 0xE dst_reg(2) src_reg(2) |
    "sub": 0xF dst_reg(2) immediate(10);

data =
    data: data(32);

src_reg, dst_reg =
    "X": 00 |
    "Y": 01;

%%

# disassembler
"%s %s, %s" = instruction dst_reg src_reg;
"%s %s, %d" = instruction dst_reg immediate;
"%x"        = data;
```

## Decoded instruction

Return the decoder from `CPU.getDecoder()`. Use the same address mapping as the CPU. If ordinary reads have side
effects, use [`MemoryContext.peek()`]({{ site.baseurl }}/memory/#cell-type-size-and-annotations) for inspection.

Return a [DecodedInstruction][decoded]{:target="_blank"} built from the cells read during decoding. Count
length in addressable cells. For example, an instruction stored as one object has length 1.

## Observed instruction flow

The decoder describes the instruction at an address. To record where execution actually goes, report the resulting
address through [Optional machine debugging]({{ site.baseurl }}/cpu/debugging#runtime-instruction-flow).

## Decoder section

List the rules to try in `root`, in order. In the example, try `instruction` first and fall back to `data` if no
instruction matches.

A rule can have several variants separated by `|`. Fixed bits identify the variant, and subrules read fields such
as a register or immediate value. For example, `0xF dst_reg(2) immediate(10)` matches four fixed bits, reads two
register bits, and then reads a ten-bit immediate.

## Disassembler section

Each format lists the fields it needs on the right of `=`. Edigen picks the format whose fields match the decoded
instruction. In the example, the input `1111 0100 0000 0011` matches `sub` with register `Y` and immediate `3`.
The format `"%s %s, %d"` displays `sub Y, 3`.

Use the [EDS language reference][eds-language]{:target="_blank"} for rule syntax, format specifiers, and operand
transforms such as byte-order reversal.

## Gradle integration

The current emuStudio CPU plugins use `edigen-gradle-plugin` to generate sources during Java compilation:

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
