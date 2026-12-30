---
layout: default
title: Assembler "as-z80"
nav_order: 3
parent: ZX Spectrum
permalink: /zxspectrum/as-z80
---

{% include analytics.html category="ZXSpectrum" %}

# Assembler "as-z80"

The Z80 assembler (`as-z80`) turns Z80 source code into machine code for the virtual Spectrum. You can load the program
straight into RAM, or write a TAP or TZX tape that the Spectrum loads like a real cassette. This page covers:

- running a program from the editor;
- compiling from the command line;
- loading a program from tape and building multi-block tapes;
- Spectrum memory, ports, and ROM routines in assembly;
- the settings of tapes.

All Spectrum models share this assembler with the [MITS Altair8800]({{ site.baseurl }}/altair8800/as-z80). The Altair
page has the full reference for syntax, expressions, directives, macros, and
[output formats]({{ site.baseurl }}/altair8800/as-z80#output-files).

## Original manuals

- [Zilog Z80 CPU User Manual](https://www.zilog.com/docs/z80/um0080.pdf), with the instruction set and the assembly
  notation the assembler follows

## Run a program from the editor

The quickest way to test code is to compile it in the editor and start it directly in RAM. This program turns the border
red and stops:

```asm
    ORG 8000h
start:
    LD A, 2             ; red border
    OUT (0FEh), A
finished:
    HALT
    JR finished
```

1. Open a Spectrum computer, for example **Sinclair ZX Spectrum 48K Issue 3**.
2. In the **Source code editor** tab, create the file `border.asm` with the program above.
3. Click **Save & Compile source file**. The status shows **Compiled to border.hex**, and the output ends with
   `Program starts at 0x8000`.
4. Click **Load to memory**. The output shows `Loaded to memory. The next reset starts the program at 0x8000.`
5. In the **Emulator** tab, select **ZX Spectrum ULA** in **Peripheral devices** and click **Show device...**.
6. Click **Reset emulation**, then **Run emulation**. The border turns red, and the CPU stops at `HALT`.

{: .warning }
Do not skip the reset. Without it, the CPU starts in the ROM, which clears RAM and erases your program.

The program starts without BASIC: interrupts are disabled and the system variables are not set. Programs that need BASIC
or the ROM routines can start in one of two ways:

- **From BASIC in the same session**, described in the next section. It is quicker when you change the program often.
- **From tape**, described in [Load an assembled program from tape](#load-an-assembled-program-from-tape). It works like on
  a real Spectrum.

### Start the program from BASIC

1. Open the computer and the **ZX Spectrum ULA** window. Click **Run emulation** and wait for the message
   `© 1982 Sinclair Research Ltd`.
2. In the **Source code editor** tab, compile the program and click **Load to memory**. The emulation pauses.
3. In the **Emulator** tab, click **Run emulation**, without a reset. BASIC continues.
4. In the display, enter `RANDOMIZE USR 32768`: press <kbd>T</kbd>, <kbd>Shift</kbd>+<kbd>Ctrl</kbd>, then <kbd>L</kbd>,
   type `32768`, and press <kbd>Enter</kbd>. The program starts at `8000h`.

A program that ends with `RET` returns to BASIC, which reports `0 OK`. Then you can change the source and repeat steps 2–4.

{: .tip }
<kbd>Shift</kbd>+<kbd>Ctrl</kbd> presses CAPS SHIFT and SYMBOL SHIFT together, which switches the 48K editor to
extended mode. The next key then types the keyword printed above it, such as `CODE` on <kbd>I</kbd>.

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

1. Build `border.tap` with the [command line](#command-line), or choose `tap` in the list beside **Save & Compile source
   file** and compile. The tape has one `CODE` file named `border` that loads at `8000h`. Do not click **Load to memory**.
2. Open the **ZX Spectrum ULA** and **Audio tape player** windows and click **Run emulation**. Wait for the message
   `© 1982 Sinclair Research Ltd`.
3. In the [tape player]({{ site.baseurl }}/zxspectrum/audiotape-player#load-a-tape), choose the directory with `border.tap`, select the
   tape, and click **Load**.
4. In the display, enter `CLEAR 32767`: press <kbd>X</kbd>, type `32767`, and press <kbd>Enter</kbd>. BASIC reports `0 OK`.
5. Enter `LOAD "" CODE`: press <kbd>J</kbd>, <kbd>"</kbd> twice, <kbd>Shift</kbd>+<kbd>Ctrl</kbd>, then <kbd>I</kbd> and
   <kbd>Enter</kbd>.
6. In the tape player, click **Play**. The Spectrum shows `Bytes: border` and then `0 OK`.
7. Enter `RANDOMIZE USR 32768`: press <kbd>T</kbd>, <kbd>Shift</kbd>+<kbd>Ctrl</kbd>, then <kbd>L</kbd>, type
   `32768`, and press <kbd>Enter</kbd>. The border turns red and BASIC reports `0 OK`.

{: .note }
After **Load to memory**, every reset starts at the address of the program instead of the ROM. To start BASIC again, close
emuStudio and open the computer.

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
2. Start the Spectrum and load `stripes.tap` in the tape player, as in steps 2–3 above.
3. Enter these commands on one line. The keyword `CLEAR` is on <kbd>X</kbd>, and the colon is on your keyboard or on
   <kbd>Ctrl</kbd>+<kbd>Z</kbd>. One line lets the ROM wait for the next block while the tape plays:

   ```
   CLEAR 32767: LOAD "" CODE: LOAD "" CODE: RANDOMIZE USR 32768
   ```

4. Click **Play**. The first block loads the stripes into screen memory at `4000h`. The second loads the program at
   `8000h`, which turns the border blue.

{: .warning }
The whole-program output and the `SAVE` destinations must have different filenames. Compiling `stripes.asm` with the
`tap` format fails, because the output would also be `stripes.tap`.

[Save part of a program]({{ site.baseurl }}/altair8800/as-z80#save-part-of-a-program) lists the other types of blocks: BASIC, NUMBERS,
CHARS, and HEADLESS.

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
| `7FFDh`, `1FFDh` | [ZX Spectrum bus]({{ site.baseurl }}/zxspectrum/zxspectrum-bus#io-port-dispatch) | Memory paging on the 128K models |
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
about 335 Hz for about 0.75 seconds. [Run it from the editor](#run-a-program-from-the-editor).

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

## Configuration

The settings of the assembler change the tapes that it writes: the name of the program and the timing of TZX blocks. They do
not change the machine code. To change them, choose **Emulation → Settings...** and select **Zilog Z80 Assembler**. The changes
take effect when you open the computer next time.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 676px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/as-z80-settings.png" alt="Settings of the Zilog Z80 Assembler, with the program name and the timing of TZX tapes">
  <span class="circle" style="left: 26.58%; top: 11.92%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 88.71%; top: 96.22%;" aria-hidden="true">2</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **Zilog Z80 Assembler** under **Compiler**. |
| <span class="circle">2</span> | **Save**. Save the settings to the computer configuration file. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#change-settings-in-a-terminal), choose
**Settings** on the main screen and select **Zilog Z80 Assembler** in the list.

<figure class="guide-screenshot" style="--screenshot-width: 777px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/as-z80-settings-terminal.png" alt="Settings dialog in the terminal version with Zilog Z80 Assembler selected and its settings on the right side">
  <span class="circle" style="left: 25.43%; top: 11.88%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 78.96%; top: 88.78%;" aria-hidden="true">2</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **Zilog Z80 Assembler** under **Compiler**. |
| <span class="circle">2</span> | **Save**. Save the settings to the computer configuration file. |

</div>
</div>

The defaults are the timings of the ROM, so `LOAD` reads the tape. With **Use custom TZX timing (turbo blocks)**, the
assembler uses the pulse lengths below it, and the program needs its own loader. The same settings are in the
`[COMPILER.settings]` table of the computer configuration file:

|---
|Name | Type | Default value | Valid values | Description
|-|:-----|-|-|-
|`tape_name` | `string` | `""` | Text | Name of the program on the tape, up to 10 characters. If empty, it is the name of the output file.
|`tzx_pause_ms` | `integer` | `1000` | 0–65535 | Pause after a TZX block in milliseconds
|`tzx_turbo` | `boolean` | `false` | `true`, `false` | Use the custom timing below
|`tzx_pilot_pulse` | `integer` | `2168` | 1–65535 | Length of a pilot pulse in T-states
|`tzx_pilot_pulses` | `integer` | `3223` | 0–65535 | Number of pilot pulses
|`tzx_sync1_pulse`, `tzx_sync2_pulse` | `integer` | `667`, `735` | 1–65535 | Lengths of the two sync pulses
|`tzx_zero_pulse`, `tzx_one_pulse` | `integer` | `855`, `1710` | 1–65535 | Lengths of the pulses of bits 0 and 1
|`tzx_tone_pulse` | `integer` | `2168` | 1–65535 | Length of a pulse of the tone before data
|`tzx_tone_pulses` | `integer` | `0` | 0–65535 | Number of pulses of the tone before data; 0 means no tone
|---

For example, these settings name the program `GAME` and shorten the pause between blocks:

```toml
[COMPILER.settings]
tape_name = "GAME"
tzx_pause_ms = 500
```
