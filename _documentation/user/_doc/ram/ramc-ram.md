---
layout: default
title: Compiler "ramc-ram"
nav_order: 3
parent: RAM
permalink: /ram/ramc-ram
---

{% include analytics.html category="RAM" %}

# Compiler "ramc-ram"

Write RAM programs with direct and indirect register access, tape input and output, and conditional jumps. Compile them in emuStudio or run the compiler from the command line.

Source files have the extension `.ram`. The compiler writes the program to a file with the extension `.bram`.

This page first shows how to run the compiler from the command line. It then describes the language: numbers, the input
section, and the instructions.

## Original manuals

- [Stephen Cook and Robert Reckhow, Time Bounded Random Access Machines (1973)](https://www.cs.toronto.edu/~sacook/homepage/rams.pdf)

<span id="compile-from-the-command-line"></span>

## Command line

Run the supplied launcher from the emuStudio installation directory:

```
bin/ramc-ram --output program.bram program.ram
```

On Windows, use `bin\ramc-ram.bat`. Options are `--output`/`-o`, `--help`/`-h`, and `--version`/`-v`. Without
`--output`, the compiler uses the input filename with the `.bram` extension.

After a successful run, the compiler prints the number of instructions and returns `0`. If the source contains an error,
it prints the line and column of the error and returns `1`.

To run the compiled file, open it with **Load image** in the
[memory window]({{ site.baseurl }}/ram/ram-mem#ram-program-memory-window). To compile and run in one command, use
[RAM automation]({{ site.baseurl }}/ram/automation).

## Language

A program supplies its input symbols and lists its instructions, one on each line. The following sections describe the
range of numbers, the input section, and the instruction set. A [complete program](#code-example) closes the page.

### Numeric limits

The example uses a value within the signed 32-bit range.

```text
<input> 2147483647
```

This implementation uses signed 32-bit integers (`-2147483648` through `2147483647`) for numeric values. Arithmetic
can overflow this range; it does not provide the unbounded integers of the theoretical machine. Integer division
truncates toward zero. Register indices must be non-negative.

The following operations stop the program with an error:

- dividing by zero
- arithmetic with a register that holds text
- running past the last instruction without `HALT`

### Language syntax

A program consists of two sections. You can mix and repeat them in any order, but the preferred order is:

{:.code-example}
```
INPUT section
INSTRUCTIONS section
```

#### Input section

The `INPUT` section defines the input tape with one or more lines of the form:

{:.code-example}
```
<input> ITEMS
```

`ITEMS` is a space-separated list of integers or strings. Quote strings with single (`'`) or double (`"`) quotes. Write
integers with an optional sign in one of these notations:

- decimal: `42`
- hexadecimal: `0x2A` or `2Ah`
- octal: `52o` or `52q`
- binary: `101010b`

For example, the input section might be:

{:.code-example}
```
    <input> 1 2 3 'hello' 'world!'
```

This defines five inputs: `1`, `2`, `3`, `hello`, and `world!`. Floating-point values are not supported.

The symbols are written to the input tape at each CPU reset. If the tape reads its symbols
[from a file]({{ site.baseurl }}/ram/abstract-tape#read-and-save-a-tape-automatically), the file replaces them.

#### Instructions section

RAM is a theoretical model, so its instruction syntax differs between textbooks and simulators. This section describes
the syntax that emuStudio uses.

Write each instruction on a separate line, in the following form:

{:.code-example}
```
    [LABEL:] INSTRUCTION [; optional comment]
```

`LABEL` is an optional identifier followed by a colon (`:`). It names the instruction, so that jumps can refer to it.
Each label must be unique. Operation codes and labels are not case-sensitive.

Comments can be one-line or multi-line. One-line comments begin with a semicolon (`;`), hash sign (`#`),
double-dash (`--`) or double-slash (`//`). A one-line comment continues to the end of the line. Multi-line comments
start with `/*` and end with `*/`.

An instruction consists of an operation code and, where required, an operand. Separate them with spaces or tabs on the
same line.

An operand has one of three forms:

- **Constant** (`=i`): the value _i_ itself. `WRITE` and `LOAD` also accept a string, for example `WRITE ='done'`.
- **Direct** (`i`): the register _R<sub>i</sub>_.
- **Indirect** (`*i`): the register whose number is stored in _R<sub>i</sub>_. The table writes it as
  _M[R<sub>i</sub>]_.

The following table lists all instructions:

|---
| Instruction | Constant (`=i`)        | Direct (`i`)              | Indirect (`*i`)
|-|-|-|-
| `READ`      | | _R<sub>i</sub>_ &larr; next input | _M[R<sub>i</sub>]_ &larr; next input |
| `WRITE`     | output &larr; _i_          | output &larr; _R<sub>i</sub>_          | output &larr; _M[R<sub>i</sub>]_
| `LOAD`      | _R<sub>0</sub>_ &larr; _i_          | _R<sub>0</sub>_ &larr; _R<sub>i</sub>_          | _R<sub>0</sub>_ &larr; _M[R<sub>i</sub>]_
| `STORE`     | | _R<sub>i</sub>_ &larr; _R<sub>0</sub>_          | _M[R<sub>i</sub>]_ &larr; _R<sub>0</sub>_
|---
| `ADD`       | _R<sub>0</sub>_ &larr; _R<sub>0</sub>_ + _i_ | _R<sub>0</sub>_ &larr; _R<sub>0</sub>_ + _R<sub>i</sub>_ | _R<sub>0</sub>_ &larr; _R<sub>0</sub>_ + _M[R<sub>i</sub>]_
| `SUB`       | _R<sub>0</sub>_ &larr; _R<sub>0</sub>_ - _i_ | _R<sub>0</sub>_ &larr; _R<sub>0</sub>_ - _R<sub>i</sub>_ | _R<sub>0</sub>_ &larr; _R<sub>0</sub>_ - _M[R<sub>i</sub>]_
| `MUL`       | _R<sub>0</sub>_ &larr; _R<sub>0</sub>_ * _i_ | _R<sub>0</sub>_ &larr; _R<sub>0</sub>_ * _R<sub>i</sub>_ | _R<sub>0</sub>_ &larr; _R<sub>0</sub>_ * _M[R<sub>i</sub>]_
| `DIV`       | _R<sub>0</sub>_ &larr; _R<sub>0</sub>_ / _i_ | _R<sub>0</sub>_ &larr; _R<sub>0</sub>_ / _R<sub>i</sub>_ | _R<sub>0</sub>_ &larr; _R<sub>0</sub>_ / _M[R<sub>i</sub>]_
|---
| `JMP label` | | _IP_ &larr; address of _label_ |
| `JZ label` | | *if* _R<sub>0</sub>_ is `0` or empty, *then* _IP_ &larr; address of _label_ |
| `JGTZ label` | | *if* _R<sub>0</sub>_ is a number greater than 0, *then* _IP_ &larr; address of _label_ |
|---
| `HALT`      | | halts the simulation |
|---

Jump instructions take a label, not a number. The compiler replaces it with the address of the labeled instruction.

Empty registers and an exhausted input tape follow two rules:

- An empty register counts as `0` in arithmetic.
- `READ` past the last input symbol empties the register. To detect the end of the input, load the register and use `JZ`.
  A `0` on the input tape ends such a loop too.

#### Code example

This program reads two register numbers and two strings, then copies one register to the other:

{:.code-example}
```
; Copy R(Y) to R(X)
;
; input tape:
;   destination register: X
;   source register: Y
;
; output:
;   R(X) = R(Y)
;   R(Y) = R(Y)


<input> 3 4 'hello' 'world'

; load X,Y
read 1
read 2

; load r.X, r.Y
read *1
read *2

; copy
load *2
store *1

halt
```
