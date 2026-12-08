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

Open the image with **Emulator → Show memory… → Load image file…**. See [Load and edit store words]({{ site.baseurl }}/ssem/ssem-mem#load-and-edit-store-words).
To compile and run in one command, use [SSEM automation]({{ site.baseurl }}/ssem/automation).

## Language

This source illustrates how to write an address, a symbol, or a numeric constant.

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
accept decimal or `0x` hexadecimal. Use numeric addresses for both. Mnemonics and directives are case-insensitive.

{:.code-example}
```
01 LDN 20
```

Define each store word only once. The image fills unspecified words with zeros.

#### Starting line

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

#### Literals / constants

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

#### Comments

```text
00 NUM 5 ; operand
01 LDN 00
02 STP
```

One-line comments are supported in various forms. Generally, the comment is everything starting with some prefix until
the end of the line. Comment prefixes are:

- Double-slash (`//`)
- Semi-colon (`;`)
- Double-dash (`--`)
- Hash (`#`)

### Example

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
