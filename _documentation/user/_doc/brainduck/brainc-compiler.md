---
layout: default
title: Compiler "brainc-brainduck"
nav_order: 3
parent: BrainDuck
permalink: /brainduck/compiler
---

{% include analytics.html category="BrainDuck" %}

# Compiler "brainc-brainduck"

Compile brainfuck source into a program that the BrainDuck CPU can run. You can compile in emuStudio, where the source
editor also highlights the syntax, or from the command line.

In emuStudio, click **Save & Compile source file**. The compiler saves the program beside the source as a `.hex` file in
[Intel HEX][intelhex]{:target="_blank"} format and reports its size. To run it,
[load the program and reset the CPU]({{ site.baseurl }}/brainduck/cpu#run-a-program).

This page first shows how to run the compiler from the command line. It then describes the language and the rules that
brainfuck leaves to the implementation.

## Original manuals

- [Urban Müller’s original brainfuck distribution and examples](https://aminet.net/package/dev/lang/brainfuck-2)

<span id="compile-from-the-command-line"></span>

## Command line

From the emuStudio installation directory, compile a source file without starting emulation:

```
bin/brainc-brainduck --output program.hex program.b
```

On Windows, use `bin\brainc-brainduck.bat`. Options are `--output`/`-o`, `--help`/`-h`, and `--version`/`-v`; write them
before the input filename. Without `--output`, the compiler uses the input filename with the `.hex` extension.

After a successful run, the compiler prints the number of instructions and the address where the data start:

{:.code-example}
```
The program has 366 instructions; the data start at 367
```

The command returns `0` after a successful run, and `1` if the input file is missing. To compile and run in one command, use
[BrainDuck automation]({{ site.baseurl }}/brainduck/automation).

## Language

A BrainDuck program is a sequence of one-character instructions that work with one data pointer, `P`. The following sections
describe the instructions first, then the rules for comments, brackets, memory, and input.

### Language Syntax

The following program computes 3 × 2 and writes the byte 6:

```text
+++[>++<-]>.
```

BrainDuck supports the eight brainfuck instructions and `;`, which stops the program. The table compares them with C:

|---
|Brainfuck instruction | C language equivalent
|-|-
| `>`                    | `P++;`
| `<`                    | `P--;`
| `+`                    | `++*P;`
| `-`                    | `--*P;`
| `,`                    | `*P = getchar();`
| `.`                    | `putchar(*P);`
| `[`                    | `while (*P) {`
| `]`                    | `}`
| `;`                    | `exit(0);`
|---

The compiler adds a halt instruction after the last one, so a program needs `;` only to stop earlier.

{: .note}
> The program and its data share one memory. `P` therefore starts at the first cell **after the program**, not at address 0.
> A program that moves `P` to the left of this cell can read and change its own instructions.

### Additional details

Brainfuck leaves some behavior to the implementation. The following sections describe BrainDuck’s rules for comments,
brackets, cells, memory, line ends, and the end of input.

#### Comments

Any character other than an instruction or whitespace starts a comment, which continues to the end of the line:

    ++++[-] # Useless program in brainfuck. [-] clears the content of the memory cell.

Here, the compiler ignores everything from `#`, including the second `[-]`.

{: .warning}
Programs from other sources often have comments in brackets, `[like this]`, or start a comment with a comma or a full stop.
BrainDuck compiles these characters as instructions. Remove them, or put `#` before them.

#### Brackets

The compiler does not check that each `[` has a matching `]`. The following program compiles, but fails when it runs:

```text
[+
```

The first cell is 0, so `[` must jump behind the matching `]`, which does not exist. The CPU stops with an unknown
instruction error. If the jump is never needed, the program continues without an error.

#### Cell size

A memory cell is one byte. The example subtracts 1 from a cell with 0, which wraps to 255, and writes that byte:

```text
-.
```

#### Memory size

The bundled BrainDuck computer has 65,536 bytes for the program and its data. The example moves to the next cell, increments
it, and returns:

```text
>+<
```

A program that moves `P` below address 0 or beyond the end of memory stops with an address error. To use a larger memory,
change the [size of `byte-mem`]({{ site.baseurl }}/brainduck/byte-mem#configuration).

#### End-of-line code

The end of a line is one line feed (ASCII 10). If you press <kbd>Enter</kbd>, the example reads and writes byte 10:

```text
,.
```

Files are read without conversion. A file with Windows line ends supplies two bytes, 13 and 10.

#### End-of-file behavior

When the input has ended, `,` stores 0. The following program copies its input and stops at the end:

```text
,[.,]
```

The input ends after the last byte of an [input file or a pipe]({{ site.baseurl }}/brainduck/automation#supply-the-input).
In the terminal window, press <kbd>Ctrl</kbd>+<kbd>D</kbd> to end it. Until then, `,` waits for a key.

[intelhex]: http://en.wikipedia.org/wiki/Intel_HEX
