---
layout: default
title: Compiler "brainc-brainduck"
nav_order: 3
parent: BrainDuck
permalink: /brainduck/compiler
---

{% include analytics.html category="BrainDuck" %}

# Compiler "brainc-brainduck"

Compile a brainfuck source file to load it into BrainDuck or produce a binary from the command line. The compiler also provides syntax highlighting in emuStudio.

The BrainDuck compiler translates brainfuck source into machine code for the BrainDuck CPU. It also supplies tokens
for syntax highlighting in the source editor.

Click **Save & Compile source file** to compile the current program. The compiler saves the result beside the source
as a `.hex` file in [Intel HEX][intelhex]{:target="_blank"} format. Click **Load to memory** to clear memory, load the
program, and reset the CPU.

## Original manuals

- [Urban Müller’s original brainfuck distribution and examples](https://aminet.net/package/dev/lang/brainfuck-2)

<span id="compile-from-the-command-line"></span>

## Command line

From the emuStudio installation directory, compile a source file without starting emulation:

```
bin/brainc-brainduck --output program.hex program.b
```

On Windows, use `bin\brainc-brainduck.bat`. Options are `--output`/`-o`, `--help`/`-h`, and
`--version`/`-v`, before the input filename. Without `--output`, the result uses the input filename with a `.hex`
extension. To compile and run, use [BrainDuck automation]({{ site.baseurl }}/brainduck/automation).

## Language

### Language Syntax

```text
+++[>++<-]>.
```

The language of BrainDuck compiler is almost identical to the original brainfuck. However, brainfuck interpreter is not
specified well-enough, so there are open questions on how to treat with some special situations, which are described
below.

The eight brainfuck instructions are supported, plus `;` as an explicit halt instruction. They are best described when they are compared with C language
equivalent. Brainfuck uses only a single data pointer called `P`, pointing to bounded memory. The boundary is specified
in the shared `byte-mem` plugin.

{: .note}
> BrainDuck architecture conforms to the true von-Neumann model, instead of classic Harvard-style interpreters. It
> means that program memory and data memory are not separated. The data pointer is therefore not initialized to 0 as
> programmers might expect and potentially there can be written brainfuck programs with self-modifications.

|---
|Brainfuck instruction | C language equivalent
|-|-
| `>`                    | `P++`
| `<`                    | `P--`
| `+`                    | `++*P`
| `-`                    | `--*P`
| `,`                    | `*P = getchar()`
| `.`                    | `putchar(*P);`
| `[`                    | `while (*P) {`
| `]`                    | `}`
|---

The compiler is supplied with many example programs written in brainfuck.

### Additional details

Brainfuck leaves some behavior up to the implementation. The following sections describe BrainDuck’s rules for
comments, memory, and I/O.

#### Comments

The compiler considers a comment being everything that is not a brainfuck instruction. From the first occurrence of the
unknown character, everything to the end of the line is treated as a comment. Exceptions are whitespaces, tabulators,
and newlines. This practically means that it is impossible to write brainfuck program with syntax errors.
Bracket pairing is a separate runtime concern: the compiler does not check that each `[` has a matching `]`.

In the following example, everything starting with `#` is treated as a comment, up to the end of the line.

    ++++[-] # Useless program in brainfuck. [-] clears the content of the memory cell.

#### Cell size

The example subtracts one from a zero cell. It wraps to byte 255 and writes that byte.

```text
-.
```

A memory cell has 8-bits (cells are bytes).

#### Memory size

The example moves to the next cell, increments it, and returns to the starting cell.

```text
>+<
```

Memory size is configurable in `byte-mem`. The bundled BrainDuck computer uses 65536 bytes.

#### End-of-line code

File input with one line feed makes this example write byte 10.

```text
,.
```

The `vt100-terminal` plugin uses line feed (ASCII 10) as the end-of-line character.

#### End-of-file behavior

With a one-byte input file, the example waits at the second comma.

```text
,,.
```

The file keyboard queues the bytes in the input file and does not append an EOF byte. Once the queue is exhausted,
a BrainDuck input instruction waits for another byte. A missing file behaves the same way. For unattended programs
that may request too much input, use automation with `--waitmax`.

[intelhex]: http://en.wikipedia.org/wiki/Intel_HEX
