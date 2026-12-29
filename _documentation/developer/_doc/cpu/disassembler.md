---
layout: default
title: Instruction decoder
nav_order: 4
parent: Writing a CPU
permalink: /cpu/disassembler
---

{% include analytics.html category="developer_cpu" %}

# Instruction decoder

A decoder changes bytes in the memory to text such as `LDN 25`. The debugger uses it to list a program, including
instructions which have never been executed. The emulator engine does not need it.

There are two ways to get a decoder:

**Generate it** if instructions are bytes. You describe the instructions in a file, and [Edigen][edigen]{:target="_blank"}
generates the class. Almost all bundled CPUs do it.

**Write it by hand** if the memory holds something else than bytes. The Random Access Machine has whole instructions in
its memory, so its decoder has only a few lines.

This page explains what a decoder returns, shows both ways, and ends with tests.

## Decoded instruction {#decoded-instruction}

[Decoder][decoder]{:target="_blank"} has one method, `decode(int address)`. It returns a
[DecodedInstruction][decoded]{:target="_blank"} with four values:

{:.table-responsive}
{:.table .table-stripped}
|---
| Method | Value
|-|-
| `getAddress()` | Address of the first cell of the instruction
|---
| `getLength()` | Number of cells which the instruction takes, at least 1
|---
| `getText()` | Text for users, with operands
|---
| `getOpcode()` | Bytes of the instruction. It is empty if the memory does not hold bytes
|===

A decoder must follow these rules:

- It reads the memory with `peek`. Then listing a program has no side effects.
- It works on any thread, also when the CPU runs. Do not keep a state in its fields.
- It throws `InvalidInstructionException` if it does not know the instruction, and `IndexOutOfBoundsException` if the
  instruction does not fit in the memory. The debugger expects both, and shows no instruction then.

The CPU returns the decoder from [its context]({{ site.baseurl }}/cpu/rootclass#cpu-context).

## Generate a decoder with Edigen

Follow these steps:

1. Apply the [Edigen Gradle plugin][edigen-gradle]{:target="_blank"} in `build.gradle`, and name the class to generate.
   In plugins outside of the emuStudio repository, also give the version, 2.0.0 or newer:

   ```groovy
   plugins {
     id 'net.emustudio.edigen-gradle-plugin'
   }

   edigen {
     decoderName = 'net.emustudio.plugins.cpu.ssem.DecoderImpl'
   }
   ```

2. Describe instructions in the file `src/main/edigen/cpu.eds`. The next section explains it.
3. Build the project. The class is now in `build/generated-sources/edigen`, and Gradle compiles it with other sources.
4. Create the decoder in `initialize()` of the CPU:

   ```java
   memory = applicationApi.getContextPool().getOrThrow(MemoryContext.class);
   decoder = new DecoderImpl(memory);
   ```

After you load a program, the debugger shows its instructions.

### Describe the instructions

The specification has two parts divided by `%%`. The first part describes bits, and the second one describes text. This is
the whole specification of SSEM:

{:.code-example}
```text
root instruction, data;

instruction = "JMP": line(5)     ignore8(8) 000 ignore16(16) |
              "JPR": line(5)     ignore8(8) 100 ignore16(16) |
              "LDN": line(5)     ignore8(8) 010 ignore16(16) |
              "STO": line(5)     ignore8(8) 110 ignore16(16) |
              "SUB": line(5)     ignore8(8) 001 ignore16(16) |
              "CMP": 00000       ignore8(8) 011 ignore16(16) |
              "STP": 00000       ignore8(8) 111 ignore16(16);

data = data: data(32);

%%

"%s %d" = instruction line(bit_reverse) ignore8 ignore16;
"%s" = instruction ignore8 ignore16;
"NUM %d" = data(bit_reverse);
```

*The first part* consists of rules:

- `root` names the rules to try, in this order. If the bits are not an `instruction`, they are `data`.
- A rule has variants divided by `|`. The variant `"LDN"` matches if there is `010` after 13 bits.
- `line(5)` takes 5 bits and gives them the name `line`.

*The second part* says how to print them. Edigen selects the format which has exactly the names found by the rules. `%s`
prints text and `%d` a decimal number. SSEM stores the lowest bit first, so `bit_reverse` turns the bits around.

The following table shows results for a few inputs:

{:.table-responsive}
{:.table .table-stripped}
|---
| Bytes | What matches | Text
|-|-|-
| `9B E2 FC 3F` | `instruction` = LDN, `line` = `10011` | `LDN 25`
|---
| `00 07 00 00` | `instruction` = STP | `STP`
|---
| `A0 05 00 00` | No instruction, so `data` | `NUM 40965`
|===

Larger CPUs also share rules between instructions and use prefixes. See the
[8080 specification][eds-8080]{:target="_blank"} and the [EDS language reference][eds-language]{:target="_blank"}.

## Write a decoder by hand

This is the whole [decoder of RAM][decoder-ram]{:target="_blank"}. One cell of the memory is one instruction, so the length
is always 1:

{:.code-example}
```java
class DecoderImpl implements Decoder {
    private static final byte[] NO_BYTES = new byte[0];

    private final RamMemoryContext memory;

    DecoderImpl(RamMemoryContext memory) {
        this.memory = Objects.requireNonNull(memory);
    }

    @Override
    public DecodedInstruction decode(int address) throws InvalidInstructionException {
        RamInstruction instruction = memory.peek(address);
        if (instruction == null) {
            throw new InvalidInstructionException("No instruction at address " + address);
        }
        return new DecodedInstruction(address, 1, instruction.toString(), NO_BYTES);
    }
}
```

## Test the decoder

A test writes bytes to a memory and compares the text. `ByteMemoryStub` comes from the
[CPU testing suite]({{ site.baseurl }}/cpu/#test-instructions):

{:.code-example}
```java
public class DecoderTest {
    private final ByteMemoryStub memory = new ByteMemoryStub(Numbers.Strategy.REVERSE_BITS);
    private final DecoderImpl decoder = new DecoderImpl(memory);

    @Test
    public void testLDN() throws InvalidInstructionException {
        memory.setMemory(new short[]{0x9B, 0xE2, 0xFC, 0x3F});

        DecodedInstruction instruction = decoder.decode(0);
        assertEquals("LDN 25", instruction.getText());
        assertEquals(4, instruction.getLength());
        assertArrayEquals(new byte[]{(byte) 0x9B, (byte) 0xE2, (byte) 0xFC, 0x3F}, instruction.getOpcode());
    }
```

Test each kind of instruction, and also bytes which are not an instruction. Use the same bytes in tests of the engine,
because the decoder and the engine must agree on the length.

[edigen]: https://github.com/emustudio/edigen
[eds-language]: https://github.com/emustudio/edigen/blob/develop/docs/_eds-language.adoc
[edigen-gradle]: https://github.com/emustudio/edigen-gradle-plugin
[decoder]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/cpu/Decoder.html
[decoded]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/cpu/DecodedInstruction.html
[eds-8080]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/8080-cpu/src/main/edigen/cpu.eds
[decoder-ram]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/ram-cpu/src/main/java/net/emustudio/plugins/cpu/ram/DecoderImpl.java
