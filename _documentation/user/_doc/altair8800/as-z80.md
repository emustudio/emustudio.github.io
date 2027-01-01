---
layout: default
title: Assembler "as-z80"
nav_order: 4
parent: MITS Altair8800
permalink: /altair8800/as-z80
---

{% include analytics.html category="Altair8800" %}

# Assembler "as-z80"

The `as-z80` assembler translates Zilog Z80 source into machine code. It accepts the instructions described in the
[Z80 CPU manual][asz80]{:target="_blank"} and several
[undocumented ones](#additional-instruction-forms). It runs in emuStudio and as a command-line program.

{: .note }
> This assembler plugin is shared across multiple virtual computers. It is used in both
> [MITS Altair8800]({{ site.baseurl }}/altair8800/) (with Z80 CPU) and
> [ZX Spectrum]({{ site.baseurl }}/zxspectrum/) computers. For 8080 programs, use
> [as-8080]({{ site.baseurl }}/altair8800/as-8080) instead.

This page first shows how to compile a program [in emuStudio](#compile-in-emustudio) and from the
[command line](#command-line). It continues with the [output files](#output-files) and the
[settings](#configuration). The rest is a reference of the [language](#language): symbols, expressions, data, and
directives.

Both assemblers share the directives and most of the expression syntax. If you know
[as-8080]({{ site.baseurl }}/altair8800/as-8080), note that `SET`, `AND`, `OR`, and `XOR` are instructions here. Use
`VAR` for variables and `&`, `|`, and `^` in expressions.

## Original manuals

- [Zilog Z80 CPU User Manual and assembly notation](https://www.zilog.com/docs/z80/um0080.pdf)

## Compile in emuStudio

Compile the source in the editor, load the result into memory, and run it. Try the steps with this program on the
MITS Altair8800:

```asm
    ORG 0100h
    LD A, 42
    HALT
```

1. Save the program as a file with the extension `.asm`.
2. Choose the [output format](#output-files) in the list beside **Save & Compile source file**. Keep `hex` if you only
   want to run the program.
3. Click **Save & Compile source file** or choose **Project → Compile**. emuStudio saves all changed files and writes
   the output file beside the source. The status reads **Compiled to** and the name of the file.
4. Click **Load to memory** in the compiler output. emuStudio pauses the computer if it is running and copies the
   program into memory. A message shows the address where the program starts after the next reset, here `0x0100`.
5. Switch to the **Emulator** tab, click **Reset**, and then **Run**. The CPU stops at the
   `HALT` instruction and register `A` contains `2A`.

If the source contains errors, the status shows their number and no file is written. Click a message to go to its
position in the source.

{: .note }
**Load to memory** does not reset the CPU. Without **Reset**, the CPU continues from its current address.

The program starts at the lowest address it writes. The debugger shows the source labels and can open the source line
of an instruction, see [Debugger analysis]({{ site.baseurl }}/application/debugger-analysis#browse-the-instruction-listing).

[Automation]({{ site.baseurl }}/application/automation#program-source) needs no clicks: it compiles the program, loads
it, resets the computer, and runs it.

<span id="compile-from-the-command-line"></span>

## Command line

The command-line assembler writes the output file without starting emuStudio. Run it from the emuStudio installation
directory:

- on Linux:
```
> bin/as-z80 [-I directory] [--output output_file] source_file.asm
```

- on Windows:
```
> bin\as-z80.bat [-I directory] [--output output_file] source_file.asm
```

The source file must be the last argument.

|---
| Option | Description
|-|-
| `--output file`, `-o file` | Name of the output file. Its extension selects the [format](#output-files).
| `-I directory`, `--inc=directory` | Search this directory for files of `INCLUDE` and `INCBIN`. The option can be repeated.
| `--inc` | Forget the search directories given so far, including the working directory. The standard library stays.
| `--version`, `-v` | Print the version.
| `--help`, `-h` | Print the help.
|---

Without `--output`, the assembler writes Intel HEX beside the source. It replaces the extension `.asm` or `.inc` with
`.hex`, and appends `.hex` to other names.

On success, the assembler prints the name of the output file and the start address, and exits with code 0:

```
> bin/as-z80 --output hello.bin hello.asm
Output: hello.bin
Program starts at 0x0100
```

On failure, it prints each error as `file:line:column: message` and exits with code 1. It writes no file, but an output
file from an earlier run stays in place.

### Search order of included files

A relative file name in `INCLUDE` or `INCBIN` is searched in this order:

1. the directory of the source file that contains the directive;
2. the `-I` directories, from the last one to the first;
3. the working directory, unless `--inc` removed it;
4. the [standard library]({{ site.baseurl }}/application/projects#standard-library), `stdlib` in the emuStudio
   installation.

For example, `bin/as-z80 -I lib -I drivers main.asm` searches beside `main.asm`, then in `drivers`, then in `lib`,
then in the working directory, and finally in the standard library.

In emuStudio, the [project folder]({{ site.baseurl }}/application/projects#include-search-order) takes the place of
steps 2 and 3.

## Output files

The extension of the output file selects its format. In the editor, choose it beside **Save & Compile source file**. On
the command line, use `--output`, for example `--output program.bin`. For automation, use
[`--format`]({{ site.baseurl }}/application/automation#program-source). The default is `hex`.

|---
| Extension | Content
|-|-
| `hex` | Intel HEX with load addresses.
| `bin` | Bytes from the lowest to the highest written address, with zeros in the gaps.
| `tap` | ZX Spectrum tape with one CODE block. Its header holds the start address and length.
| `tzx` | ZX Spectrum tape as in `tap`, with standard or [custom timing](#configuration).
| `rsx`, `prl` | Page-relocatable file for the CP/M Plus program `GENCOM`. The editor offers only `rsx`.
|---

Two groups of formats restrict the program:

- `tap` and `tzx` need a program without gaps. Use `DS` to fill a gap, or [`SAVE TAP`](#save-part-of-a-program) to put
  separate parts on one tape.
- `rsx` and `prl` need a program without gaps that starts at `0100h` and does not use `DISP`. Write the RSX prefix
  in the source. The assembler marks the bytes that depend on the load address, for example in `DW label + 2` or
  `DB label >> 8`. Fixed addresses, such as `CALL 5`, and relative branches stay unmarked.

The tape header contains the output file name without its extension. In emuStudio, the setting
[`tape_name`](#configuration) can replace it. The header has room for 10 ASCII characters. The assembler cuts longer
names.

### Save part of a program

The `SAVE` directive writes extra files while the program compiles. Save this example as `ranges.asm` and compile it.
Besides the usual output, it creates `data.bin` and `data.tap`.

```asm
    SAVE BIN "data.bin", data_start, data_end - data_start
    SAVE TAP "data.tap", EMPTY
    SAVE TAP "data.tap", CODE, "DATA", data_start, data_end - data_start

    ORG 8000h
data_start:
    DB 1, 2, 3
data_end:
```

Relative file names start in the directory of the compiled source file. `SAVE` can use labels defined later. The
`start` argument is a load address. For code inside [`DISP`](#assemble-code-for-a-different-run-address), give the
address where the code loads instead of its label.

There are two kinds of files, raw data and tapes:

- `SAVE BIN "file", start[, length]` replaces the file and fills gaps with zeros. Without `length`, it saves everything
  from `start` to the highest written address.
- `SAVE TAP "file", block` appends one block to a tape. The saved range must not contain gaps. `SAVE TAP "file", EMPTY`
  creates an empty tape or clears an existing one.

{: .tip }
Put `EMPTY` before the first block of each tape. Otherwise, every compilation appends the same blocks again.

|---
| `block` of `SAVE TAP` | Content
|-|-
| `BASIC, "name", start, length[, autorun[, lengthWithoutVariables]]` | BASIC program. `autorun` is the line where it starts. The default `8000h` means no automatic start. The last argument defaults to `length`.
| `CODE, "name", start, length[, loadAddress[, headerParameter]]` | Machine code or data. `loadAddress` defaults to `start`. The last argument is the third parameter in the header and defaults to `8000h`.
| `NUMBERS, "name", start, length[, letter]` | Array of numbers. `letter` is the variable name in quotes, by default `'A'`.
| `CHARS, "name", start, length[, letter]` | Array of characters. `letter` is the variable name in quotes, by default `'A'`.
| `HEADLESS, start, length[, flag]` | Data block without a header. `flag` defaults to `FFh`.
|---

A file written by `SAVE` must have a different name than the output file of the whole program.

## Configuration

The settings affect only the formats `tap` and `tzx`. To change them, choose **Emulation → Settings...** and select
**Zilog Z80 Assembler**. The changes take effect when you open the computer next time. The command-line assembler does not use the
settings.

|---
|Name | Type | Default value | Valid values | Description
|-|-|-|-|-
|`tape_name`        | `string` | `""`    | any text | Name in the header of TAP and TZX. The empty text means the name of the output file.
|`tzx_pause_ms`     | `integer` | 1000    | 0–65535 | Pause after a TZX block in milliseconds
|`tzx_turbo`        | `boolean` | `false` | `true`/`false` | Whether the TZX data block uses the custom timing below
|`tzx_pilot_pulse`  | `integer` | 2168    | 1–65535 | Length of a pilot pulse
|`tzx_pilot_pulses` | `integer` | 3223    | 0–65535 | Number of pilot pulses
|`tzx_sync1_pulse`  | `integer` | 667     | 1–65535 | Length of the first sync pulse
|`tzx_sync2_pulse`  | `integer` | 735     | 1–65535 | Length of the second sync pulse
|`tzx_zero_pulse`   | `integer` | 855     | 1–65535 | Length of a pulse of bit 0
|`tzx_one_pulse`    | `integer` | 1710    | 1–65535 | Length of a pulse of bit 1
|`tzx_tone_pulse`   | `integer` | 2168    | 1–65535 | Length of a pulse of the tone before the data block
|`tzx_tone_pulses`  | `integer` | 0       | 0–65535 | Number of pulses of the tone. Zero means no tone.
|---

Pulse lengths are in T-states of a 3.5 MHz clock. The default lengths match the ROM of the ZX Spectrum. The timing
applies only to the data block: the header block keeps the standard speed, so the ROM can always read it. Data with
other timing needs a matching loader.

The same names are in the `settings` table of the compiler in the computer configuration file:

```toml
[COMPILER.settings]
tape_name = "GAME"
tzx_turbo = true
tzx_pilot_pulses = 1000
```

To change a setting for one automation run, use `--set`, for example `--set compiler.tzx_turbo=true`. A text
value needs its own quotes, as in `--set 'compiler.tape_name="GAME"'`.

## Language

A program is a sequence of instructions, data definitions, and directives. This section starts with the basic elements:
symbols, statements, instruction operands, and expressions. Then it describes the directives, from data definitions to
macros.

The following example uses most of the elements:

```asm
    ORG 0100h
count EQU 8             ; constant

start:                  ; label
    LD B, count         ; instruction with an operand
    LD HL, table + 1    ; expression
    HALT
table: DB 1, 2, 3       ; data
```

### Lexical symbols

The assembler does not distinguish upper and lower case. For example, `start`, `Start`, and `START` are the same label.
The symbols are:

|---
| Type | Description
|-|-
| Keywords | Names of instructions, registers, and directives
| Directives | `ORG`, `DISP`, `ENT`, `DB`, `DW`, `DS`, `ALIGN`, `INCBIN`, `INCLUDE`, `EQU`, `VAR`, `DEFL`, `IF`, `ELSE`, `ENDIF`, `MACRO`, `ENDM`, `DUP`, `EDUP`, `ASSERT`, `SAVE`, `END`, and their aliases
| Identifiers | Names of labels, constants, variables, macros, and their parameters
| Constants | Integers, characters, and strings
| Operators | Arithmetic, comparison, and bitwise operators. See [Expressions](#expressions).
| Current address | `$`
| Comments | `;`, `#`, `--`, or `//` through the end of the line. `/* … */` can span several lines.
|---

The directives `DS`, `ALIGN`, `INCBIN`, `DUP`, `EDUP`, `ASSERT`, `SAVE`, `DEFL`, and their aliases can also start with a
dot, for example `.ALIGN 4`.

{: .warning }
> Two minus signs always start a comment. `DB 3 -- 1` emits `03`. Write `3 - -1` to subtract a negative number.

#### Constants

Integers can be written in four number systems. All items in this example have the value 42:

```asm
DB 101010b, 52o, 42, 2Ah
```

|---
| Number system | Syntax | Examples
|-|-|-
| Binary | Digits `0` and `1` with the suffix `b` | `101010b`
| Octal | Digits `0`–`7` with the suffix `o` or `q` | `52o`, `52q`
| Decimal | Digits `0`–`9` with the optional suffix `d` | `42`, `42d`
| Hexadecimal | Digits `0`–`9` and `A`–`F` with the suffix `h` or prefix `0x` | `2Ah`, `FFh`, `0x2A`
|---

A hexadecimal number can start with a letter. The largest literal is `7FFFFFFFh`.

Characters and strings are in single or double quotes. Every character becomes one byte. A backslash has no special
meaning, so `"\n"` is two characters. To write a quote character, use the other quotes around the string:

```asm
DB "It's", 'say "hi"'
```

{: .note }
Strings in [`DS`](#storage-with-ds) differ: there, a backslash starts an escape sequence, such as `\n` for a new line.

#### Identifiers

An identifier starts with a letter, `_`, `?`, `@`, or a dot. Digits can follow. Two kinds of names cannot be used:

- keywords, such as `add` or `include`;
- names that read as numbers, such as `beach` or `each`. They consist of hexadecimal digits and end with `h`.

{: .tip }
Avoid names of registers, such as `l`. The assembler accepts some of them, but refuses `JP l`.

All names are global and shared by the included files. Labels, constants, and variables share one namespace. The
following example fails with an error, because `label` is already defined. Macros have their own namespace.

```asm
label:
label VAR 1
```

### Instructions syntax

An instruction or a directive has these parts:

{:.code-example}
```
LABEL: CODE OPERANDS ; COMMENT
```

|---
| Part | Required | Notes
|-|-|-
|`LABEL`    | Optional | Identifier followed by a colon. Its value is the current address. It can be alone on a line.
|`CODE`     | Mandatory | Name of the instruction or directive.
|`OPERANDS` | It depends | Operands separated by commas.
|`COMMENT`  | Optional | Any [comment](#lexical-symbols). It can also be on its own line.
|---

For example:

{:.code-example}
```
HERE:   LD C, 0   ; Put 0 into C register
        DB 3Ah    ; Data constant of size 1 byte
LOOP:   JP LOOP   ; Infinite loop
```

Labels can be used before they are defined.

#### Several statements on a line

Separate statements on one line with a colon:

```asm
LD A, 1 : LD B, 2 : HALT
```

{: .warning }
Put a space before the colon after an instruction without operands. In `DI: EI`, the word `DI` is a label and only
`EI` is assembled. Write `DI : EI`.

#### Operands

The instruction determines which operands it accepts:

|---
| Operand form | Example
|-|-
| Implicit | `NOP` has no operands.
| Register | `LD A, B` uses the 8-bit registers `A`, `B`, `C`, `D`, `E`, `H`, and `L`. `LD A, I` and `LD A, R` read the special registers.
| Register pair | `INC DE` uses one of `BC`, `DE`, `HL`, `SP`, `IX`, and `IY`. `PUSH AF` saves `A` with the flags. The shadow pair appears in `EX AF, AF'`.
| Register indirect | `LD A, (HL)` reads memory at the address in `HL`.
| Indexed | `LD A, (IX-2)` and `LD (IY+3), A` use a displacement from −128 to 127. Write a zero displacement too, as in `(IX+0)`.
| Immediate | `LD A, 42` takes an 8-bit value. `LD HL, 1234h` takes a 16-bit value.
| Direct memory | `LD (1234h), HL` stores `L` at `1234h` and `H` at `1235h`. `JP there` jumps to a label.
| I/O port | `OUT (0FEh), A` uses an immediate port number. `IN A, (C)` uses the port addressed by `BC`.
| Restart | `RST 8` calls the address `0008h`. The operand is one of the addresses 0, 8, 10h, 18h, 20h, 28h, 30h, and 38h.
| Condition | `JP NZ, there`. `JP`, `CALL`, and `RET` accept `NZ`, `Z`, `NC`, `C`, `PO`, `PE`, `P`, and `M`. `JR` accepts only the first four.
| Relative branch | `JR loop` computes the distance to a label. See [Relative branches](#relative-branches).
|---

An immediate value, address, or port can be any [expression](#expressions), for example `LD A, 2 << 4` or `JP $+6`. An
8-bit operand can also be a character, as in `LD A, '*'`. A 16-bit operand can be one or two characters, and the first
one is in the lower byte: `LD BC, 'AB'` loads `41h` into `C` and `42h` into `B`.

The assembler reports a displacement out of the range as an error, for example `(IX+200)`.

#### Relative branches

`JR` and `DJNZ` store the distance from the next instruction in one byte, from −128 to 127. The operand can be a target
address or the distance itself:

- **Label or `$`**. The assembler computes the distance. If the target is too far, it reports
  `Relative jump is out of range`.
- **Number or expression**. The assembler uses the value as the distance. `JR 2` skips two bytes after the instruction.

{:.code-example}
```
    ORG 8000h
    JR next         ; 18 01, skip the data byte
    DB 0
next:
    DJNZ next       ; 10 FE, branch back to next
    JR $            ; 18 FE, branch back to this instruction
```

{: .warning }
Expressions with a label or `$` are distances too. `JR $+2` at the address `8000h` means the distance `8002h` and
fails. Write `JR 0`, or subtract the address of the next instruction: `JR next + 1 - $ - 2`.

#### Additional instruction forms

The assembler accepts these undocumented instructions:

|---
| Form | Example
|-|-
| High and low halves of the index registers | `LD IXH, 7`, `INC IXL`, `DEC IYH`, `LD A, IYL`
| Shift left and set bit 0 | `SLL A`, `SLL (IX+1)`
| Indexed rotate, shift, set, or reset with a result register | `RLC (IX+1), B`, `RES 1, (IY-1), B`
| Indexed `BIT` with a register operand | `BIT 0, (IX+1), B`
| Input that sets only the flags, output of zero | `IN (C)`, `OUT (C), 0`
| Alternate encoding of interrupt mode 0 | `IM 0/1`
|---

For example:

```asm
SLL B                ; CB 30
LD IXH, 7            ; DD 26 07
RLC (IX+1), B        ; DD CB 01 00
```

Some assemblers use other spellings, which `as-z80` refuses. Replace them when you port a program:

|---
| Refused | Use instead
|-|-
| `SUB A, 5`, `AND A, 5`, `CP A, 5` | `SUB 5`, `AND 5`, `CP 5`
| `ADD 5` | `ADD A, 5`
| `LD A, (IX)` | `LD A, (IX+0)`
| `JP IX` | `JP (IX)`
| `EX AF, AF` | `EX AF, AF'`
| `IN F, (C)` | `IN (C)`
| `SLI A`, `SL1 A` | `SLL A`
| `LD HX, 7`, `LD LX, 7` | `LD IXH, 7`, `LD IXL, 7`
|---

### Expressions

An expression combines constants, labels, variables, and `$` with operators. The assembler computes its value during
compilation. Expressions can be used in operands and most directives:

```asm
value EQU (2 + 3) * 4
DB value, value / 3, value MOD 3, value > 10    ; 14 06 02 01
```

The table lists the operators from the highest priority to the lowest. Operators in one row have the same priority.

|---
|Priority | Operators | Meaning
|-|-|-
| 1 | `( )` | Grouping
| 2 | `+`, `-`, `NOT`, `~` | Unary plus and minus, bitwise complement
| 3 | `*`, `/`, `MOD`, `%` | Multiplication, integer division, remainder
| 4 | `+`, `-` | Addition, subtraction
| 5 | `SHL`, `<<`, `SHR`, `>>` | Shift left or right by the number of bits in the right operand
| 6 | `>`, `<`, `>=`, `<=` | Comparison. The result is 1 when true and 0 when false.
| 7 | `=`, `==`, `!=` | Equality and inequality. The result is 1 when true and 0 when false.
| 8 | `&` | Bitwise AND
| 9 | `^` | Bitwise XOR
| 10 | <code>&#124;</code> | Bitwise OR
|---

Comparisons and equality with the same priority group from right to left, the other binary operators from left to right.
Use parentheses to make the order clear.

Expressions use signed 32-bit integers. A few rules follow:

- The value must fit into the operand or data item: −128 to 255 for a byte and −32768 to 65535 for a word. To use
  only the low byte, write `value & 0FFh`.
- Division by zero is an error.
- `SHR` and `>>` fill the upper bits with zeros, also for negative numbers.
- `NOT` inverts all bits, so `NOT 1` is not zero. To negate a condition, write `value == 0`.
- A single character can be used as a number, as in `'A' + 1`.
- Definitions must not be circular.

### Defining data

Use `DB` to emit bytes and `DW` to emit 16-bit words. Both accept several items separated by commas. Negative numbers
use [two's complement][twocompl]{:target="_blank"}.

|---
| Directive | Notes
|-|-
| `DB item[, item…]` | Emit a byte for a number, or one byte per character of a string. Numbers can range from −128 to 255.
| `DW item[, item…]` | Emit words in [little-endian order][littleendian]{:target="_blank"}. Numbers can range from −32768 to 65535. A string can have one or two characters. The first one is in the lower byte.
|---

A `DB` item can also be an instruction, such as `DB INC A`.
`$` in an item is the address of that item.

#### Examples

{:.code-example}
```
COMP EQU 3B1Ch
FILL EQU 3EB4h

HERE:  DB 0A3H          ; A3
W0RD1: DB 5*2, 2FH-0AH  ; 0A25
W0RD2: DB 5ABCH SHR 8   ; 5A
STR:   DB 'STRINGSpl'   ; 535452494E4753706C
MINUS: DB -03H          ; FD
CODE:  DB 1, INC A, 2   ; 013C02

ADD1:  DW COMP          ; 1C3B
ADD2:  DW FILL          ; B43E
ADD3:  DW 3C01H, 3CAEH  ; 013CAE3C
PAIR:  DW "AB", "C"     ; 41424300
```

{% include assembler-directives.md %}

### Including other source files

Use `INCLUDE` to split a program into several files and to share code between programs. The assembler processes the
included file at the point of the directive.

{:.code-example}
```
INCLUDE "filename"
```

The file name is in single or double quotes. A relative path starts in the directory of the file that contains the
directive. If the file is not there, the assembler continues with the
[search directories](#search-order-of-included-files). For example, if `main.asm` includes `lib/io.asm` and
`lib/io.asm` includes `ports.asm`, the assembler looks for `lib/ports.asm` first.

The included file shares the current address and all names with the rest of the program. A file must not include itself,
directly or through other files.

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

Then `b.asm` compiles to:

{:.code-example}
```
06 80     ; ld b, 80h
```

### Origin address

Use `ORG expression` to set the address of the code that follows. Without `ORG`, a program starts at address 0. All
addresses must fit within `0000h`–`FFFFh`.

`ORG` can also move the address forward inside a program. There are two ways to leave a space: `ORG` skips the
addresses and `DS` fills them with zeros. In both cases, `next` below is at `2C10h`.

|---
| Address | With `ORG` | With `DS` | Bytes
|-|-|-|-
| `2C00`  | `LD A, C`      | `LD A, C`      | `79`
| `2C01`  | `JP next`      | `JP next`      | `C3 10 2C`
| `2C04`  | `ORG $+12`     | `DS 12`        | None with `ORG`, twelve zeros with `DS`
| `2C10`  | `next: XOR A`  | `next: XOR A`  | `AF`
|---

For example, the first way is written as:

{:.code-example}
```
    ORG 2C00h
    LD A, C
    JP next
    ORG $+12
next: XOR A
```

Loading the program keeps the previous memory content in the skipped addresses. If the program writes an address more
than once, the last byte wins.

#### Assemble code for a different run address

Some programs copy a part of themselves to another address and run it there. Such code has two addresses: the load
address, where its bytes are in the output, and the assembly address, which labels and `$` use. `ORG` sets both.
`DISP expression` changes only the assembly address, and `ENT` makes it equal to the load address again.

{:.code-example}
```asm
    ORG 0100h
    DB 1
    DISP 0F000h
payload: DW payload
    ENT
resume: DW $
```

The label `payload` is `F000h`, but its two bytes `00 F0` load at `0101h`. The label `resume` is `0103h`, where its
bytes load too.

To try a complete program, open `examples/altair8800/z80/relocating_bootloader.asm` on the MITS Altair8800 with the Z80
CPU. [Compile, load, and run it](#compile-in-emustudio). It copies its payload from `010Fh` to `F000h`, prints `R` on
the terminal, and halts.

Between `DISP` and `ENT`, `ORG` changes only the assembly address and issues a warning. A nested `DISP` is ignored with
a warning. `ENT` without `DISP` is an error. The end of the program also ends the block.

The output file, the memory, and the debugger use load addresses.

### Equate

Use `EQU` to name a constant. Any expression can then use the name instead of the value:

```asm
port EQU 0FEh
    IN A, (port)
```

Syntax: `[identifier] EQU [expression]`

A constant can be used before its definition. It cannot be redefined.

### Variables

A variable is a name whose value can change during compilation. This example emits `03 04`:

```asm
counter VAR 3
    DB counter
counter VAR counter + 1
    DB counter
```

There are three equivalent ways to set a variable:

- `[identifier] VAR [expression]`
- `[identifier] DEFL [expression]`
- `[identifier] = [expression]`

A statement uses the value from the closest assignment above it. A statement before the first assignment uses the
first value.

### Conditional assembly

Use `IF` and `ENDIF` to assemble a block only when a condition holds. Add `ELSE` to assemble other statements when it
does not.

{:.code-example}
```
IF [expression]
    ; statements for a nonzero value
ELSE
    ; statements for zero
ENDIF
```

The `ELSE` part is optional. The assembler skips the part that does not apply, including its labels, macro calls, and
included files. For example, this program emits only `05h` and defines `item` once:

```asm
IF 0
item: DB 1
ENDIF
item: DB 5
```

Blocks can be nested. An `ELSE` belongs to the nearest open `IF`, and each `IF` can have only one. Write `ELSE` as a
separate statement, without a label.

This program has two variants. It emits `01`, because `debug` is not zero:

```asm
IF debug
    DB 1
ELSE
    DB 2
ENDIF
debug EQU 1
```

As the example shows, the condition can use a symbol defined later. The symbol must not depend on the block itself. In
this example, the value of `size` depends on whether the block emits a byte, so the assembler reports the expression as
ambiguous:

```asm
IF size
    DB 1
ENDIF
size VAR $
```

### Defining and using macros

A macro is a named block of statements. The assembler inserts the block wherever the macro is called.

{:.code-example}
```
name MACRO [parameter, …]
    ; statements
ENDM
```

Call the macro by its name, with one expression for each parameter. The parameters act as constants inside the macro.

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

The following rules apply:

- A macro can be called before its definition, and the definition can be in an included file.
- A macro can call other macros, but not itself, directly or through other macros.
- Parameter names must differ from the labels, constants, and variables of the program.
- Labels inside a macro are global. A macro with a label can be called only once, because a second call defines the label
  again.

For example, this macro can be called once per program, because it defines the label `rotate`:

{:.code-example}
```
SHIFT MACRO amount
    LD B, amount    ; number of shifts
rotate:
    SRL A
    DJNZ rotate
ENDM

    LD A, 80h
    SHIFT 3
    HALT            ; A contains 10h
```

### END pseudo-instruction

Use `END` to stop assembly. The assembler ignores the rest of the program, also when `END` is in an included file, a
macro, or a repeat block. This example emits only the bytes of the first instruction:

{:.code-example}
```
LD A, 0
END
HALT   ; skipped
```

[asz80]: http://www.z80.info/zip/z80cpu_um.pdf
[twocompl]: https://en.wikipedia.org/wiki/Two's_complement
[littleendian]: https://en.wikipedia.org/wiki/Endianness#Little-endian
