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
windows, or non-interactive mode to run without GUI windows; supported devices read input from files and write output
to files. Automation suits batch runs, reproducible tests, and checking programs such as school assignments.

This page explains the two automation modes, where input comes from, and how to start, limit, and evaluate a run.
Each virtual computer's documentation describes its automation-specific behavior.

## Modes

Automation runs in one of two modes: interactive and non-interactive. They differ in whether device windows appear.

In **interactive mode** (default), emuStudio shows device GUIs automatically when the devices support them. You can interact with
them, but the source editor and debugger are unavailable.

In **non-interactive mode** (`--no-gui`), emuStudio runs without a display server. File-backed devices use the inputs and
outputs described in [Device input](#device-input) and [Device output](#device-output). Screen and audio capture work
with the file outputs listed below.

{: .note}
Non-interactive runs ignore breakpoints and log this in `logs/automation.log` when the CPU starts. Saved breakpoints
remain available for interactive runs.

## Input

A run combines the program the CPU executes with any input its devices supply. Device input can come from configured
files, values defined in the program source, or data the guest requests from the host during the run.

### Program source

The CPU runs either a source file you supply or code already loaded by the computer configuration.

With `--input-file`, emuStudio compiles the source file and loads it into memory before the CPU runs. Add `--format`
after `automation` to choose the output file type for that run. For example, `--format bin` writes raw bytes beside
the source with the 8080 or Z80 assembler. Both default to `hex` and also accept `tap`, `tzx`, and `prl`. Use `prl`
to write an `.rsx` file for CP/M Plus. See [Assembler output files]({{ site.baseurl }}/altair8800/as-z80#output-files).

For custom TZX timings, add `--format tzx --set compiler.tzxTurbo=true` to the run. For example,
`--set compiler.tzxPilotPulse=2200` sets the data block's pilot pulse to 2200 T-states.

Omit `--input-file` to boot from a memory image or device media. Device media boot requires the guest's bootstrap code
in ROM or RAM.

### Initial memory

| Memory | Settings and format |
|---|---|
| Byte memory | Use consecutive `imageNameN` entries starting at 0. Set `imageAddressN` for raw binaries and ROMs. Intel HEX and Spectrum TAP/TZX CODE blocks carry addresses. `imageBankN` defaults to 0. Addresses at or above `commonBoundary` use shared memory. |
| RAM | Load a compiler-generated `.bram` image with `imageName0`. |
| RASP | Load a compiler-generated `.brasp` image with `imageName0`. Use `dataFileName` and `dataAddress` for a UTF-8 data file with one integer per line. |
| SSEM | Load a compiler-generated `.bssem` image with `imageName0`. Use `dataFileName` and `dataAddress` for raw four-byte words in SSEM memory order. The address is a byte offset aligned to four bytes. |

Memory images load before the initial machine reset and optional compilation. Compilation can replace their contents.
RASP and SSEM data files overlay memory after compilation and CPU reset, before guest execution. `dataAddress` defaults
to 0. The compiler's entry point takes precedence over an image entry point. `--program-location` takes precedence over both.

### Device input

Prepare any configured input files before the run. In interactive mode, you can also use device windows to type into
a terminal or attach media.

Relative file paths in device settings resolve against the directory where you start emuStudio. The same rule applies
to [device output](#device-output).

The bundled devices support these inputs.

|---
| Device | Input | Source | Mode
|-|-|-|-
| [ADM-3A terminal]({{ site.baseurl }}/altair8800/adm3a-terminal) | Raw bytes | `adm3A-terminal.in`, configurable with `inputFileName` | Non-interactive
| [VT100 terminal]({{ site.baseurl }}/brainduck/terminal#configuration-file) | Raw bytes | `vt100-terminal.in`, configurable with `inputFileName` | Non-interactive
| [88-PTR/PTP]({{ site.baseurl }}/altair8800/88-ptr-ptp) | Raw paper tape | `inputFileName` | Both
| [88-DCDD]({{ site.baseurl }}/altair8800/88-dcdd) | Floppy disk images | `image0` … `image15`, mounted at startup | Both
| [88-MDS]({{ site.baseurl }}/altair8800/88-mds) | Raw minidisk images | `image0` … `image15`, attached at startup | Both
| [88-HDSK]({{ site.baseurl }}/altair8800/88-hdsk) | Hard disk images | `image0` … `image7` in MITS mode, `image0` … `image15` in SIMH mode | Both
| [ZX Spectrum Audio Tape Player]({{ site.baseurl }}/zxspectrum48k/audiotape-player) | TAP and TZX images | `inputFileName` starts playback. Use `automationEvents` for a sequence. | Both
| Abstract tape ([RAM]({{ site.baseurl }}/ram/ramc-ram), [RASP]({{ site.baseurl }}/rasp/raspc-rasp)) | Tape symbols | `inputFileName` reads one symbol per UTF-8 line and replaces the tape contents after CPU reset. RAM accepts numbers and strings. RASP accepts integers. | Both
| [Space Invaders]({{ site.baseurl }}/spaceinvaders/automation) | Held cabinet controls | `inputFileName` reads one control per UTF-8 line. Use `COIN`, `START_1`, `START_2`, `FIRE`, `LEFT`, `RIGHT`, or `TILT`. | Both
| [IBM PC/XT]({{ site.baseurl }}/ibmpcxt/automation) | Raw floppy and fixed disk images, ASCII keyboard input | Set `imageFileName` on each drive and `inputFileName` on the motherboard. | Both
|---

The terminals allow their default input files to be absent. A custom input path must point to a readable file.

#### Host data requested by the guest

With `simh-pseudo` connected to the virtual computer, guest software can request host data at runtime in either
automation mode.

- **Paper tape.** Command 4 attaches the host file named in the CP/M command line to the guest's paper tape reader.
  The guest then reads bytes through the [88-PTR/PTP reader]({{ site.baseurl }}/altair8800/88-ptr-ptp).
- **File names.** Command 29 lists names that match a host wildcard pattern supplied by the guest. Relative patterns
  resolve from emuStudio's working directory.
- **URL text.** Command 30 fetches text from a URL supplied by the guest and returns up to 1,024 characters as bytes.
- **Clock.** Commands 7 and 9 read the host's UTC clock with the guest's ZSDOS or CP/M 3 clock offset, respectively.

See [SIMH pseudo-device commands]({{ site.baseurl }}/altair8800/simh-pseudo) for connections and command formats.

## Running automation

A single command selects the virtual computer, the program, and the mode. The following example runs a program on the MITS
Altair8800 in non-interactive mode with a 5-second CPU execution limit:

    ./emuStudio -cf config/MITSAltair8800.toml --input-file examples/altair8800/8080/reverse.asm auto --no-gui --waitmax 5000

The arguments work as follows:

- `-cf` (or `--computer-file`) takes the path to the computer config file and opens the virtual computer.
- `--input-file` supplies the source file to compile and load.
- `auto` starts automation. Select one virtual computer with `-cf`, `-cn`, or `-ci`. In interactive mode, you can omit these options and use the chooser.
- `--no-gui` selects non-interactive mode. Without it, automation opens the device GUIs and starts the CPU.
- `--waitmax 5000` limits how long the session waits for the CPU, as described below.

## Controlling the run

Computer selection, `--input-file`, `--config-dir`, and `--plugins-dir` may go before or after `auto`.
Specify each of those options once. Put the automation-specific options after `auto` or `automation`.

`-p ADDRESS` (or `--program-location ADDRESS`) overrides the starting instruction address. Addresses can use decimal or
a radix prefix such as `0x8000`. Without it, the CPU uses its reset or compiled-program location.

`--waitmax MILLISECONDS` limits the wait for the CPU to stop after it starts. Compilation, plugin startup, and cleanup
take place outside this limit. When the limit expires, emuStudio stops the CPU and reports `TIMED_OUT`. Omit the option
to wait indefinitely.

In interactive mode, click **Stop** once the progress dialog reaches **Running emulation…**. The button is disabled
during compilation and reset. In non-interactive mode, press **Ctrl+C**.

### Override plugin settings

Repeat `--set TARGET.KEY=VALUE` after `automation`. Use `compiler`, `cpu`, `memory`, or `device:SELECTOR` as the target.
The selector can be the device's unique name in the computer configuration, its ID, or its zero-based position among `[[DEVICE]]` entries.
The bundled RAM configuration uses device 0 for storage, 1 for input, and 2 for output. RASP uses 0 for input and 1 for output.

Use TOML literals for values. Quote strings inside the assignment. If you repeat a key, the last value wins.
Overrides take precedence over settings in the computer config file before plugins initialize and apply to the current run.
Use setting keys the target plugin reads during startup or compilation. The log identifies invalid or unused overrides.

For a three-byte echo, save `,.,.,.` as `echo.b` and put three bytes in `input.bin`.

```sh
./emuStudio automation --no-gui --computer-name BrainDuck \
  --input-file echo.b \
  --set 'device:VT100-terminal.inputFileName="input.bin"' \
  --set 'device:VT100-terminal.outputFileName="echo.bin"'
```

## Results

A run leaves device output, an exit status, and an automation log. After execution, emuStudio waits for the CPU and
plugins to finish their shutdown work before closing the virtual computer.

### Device output

Where device output goes depends on the mode. In interactive mode, devices show output in their windows. In
non-interactive mode, devices write output to files.

Relative file names resolve against the directory where you start emuStudio. Create output parent directories first.
Each run replaces existing capture files. Writable disk images change in place. A failed run can leave empty or partial
captures.

For example, these bundled devices write the following files in non-interactive mode:

|---
| Device | Output | Default file
|-|-|-
| [ADM-3A terminal]({{ site.baseurl }}/altair8800/adm3a-terminal) | Raw terminal bytes | `adm3A-terminal.out`, configurable with `outputFileName`
| [VT100 terminal]({{ site.baseurl }}/brainduck/terminal#configuration-file) | Raw guest bytes, including control bytes and `80h`–`FFh` | `vt100-terminal.out`, configurable with `outputFileName`
| [88-PTR/PTP]({{ site.baseurl }}/altair8800/88-ptr-ptp) | Raw punch bytes | Set `outputFileName`
| [Abstract tape]({{ site.baseurl }}/ram/abstract-tape) | UTF-8 lines in `position value` format | Set `outputFileName`. Tapes without file input default to a file named from the tape title.
| [SSEM CPU]({{ site.baseurl }}/ssem/automation) | Final memory dump and register values | `ssem.out`, configurable with `outputFileName`
| [Space Invaders]({{ site.baseurl }}/spaceinvaders/automation) | Final 224 × 256 PNG and game audio | Set `screenOutputFileName` and `audioOutputFileName`. Audio capture uses numbered WAV samples in `soundSamplesDirectory`.
| [IBM PC/XT]({{ site.baseurl }}/ibmpcxt/automation) | Final visible text rows | Set `outputFileName` on the display adapter.
| [ZX Spectrum ULA]({{ site.baseurl }}/zxspectrum48k/zxspectrum-ula) | Final 6,912-byte `.scr` screen and beeper audio | Set `outputFileName` for the screen and `audioOutputFileName` for the beeper.
| [ZX Spectrum AY]({{ site.baseurl }}/zxspectrum48k/audio-ay3_8910-chip) | AY audio | Set `outputFileName`.
|---

Audio captures are 48 kHz stereo signed 16-bit little-endian PCM. The launcher flushes and closes captures during
shutdown. For files that devices read, see [Device input](#device-input).

### Exit status and log

Exit status `0` covers `NORMAL_STOP`, `BREAKPOINT`, and `TIMED_OUT` when cleanup succeeds. Setup, compilation, guest,
capture, and cleanup failures return `1`. Command-line parser errors return `2`. On Unix, SIGINT and SIGTERM cancel
a running session and exit with `130` and `143`, respectively.

Scripts that require a normal stop should check the `Run result:` entry in `logs/automation.log`, relative to the
current working directory.
