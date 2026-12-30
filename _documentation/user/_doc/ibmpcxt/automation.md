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
and writes the final text screen to another file. This page walks through three complete runs, explains how to check
the result, and then lists every setting that `--set` can override.

![Terminal with a headless run of the calculator example: the log ends with Normal stop and Emulation completed, and screen.txt shows 5-7 and Result: -2]({{ site.baseurl }}/assets/ibmpcxt/headless-automation.png){: style="max-width: 635px; width: 100%; height: auto;" }

Run every example from the emuStudio installation directory. Relative paths of ROMs and disk images start in the
`media/` directory there. Relative paths of key files and output files start in the current directory. The
`media/ibm-pc-xt/` directory needs these files:

- `xt-bios.bin`: the system BIOS ROM. emuStudio includes GLaBIOS under this name. A run fails if this file is missing,
  even when the program never calls the BIOS.
- `pcdos200.img`: a 180 KiB PC DOS 2.00 system diskette, for the DOS examples. Copy it there first.

[Get the BIOS and the system diskette]({{ site.baseurl }}/ibmpcxt/software#get-the-bios-and-system-diskette)

<span id="boot-and-capture-screen-text"></span>

## Boot PC DOS and capture the screen

This run boots PC DOS from drive **A:**, answers the date and time prompts, lists the diskette, and saves the screen.

1. Write the keystrokes to `keys.txt`. The two `\n` escapes press Enter at the date and time prompts. Then `dir\n`
   types the command and presses Enter.

   ```bash
   printf '%s' '\n\ndir\n' > keys.txt
   ```

1. Start the run:

   ```bash
   ./emuStudio -cf config/IBMPCXT5160.toml auto --no-gui --waitmax 15000 \
     --set 'device:pc-floppy.image_a="ibm-pc-xt/pcdos200.img"' \
     --set 'device:ibm-xt-board.input_file="keys.txt"' \
     --set 'device:pc-video.output_file="screen.txt"'
   ```

   The computer comes before `auto`, and the options of the run come after it.
1. Wait for the run to end. DOS never halts, so the run lasts the full 15 seconds of `--waitmax`. The log shows
   `Emulation did not finish in 15000 ms; stopping`, and the exit status is `0`.
1. Open `screen.txt`. The last rows show the end of the directory listing and the next prompt:

   ```text
   BASIC    COM    16256   3-08-83  12:00p
   BASICA   COM    25984   3-08-83  12:00p
          23 File(s)     31232 bytes free

   A>
   ```

`screen.txt` holds the 25 rows of the text screen at the moment the run ends. emuStudio removes trailing spaces from
each row and writes the characters as UTF-8. The file is empty when the program has switched to a graphics mode or
turned the picture off. To capture a monochrome run, add `--set 'device:pc-video.display="MDA"'`.

Next, adapt the diskette settings to your images:

- **Image size**: emuStudio finds the disk size from the length of the file. A file of another length stops the run with
  `must contain exactly 160, 180, 320 or 360 KiB`.
  [Supported disk sizes]({{ site.baseurl }}/ibmpcxt/pc-floppy#supported-disk-sizes)
- **Other drives**: use `image_b`, `image_c`, and `image_d` for drives **B:**, **C:**, and **D:**.
- **Writing**: diskettes are write-protected by default. Set `read_only_a=false` (or `read_only_b`, and so on) to let the
  guest write to the image file.

## Send keystrokes

The [boot example](#boot-pc-dos-and-capture-the-screen) used a file with keys. This section explains its format and
timing.

Save the keys as plain ASCII text and set `device:ibm-xt-board.input_file` to that file. emuStudio types each
character on the US keyboard layout and adds Shift for capitals and symbols. Each line ending presses Enter, and a CR LF
pair counts as one Enter. These escapes stand for other keys:

| Escape | Key or action |
|:-------|:--------------|
| `\\` | Literal backslash |
| `\n` or `\r` | Enter |
| `\t` | Tab |
| `\b` | Backspace |
| `\e` | Esc |
| `\xHH` | One raw XT scan-code byte, written as two hex digits. `\x3B` presses F1 and `\xBB` releases it, so `\x3B\xBB` taps F1. |

Any other character or escape stops the run with exit status `1` and an error such as
`Cannot read keys from keys.txt at character 2 - unknown escape \q`.

Typing starts after `device:ibm-xt-board.input_delay_ms` milliseconds of emulated time from reset. The default is
`2500`. After that, emuStudio sends at most one scan code every 20 ms of emulated time, and an ordinary key sends two:
press and release.

{: .tip }
> If keys go missing, raise `input_delay_ms` so that typing starts after the prompt appears, and raise `--waitmax` so that
> the last key arrives before the run ends. The screen file shows how far the guest got.

## Run a bundled assembly example

The `-i` option assembles a source file and loads it, and then the run starts at its entry point. This run types `5-7`
into the bundled calculator and saves its answer. The screenshot at the top of this page shows it.

1. Write the calculator input:

   ```bash
   printf '%s\n' '5-7' > calculator.txt
   ```

1. Run the example. The calculator has no boot prompts, so typing starts after 100 ms.

   ```bash
   ./emuStudio -cf config/IBMPCXT5160.toml -i examples/ibm-pc-xt/calculator.asm auto \
     --no-gui --waitmax 5000 --set 'device:ibm-xt-board.input_file="calculator.txt"' \
     --set 'device:ibm-xt-board.input_delay_ms=100' \
     --set 'device:pc-video.output_file="screen.txt"'
   ```

1. Check the result. The program halts, so the log ends with `Normal stop`, `Instruction location = 0x01BB`, and
   `Emulation completed`. The exit status is `0`, and `screen.txt` starts with:

   ```text
   Calculator: 0-255 operands, + - * /, then Enter.
   5-7
   Result: -2
   ```

The assembler writes `calculator.hex` next to the source file, so the directory of the source must be writable. To
automate another example, change the source path and write the keys that the program expects.

[Bundled examples and controls]({{ site.baseurl }}/ibmpcxt/software#run-a-bundled-assembly-example) ·
[Assemble and run without the GUI]({{ site.baseurl }}/ibmpcxt/as-8086#assemble-and-run-without-the-gui)

## Attach or boot from a fixed disk

A fixed disk needs two settings: the IBM Xebec option ROM in `device:pc-disk.option_rom` and the raw disk image in
`device:pc-disk.image_0`. Without the ROM, the run fails with `option_rom: is required if there is a disk image`.

This run boots DOS from the diskette and lists a fixed disk prepared with FDISK and FORMAT. With four diskette drives
in the preset, DOS 2.00 calls the fixed disk **E:**, so the key file types `dir e:`. Copy the ROM to
`media/ibm-pc-xt/xebec.rom` and the disk image to `media/ibm-pc-xt/xt-fixed.img` first.

```bash
printf '%s' '\n\ndir e:\n' > keys.txt

./emuStudio -cf config/IBMPCXT5160.toml auto --no-gui --waitmax 20000 \
  --set 'device:pc-floppy.image_a="ibm-pc-xt/pcdos200.img"' \
  --set 'device:pc-disk.option_rom="ibm-pc-xt/xebec.rom"' \
  --set 'device:pc-disk.image_0="ibm-pc-xt/xt-fixed.img"' \
  --set 'device:ibm-xt-board.input_file="keys.txt"' \
  --set 'device:pc-video.output_file="screen.txt"'
```

The run ends at the time limit with exit status `0`. The GLaBIOS summary at the top of `screen.txt` reports the disk
as `C:     [ 10 MB ]`, but DOS lists it as drive E:

```text
A>dir e:

 Volume in drive E has no label
 Directory of  E:\

COMMAND  COM    17664   3-08-83  12:00p
        1 File(s)  10543104 bytes free

A>
```

To boot from the fixed disk instead, leave out `device:pc-floppy.image_a`. DOS then shows the `E>` prompt. Adjust the
disk settings as needed:

- **Image size**: emuStudio finds the disk size from the length of the file.
  [Supported disk sizes]({{ site.baseurl }}/ibmpcxt/pc-disk#supported-disk-sizes)
- **Second drive**: use `image_1` and `read_only_1`.
- **Writing**: fixed disks are writable by default. Set `read_only_0=true` to protect the image file.

[Install PC DOS on a fixed disk]({{ site.baseurl }}/ibmpcxt/software#install-pc-dos-on-a-fixed-disk)

## Check the result

A script can check a run in three places: the exit status, the log, and the output files.

| Exit status | Meaning |
|:--|:--|
| `0` | The CPU stopped normally (it halted with interrupts disabled), or the run reached the time limit. |
| `1` | The computer could not start, the source did not compile or load, or the CPU stopped with an error. Invalid settings and missing files belong here. |
| `2` | The command line is wrong. |

{: .warning }
> A run that reaches `--waitmax` still exits with `0`. To recognize it, search the log for `Emulation did not finish`, or
> check the saved screen.

The log appears on standard error and in `logs/automation.log`, relative to the current directory. Each run overwrites
the file. The last lines name the address where the CPU stopped, for example `Instruction location = 0x01BB`.

[Exit status and log]({{ site.baseurl }}/application/automation#exit-status-and-log)

## Choose a `--set` target
{: #choose-a-set-target }

`--set TARGET.KEY=VALUE` overrides one plugin setting for one run and leaves the computer configuration unchanged.
Repeat the option for more settings. `VALUE` is a TOML literal, so quote strings with `"` and wrap the whole
argument in single quotes for the shell.

`TARGET` is `compiler`, `cpu`, `memory`, or `device:` followed by a device name, a device ID, or a zero-based index. The PC/XT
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
| 8 | `device:i8087-coprocessor` | `i8087-coprocessor` |
| 9 | `device:pc-parallel` | `pc-parallel` |
| 10 | `device:pc-serial-com1` | `pc-serial` |
| 11 | `device:pc-serial-com2` | `pc-serial` |
| 12 | `device:vt100-com1` | `vt100-terminal` |
| 13 | `device:vt100-com2` | `vt100-terminal` |

For example, `--set 'device:pc-video.display="MDA"'` and `--set 'device:5.display="MDA"'` both switch the display
adapter to MDA for one run.

{: .note }
> A wrong target, setting, or value stops the run with exit status `1`. The error names the reason, for example
> `Setting 'enabled' is not declared in plugin PC speaker` or
> `Setting 'display' must be one of [CGA, MDA], but is VGA`.

[Override plugin settings]({{ site.baseurl }}/application/automation#override-plugin-settings)

## Headless settings by plugin

The tables below list the settings of each plugin. **Plugin default** applies when the computer configuration omits the
setting, and **Preset value** shows what the IBM PC/XT (5160) preset sets. A dash in **Preset value** means that the preset
leaves the plugin default in place.

### Plugins without settings

`as-8086`, `pc-pic`, `pc-pit`, `pc-dma`, and `i8087-coprocessor` have no settings. Any `--set` for them stops the run.

### `8086-cpu`

| Setting | Plugin default | Preset value | Purpose and accepted values |
|:--|:--|:--|:--|
| `model` | `"8088"` | `"8088"` | CPU model: `"8086"` or `"8088"`. |
| `frequency_khz` | `4773` | `4773` | Clock frequency in kHz. |

### `byte-mem`

| Setting | Plugin default | Preset value | Purpose and accepted values |
|:--|:--|:--|:--|
| `size` | `"64K"` | `"1M"` | Memory size in bytes: a number from 1 to 16M with an optional suffix `K` or `M`, for example `"48K"`, `"1M"`, or `"0x4000"`. The PC/XT motherboard needs `"1M"`. |
| `banks` | `1` | — | Number of memory banks, `1` to `256`. |
| `common_boundary` | `0` | — | Address where the memory shared by all banks starts. |
| `images` | `[]` | — | List of memory images (Intel HEX or binary files) to load at start. |
| `image_addresses` | `[]` | — | List of load addresses of binary images, in the order of `images`. |
| `image_banks` | `[]` | — | List of banks to load the images to, in the order of `images`. |
| `rom_starts`, `rom_ends` | `[]` | — | Lists of the first and last addresses of read-only ranges. |

### `pc-floppy`

| Setting | Plugin default | Preset value | Purpose and accepted values |
|:--|:--|:--|:--|
| `image_a`, `image_b`, `image_c`, `image_d` | None | — | Diskette images mounted at start, 160, 180, 320, or 360 KiB each. |
| `read_only_a`, `read_only_b`, `read_only_c`, `read_only_d` | `true` | — | Write protection of the drive. |
| `irq` | `6` | — | Interrupt line, `0` through `7`. |
| `dma_channel` | `2` | — | DMA channel, `0` through `3`. |

### `pc-disk`

| Setting | Plugin default | Preset value | Purpose and accepted values |
|:--|:--|:--|:--|
| `option_rom` | None | — | Xebec option ROM. Required when an image is set. The file must be 512 bytes to 32 KiB in multiples of 512, start with `55 AA`, and have a valid checksum. |
| `image_0`, `image_1` | None | — | Images of drives 0 and 1 mounted at start, 5, 10, 15, or 25 MB each. |
| `read_only_0`, `read_only_1` | `false` | — | Write protection of the drive. |
| `irq` | `5` | — | Interrupt line, `0` through `7`. |
| `dma_channel` | `3` | — | DMA channel, `0` through `3`. |

### `pc-video`

| Setting | Plugin default | Preset value | Purpose and accepted values |
|:--|:--|:--|:--|
| `display` | `"CGA"` | `"CGA"` | Display adapter: `"CGA"` or `"MDA"`. |
| `no_artwork` | `false` | `false` | Hides the pictures of the monitor and the keyboard in the window. It has no effect without windows. |
| `cga_flicker` | `false` | `false` | Copies the timing and picture faults of the original CGA. |
| `output_file` | None | — | File that receives the final text screen when the run ends. |

### `pc-speaker`

| Setting | Plugin default | Preset value | Purpose and accepted values |
|:--|:--|:--|:--|
| `volume` | `100` | — | Volume from `0` to `100` percent. |

### `ibm-xt-board`

| Setting | Plugin default | Preset value | Purpose and accepted values |
|:--|:--|:--|:--|
| `firmware` | `"ibm-pc-xt/xt-bios.bin"` | `"ibm-pc-xt/xt-bios.bin"` | System BIOS ROM of 8, 16, 32, 40, or 64 KiB. Headless runs need the file. |
| `ram_kb` | `640` | — | Conventional RAM in KiB, `64` to `640` in steps of 16. |
| `input_file` | None | — | File with keys typed after start. See [Send keystrokes](#send-keystrokes). |
| `input_delay_ms` | `2500` | — | Emulated milliseconds from reset before typing starts. Must not be negative. |

### `pc-parallel`

| Setting | Plugin default | Preset value | Purpose and accepted values |
|:--|:--|:--|:--|
| `enabled_3bc`, `enabled_378`, `enabled_278` | `true` | `true` | Installs the printer port at `3BCh`, `378h`, or `278h`. |
| `output_file_3bc`, `output_file_378`, `output_file_278` | None | — | File for the bytes printed to that port. New output is appended. |

### `pc-serial`

| Setting | Plugin default | Preset value | Purpose and accepted values |
|:--|:--|:--|:--|
| `port` | `"COM1"` | `"COM1"` (`pc-serial-com1`), `"COM2"` (`pc-serial-com2`) | Serial port: `"COM1"` or `"COM2"`. |
| `mode` | `"TERMINAL"` | `"TERMINAL"` | `"TERMINAL"` connects the VT100 terminal, `"FILES"` uses the files below, and `"LOOPBACK"` returns each sent byte to the port. |
| `input_file` | None | — | In `"FILES"` mode, bytes the guest receives. |
| `output_file` | None | — | In `"FILES"` mode, bytes the guest sends. The file is overwritten. |

### `vt100-terminal`

| Setting | Plugin default | Preset value | Purpose and accepted values |
|:--|:--|:--|:--|
| `input_file` | `"-"` | `""` | File with the keyboard input for the terminal. `"-"` reads the console, and `""` gives no input. |
| `output_file` | `"-"` | `""` | File for the terminal output. `"-"` writes to the console, and `""` writes nothing. |
| `columns` | `80` | — | Terminal width in characters. |
| `rows` | `24` | — | Terminal height in rows. |
| `enter_key` | `"LF"` | `"CR"` | Character that the <kbd>Enter</kbd> key sends: `"LF"` or `"CR"`. It doesn't change bytes from a file. |
| `window_title` | None | `"COM1 terminal"` (`vt100-com1`), `"COM2 terminal"` (`vt100-com2`) | Title of the window. It has no effect without windows. |
