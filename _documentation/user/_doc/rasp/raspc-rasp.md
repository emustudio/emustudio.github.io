---
layout: default
title: Compiler "raspc-rasp"
nav_order: 2
parent: RASP
permalink: /rasp/raspc-rasp
---

{% include analytics.html category="RASP" %}

# Compiler "raspc-rasp"

Write RASP programs with direct register access, tape input and output, and conditional jumps. Compile them in emuStudio or run the compiler from the command line.

Source files have the extension `.rasp`. The compiler writes a memory image with the extension `.brasp`. The image
contains the program, its labels, its start address, and the input values.

This page first shows how to run the compiler from the command line. It then describes the language: numbers, the input
section, the placement of the program in memory, and the instructions.

## Original manuals

- [Calvin Elgot and Abraham Robinson, Random-Access Stored-Program Machines (1964)](https://research.ibm.com/publications/random-access-stored-program-machines-an-approach-to-programming-languages)
- [Stephen Cook and Robert Reckhow, Time Bounded Random Access Machines (1973)](https://www.cs.toronto.edu/~sacook/homepage/rams.pdf)

<span id="compile-from-the-command-line"></span>

## Command line

Run the supplied launcher from the emuStudio installation directory:

```
bin/raspc-rasp --output program.brasp program.rasp
```

On Windows, use `bin\raspc-rasp.bat`. Options are `--output`/`-o`, `--help`/`-h`, and `--version`/`-v`. Put them before
the input filename. Without `--output`, the compiler uses the input filename with the `.brasp` extension.

After a successful run, the compiler prints the start address of the program and returns `0`. If the source contains an
error, it prints the line and column of the error and returns `1`.

To run the compiled file, open it with **Load image** in the
[memory window]({{ site.baseurl }}/rasp/rasp-mem#load-a-compiled-program). To compile and run in one command, use
[RASP automation]({{ site.baseurl }}/rasp/automation).

## Language

A program supplies its input values, chooses its place in memory, and lists its instructions. The following sections
describe the range of numbers, the input section, the origin, and the instruction set. A [complete program](#code-example)
closes the page.

### Numeric limits

The example uses a value within the signed 32-bit range.

```text
<input> 2147483647
```

RASP uses signed 32-bit integers (`-2147483648` through `2147483647`). The compiler rejects numbers outside this
range. Arithmetic wraps on overflow, and integer division truncates toward zero. Register numbers are memory addresses,
so they must be between `0` and `65535`.

Write integers with an optional sign in one of these notations:

- decimal: `42` or `42d`
- hexadecimal: `0x2A` or `2Ah`
- octal: `52o` or `52q`
- binary: `101010b`

The following operations stop the program with an error:

- dividing by zero
- executing a cell without a valid operation code, for example past the last instruction when `HALT` is missing

### Language syntax

A RASP program contains instructions and optional `<input>` and `ORG` directives. Place directives on their own
lines, including between instructions. For a small program, put the input values first, then the origin, then
the instructions. Mnemonics, directives, and label names are case-insensitive.

#### Input section

Use `<input>` followed by one or more whitespace-separated integers to supply input tape values.
Multiple directives append values in source order.

```
<input> 1 2 3 -4 0x10
```

Each CPU reset puts the values on the input tape and moves it to the first one. If the tape reads its symbols
[from a file]({{ site.baseurl }}/ram/abstract-tape#read-and-save-a-tape-automatically), the file replaces them. A program
without `<input>` reads what you type on the tape.

Each `READ` takes the value at the current position and advances the tape. `READ` past the last value stores `0`.

#### ORG section

`ORG` sets the address of the next instruction. The example places the `read` opcode at address 5 and its operand
at address 6.

{:.code-example}
```
org 5
read 0
```

The assembler starts placing instructions at address 20 by default, leaving addresses 0–19 for registers, including
the accumulator at address 0. Instructions with an operand occupy two words. `HALT` occupies one word.

You can use `ORG` several times to place parts of the program at different addresses. Three rules apply:

- Execution starts at the first instruction in the source, even if a later `ORG` uses a lower address.
- Instructions must not overlap and must fit in memory, addresses 0–65535. Otherwise, the compiler reports an error.
- A label on the same line as `ORG` keeps the address from before the directive. Put the label after `ORG` to name the
  new address.

{: .warning}
Registers and instructions share memory. Writing to a register that overlaps the program changes the operation code or
operand stored there. The compiler does not check this.

#### Instructions section

Write one instruction per line. Use a space or tab to separate the mnemonic and operand where needed.

{:.code-example}
```
[LABEL:] MNEMONIC [OPERAND] [; optional comment]
```

Define a label with a name followed by `:`, on its own line or before an instruction. Start the name with a letter
(`A`–`Z`), `_`, `?`, or `@`. Later characters may also be digits. Choose a name distinct from mnemonics and
numeric literals. Jumps can refer to labels defined later in the file. The compiler rejects duplicate and undefined labels.

Start a line comment with `;`, `#`, `--`, or `//`. It runs to the end of the line. Put a block comment
(`/* … */`) on its own line or after a complete statement. The block may span multiple lines.

The table shows which instructions take a constant (`=i`), a direct register address (`i`), or a label.
`HALT` takes no operand and stops execution normally.

|---
| Instruction | Constant (`=i`)        | Direct (`i`)              | Label
|-|-|-|-
| `READ`      |                        | _R<sub>i</sub>_ &larr; next input |
| `WRITE`     | output &larr; _i_      | output &larr; _R<sub>i</sub>_          |
| `LOAD`      | _R<sub>0</sub>_ &larr; _i_    | _R<sub>0</sub>_ &larr; _R<sub>i</sub>_          |
| `STORE`     | | _R<sub>i</sub>_ &larr; _R<sub>0</sub>_          |
|---
| `ADD`       | _R<sub>0</sub>_ &larr; _R<sub>0</sub>_ + _i_ | _R<sub>0</sub>_ &larr; _R<sub>0</sub>_ + _R<sub>i</sub>_ |
| `SUB`       | _R<sub>0</sub>_ &larr; _R<sub>0</sub>_ - _i_ | _R<sub>0</sub>_ &larr; _R<sub>0</sub>_ - _R<sub>i</sub>_ |
| `MUL`       | _R<sub>0</sub>_ &larr; _R<sub>0</sub>_ * _i_ | _R<sub>0</sub>_ &larr; _R<sub>0</sub>_ * _R<sub>i</sub>_ |
| `DIV`       | _R<sub>0</sub>_ &larr; _R<sub>0</sub>_ / _i_ | _R<sub>0</sub>_ &larr; _R<sub>0</sub>_ / _R<sub>i</sub>_ |
|---
| `JMP`       | | | _IP_ &larr; _label_
| `JZ`        | | | *if* _R<sub>0</sub>_ == 0 *then* _IP_ &larr; _label_ |
| `JGTZ`      | | | *if* _R<sub>0</sub>_ > 0 *then* _IP_ &larr; _label_ |
|---


#### Code example

This example reads `5` from the input tape and writes its factorial, `120`, to the output tape.

1. Open the **Random-Access Stored Program (RASP)** computer in emuStudio and save the example as `factorial.rasp`
   in the source editor.
2. Choose **Save & Compile source file**. On success, the compiler writes `factorial.brasp`.
3. Click **Load to memory**. The program replaces the content of RASP memory.
4. Switch to **Emulator** and click **Reset**. The CPU moves to address 5 and the input tape receives the value `5`.
5. Click **Run**. When the run state changes to **stopped**, open **Abstract tape (Output tape)** in **Peripheral
   devices**. The tape contains `120`.

{:.code-example}
```
; N! (factorial)
; Program reads an integer number from the input tape, calculates its factorial and prints the result
; onto the output tape.

<input> 5

org 5 ; place the program after registers 0–4

;saves the constant 1 into R2 and R3 registers
load =1
store 2
store 3

;reads a number from the input tape
read 1

;if the number is greater than 0, jump to "ok", otherwise, jump to "finish"
load 1
jgtz ok
jmp finish

;the loop to calculate the factorial value
ok:
load 3
sub 1
jz finish
load 3
add =1
store 3
mul 2
store 2
jmp ok

;print the result
finish:
write 2

halt
```
