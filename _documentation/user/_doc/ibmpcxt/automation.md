---
layout: default
title: Automation
nav_order: 2
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/automation
---

{% include analytics.html category="IBMPCXT" %}

# Automation for IBM PC/XT (5160)

![Headless emuStudio run for IBM PC/XT (5160)]({{ site.baseurl }}/assets/ibmpcxt/headless-automation.png)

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

## Headless settings by plugin

Use the keys in the corresponding compiler, CPU, memory, or device settings table. To override a value for one run, use [per-run settings]({{ site.baseurl }}/application/automation#override-plugin-settings). When the same device occurs more than once, use its zero-based position in the device list.

### `as-8086`

There are no plugin-specific configuration keys for headless operation.

### `i8086-cpu`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `frequency_khz` | — | CPU frequency (kHz). Type is integer. |
| `model` | `"8088"` | CPU model. Values are `"8086"`, `"8088"`. |

### `byte-mem`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `banksCount` | `1` | Number of banks. Type is integer. |
| `commonBoundary` | `0` | Common memory boundary. Type is integer. |
| `imageAddress0` | — | Image address 0. Type is integer. |
| `imageAddress1` | — | Image address 1. Type is integer. |
| `imageAddress2` | — | Image address 2. Type is integer. |
| `imageAddress3` | — | Image address 3. Type is integer. |
| `imageBank0` | `0` | Image bank 0. Type is integer. |
| `imageBank1` | `0` | Image bank 1. Type is integer. |
| `imageBank2` | `0` | Image bank 2. Type is integer. |
| `imageBank3` | `0` | Image bank 3. Type is integer. |
| `imageName0` | — | Image file 0. Type is string. |
| `imageName1` | — | Image file 1. Type is string. |
| `imageName2` | — | Image file 2. Type is string. |
| `imageName3` | — | Image file 3. Type is string. |
| `memorySize` | `65536` | Memory size (bytes). Type is integer. |
| `ROMfrom0` | — | ROM start address 0. Type is integer. |
| `ROMfrom1` | — | ROM start address 1. Type is integer. |
| `ROMfrom2` | — | ROM start address 2. Type is integer. |
| `ROMfrom3` | — | ROM start address 3. Type is integer. |
| `ROMto0` | — | ROM end address 0. Type is integer. |
| `ROMto1` | — | ROM end address 1. Type is integer. |
| `ROMto2` | — | ROM end address 2. Type is integer. |
| `ROMto3` | — | ROM end address 3. Type is integer. |
| `size` | `"64K"` | Memory size. Type is string. |

### `pc-pic`

There are no plugin-specific configuration keys for headless operation.

### `pc-pit`

There are no plugin-specific configuration keys for headless operation.

### `pc-dma`

There are no plugin-specific configuration keys for headless operation.

### `pc-floppy`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `dmaChannel` | `2` | DMA channel. Values are `0`, `1`, `2`, `3`. |
| `irq` | `6` | IRQ. Values are `0`, `1`, `2`, `3`, `4`, `5`, `6`, `7`. |
| `imageFileName` | `""` | Disk image file. Type is string. |
| `imageFileNameB` | `""` | Disk image file B. Type is string. |
| `imageFileNameC` | `""` | Disk image file C. Type is string. |
| `imageFileNameD` | `""` | Disk image file D. Type is string. |
| `readOnly` | `true` | Read only. Type is boolean. |
| `readOnlyB` | `true` | Read only B. Type is boolean. |
| `readOnlyC` | `true` | Read only C. Type is boolean. |
| `readOnlyD` | `true` | Read only D. Type is boolean. |
| `sectors` | `720` | Disk size (sectors). Values are `320`, `360`, `640`, `720`. |
| `sectorsB` | `720` | Disk size (sectors) B. Values are `320`, `360`, `640`, `720`. |
| `sectorsC` | `720` | Disk size (sectors) C. Values are `320`, `360`, `640`, `720`. |
| `sectorsD` | `720` | Disk size (sectors) D. Values are `320`, `360`, `640`, `720`. |

### `pc-disk`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `firmwareFileName` | `""` | Option ROM image. Type is string. |
| `imageFileName` | `""` | Disk image file. Type is string. |
| `imageFileName1` | `""` | Disk image file 1. Type is string. |
| `readOnly` | `false` | Read only. Type is boolean. |
| `readOnly1` | `false` | Read only 1. Type is boolean. |
| `sectors` | `20808` | Disk size (sectors). Values are `10404`, `20808`, `31212`, `51000`. |
| `sectors1` | `20808` | Disk size (sectors) 1. Values are `10404`, `20808`, `31212`, `51000`. |
| `irq` | `5` | Interrupt channel. Type is integer. |
| `dmaChannel` | `3` | DMA channel. Type is integer. |

### `pc-video`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `display` | `"CGA"` | Display adapter. Values are `"CGA"`, `"MDA"`. |
| `outputFileName` | `""` | Screen text output file. Type is string. |

### `pc-speaker`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `enabled` | `true` | Enabled. Type is boolean. |
| `volumePercent` | `100` | Volume from 0 to 100 percent. Type is integer. |

### `ibm-xt-board`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `firmwareFileName` | `"xt-bios.bin"` | BIOS image. Type is string. |
| `inputDelayMillis` | `2500` | Keyboard input delay (ms). Type is integer. |
| `inputFileName` | `""` | Keyboard input file. Type is string. |
| `conventionalRamKiB` | `640` | Conventional RAM in KiB. Type is integer. |

### `i8087-coprocessor`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `enabled` | `true` | Enabled. Type is boolean. |

### `pc-parallel`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `enabled3bc` | `true` | Port 3BCh enabled. Type is boolean. |
| `enabled378` | `true` | Port 378h enabled. Type is boolean. |
| `enabled278` | `true` | Port 278h enabled. Type is boolean. |
| `captureFile3bc` | `""` | Port 3BCh capture file. Type is string. |
| `captureFile378` | `""` | Port 378h capture file. Type is string. |
| `captureFile278` | `""` | Port 278h capture file. Type is string. |

### `pc-serial`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `enabled` | `true` | Serial port enabled. Type is boolean. |
| `port` | `"COM1"` | Serial port. Values are `"COM1"`, `"COM2"`. |
| `mode` | `"TERMINAL"` | Connection. Values are `"TERMINAL"`, `"FILES"`, `"LOOPBACK"`. |
| `inputFileName` | `""` | Raw input file. Type is string. |
| `outputFileName` | `""` | Raw output file. Type is string. |

### `vt100-terminal`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `columns` | `80` | Columns. Type is integer. |
| `inputFileName` | `"vt100-terminal.in"` | Input file. Type is string. |
| `inputReadDelayMillis` | `0` | Input delay (ms). Type is integer. |
| `outputFileName` | `"vt100-terminal.out"` | Output file. Type is string. |
| `rows` | `24` | Rows. Type is integer. |
