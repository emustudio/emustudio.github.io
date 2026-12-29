---
layout: default
title: Automation
nav_order: 2
parent: MITS Altair8800
permalink: /altair8800/automation
---

{% include analytics.html category="Altair8800" %}

# Automation for MITS Altair8800

Compile and run an Altair program, or start CP/M, with one command and without a window. This page shows a run of a
bundled example, then how to use files for input and output, how to boot from a disk, and which settings to change.

![Headless run of the example that reverses text, with the log messages and the terminal output]({{ site.baseurl }}/assets/altair8800/headless-automation.png){: style="max-width: 900px; width: 100%; height: auto;" }

## Example

The bundled example `reverse.asm` reads a line from the terminal and prints it backwards. Run it from the emuStudio
installation directory. The command works without a display:

```sh
printf 'hello\r' | ./emuStudio -cf config/MITSAltair8800.toml \
  -i examples/altair8800/8080/reverse.asm auto --no-gui
```

- `printf` types the input. The Altair expects a carriage return (`\r`) for the <kbd>Enter</kbd> key.
- `-cf` selects the computer configuration file. For the Zilog Z80, use `config/MITSAltair8800Z80.toml` and an example
  from `examples/altair8800/z80`.
- `-i` selects the source file. emuStudio compiles it, loads it to the memory, and resets the computer.
- `auto` runs the program without waiting for you.
- `--no-gui` keeps the run in the console. The ADM-3A terminal reads the standard input and prints to the standard
  output.

The console first lists the plugins and the compiler messages. The run ends as follows:

{:.code-example}
```
[INFO] Running emulation...
Reversed text ...
Enter text: hello
olleh[INFO] Normal stop
[INFO] Instruction location = 0x041C
[INFO] Emulation completed
```

The log goes to the standard error output. To see only the output of the program, add `2>/dev/null` to the command.
See [Exit status and log]({{ site.baseurl }}/application/automation#exit-status-and-log) to check how the run ended.

## Use files for input and output

To keep the input and output of the terminal in files, set `input_file` and `output_file` for this run:

```sh
./emuStudio -cf config/MITSAltair8800.toml \
  -i examples/altair8800/8080/reverse.asm auto --no-gui \
  --set 'device:adm3A-terminal.input_file="input.txt"' \
  --set 'device:adm3A-terminal.output_file="output.txt"'
```

After the run, `output.txt` contains everything that the program printed to the terminal.

{: .note}
End each line of the input file with a carriage return (`0Dh`). For example, `printf 'hello\r' > input.txt` creates it.

Paper tapes also use files. See the [PTR/PTP configuration file]({{ site.baseurl }}/altair8800/88-ptr-ptp#configuration-file).

## Boot from a disk

Without `-i`, the computer runs what is already in the memory. Both bundled computers have a boot ROM at `FF00h` and a
CP/M 2.2 disk in drive A. The following command starts CP/M and lists the disk:

```sh
printf 'DIR\r' | ./emuStudio -cf config/MITSAltair8800.toml \
  auto --no-gui -p 0xFF00 --waitmax 5000 2>/dev/null
```

- `-p` sets the address where the CPU starts.
- `--waitmax` stops the CPU after 5 seconds. CP/M waits for another command and never stops itself.

The terminal prints the CP/M banner and the files on the disk:

{:.code-example}
```
64K CP/M 2.2 for emuStudio

A>DIR
A: ASM      COM : DDT      COM : DUMP     COM : ED       COM
A: LOAD     COM : PIP      COM : STAT     COM : SUBMIT   COM
A: XSUB     COM : DUMP     ASM : ZEXDOC   COM : ZEXALL   COM
A>
```

To boot another disk, add its image, for example `--set 'device:88-floppy.images=["/path/to/system.dsk"]'`. The
computer writes to the image, so use a copy.

## Headless settings by plugin

Change a setting for one run with [`--set`]({{ site.baseurl }}/application/automation#override-plugin-settings), or for
all runs in the computer configuration file. These settings are useful without a window:

| Setting | Purpose |
| --- | --- |
| `cpu.frequency_khz` | CPU frequency in kHz. A higher number finishes long calculations sooner. The default is `2000` for the Intel 8080 and `4000` for the Zilog Z80. |
| `memory.images`, `memory.image_addresses` | [Memory images]({{ site.baseurl }}/altair8800/byte-mem#configuration) loaded at start, and the addresses of binary ones. |
| `device:adm3A-terminal.input_file`, `.output_file` | Files with the input and output of the [ADM-3A terminal]({{ site.baseurl }}/altair8800/adm3a-terminal#configuration-file). `"-"` means the console. |
| `device:88-floppy.images`, `.read_only` | [Floppy disk images]({{ site.baseurl }}/altair8800/88-floppy#configuration-file) and their write protection. |
| `device:88-hdsk.images`, `.read_only` | [Hard disk images]({{ site.baseurl }}/altair8800/88-hdsk#configuration-file) and their write protection. |
| `device:88-ptr-ptp.input_file`, `.output_file` | [Paper tapes]({{ site.baseurl }}/altair8800/88-ptr-ptp#configuration-file) for the reader and the punch. |
| `device:88-sio.input_to_upper_case`, `.clear_output_bit8` | [Character changes]({{ site.baseurl }}/altair8800/88-sio#configuration-file) that the original MITS software needs. |

The remaining settings are on the pages of the plugins:
[Intel 8080 Assembler]({{ site.baseurl }}/altair8800/as-8080#configuration),
[Zilog Z80 Assembler]({{ site.baseurl }}/altair8800/as-z80#configuration),
[MITS 88-PIO]({{ site.baseurl }}/altair8800/88-pio#configuration-file), and
[VT100 terminal]({{ site.baseurl }}/altair8800/vt100-terminal). The front panel and `simh-pseudo` have no settings.
