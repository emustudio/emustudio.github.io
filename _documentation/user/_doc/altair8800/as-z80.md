---
layout: default
title: Assembler "as-z80"
nav_order: 4
parent: MITS Altair8800
permalink: /altair8800/as-z80
---

{% include analytics.html category="Altair8800" %}

# Assembler "as-z80"

Assemble Z80 source in emuStudio or from the command line. The same syntax and directives apply to the Altair and ZX Spectrum configurations.

{: .note}
> This assembler plugin is shared across multiple virtual computers. It is used in both
> [MITS Altair8800]({{ site.baseurl }}/altair8800/) (with Z80 CPU) and
> [ZX Spectrum]({{ site.baseurl }}/zxspectrum/) computers.

The assembler uses syntax similar to `as-8080`. The [Z80 manual][asz80]{:target="_blank"} describes the CPU's
documented instructions. Use this guide for the assembler's operand syntax, expressions, directives, and
additional instruction forms.

## Original manuals

- [Zilog Z80 CPU User Manual and assembly notation](https://www.zilog.com/docs/z80/um0080.pdf)

<span id="compile-from-the-command-line"></span>

## Command line

Run the launcher from the emuStudio installation directory. Give it a source file to assemble.
Without `--output`, the assembler writes the result beside the source, replacing `.asm` or `.inc` with
`.hex`. For other filenames it appends `.hex`.

- on Linux:
```
> bin/as-z80 [-I directory] [--output output_file.hex] source_file.asm
```

- on Windows:
```
> bin\as-z80.bat [-I directory] [--output output_file.hex] source_file.asm
```

Place options before the source file. You can run `--help` or `--version` on its own.

Use `-I directory` or `--inc=directory` to add a search directory for `INCLUDE` and `INCBIN`.
The search starts with the last added directory and ends with the working directory.
Use `--inc` on its own to clear the list before adding directories.

```
Options:
	--output, -o	file: name of the output file
	--version, -v	: print version
	--help, -h	: this help
```

{% include assembler-output.md %}

## Language

This source illustrates how to write an address, a symbol, or a numeric constant.

```text
org 8000h
screen equ 4000h
buffer: db 0
```

### Lexical symbols

The assembler does not differentiate between upper and lower case (it is case-insensitive). The token/symbol types are
as follows:

|---
|Type | Description
|-|-
| Keywords | Instruction and register names, directives (`ORG`, `DISP`, `ENT`, `EQU`, `VAR`, `MACRO`, `ENDM`, `INCLUDE`, `IF`, `ENDIF`, `END`), and data definitions (`DB`, `DW`, `DS`)
| Identifiers | `[a-zA-Z_?@.][a-zA-Z_?@.0-9]*` except keywords
| Labels | An identifier followed by `:` |
| Constants | strings or integers
| Operators | `+`, `-`, `*`, `/`, `=`, `%` / `MOD`, `&`, `\|`, `^`, `~` / `NOT`, `<<` / `SHL`, `>>` / `SHR`, `>`, `<`, `>=`, `<=`
| Current address | `$`
| Comments | `;`, `#`, `--`, or `//` through the end of the line. Use `/* … */` on its own or after a complete statement. |
|---

Put comments on a separate line above an `IF` or `MACRO` header.

#### Constants

```text
db 42, 2Ah, 101010b
```

Numeric constants can be only integers, encoded with one of several number radixes. The possible formats are written
using regexes:

- binary numbers: `[0-1]+[bB]`
- decimal numbers: `[0-9]+[dD]?`
- octal numbers: `[0-7]+[oOqQ]`
- hexadecimal numbers: `[0-9a-fA-F]+[hH]` or `0[xX][0-9a-fA-F]+`. For example, `FFh`, `0FFh`, and `0xFF` are equivalent.

Characters or strings can be enclosed in single or double quotes, e.g. `LD E, "*"`.

#### Identifiers

Identifiers must fit to the following regex: `[a-zA-Z_?@.][a-zA-Z_?@.0-9]*`. It means, that it has to start with a
letter a-z (or A-Z), underscore (`_`), question mark (`?`), at-sign (`@`), or dot (`.`). Subsequent
characters can also be digits.

Choose names distinct from keywords and numeric literals. Labels, `EQU` constants, and `VAR` variables share a
namespace. A macro name can also be the name of a label, constant, or variable. The following code tries to reuse
a label name as a variable and produces an error.

```
label:
label var 1
```

### Instructions syntax

Write each instruction on a separate line. An instruction has these optional and required parts:

{:.code-example}
```
LABEL: CODE OPERANDS ; COMMENT
```

|---
| Part | Required | Notes
|-|-|-
|`LABEL`    | Optional | Identifier of the memory position, followed by a colon (`:`). It can be used as forward or backward reference in instructions which expect memory address (or 16 bit number).
|`CODE`     | Mandatory | Instruction name.
|`OPERANDS` | It depends | If applicable, a comma-separated (`,`) operands of the instruction.
|`COMMENT`  | Optional | semi-colon (`;`) followed by any text until the end of the line.
|---

Fields `CODE` and `OPERANDS` must be separated by at least one space. For example:

{:.code-example}
```
    HERE:   LD C, 0  ; Put 0 into C register
            DB 3Ah   ; Data constant of size 1 byte
    LOOP:   JP LOOP  ; Infinite loop
```

Labels are optional. Instructions and pseudo-instructions and register names are reserved for assembler and cannot be
used as labels. Also, there cannot be more definitions of the same label.

Separate operands with commas. The instruction determines which forms it accepts.

|---
| Operand form | Example |
|-|-
| Implicit | `NOP` has no operands. |
| Register | `LD A, B` uses 8-bit registers. `PUSH AF` uses a register pair. |
| Register indirect | `LD A, (HL)` reads memory at the address in `HL`. |
| Indexed | `LD A, (IX-2)` and `LD (IY+3), A` use a displacement from −128 to +127. Write `(IX+0)` or `(IY+0)` for a zero displacement. |
| Immediate | `LD A, 42` takes an 8-bit value. `LD HL, 1234h` takes a 16-bit value. |
| Direct memory | `LD (1234h), HL` writes to a 16-bit address. |
| I/O port | `OUT (0FEh), A` takes an immediate port number. `IN A, (C)` uses the port addressed by `BC`. |
| Relative branch | `JR loop` computes a displacement to a label. |
|---

The general-purpose registers are `A`, `B`, `C`, `D`, `E`, `H`, and `L`. Register pairs include `AF`,
`BC`, `DE`, and `HL`. Use `SP` for the stack pointer, `IX` and `IY` for the index registers, `I` and `R`
where the instruction accepts them, and `AF'` in `EX AF, AF'`.

Immediate data or addresses can be defined in various ways:

- Integer constant
- Integer constant as a result of evaluation of some expression (e.g. `2 << 4`, or `2 + 2`)
- Current address - denoted by special variable `$`. For example, instruction `JP $+6` denotes a jump by 6-bytes further
  from the current address.
- Character constants in either quote style, for example `LD A, '*'`
- Labels. For example: `JP THERE` will jump to the label `THERE`.
- Variables. For example:

{:.code-example}

```
    VALUE VAR 'A'
    LD A, VALUE
```

#### Relative branches

`JR` and `DJNZ` use a one-byte displacement measured from the next instruction. For a bare label or bare `$`,
the assembler calculates that displacement for you. Numbers and arithmetic expressions supply the displacement
directly. Keep it between −128 and +127 bytes to reach the intended address.

{:.code-example}
```
    ORG 8000h
    JR next         ; 18 01, skip the data byte
    DB 0
next:
    DJNZ next       ; 10 FE, branch back to next
    JR $            ; 18 FE, branch back to this instruction
```

Use `JR 2` to skip two bytes from the next instruction. In `JR $+2`, the expression evaluates to the current
assembly address plus two and the assembler treats that value as the displacement. At `8000h`, it fails the byte-size check.

`JR` accepts the conditions `NZ`, `Z`, `NC`, and `C`. `JP`, `CALL`, and `RET` also accept `PO`, `PE`,
`P`, and `M`.

#### Additional instruction forms

```text
sll b
```

The assembler accepts these forms in addition to the documented Z80 instructions.

|---
| Form | Example |
|-|-
| High and low halves of the index registers | `LD IXH, 7`, `INC IXL`, `DEC IYH`, `LD A, IYL` |
| Shift left and set bit 0 | `SLL A` or `SLL (IX+1)` |
| Indexed rotate, shift, set, or reset with a result register | `RLC (IX+1), B` or `RES 1, (IY-1), B` |
| Indexed `BIT` encoding with a third register operand | `BIT 0, (IX+1), B` |
| Additional port forms | `IN (C)` and `OUT (C), 0` |
| Alternate interrupt-mode-zero encoding | `IM 0/1` |
|---

### Expressions

```text
value equ (2 + 3) * 4
db value
```

The assembler evaluates expressions at compile time. Most numeric operands and directives accept expressions
made from literals, symbols, and operators. Circular definitions produce an error.

There exist several operators, such as:

|---
| Expression | Notes
|-|-
|`+`  | Addition. Example: `DB 2 + 2`; evaluates to `DB 4`
|`-`  | Subtraction. Example: `DW $ - 2`; evaluates to the current compilation address minus 2.
|`*`  | Multiply.
|`/`  | Integer division.
|`=`  | Comparison for equality. Returns 1 if operands equal, 0 otherwise. Example: `DB 2 = 2`; evaluates to `DB 1`.
|`%`  | Remainder after integer division. Example `DB 4 mod 3`; evaluates to `DB 1`.
|`&`  | Bitwise AND.
|`\|` | Bitwise OR.
|`^`  | Bitwise XOR.
|`~`  | Bitwise complement (also written `NOT`).
|`<<` | Shift left by the number of bits in the right operand. Example: `DB 1 SHL 3`; evaluates to `DB 8`
|`>>` | Shift right by the number of bits in the right operand.
|`>`  | Greater than. Example: `DB 3 > 2`; evaluates to `DB 1`
|`<`  | Less than.
|`>=` | Greater or equal than.
|`<=` | Less or equal than.
|---

Operator priorities are as follows:

|---
|Priority | Operator | Type
|-|-|-
| 1 | `( )` | Grouping
| 2 | `+`, `-`, `NOT`, `~` | Unary
| 3 | `*`, `/`, `MOD`, `%` | Binary
| 4 | `+`, `-` | Binary
| 5 | `SHL`, `<<`, `SHR`, `>>` | Binary
| 6 | `>`, `<`, `>=`, `<=` | Binary
| 7 | `=` | Binary
| 8 | `&` | Binary
| 9 | `^` | Binary
| 10 | `\|` | Binary
|---

Expressions use signed 32-bit integer arithmetic. The assembler checks the final value against the size required by
the instruction or data directive; oversized values can produce a compilation error. Use an explicit mask such as
`value & 0FFh` when the low byte is intended. Right shifts (`SHR` / `>>`) shift in zeros.
At the same precedence, comparisons and equality group from right to left. The other binary operators group from
left to right. Use parentheses to make the intended grouping explicit.

### Defining data

Use `DB` to emit bytes and `DW` to emit words. Negative integers use
[two's complement][twocompl]{:target="_blank"}.

|---
| Expression | Notes
|-|-
| `DB item[, item…]`  | Emit bytes. A number can range from −128 to 255. A string in either quote style emits one byte per character. |
| `DW item[, item…]`  | Emit 16-bit [little-endian][littleendian]{:target="_blank"} words. A number can range from −32768 to 65535. A quoted one- or two-character item fills the word from the low byte. |
|---

You can also write `DB INC A` to emit instruction bytes. Put an instruction on its own `DB` line because mixing it
with data items can reorder or omit bytes.

#### Examples

{:.code-example}
```
COMP EQU 3B1Ch
FILL EQU 3EB4h

HERE:  DB 0A3H          ; A3
W0RD1: DB 5*2, 2FH-0AH  ; 0A25
W0RD2: DB 5ABCH SHR 8   ; 5A
STR:   DB "STRINGSpl"   ; 535452494E4753706C
MINUS: DB -03H          ; FD

ADD1: dw COMP          ; 1C3B
ADD2: dw FILL          ; B43E
ADD3: dw 3C01H, 3CAEH  ; 013CAE3C
PAIR: DW "AB", "C"     ; 41424300
CODE: DB INC A         ; 3C
BUF:  DS 4             ; 00000000
```

{% include assembler-directives.md %}

### Including other source files

Use `INCLUDE` to assemble source from another file at the point where it is included.

{:.code-example}
```
INCLUDE "filename"
```

Use a relative or absolute path in single or double quotes. A relative path starts in the directory of the file containing the
`INCLUDE` directive. For example, if `main.asm` includes `lib/io.asm` and `lib/io.asm` includes `ports.asm`, the
assembler looks for `lib/ports.asm` first. If the file is absent there, it uses the include search paths.
The assembler rejects circular includes.

Included source shares the program's symbols and current address. Its instructions, data, and directives such as
`ORG` affect the address of the source that follows.

#### Example

Let `a.asm` contain:

{:.code-example}
```
ld b, 80h
```

Let `b.asm` contain:

{:.code-example}
```
include "a.asm"
```

Compiling `b.asm` emits these bytes.

{:.code-example}
```
06 80     ; ld b, 80h
```

### Origin address

Use `ORG expression` to set where code assembles and where it loads. Both addresses start at zero.
Moving the load address forward with `ORG` leaves a gap in the HEX output. Use `DS` to fill space with zeros.

{:.code-example}
```
    ORG 2C00h
    LD A, C
    JP next
    ORG 2C10h       ; the output skips 2C04h through 2C0Fh
next: XOR A
```

#### Assemble code for a different run address

Use `DISP expression` to change the logical address used by labels, `$`, and relative branches. Bytes keep loading
at the next physical address. `ENT` ends displacement and sets the logical address to the next load address.
Each emitted byte advances both addresses.

{:.code-example}
```asm
    ORG 0100h
    DB 1
    DISP 0F000h
payload: DW payload
    ENT
resume: DW $
```

`payload` evaluates to `F000h`, so its word is `00 F0` at load addresses `0101h` and `0102h`.
`resume` assembles and loads at `0103h`. Keep your existing `ORG` to place a program in memory. Add `DISP` and `ENT`
around a payload that your program copies to its run address.

To try a complete program, open and compile `examples/altair8800/z80/relocating_bootloader.asm` on the MITS Altair8800
(Z80) virtual computer. Run it from `0100h`. It copies the payload from `010Fh` to `F000h`, prints `R`, and halts.

Inside a displacement block, `ORG` changes the logical address and issues a warning. A nested `DISP` issues a warning
and leaves the active displacement in effect. `ENT` requires an active displacement. `END` or the end of the source
also closes the block.

Origins and emitted bytes must fit within `0000h`–`FFFFh`. The HEX file, RAM, and debugger use physical load addresses.
Execution starts at the lowest address written. A forward jump in the load address leaves existing memory in the gap
untouched. At an address written more than once, the latest byte and source line take effect, and all labels remain visible.

### Equate

```text
screen equ 4000h
ld hl, screen
```

Syntax: `[identifier] EQU [expression]`

Define a constant. The `[identifier]` is a mandatory name of the constant.

`[expression]` is evaluated as a signed 32-bit integer; its use in an instruction or data directive determines the required output size.

The pseudo-instruction will define a constant - assign a name to the given expression. The name of the constant then can
be used anywhere where the constant is expected and the compiler will replace it with the expression.

It is not possible to redefine a constant.

### Variables

```text
counter var 3
counter var counter + 1
db counter
```

Syntax: `[identifier] VAR [expression]`

Define or re-define a variable. The `[identifier]` is the variable name.

`[expression]` is evaluated as a signed 32-bit integer; its use in an instruction or data directive determines the required output size.

The pseudo-instruction will define a variable - assign a name to the given expression. Then, the name of the variable
can be used anywhere where the constant is expected.

It is possible to redefine a variable, which effectively means to reassign a new expression to the same name and
forgetting the old one. The reassignment is aware of locality, i.e. before it the old value will be used, after it the
new value will be used.

### Conditional assembly

Use `IF` and `ENDIF` to emit a block only when its expression evaluates to a nonzero value. Blocks can nest.
A zero condition skips the body, including file reads, macro calls, and symbol declarations.
For example, this block emits only `05h` and defines `item` once.

```
IF 0
item: DB 1
ENDIF
item: DB 5
```

{:.code-example}
```
IF enabled
    IF 1
        DB 42
    ENDIF
ENDIF
enabled EQU 1
```

The assembler can resolve a forward constant such as `enabled`. Use `$` in the condition to refer to the
current assembly address. A condition that depends on the address
after its own block is ambiguous because including the block can change that address.

For example, the address assigned to `variable` below depends on whether the block emits a byte.

```
if variable
  ld (bc), a
endif
variable var $
```

### Defining and using macros

A macro expands its body at each call. Define it with a name and an optional comma-separated list of parameters.

{:.code-example}
```
name MACRO [parameter, …]
    ; macro body
ENDM
```

Call the macro by name with one expression per parameter, in the order you declared them. Parameters act as
constants inside the macro. Choose parameter names distinct from labels, constants, and variables in the program.
Labels defined in the expanded body belong to the program, so expanding a macro with a fixed label twice
produces a duplicate-label error.

A macro can call other macros. Calls can appear before or after definitions, including definitions in included
files. The assembler rejects recursive calls.

#### Examples

{:.code-example}
```
ADD_VALUE MACRO amount
    ADD A, amount
ENDM

ADD_TWO MACRO
    ADD_VALUE 2
ENDM

    LD A, 0
    ADD_VALUE 1+2
    ADD_TWO
    ADD_TWO
    HALT            ; A contains 7
```

### END pseudo-instruction

Use `END` to stop assembly. An active `END` also stops assembly when it appears in an included file, a macro,
or a repeat block. This example emits only the bytes for `LD A, 0`.

{:.code-example}
```
LD A, 0
END
HALT   ; skipped
```

### Compile in emuStudio

Save the example as a source file, compile it in the editor, and load it into memory.

```text
org 8000h
halt
```

Open an `.asm` or `.inc` file in the [source editor]({{ site.baseurl }}/application/source-editing) and choose an
[output format](#output-files) beside **Save & Compile source file**. Compile to write the file beside the source. The
lowest emitted address becomes the program start address. Then click **Load to memory** to write the generated bytes
into emulated memory and reset the CPU to that address.
The [debugger]({{ site.baseurl }}/application/debugger-analysis#browse-the-instruction-listing) can then show
compiler labels and take you from an instruction to its source.

[asz80]: http://www.z80.info/zip/z80cpu_um.pdf
[twocompl]: https://en.wikipedia.org/wiki/Two's_complement
[littleendian]: https://en.wikipedia.org/wiki/Endianness#Little-endian
