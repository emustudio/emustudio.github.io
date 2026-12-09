---
layout: default
title: Assembler "as-z80"
nav_order: 3
parent: ZX Spectrum 48K
permalink: /zxspectrum48k/as-z80
---

{% include analytics.html category="ZXSpectrum48K" %}

# Assembler "as-z80"

Use the shared Z80 assembler to write programs for the Spectrum. Place code in RAM and use the example below to write to the screen or ULA ports.

The ZX Spectrum 48K uses the same Z80 assembler plugin as the [MITS Altair8800]({{ site.baseurl }}/altair8800/as-z80).
Please refer to the [as-z80 documentation]({{ site.baseurl }}/altair8800/as-z80) for the complete assembler reference.

## Original manuals

- [Zilog Z80 CPU User Manual and assembly notation](https://www.zilog.com/docs/z80/um0080.pdf)

<span id="compile-from-the-command-line"></span>

## Command line

The assembler can be run independently:

- on Linux:
```
> bin/as-z80 [-I directory] [--output output_file.hex] source_file.asm
```

- on Windows:
```
> bin\as-z80.bat [-I directory] [--output output_file.hex] source_file.asm
```

See the [shared command-line reference]({{ site.baseurl }}/altair8800/as-z80#command-line)
for include search paths.

## Load an assembled program from tape

Save this program as `border.asm`. It changes the border to red and returns to BASIC.

```asm
    ORG 8000h
    LD A, 2
    OUT (0FEh), A
    RET
```

1. Choose `tap` or `tzx` beside **Save & Compile source file**, then compile.
2. Close emuStudio, then [open the Spectrum again]({{ site.baseurl }}/application/opening-computer) with its 48K ROM
   configured. In **Emulator → Peripheral devices**, select **ZX Spectrum ULA** and click **Show device…**.
   Click **Run** and wait for the BASIC prompt before loading the tape.
3. Open `border.tap` or `border.tzx` in [Audio Tape Player]({{ site.baseurl }}/zxspectrum48k/audiotape-player).
   In Spectrum BASIC, enter `CLEAR 32767`, then `LOAD "" CODE`. Click **Play** to load the program at `8000h`.
4. Enter `RANDOMIZE USR 32768`. The border turns red.

Use [`SAVE TAP`]({{ site.baseurl }}/altair8800/as-z80#save-part-of-a-program) to put several ranges on one tape. For
example, append a screen as one CODE block and the program as another. See the [output format reference]({{ site.baseurl }}/altair8800/as-z80#output-files) for tape names and TZX timings.

## Language

Use the [shared language reference]({{ site.baseurl }}/altair8800/as-z80#language) for symbols, expressions, directives, and macros. The example below places the program at address `8000h` and gives the ULA port a name.

```asm
org 8000h
ULA_PORT equ 0FEh
```

`ORG 8000h` sets both the assembly and load addresses. For a payload your program copies to a different address,
use `DISP` to assemble it for that address and `ENT` to resume assembly at the next load address.
See [origin addresses and displacement]({{ site.baseurl }}/altair8800/as-z80#origin-address) for an example.

### ZX Spectrum specific notes

```text
org 8000h
ld a, 2
out (0FEh), a
ret
```

When writing assembly for the ZX Spectrum, keep the following in mind:

- Programs should be assembled to start at address `0x8000` (32768) or higher, since addresses `0x0000`–`0x3FFF` are
  ROM and `0x4000`–`0x5AFF` are screen/attribute memory.
- The ULA is accessed through port `0xFE` (254). Writing controls border colour and audio; reading returns keyboard
  state.
- The ROM `BEEP` routine is available at address `0x03B5` (if the 48K ROM is loaded).
- The standard program entry point from BASIC is `RANDOMIZE USR <address>`.

### First program

The distribution includes ZX Spectrum examples for the Z80 assembler. Open an example from the editor, compile it,
and run it from `8000h`. The examples use `ORG 8000h` to assemble and load the program above ROM and display memory.

For a new program, select the ZX Spectrum 48K computer, create an assembly file beginning with `ORG 8000H`, compile it,
set the instruction pointer to `8000h`, and run or single-step it in the emulator. Load a legal 48K ROM image in the
memory settings first when the program calls ROM routines.

#### Example: Simple beeper tone

{:.code-example}
```
org 8000H

BEEPER_PORT equ 0FEH
BEEPER_ON   equ 10H    ; EAR bit on
BEEPER_OFF  equ 08H    ; EAR bit off

start:
    ld b, 255           ; number of half-waves

play_loop:
    ld a, BEEPER_ON
    out (BEEPER_PORT), a

    ld de, 200          ; half-period delay
delay1:
    dec de
    ld a, d
    or e
    jr nz, delay1

    ld a, BEEPER_OFF
    out (BEEPER_PORT), a

    ld de, 200
delay2:
    dec de
    ld a, d
    or e
    jr nz, delay2

    djnz play_loop

    halt
```
