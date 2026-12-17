---
layout: default
title: Automation
description: "Run the IBM PC/XT without windows: boot PC DOS, type keys from a file, capture the screen as text, and override plugin settings for one run."
nav_order: 2
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/automation
---

{% include analytics.html category="IBMPCXT" %}

# Automation for IBM PC/XT (5160)

Headless [automation]({{ site.baseurl }}/application/automation) runs the IBM PC/XT without windows, so scripts can
test programs and disk images. A run boots the BIOS or starts an assembled program, types keys from a text file,
and writes the final text screen to another file. This page walks through four complete runs, explains how to check
the result, and then lists every setting that `--set` can override.

![Headless emuStudio run for IBM PC/XT (5160)]({{ site.baseurl }}/assets/ibmpcxt/headless-automation.png)

Every example runs from the emuStudio installation directory, and relative paths resolve from the directory where you
start emuStudio. Put these files there first:

- `xt-bios.bin`: the system BIOS ROM, for example GLaBIOS. A headless run fails if this file is missing, even when
  the program never calls the BIOS.
- `pcdos.img`: a 180 KiB PC DOS 2.00 system diskette, for the DOS examples.

[Get the BIOS and the system diskette]({{ site.baseurl }}/ibmpcxt/software#get-the-bios-and-system-diskette)

<span id="boot-and-capture-screen-text"></span>

## Boot PC DOS and capture the screen

This run boots PC DOS from drive **A:**, answers the date and time prompts, lists the diskette, and saves the screen.

1. Write the keystrokes to `keys.txt`. The two `\n` escapes press Enter at the date and time prompts. Then `dir\n`
   types the command and presses Enter.

   ```bash
   printf '%s' '\n\ndir\n' > keys.txt
   ```

1. Start the run. `sectors=360` matches the 180 KiB image.

   ```bash
   ./emuStudio automation --no-gui --computer-name 'IBM PC/XT (5160)' \
     --set 'device:pc-floppy.imageFileName="pcdos.img"' \
     --set 'device:pc-floppy.sectors=360' \
     --set 'device:ibm-xt-board.inputFileName="keys.txt"' \
     --set 'device:pc-video.outputFileName="screen.txt"' \
     --waitmax 30000
   ```

1. Wait for the run to end. DOS never halts, so the run lasts the full 30 seconds of `--waitmax`.
   `logs/automation.log` ends with `Run result: TIMED_OUT`, and the exit status is `0`.
1. Open `screen.txt`. The last rows show the end of the directory listing and the next prompt:

   ```text
   BASIC    COM    16256   3-08-83  12:00p
   BASICA   COM    25984   3-08-83  12:00p
          23 File(s)     31232 bytes free

   A>
   ```

`screen.txt` holds the 25 rows of the 80×25 text screen at the moment the run ends. emuStudio removes trailing
spaces from each row and writes the characters as UTF-8. The file is empty when the program has switched to a
graphics mode or turned the picture off. To capture a monochrome run, add
`--set 'device:pc-video.display="MDA"'`.

Next, adapt the floppy settings to your images:

- **Image size**: set `sectors` to the image size in bytes divided by 512. The default is `720` (360 KiB).
  [Supported disk sizes]({{ site.baseurl }}/ibmpcxt/pc-floppy#supported-disk-sizes)
- **Other drives**: the keys without a suffix configure **A:**. Append `B`, `C`, or `D` for the other drives, as in
  `imageFileNameB` and `sectorsB`.
- **Writing**: images are write-protected by default. Set `readOnly=false` (or `readOnlyB`, and so on) to let the
  guest write to the image file.

## Send keystrokes

The [boot example](#boot-pc-dos-and-capture-the-screen) used an input file. This section explains its format and
timing.

Save the keys as plain ASCII text and set `device:ibm-xt-board.inputFileName` to that file. emuStudio types each
character on the US keyboard layout and adds Shift for capitals and symbols. A character without a key on that
layout stops the run with an error. Each line ending presses Enter, and a CR LF pair counts as one Enter.

| Escape | Key or action |
|:-------|:--------------|
| `\\` | Literal backslash |
| `\n` or `\r` | Enter |
| `\t` | Tab |
| `\b` | Backspace |
| `\e` | Esc |
| `\xHH` | One raw XT scan-code byte, written as two hex digits. `\x3B` presses F1 and `\xBB` releases it, so `\x3B\xBB` taps F1. |

Typing starts after `device:ibm-xt-board.inputDelayMillis` milliseconds of emulated time from reset. The default is
`2500`. After that, emuStudio sends one scan code every 20 ms of emulated time, and an ordinary key sends two: press
and release.

{: .tip }
> If keys go missing, raise `inputDelayMillis` so typing starts after the prompt appears, and raise `--waitmax` so
> the last key arrives before the run ends. The screen capture shows how far the guest got.

## Run a bundled assembly example

`--input-file` assembles a source file, loads it at its entry point, and runs it. This run feeds `5-7` to the
bundled calculator and captures its answer.

1. Write the calculator input:

   ```bash
   printf '%s\n' '5-7' > calculator.txt
   ```

1. Run the example. The calculator needs no boot prompts, so input starts after 100 ms.

   ```bash
   ./emuStudio automation --no-gui --computer-name 'IBM PC/XT (5160)' \
     --input-file examples/ibm-pc-xt/calculator.asm \
     --set 'device:ibm-xt-board.inputFileName="calculator.txt"' \
     --set 'device:ibm-xt-board.inputDelayMillis=100' \
     --set 'device:pc-video.outputFileName="screen.txt"' \
     --waitmax 5000
   ```

1. Check the result. The program halts, so the log shows `Run result: NORMAL_STOP` and the exit status is `0`.
   `screen.txt` starts with:

   ```text
   Calculator: 0-255 operands, + - * /, then Enter.
   5-7
   Result: -2
   ```

To automate another example, change the source path and write the keys that program expects. `--program-location`
starts the program at another address. Breakpoints are ignored without the GUI.

[Bundled examples and controls]({{ site.baseurl }}/ibmpcxt/software#run-a-bundled-assembly-example) ·
[Assemble and run without the GUI]({{ site.baseurl }}/ibmpcxt/as-8086#assemble-and-run-without-the-gui)

## Attach or boot from a fixed disk

A fixed disk needs two settings: the IBM Xebec option ROM in `device:pc-disk.firmwareFileName` and the raw disk image
in `device:pc-disk.imageFileName`. Without the ROM, the run fails with `Set firmwareFileName for the Xebec adapter`.

This run boots DOS from the diskette and lists a fixed disk prepared with FDISK and FORMAT. With four floppy drives
in the preset, DOS 2.00 calls the fixed disk **E:**, so the key file types `dir e:`.

```bash
printf '%s' '\n\ndir e:\n' > keys.txt

./emuStudio automation --no-gui --computer-name 'IBM PC/XT (5160)' \
  --set 'device:pc-floppy.imageFileName="pcdos.img"' \
  --set 'device:pc-floppy.sectors=360' \
  --set 'device:pc-disk.firmwareFileName="xebec.rom"' \
  --set 'device:pc-disk.imageFileName="fixed.img"' \
  --set 'device:ibm-xt-board.inputFileName="keys.txt"' \
  --set 'device:pc-video.outputFileName="screen.txt"' \
  --waitmax 30000
```

The run ends with `TIMED_OUT` and exit status `0`. The GLaBIOS summary at the top of `screen.txt` reports the disk
as `C:     [ 10 MB ]`, but DOS lists it as drive E:

```text
A>dir e:

 Volume in drive E has no label
 Directory of  E:\

COMMAND  COM    17664   3-08-83  12:00p
        1 File(s)  10543104 bytes free

A>
```

To boot from the fixed disk instead, leave `device:pc-floppy.imageFileName` empty. Then adjust the disk settings as
needed:

- **Image size**: set `sectors` to the image size in bytes divided by 512. The default is `20808` (10 MB).
  [Supported disk sizes]({{ site.baseurl }}/ibmpcxt/pc-disk#supported-disk-sizes)
- **Second drive**: append `1` to the keys, as in `imageFileName1`, `sectors1`, and `readOnly1`.
- **Writing**: fixed-disk images are writable by default. Set `readOnly=true` to protect the image file.

[Install PC DOS on a fixed disk]({{ site.baseurl }}/ibmpcxt/software#install-pc-dos-on-a-fixed-disk)

## Check the result

A script can check a run in three places: the exit status, the log, and any output files.

| Exit status | Run result |
|:--|:--|
| `0` | `NORMAL_STOP` (the CPU halted with interrupts disabled), `BREAKPOINT`, or `TIMED_OUT` |
| `1` | `ADDRESS_FALLOUT`, `BAD_INSTRUCTION`, `CANCELLED`, or `FAILED`, including invalid settings and missing files |
| `2` | Invalid command-line options |

{: .warning }
> A run that reaches `--waitmax` still exits with `0`. To tell `TIMED_OUT` from `NORMAL_STOP`, read the
> `Run result:` line in `logs/automation.log` or check the captured screen.

emuStudio writes `logs/automation.log` in the working directory. Its last lines name the instruction where the run
stopped, for example `Instruction location = 0x010F`, and the run result.

[Exit status and log]({{ site.baseurl }}/application/automation#exit-status-and-log)

## Choose a --set target

`--set TARGET.KEY=VALUE` overrides one plugin setting for one run and leaves the computer configuration unchanged.
Repeat the option for more settings. `VALUE` is a TOML literal, so quote strings with `"` and wrap the whole
argument in single quotes for the shell.

`TARGET` is `compiler`, `cpu`, `memory`, or `device:` followed by a device name or a zero-based index. The PC/XT
preset defines these devices:

| Index | Device target | Plugin |
|:--|:--|:--|
| 0 | `device:pc-pic` | `pc-pic` |
| 1 | `device:pc-pit` | `pc-pit` |
| 2 | `device:pc-dma` | `pc-dma` |
| 3 | `device:pc-floppy` | `pc-floppy` |
| 4 | `device:pc-disk` | `pc-disk` |
| 5 | `device:pc-video` | `pc-video` |
| 6 | `device:pc-speaker` | `pc-speaker` |
| 7 | `device:ibm-xt-board` | `ibm-xt-board` |
| 8 | `device:i8087` | `i8087-coprocessor` |
| 9 | `device:pc-parallel` | `pc-parallel` |
| 10 | `device:pc-serial-com1` | `pc-serial` |
| 11 | `device:pc-serial-com2` | `pc-serial` |
| 12 | `device:vt100-com1` | `vt100-terminal` |
| 13 | `device:vt100-com2` | `vt100-terminal` |

For example, `--set 'device:pc-video.display="MDA"'` and `--set 'device:5.display="MDA"'` both switch the display
adapter to MDA for one run.

{: .note }
> A key that the plugin does not read stops the run with exit status `1` and an error such as
> `--set pc-speaker.enabled is not used by this plugin in this run`. `cpu.frequency_khz` is rejected too. Change the
> CPU frequency in the computer configuration file instead.

[Override plugin settings]({{ site.baseurl }}/application/automation#override-plugin-settings)

## Headless settings by plugin

The tables below list the keys that each plugin reads. **Plugin default** applies when the computer configuration
omits the key, and **Preset value** shows what the IBM PC/XT (5160) preset sets. A dash means the preset leaves the
plugin default in place.

### Plugins without settings

`as-8086`, `pc-pic`, `pc-pit`, and `pc-dma` read no settings. Any `--set` for them stops the run.

### `8086-cpu`

| Setting | Plugin default | Preset value | Purpose and accepted values |
|:--|:--|:--|:--|
| `model` | `"8088"` | `"8088"` | CPU model: `"8086"` or `"8088"`. |
| `frequency_khz` | `4773` (8088), `5000` (8086) | `4773` | Clock frequency in kHz. Set it in the configuration file; `--set` rejects it. |

### `byte-mem`

| Setting | Plugin default | Preset value | Purpose and accepted values |
|:--|:--|:--|:--|
| `size` | — | `"1M"` | Memory size as an integer or a string with a `K` or `M` suffix. Takes precedence over `memorySize`. The PC/XT board needs `"1M"`. |
| `memorySize` | `65536` | — | Memory size in bytes, used when `size` is missing. |
| `banksCount` | `1` | — | Number of memory banks. |
| `commonBoundary` | `0` | — | Address where the memory shared by all banks starts. |
| `imageNameN` | — | — | Binary image to load at start. `N` is `0`, `1`, `2`, and so on, without gaps. |
| `imageAddressN` | — | — | Load address of image `N`. Required for raw binary images. |
| `imageBankN` | `0` | — | Bank of image `N`. |
| `ROMfromN`, `ROMtoN` | — | — | First and last address of read-only range `N`. |

### `pc-floppy`

| Setting | Plugin default | Preset value | Purpose and accepted values |
|:--|:--|:--|:--|
| `imageFileName` | `""` | `""` | Drive A: image file. The file size must equal `sectors` × 512. |
| `sectors` | `720` | `720` | Drive A: size in sectors: `320`, `360`, `640`, or `720`. |
| `readOnly` | `true` | `true` | Write-protects the drive A: image. |
| `imageFileNameB`, `sectorsB`, `readOnlyB` | as for A: | as for A: | The same settings for drive B:. Use the suffix `C` or `D` for drives C: and D:. |
| `irq` | `6` | — | Interrupt line, `0` through `7`. |
| `dmaChannel` | `2` | — | DMA channel, `0` through `3`. |

### `pc-disk`

| Setting | Plugin default | Preset value | Purpose and accepted values |
|:--|:--|:--|:--|
| `firmwareFileName` | `""` | `""` | Xebec option ROM. Required when an image is set. The file must be 512 bytes to 32 KiB in multiples of 512, start with `55 AA`, and have a valid checksum. |
| `imageFileName` | `""` | `""` | Drive 0 image file. |
| `sectors` | `20808` | `20808` | Drive 0 size in sectors: `10404`, `20808`, `31212`, or `51000`. |
| `readOnly` | `false` | `false` | Write-protects the drive 0 image. |
| `imageFileName1`, `sectors1`, `readOnly1` | as for drive 0 | as for drive 0 | The same settings for drive 1. |
| `irq` | `5` | — | Interrupt line. |
| `dmaChannel` | `3` | — | DMA channel. |

### `pc-video`

| Setting | Plugin default | Preset value | Purpose and accepted values |
|:--|:--|:--|:--|
| `display` | `"CGA"` | `"CGA"` | Display adapter: `"CGA"` or `"MDA"`. |
| `outputFileName` | `""` | — | File that receives the final text screen when the run ends. |

### `pc-speaker`

| Setting | Plugin default | Preset value | Purpose and accepted values |
|:--|:--|:--|:--|
| `volumePercent` | `100` | — | Volume from `0` to `100` percent. |

### `ibm-xt-board`

| Setting | Plugin default | Preset value | Purpose and accepted values |
|:--|:--|:--|:--|
| `firmwareFileName` | `"xt-bios.bin"` | `"xt-bios.bin"` | System BIOS ROM of 8, 16, 32, 40, or 64 KiB. Headless runs need the file. |
| `conventionalRamKiB` | `640` | — | Conventional RAM in KiB, `64` to `640` in steps of 64. |
| `inputFileName` | `""` | — | Keyboard input file. See [Send keystrokes](#send-keystrokes). |
| `inputDelayMillis` | `2500` | — | Emulated milliseconds from reset before typing starts. Must not be negative. |

### `pc-parallel`

| Setting | Plugin default | Preset value | Purpose and accepted values |
|:--|:--|:--|:--|
| `enabled3bc`, `enabled378`, `enabled278` | `true` | `true` | Enables the printer port at `3BCh`, `378h`, or `278h`. |
| `captureFile3bc`, `captureFile378`, `captureFile278` | `""` | — | File that collects the bytes printed on that port. New output is appended. |

### `pc-serial`

| Setting | Plugin default | Preset value | Purpose and accepted values |
|:--|:--|:--|:--|
| `port` | `"COM1"` | `"COM1"` (`pc-serial-com1`), `"COM2"` (`pc-serial-com2`) | Serial port: `"COM1"` or `"COM2"`. |
| `mode` | `"TERMINAL"` | `"TERMINAL"` | `"TERMINAL"` connects the VT100 terminal, `"FILES"` uses the files below, and `"LOOPBACK"` returns each sent byte to the port. |
| `inputFileName` | `""` | — | In `"FILES"` mode, bytes the guest receives. |
| `outputFileName` | `""` | — | In `"FILES"` mode, bytes the guest sends. The file is overwritten. |

### `vt100-terminal`

| Setting | Plugin default | Preset value | Purpose and accepted values |
|:--|:--|:--|:--|
| `inputFileName` | `"vt100-terminal.in"` | `""` | Headless keyboard input for the terminal. |
| `outputFileName` | `"vt100-terminal.out"` | `""` | Headless terminal output. Nothing is written when it is blank. |
| `inputReadDelayMillis` | `0` | — | Real-time pause after each input byte, in milliseconds. |
| `columns` | `80` | — | Terminal width in characters. |
| `rows` | `24` | — | Terminal height in rows. |
| `windowTitle` | `"VT100 Terminal"` | `"COM1 Terminal"` (`vt100-com1`), `"COM2 Terminal"` (`vt100-com2`) | Title of the terminal window. |
