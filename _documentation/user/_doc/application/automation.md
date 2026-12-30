---
layout: default
title: Automation
nav_order: 1
parent: emuStudio Application
permalink: /application/automation
---

{% include analytics.html category="Application" %}

# Automation

Use automation to run a virtual computer from the command line, without opening the main window. emuStudio loads a
virtual computer, optionally compiles a source file, and runs the CPU until it stops. Choose interactive mode to use device
windows, or non-interactive mode to run in the console. Automation suits batch runs, reproducible tests, and checking
programs such as school assignments.

This page explains the two automation modes, where input comes from, and how to start, limit, and evaluate a run.
Each virtual computer's documentation describes its automation-specific behavior.

## Modes

Automation runs in one of two modes: interactive and non-interactive. They differ in whether windows appear.

In **interactive mode** (default), emuStudio shows the windows of memory and devices, and a window with the progress. You
can type into a terminal or attach media, but the source editor and debugger are unavailable. After the CPU stops, the
windows stay open so you can read the results. emuStudio ends when you close them.

In **non-interactive mode** (`--no-gui`), emuStudio shows no windows and needs no display. Devices read input from the
console or files and write output there, as described in [Device input](#device-input) and
[Device output](#device-output). emuStudio ends when the CPU stops.

Both modes need every plugin of the virtual computer to support automation. All bundled plugins do. If another plugin
does not, emuStudio refuses the run before the CPU starts, and names the plugin in the log:

    Automation is not supported by: My device

Interactive mode also shows this message in a dialog. The [exit status](#exit-status-and-log) is `1`. To run the
automation, remove the plugin from the virtual computer in the
[schema editor]({{ site.baseurl }}/application/computer-schema), or replace it.

{: .note}
Breakpoints which you set in the main window are not saved, so they do not affect an automatic run.

## Running automation

A single command selects the virtual computer, the program, and the mode. The following example runs a program on the MITS
Altair8800 in non-interactive mode. The program reverses the text it reads from the terminal:

```sh
printf 'hello\r' | ./emuStudio -cf config/MITSAltair8800.toml \
  -i examples/altair8800/8080/reverse.asm \
  auto --no-gui --waitmax 5000
```

emuStudio prints what the program wrote to the terminal, together with its own messages:

    Reversed text ...
    Enter text: hello
    olleh

The arguments work as follows:

- `-cf` (or `--computer-file`) takes the path to the computer config file and opens the virtual computer. You can select it
  by name with `-cn` or by index with `-ci` instead.
- `-i` (or `--input-file`) supplies the source file to compile and load.
- `auto` (or `automation`) starts automation.
- `--no-gui` selects non-interactive mode.
- `--waitmax 5000` stops the CPU after 5 seconds if the program does not finish.

In interactive mode, you can omit the virtual computer and choose it in a dialog.

{: .warning}
Put the virtual computer and the source file before `auto`, and the other options after it. Only `--no-gui`,
`--config-dir`, and `--plugins-dir` work on either side.

## Controlling the run

The options after `auto` control where the program starts, how long it runs, and which plugin settings it uses.

`-p ADDRESS` (or `--program-location ADDRESS`) sets the address where the CPU starts. Addresses can use decimal or
a radix prefix such as `0x8000`. Without it, the CPU starts at the address given by the compiled program.

`-w MILLISECONDS` (or `--waitmax MILLISECONDS`) limits the emulation time. Compilation and loading do not count. When the
limit expires, emuStudio stops the CPU and writes `Emulation did not finish` to the log. Without this option, the CPU
runs until the program ends.

To stop a run yourself, click **Stop** in the progress window. The button works once **Running emulation...** appears. In
non-interactive mode, press **Ctrl+C**. This ends emuStudio at once, so output files can stay empty. Use `--waitmax` if you
need them.

### Override plugin settings

`--set TARGET.KEY=VALUE` changes a plugin setting for this run only. The computer config file stays the same. Repeat the
option to change more settings.

- `TARGET` is `compiler`, `cpu`, `memory`, or `device:SELECTOR`. The selector is the device's name in the computer
  config file, its ID, or its position among the devices, starting from 0. Names are case-sensitive.
- `KEY` is the name of the setting. The documentation of each plugin lists its settings.
- `VALUE` is a TOML value. Put quotes around a text, for example `"input.bin"`. Write a list as `["a.dsk", "b.dsk"]`.

If you repeat a key, the last value wins. An unknown setting or a value of a wrong type ends the run with an error. When
more devices have the same name, use the position or ID. For example, the RAM computer has the storage tape at position
0, input tape at 1, and output tape at 2. RASP has the input tape at 0 and output tape at 1.

For example, BrainDuck can read input from a file and write output to another one. Save the program `,.,.,.` as `echo.b`
and put three characters in `input.bin`:

```sh
./emuStudio -cn BrainDuck -i echo.b automation --no-gui \
  --set 'device:VT100-terminal.input_file="input.bin"' \
  --set 'device:VT100-terminal.output_file="echo.bin"'
```

After the run, `echo.bin` contains the same three characters.

## Input

A run combines the program the CPU executes with any input its devices supply. Device input can come from the console,
files, values defined in the program source, or data the guest requests from the host during the run.

### Program source

The CPU runs either a source file you supply or code already loaded by the computer configuration.

**With `--input-file`**, emuStudio compiles the source file and loads it into memory before the CPU runs. Add `--format`
after `auto` to choose the output file type for that run. For example, `--format bin` writes raw bytes beside
the source with the 8080 or Z80 assembler. Both default to `hex` and also accept `tap`, `tzx`, `prl`, and `rsx`. The last
two write a relocatable file for CP/M Plus. See [Assembler output files]({{ site.baseurl }}/altair8800/as-z80#output-files).

For custom TZX timings, add `--format tzx --set compiler.tzx_turbo=true` to the run. For example,
`--set compiler.tzx_pilot_pulse=2200` sets the data block's pilot pulse to 2200 T-states.

**Without `--input-file`**, the CPU runs a memory image or boots from device media. Booting from media requires the
guest's bootstrap code in ROM or RAM.

### Initial memory

Byte memory can load images when the virtual computer starts. List the files in the `images` setting. HEX, TAP, and TZX
files carry their addresses. For other files, set the addresses in `image_addresses` in the same order. `image_banks`
selects memory banks. See [Byte memory]({{ site.baseurl }}/altair8800/byte-mem) for all settings.

Images load before compilation, so a compiled program can replace their contents. The memories of RAM, RASP, and SSEM
start empty.

### Device input

Prepare input files before the run. In interactive mode, you can also use device windows to type into a terminal or
attach media.

Where a relative file path starts depends on what the file is:

- **ROM, disk, and tape images** start in the `media/` directory of the installation.
- **Other input files and all output files** start in the directory where you run emuStudio.

The bundled devices support these inputs:

|---
| Device | Input | Setting | Mode
|-|-|-|-
| [ADM-3A terminal]({{ site.baseurl }}/altair8800/adm3a-terminal) | Keyboard input as raw bytes | `input_file`, the console by default | Both
| [VT100 terminal]({{ site.baseurl }}/brainduck/terminal#configuration-file) | Keyboard input as raw bytes | `input_file`, the console by default | Both
| [88-PTR/PTP]({{ site.baseurl }}/altair8800/88-ptr-ptp) | Raw paper tape | `input_file`, relative paths start in the current directory | Both
| [88-floppy]({{ site.baseurl }}/altair8800/88-floppy) | Floppy disk and minidisk images | `images`, a list with one path for each drive | Both
| [88-HDSK]({{ site.baseurl }}/altair8800/88-hdsk) | Hard disk images | `images`, a list with one path for each drive | Both
| [ZX Spectrum Tape Player]({{ site.baseurl }}/zxspectrum/audiotape-player) | TAP and TZX images | `input_file` plays one tape. `automation_events` lists steps instead, such as `DELAY:2` or `PLAY`. | Both
| Abstract tape ([RAM]({{ site.baseurl }}/ram/ramc-ram), [RASP]({{ site.baseurl }}/rasp/raspc-rasp)) | Tape symbols, one per line | `input_file`, read at each reset | Both
| [Space Invaders]({{ site.baseurl }}/spaceinvaders/automation) | Held cabinet controls, one per line: `COIN`, `START_1`, `START_2`, `FIRE`, `LEFT`, `RIGHT`, or `TILT` | `input_file` | Both
| [IBM PC/XT]({{ site.baseurl }}/ibmpcxt/automation) | Disk images and keyboard input | `image_a` … `image_d` of the floppy controller, `image_0` and `image_1` of the hard disk controller, `input_file` of the motherboard | Both
|---

{: .note}
Every device which reads the console gets the whole console input from its beginning.

#### Host data requested by the guest

With `simh-pseudo` connected to the virtual computer, guest software can request host data at runtime in either
automation mode.

- **Paper tape.** Command 4 attaches the host file named in the CP/M command line to the guest's paper tape reader.
  The guest then reads bytes through the [88-PTR/PTP reader]({{ site.baseurl }}/altair8800/88-ptr-ptp).
- **File names.** Command 29 lists names that match a host wildcard pattern supplied by the guest. Relative patterns
  resolve from emuStudio's working directory.
- **URL text.** Command 30 fetches text from a URL supplied by the guest and returns up to 1,024 characters as bytes.
- **Clock.** Commands 7 and 9 read the ZSDOS and the CP/M 3 clock. Both follow the local time of the host.

See [SIMH pseudo-device commands]({{ site.baseurl }}/altair8800/simh-pseudo) for connections and command formats.

## Results

A run leaves three kinds of results: device output, an exit status, and an automation log. Use the output to check what
the program did, and the exit status with the log to check how the run ended.

### Device output

Where device output goes depends on the mode. In interactive mode, devices show output in their windows, and
terminals also print it to the console. In non-interactive mode, terminals, tapes, and the SSEM display print to the
console. Many devices can also write to files.

Relative file names start in the directory where you run emuStudio. Create the output directories first. Disk images
which are not read-only change in place.

|---
| Device | Output | Setting
|-|-|-
| [ADM-3A terminal]({{ site.baseurl }}/altair8800/adm3a-terminal) | Raw terminal bytes | `output_file`, the console by default
| [VT100 terminal]({{ site.baseurl }}/brainduck/terminal#configuration-file) | Raw terminal bytes | `output_file`, the console by default
| [88-PTR/PTP]({{ site.baseurl }}/altair8800/88-ptr-ptp) | Raw punched bytes | `output_file`
| [Abstract tape]({{ site.baseurl }}/ram/abstract-tape) | Tape symbols, one per line | `output_file`. Without windows, the tape is also printed to the console.
| [SSEM CRT display]({{ site.baseurl }}/ssem/automation) | The 32 store lines as text | None. The display prints to the console.
| [Space Invaders]({{ site.baseurl }}/spaceinvaders/automation) | Final screen as PNG, sound as WAV | `screen_file`, `audio_file`
| [IBM PC/XT]({{ site.baseurl }}/ibmpcxt/automation) | Text of the final screen | `output_file` of the display adapter
| [ZX Spectrum ULA]({{ site.baseurl }}/zxspectrum/zxspectrum-ula) | Final screen as `.scr`, beeper sound as WAV | `screen_file`, `audio_file`
| [ZX Spectrum AY-3-8910]({{ site.baseurl }}/zxspectrum/audio-ay3_8910-chip) | Sound as WAV | `audio_file`
|---

A device with `audio_file` writes the sound to the file instead of playing it.

In non-interactive mode, device output goes to the standard output and log messages to the standard error output. To
keep only the output of the program, redirect the standard output:

    ./emuStudio -cn "MITS Altair8800" -i hello.asm auto --no-gui > output.txt

### Exit status and log

The exit status tells whether emuStudio could perform the run:

| Exit status | Meaning |
|:--|:--|
| `0` | The CPU stopped normally, at a breakpoint, or after the time limit. |
| `1` | The computer could not start, the source did not compile or load, or the CPU stopped with an error. |
| `2` | The command line is wrong. |

The log is in `logs/automation.log`, relative to the directory where you run emuStudio. Each run overwrites it. The log of
a successful run ends with these lines:

    Normal stop
    Instruction location = 0x03F2
    Emulation completed

{: .warning}
Exit status `0` does not prove that the program finished or that its files were correct. Search the log for
`Emulation did not finish` to recognize the time limit, and for `Cannot` to find input files, disk images, or output
files which a device could not use.

See [Logging]({{ site.baseurl }}/application/logging) for the log configuration.
