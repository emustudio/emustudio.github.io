---
layout: default
title: Assembler "as-z80"
nav_order: 3
parent: ZX Spectrum
permalink: /zxspectrum/as-z80
---

{% include analytics.html category="ZXSpectrum" %}

# Assembler "as-z80"

The Z80 assembler (`as-z80`) turns Z80 source code into machine code for the virtual Spectrum. It can load the program
straight into RAM or write a TAP or TZX tape that the Spectrum loads like a real cassette. This page covers:

- running a program from the editor;
- compiling from the command line;
- loading a program from tape and building multi-block tapes;
- Spectrum memory, ports, and ROM routines in assembly.

All Spectrum models share this assembler with the [MITS Altair8800]({{ site.baseurl }}/altair8800/as-z80). The Altair
page holds the full reference for syntax, expressions, directives, macros, and
[output formats]({{ site.baseurl }}/altair8800/as-z80#output-files).

## Original manuals

- [Zilog Z80 CPU User Manual](https://www.zilog.com/docs/z80/um0080.pdf), with the instruction set and the assembly
  notation the assembler follows

## Run a program from the editor

The quickest way to test code is to compile it in the editor and run it from RAM. This program turns the border red
and stops.

```asm
    ORG 8000h
start:
    LD A, 2             ; red border
    OUT (0FEh), A
finished:
    HALT
    JR finished
```

1. [Open a Spectrum computer]({{ site.baseurl }}/zxspectrum/models#choose-rom-files-in-the-computer-editor) with its
   ROM set, for example **Sinclair ZX Spectrum 48K Issue 3**.
2. In the editor, create `border.asm` with the program above.
3. Click **Save & Compile source file**. The output pane reports **Compiled** and the entry point `0x8000`.
4. Click **Load to memory**. emuStudio writes the bytes at `8000h` and sets the CPU to start there.
5. In **Emulator → Peripheral devices**, select **Spectrum ULA** and click **Show device…**.
6. Click **Run**. The border turns red.

{: .note }
The program starts without the ROM start-up, so interrupts are off and the BASIC system variables are not set. To
call ROM routines that use them, or to return to BASIC, [load the program from tape](#load-an-assembled-program-from-tape).

<span id="compile-from-the-command-line"></span>

## Command line

The standalone assembler writes a file without loading it into an emulator. Run it from the emuStudio installation
directory:

- on Linux:
```
> bin/as-z80 [-I directory] [--output output_file] source_file.asm
```

- on Windows:
```
> bin\as-z80.bat [-I directory] [--output output_file] source_file.asm
```

The extension of the `--output` file selects the format. Use `.tap` or `.tzx` for a Spectrum tape:

```
> bin/as-z80 --output border.tap border.asm
```

Without `--output`, the assembler writes Intel HEX beside the source. The
[shared command-line reference]({{ site.baseurl }}/altair8800/as-z80#command-line) covers include search paths, and
[Output files]({{ site.baseurl }}/altair8800/as-z80#output-files) lists every format.

## Load an assembled program from tape

Loading from tape runs a program the way a real Spectrum does. The ROM starts BASIC first, so the program can call ROM
routines and return to the BASIC prompt. This version of `border.asm` ends with `RET` to return to BASIC:

```asm
    ORG 8000h
    LD A, 2             ; red border
    OUT (0FEh), A
    RET
```

1. Build `border.tap` with the [command line](#command-line), or choose `tap` beside **Save & Compile source file**
   and compile. The tape holds one CODE block named `border` that loads at `8000h`. Do not click **Load to memory**.
2. If you clicked **Load to memory** earlier in this session, close emuStudio, then
   [open the Spectrum again]({{ site.baseurl }}/application/opening-computer).
3. Show the **Spectrum ULA** display and click **Run**. Wait for the `© 1982 Sinclair Research Ltd` message.
4. In the [Tape Player]({{ site.baseurl }}/zxspectrum/audiotape-player#load-a-tape), select `border.tap` and click
   **Load**.
5. Click the Spectrum display and enter `CLEAR 32767`: press <kbd>X</kbd>, type `32767`, and press <kbd>Enter</kbd>.
   BASIC reports `0 OK`.
6. Enter `LOAD "" CODE`: press <kbd>J</kbd>, <kbd>Ctrl</kbd>+<kbd>P</kbd> twice, <kbd>Shift</kbd>+<kbd>Ctrl</kbd>,
   then <kbd>I</kbd> and <kbd>Enter</kbd>.
7. In the Tape Player, click **Play**. The Spectrum shows `Bytes: border` and then `0 OK`.
8. Enter `RANDOMIZE USR 32768`: press <kbd>T</kbd>, <kbd>Shift</kbd>+<kbd>Ctrl</kbd>, then <kbd>L</kbd>, type
   `32768`, and press <kbd>Enter</kbd>. The border turns red and BASIC reports `0 OK`.

{: .note }
**Load to memory** makes `8000h` the CPU start address, so **Reset** restarts at `8000h` instead of in the ROM.
Opening the computer again restores the normal start.

{: .tip }
<kbd>Shift</kbd>+<kbd>Ctrl</kbd> presses CAPS SHIFT and SYMBOL SHIFT together, which switches the 48K editor to
extended mode. The next key then types the keyword printed above it, such as `CODE` on <kbd>I</kbd>.

### Put several blocks on one tape

The `SAVE TAP` directive writes extra tape files while the assembler compiles. Each directive appends one block, so
one source can build a tape with a loading screen and a program. Save this example as `stripes.asm`:

```asm
    SAVE TAP "stripes.tap", EMPTY
    SAVE TAP "stripes.tap", CODE, "screen", picture, 6912, 4000h
    SAVE TAP "stripes.tap", CODE, "stripes", start, finish - start

    ORG 8000h
start:
    LD A, 1             ; blue border
    OUT (0FEh), A
    RET
finish:

picture:
    DS 6144, 55h        ; bitmap: vertical stripes
    DS 768, 4Eh         ; attributes: bright yellow ink on blue paper
```

1. Compile `stripes.asm` with the default `hex` format. The assembler writes `stripes.hex` and `stripes.tap`.
   `EMPTY` clears the tape first, so each compilation rebuilds it.
2. Start the Spectrum and load `stripes.tap` in the Tape Player, as in steps 2–4 above.
3. Enter the commands on one line, separated by <kbd>Ctrl</kbd>+<kbd>Z</kbd> (`:`), so the ROM waits for the next
   block while the tape plays:

   ```
   CLEAR 32767: LOAD "" CODE: LOAD "" CODE: RANDOMIZE USR 32768
   ```

4. Click **Play**. The first block loads the stripes into screen memory at `4000h`. The second loads the program at
   `8000h`, which turns the border blue.

{: .warning }
The whole-program output and the `SAVE` destinations must have different filenames. Compiling `stripes.asm` with the
`tap` format fails, because the output would also be `stripes.tap`.

[Save part of a program]({{ site.baseurl }}/altair8800/as-z80#save-part-of-a-program) lists the BASIC, NUMBERS,
CHARS, and HEADLESS block types. To set the tape name or TZX timings of the whole-program output, choose
**Project → Compiler settings…**; [Output files]({{ site.baseurl }}/altair8800/as-z80#output-files) explains the
options.

## Language

The assembler accepts standard Zilog notation. This section shows the patterns that are specific to the Spectrum:
where to place code, how to reach the hardware ports, and how to call the ROM.

```asm
SCREEN  equ 4000h
ULA     equ 0FEh

    ORG 8000h
    LD A, 4             ; green border
    OUT (ULA), A
```

### Place programs in free RAM

`ORG 8000h` sets both the assembly address and the load address. `8000h` is the usual start for machine code, because
it lies above the screen and BASIC areas. On the 48K, it is also above contended RAM, so code there runs at full speed.

```asm
    ORG 8000h
start:
    JP main
```

The 48K memory map shows which areas a program must leave alone:

| Address | Contents |
|---|---|
| `0000h`–`3FFFh` | ROM |
| `4000h`–`57FFh` | Screen bitmap |
| `5800h`–`5AFFh` | Screen attributes |
| `5B00h`–`5CB5h` | Printer buffer and system variables |
| `5CB6h` up | BASIC program and variables, growing upward |
| `8000h`–`FFFFh` | Free for machine code, below `RAMTOP` |

`CLEAR address` sets `RAMTOP`, so BASIC stays below the address. The ULA page describes the
[screen memory layout]({{ site.baseurl }}/zxspectrum/zxspectrum-ula#screen-memory). To assemble a block for one
address and load it at another, use `DISP` and `ENT`, described in
[Assemble code for a different run address]({{ site.baseurl }}/altair8800/as-z80#assemble-code-for-a-different-run-address).

{: .note }
The 16K Spectrum has no RAM above `7FFFh`. On the 128K models, `C000h`–`FFFFh` holds the RAM bank paged in when the
program loads. See [Map memory on each model]({{ site.baseurl }}/zxspectrum/models#map-memory-on-each-model) and
[Find a CPU address in RAM]({{ site.baseurl }}/zxspectrum/byte-mem#find-a-cpu-address-in-ram).

### Use the Spectrum ports

Write to port `FEh` to set the border colour and drive the speaker. Read the same port with a half-row selector in
the high byte to scan the keyboard. This loop waits until the player presses <kbd>Space</kbd>:

```asm
wait_space:
    LD BC, 7FFEh        ; half-row SPACE, SYMBOL SHIFT, M, N, B
    IN A, (C)
    BIT 0, A            ; bit 0 is 0 while SPACE is held
    JR NZ, wait_space
```

| Port | Device | Use |
|---|---|---|
| `FEh` | [ULA]({{ site.baseurl }}/zxspectrum/zxspectrum-ula#port-0xfe) | Border, beeper, MIC output, keyboard and EAR input |
| `7FFDh`, `1FFDh` | [Spectrum Bus]({{ site.baseurl }}/zxspectrum/zxspectrum-bus#io-port-dispatch) | Memory paging on the 128K models |
| `FFFDh`, `BFFDh` | [AY-3-8910]({{ site.baseurl }}/zxspectrum/audio-ay3_8910-chip) | Sound chip register select and data |
| `1Fh` | [Kempston]({{ site.baseurl }}/zxspectrum/kempston-joystick) | Joystick input |

### Call ROM routines

The 48K BASIC ROM contains routines a program can call once BASIC has started. This example prints a message on the
upper screen and returns to BASIC. Load it [from tape](#load-an-assembled-program-from-tape) and start it with
`RANDOMIZE USR 32768`.

```asm
CHAN_OPEN equ 1601h
PR_STRING equ 203Ch

    ORG 8000h
    LD A, 2             ; channel 2: upper screen
    CALL CHAN_OPEN
    LD DE, message
    LD BC, message_end - message
    JP PR_STRING        ; print, then return to BASIC

message:
    DB "Hello from emuStudio"
message_end:
```

| Address | Routine | Input | Effect |
|---|---|---|---|
| `0D6Bh` | CLS | None | Clears the screen |
| `1601h` | CHAN-OPEN | `A` = stream, 2 for the upper screen | Selects where `RST 10h` and PR-STRING print |
| `0010h` | `RST 10h` | `A` = character code | Prints one character |
| `203Ch` | PR-STRING | `DE` = text, `BC` = length | Prints a string |
| `03B5h` | BEEPER | `HL` = 437500 / f − 30.125, `DE` = f × seconds | Plays a tone of frequency f |

On the 128K models, these addresses are valid while the 48 BASIC ROM is paged in.

### Make a beeper tone

The speaker follows the EAR bit (bit 4) of port `FEh`. Toggling it in a timed loop plays a tone. This example plays
about 335 Hz for about 0.75 seconds; compile it in the editor and click **Run**.

{:.code-example}
```
    ORG 8000h

BEEPER_PORT equ 0FEh
BEEPER_ON   equ 10h     ; EAR (bit 4) on, black border
BEEPER_OFF  equ 08h     ; EAR off, MIC (bit 3) on, as the ROM leaves it

start:
    LD B, 255           ; number of cycles

play_loop:
    LD A, BEEPER_ON
    OUT (BEEPER_PORT), A
    LD DE, 200          ; half-period delay
delay1:
    DEC DE
    LD A, D
    OR E
    JR NZ, delay1

    LD A, BEEPER_OFF
    OUT (BEEPER_PORT), A
    LD DE, 200
delay2:
    DEC DE
    LD A, D
    OR E
    JR NZ, delay2

    DJNZ play_loop

finished:
    HALT
    JR finished
```

A longer delay gives a lower note. The bundled
[Twinkle Twinkle Little Star]({{ site.baseurl }}/zxspectrum/software#twinklebeeperasm) example plays a melody the same
way, and the [Beeper]({{ site.baseurl }}/zxspectrum/zxspectrum-ula#beeper) section explains the EAR and MIC levels.
