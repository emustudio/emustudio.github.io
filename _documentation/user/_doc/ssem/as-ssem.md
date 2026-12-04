---
layout: default
title: Assembler "as-ssem"
nav_order: 3
parent: SSEM
permalink: /ssem/as-ssem
---

{% include analytics.html category="SSEM" %}

# Assembler "as-ssem"

Assemble a `.ssem` source file to produce a `.bssem` memory image. When you compile in emuStudio, the assembler also
loads the image into SSEM memory.

The implemented instructions follow the [SSEM instruction set][programming]{:target="_blank"}:

`M[S]` is the word at store line `S`, `A` is the accumulator, and `CI` is the control line. The table uses line numbers for `CI`.

| Binary code | Mnemonic | Operation |
|:--|:--|:--|
| `000` | `JMP S` | Set `CI` to the low five bits of `M[S]`. |
| `100` | `JRP S`, `JPR S`, `JMR S` | Add the signed value in `M[S]` to `CI`. |
| `010` | `LDN S` | Load `-M[S]` into `A`. |
| `110` | `STO S` | Store `A` in `M[S]`. |
| `001` | `SUB S` | Subtract `M[S]` from `A`. |
| `011` | `CMP`, `SKN` | Skip the next instruction if `A` is negative. |
| `111` | `STP`, `HLT` | Stop execution. |

The CPU increments `CI` before each fetch. To reach line 10 with `JMP`, put `NUM 9` on the operand line.
To reach line 10 with `JRP` executed on line 6, put `NUM 3` on the operand line.

The [original machine][ssem-reference]{:target="_blank"} also used opcode `101` for subtraction. The emuStudio assembler emits `001`; the current CPU
does not execute `101`.

The instructions are stored in a memory, which had 32 cells. Each cell was 32 bits long, and each instruction fit into
exactly one cell. So each instruction has 32 bits. The bit representation was reversed, so the most and the least
significant bits were put on opposite sides. For example, value `3`, in common personal computers represented as `011`,
was in SSEM represented as `110`.

The instruction format is as follows:

| Bits | 0–4 | 5–12 | 13–15 | 16–31 |
|:-----|:----|:-----|:------|:------|
| Use | Line (`LLLLL`) | Unused | Opcode (`III`) | Unused |

where bits `LLLLL` denote a "line", which is basically the memory address - index of a memory cell. It can be understood
as an instruction operand. Bits `III` specify the instruction opcode (3 bits are enough for 7 instructions).

## Compile from the command line

Run the supplied launcher from the emuStudio installation directory:

```
bin/as-ssem --output program.bssem program.ssem
```

On Windows, use `bin\as-ssem.bat`. Options are `--output`/`-o`, `--help`/`-h`, and `--version`/`-v`. Put options before
the input filename. Without `--output`, the compiler uses the input filename with the `.bssem` extension.

Open the image with **Emulator → Show memory… → Load image file…**. See [Load and edit store words]({{ site.baseurl }}/ssem/ssem-mem#load-and-edit-store-words).
To compile and run in one command, use [SSEM automation]({{ site.baseurl }}/ssem/automation).

## Language syntax

### New-lines

Separate source lines with LF or CRLF. The final newline is optional, and blank lines are ignored. A lone CR is not a
line separator.

### Instructions

Begin each instruction or directive with a store line number. Line numbers and address operands are **0 to 31** and
accept decimal or `0x` hexadecimal. Use numeric addresses for both. Mnemonics and directives are case-insensitive.

{:.code-example}
```
01 LDN 20
```

Define each store word only once. The image fills unspecified words with zeros.

### Starting line

Use `line START` once to set the initial control line. The same line can also hold an instruction or data word.
After reset, execution begins on the following line. For example, `04 START` begins execution at line 5.

```
04 START
05 LDN 20
06 STP
20 NUM -8
```

Without `START`, execution begins on line 1. Use `START` values from 0 to 30. `31 START` assembles, but the first fetch
tries line 32 and stops with an address error. The debugger shows byte addresses, so line `n` appears at `4 * n`.

### Literals / constants

Use `NUM` to store a decimal or `0x` hexadecimal value in a 32-bit word. Both forms accept a leading `-`.

{:.code-example}
```
00 NUM 0x20
01 NUM 1207943145
```

Use `BNUM` or `BINS` to enter bits in store display order, with the least significant bit on the left. When copying a
store word, write all 32 digits. Short patterns are padded with zeros on the left, so `BNUM 1` produces `000…001` in
the store display, while `NUM 1` produces `100…000`.

{:.code-example}
```
01 BNUM 10011011111000101111110000111111
```

### Comments

One-line comments are supported in various forms. Generally, the comment is everything starting with some prefix until
the end of the line. Comment prefixes are:

- Double-slash (`//`)
- Semi-colon (`;`)
- Double-dash (`--`)
- Hash (`#`)

## Example

For example, simple `5+3` addition can be implemented as follows:

{:.code-example}
```
0 START
1 LDN 7 // load negative X into the accumulator
2 SUB 8 // subtract Y from the value in the accumulator
3 STO 9 // store the negative sum at address 9
4 LDN 9 // A = -(-Sum)
5 STO 9 // store sum
6 HLT

7 NUM 3 // X
8 NUM 5 // Y
9       // here will be the result
```

When execution stops, the accumulator and memory line `9` both contain `8`.


[programming]: https://en.wikipedia.org/wiki/Manchester_Small-Scale_Experimental_Machine#Programming
[ssem-reference]: https://curation.cs.manchester.ac.uk/computer50/www.computer50.org/mark1/prog98/ssemref.html
