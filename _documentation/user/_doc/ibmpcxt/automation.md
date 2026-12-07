---
layout: default
title: Automation
nav_order: 2
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/automation
---

{% include analytics.html category="IBMPCXT" %}

# Automation

## Boot and capture screen text

Use [automation]({{ site.baseurl }}/application/automation) with `--no-gui` to boot the PC/XT and capture its
final screen text. The example uses a GLaBIOS ROM saved as `xt-bios.bin` and a bootable 360 KiB diskette image saved
as `pcdos.img`. Relative paths are resolved from the directory where you run emuStudio.

```bash
./emuStudio automation --no-gui --computer-name 'IBM PC/XT (5160)' \
  --set 'device:ibm-xt-board.firmwareFileName="xt-bios.bin"' \
  --set 'device:pc-floppy.imageFileName="pcdos.img"' \
  --set 'device:pc-video.outputFileName="screen.txt"' \
  --waitmax 15000
```

For a different [floppy size]({{ site.baseurl }}/ibmpcxt/pc-floppy#supported-disk-sizes), set the sector count
to the image size in bytes divided by 512. For a 180 KiB image, add `--set device:pc-floppy.sectors=360`.
The default for a 360 KiB image is 720 sectors.

`--waitmax` limits the run in milliseconds. When DOS is waiting for input, automation stops at the limit and
reports `TIMED_OUT`. At shutdown, `screen.txt` contains the final visible text rows in UTF-8.
In graphics mode the text file is empty. Set `device:pc-video.display="MDA"` to
capture a monochrome run.

The floppy settings above apply to drive **A:**. Append the drive letter for **B:**, **C:**, or **D:**.
For example, set `device:pc-floppy.imageFileNameB` to supply drive **B:**'s image and
`device:pc-floppy.sectorsB` to set its geometry.

## Send keystrokes

Save your keystrokes as plain ASCII text and set `device:ibm-xt-board.inputFileName` to that file.
emuStudio types printable characters using the US keyboard layout. Each line ending presses Enter,
including a final newline at the end of the file.

| Escape | Key or action |
|:-------|:--------------|
| `\\` | Literal backslash |
| `\n` or `\r` | Enter |
| `\t` | Tab |
| `\b` | Backspace |
| `\e` | Esc |
| `\xHH` | One raw XT set-1 scan-code byte written with two hex digits. For example, `\x3B\xBB` presses and releases F1. |

This example presses Enter twice at the PC DOS date and time prompts.

```bash
printf '%s' '\n\n' > enter.txt
```

Add `--set 'device:ibm-xt-board.inputFileName="enter.txt"'` to the boot command. Set
`device:ibm-xt-board.inputDelayMillis` to start input after the boot prompts appear. It counts emulated
milliseconds from reset and defaults to 2500. Use the screen capture to tune the delay and allow enough time
with `--waitmax` for all keystrokes to reach the guest.

## Run a bundled assembly example

Use `--input-file` to compile an example and start at its entry point. The headless PC/XT preset needs the path
to a system BIOS ROM. The example below runs the calculator with scripted input and captures its result.

From a writable emuStudio installation directory containing `xt-bios.bin`, write `5-7` followed by a
newline to a text file and run the calculator.

```bash
printf '%s\n' '5-7' > calculator.txt

./emuStudio automation --no-gui --computer-name 'IBM PC/XT (5160)' \
  --input-file examples/ibm-pc-xt/calculator.asm \
  --set 'device:ibm-xt-board.firmwareFileName="xt-bios.bin"' \
  --set 'device:ibm-xt-board.inputFileName="calculator.txt"' \
  --set 'device:ibm-xt-board.inputDelayMillis=100' \
  --set 'device:pc-video.display="CGA"' \
  --set 'device:pc-video.outputFileName="screen.txt"' \
  --waitmax 5000
```

The calculator ends with `NORMAL_STOP`. Open `screen.txt` to see `Result: -2`. To automate another example,
change the source path and supply the keys for that program.

[Bundled examples and controls]({{ site.baseurl }}/ibmpcxt/software#run-a-bundled-assembly-example)

## Attach or boot from a fixed disk

Set `device:pc-disk.firmwareFileName` to the IBM Xebec option ROM and `device:pc-disk.imageFileName` to
the raw disk image. To boot a prepared fixed disk, leave `device:pc-floppy.imageFileName` empty.

For another [fixed-disk size]({{ site.baseurl }}/ibmpcxt/pc-disk#supported-disk-sizes), set
`device:pc-disk.sectors` to the image size in bytes divided by 512. The default is 20,808 sectors.
Set the drive's `readOnly` to `true` to protect its image.
