---
layout: default
title: Assembler "as-ssem"
nav_order: 3
parent: SSEM
permalink: /ssem/as-ssem
---

{% include analytics.html category="SSEM" %}

# Assembler "as-ssem"

Assemble a `.ssem` source file to produce a `.bssem` memory image. The image holds all 32 store lines and the line where
the program starts. In emuStudio, click **Load to memory** after you compile to copy the program into the store.
See [Run a bundled example]({{ site.baseurl }}/ssem/software#run-a-bundled-example) for the complete steps.

This page first shows how to run the assembler from the command line, and then describes the source language.

Use the [CPU guide]({{ site.baseurl }}/ssem/ssem-cpu) and the original programming reference for the machine’s instruction set.

## Original manuals

- [University of Manchester’s SSEM instruction and programming reference](https://curation.cs.manchester.ac.uk/computer50/www.computer50.org/mark1/prog98/ssemref.html)

<span id="compile-from-the-command-line"></span>

## Command line

Run the supplied launcher from the emuStudio installation directory:

```
bin/as-ssem --output program.bssem program.ssem
```

On Windows, use `bin\as-ssem.bat`. Options are `--output`/`-o`, `--help`/`-h`, and `--version`/`-v`. Put options before
the input filename. Without `--output`, the compiler uses the input filename with the `.bssem` extension.

To open the image in emuStudio, use **Load image** in the
[memory window]({{ site.baseurl }}/ssem/ssem-mem#load-and-edit-store-words). It also resets the CPU to the start of the program.
To compile and run in one command, use [SSEM automation]({{ site.baseurl }}/ssem/automation).

## Language

Each source line starts with the number of a store line, followed by an instruction, a constant, or a directive. The
language has no labels or symbols, so you write every address as a number. The following program stores a constant in
line 0 and loads its negative value:

```text
00 NUM 5
01 LDN 00
02 STP
```

### Language syntax

#### New-lines

```text
00 NUM 5
01 LDN 00
02 STP
```

Separate source lines with LF or CRLF. The final newline is optional, and blank lines are ignored. A lone CR is not a
line separator.

#### Instructions

Begin each instruction or directive with a store line number. Line numbers and address operands are **0 to 31** and
accept decimal or `0x` hexadecimal. Mnemonics and directives are case-insensitive.

{:.code-example}
```
01 LDN 20
```

The following table lists the mnemonics and their accepted aliases. See the
[CPU guide]({{ site.baseurl }}/ssem/ssem-cpu#instruction-encoding) for the operation of each instruction.

| Mnemonic | Aliases | Operand |
| --- | --- | --- |
| `JMP` | — | Store line |
| `JRP` | `JPR`, `JMR` | Store line |
| `LDN` | — | Store line |
| `STO` | — | Store line |
| `SUB` | — | Store line |
| `CMP` | `SKN` | — |
| `STP` | `HLT` | — |

Define each store line only once. A second definition is an error. The image fills unspecified lines with zeros.

#### Starting line

Use `line START` once to set the initial control line. After reset, execution begins on the **following** line. For
example, `04 START` begins execution at line 5.

```
04 START
05 LDN 20
06 STP
20 NUM -8
```

Without `START`, execution begins on line 1. `START` accepts lines 0 to 31. Store lines wrap around, so `31 START` begins
execution at line 0. The compiler confirms the choice, for example **The program starts at line 5**.

`START` does not occupy a store line. To also store a word in line 4, write it on a separate source line, such as
`04 NUM 7`.

{: .note}
The debugger lists both the store line and the byte address. Line `n` has the address `4 * n`, in hexadecimal.

#### Literals / constants

Two directives store a constant in a 32-bit word. `NUM` takes a number, and `BNUM` takes the bits as the display shows
them.

Use `NUM` to store a decimal or `0x` hexadecimal value. Both forms accept a leading `-`. The assembler keeps only the
low 32 bits of a larger value and does not report it.

{:.code-example}
```
00 NUM 0x20
01 NUM 1207943145
```

Use `BNUM` or its alias `BINS` to enter bits in store display order, with the least significant bit on the left. When copying a
store word, write all 32 digits. Short patterns are padded with zeros on the left, so `BNUM 1` produces `000…001` in
the store display, while `NUM 1` produces `100…000`.

{:.code-example}
```
01 BNUM 10011011111000101111110000111111
```

#### Comments

```text
00 NUM 5 ; operand
01 LDN 00
02 STP
```

A comment starts with a prefix and continues to the end of the line. The assembler accepts four prefixes:

- Double-slash (`//`)
- Semicolon (`;`)
- Double-dash (`--`)
- Hash (`#`)

### Example

The following program combines the previous topics to add `3 + 5`:

{:.code-example}
```
0 START
1 LDN 7 // load negative X into the accumulator
2 SUB 8 // subtract Y from the value in the accumulator
3 STO 9 // store the negative sum in line 9
4 LDN 9 // A = -(-Sum)
5 STO 9 // store sum
6 HLT

7 NUM 3 // X
8 NUM 5 // Y
9       // here will be the result
```

When execution stops, the accumulator and memory line `9` both contain `8`.
