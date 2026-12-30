---
layout: default
title: Device "88-hdsk"
nav_order: 9
parent: MITS Altair8800
permalink: /altair8800/88-hdsk
---

{% include analytics.html category="Altair8800" %}

# Altair hard-disk controllers

The `88-hdsk` plugin connects hard disks to the Altair 8800. A disk is an image file on your computer. This page describes
the two emulated controllers, work with images and CP/M files, programming, and settings.

The controllers suit different software:

- The **SIMH** controller is a simple block device of the SIMH AltairZ80 emulator. No such hardware existed. It has 16
  drives, and it copies whole sectors between an image and the memory through one CPU port, `FDh`. Use it for CP/M
  disks made for AltairZ80.
- The **MITS** controller emulates the real hard disk from MITS. It has four drives, each with a removable and a fixed
  disk, and it is connected through the [88-4PIO]({{ site.baseurl }}/altair8800/88-pio) board. Use it for original
  software, such as Altair Hard Disk BASIC.

The bundled computers use the MITS controller. A newly added plugin uses the SIMH controller.

![Original MITS Altair hard-disk controller in its blue cabinet, with a key switch and AC and DC power indicators]({{ site.baseurl }}/assets/altair8800/88-hdsk-controller.jpg){: style="max-width: 640px; width: 100%;" }

*MITS hard-disk controller, the device that the MITS mode emulates. Photo from the [deramp.com hardware archive][hardware-photos]{:target="_blank"}.*

## Original manuals

- [MITS hard-disk installation and operating manuals](https://altairclone.com/altair_manuals.htm){:target="_blank"}
- [Datakeeper controller and Pertec drive photographs][hardware-photos]{:target="_blank"}
- [SIMH AltairZ80 hardware reference](https://schorn.ch/altair.html){:target="_blank"}

<span id="open-and-use-the-device"></span>

## 88-HDSK Window

In **Emulator → Peripheral devices**, select **Altair HDSK** and choose **Show device...**. The left side lists the
drives. The right side shows the geometry and the CP/M files of the selected drive. The drives depend on the controller.

The SIMH controller has 16 drives, named A to P. You can change the geometry of each one.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 783px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-hdsk-gui.png" alt="Hard-disk window with the SIMH controller, a mounted image, its geometry and CP/M files">
  <span class="circle" style="left: 17.4%; top: 7.19%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 16.12%; top: 23.48%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 50.1%; top: 28.99%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 52.65%; top: 54.49%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 97.92%; top: 86.81%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 17.47%; top: 95.07%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 98.5%; top: 7.19%;" aria-hidden="true">7</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Toolbar**. **Mount...** inserts an image into the selected drive, **Unmount** removes it. **New image...** creates an empty disk, and **New CP/M image...** creates a disk with an empty CP/M file system. |
| <span class="circle">2</span> | **Drives A–P**. Select a drive to see its details. With **Write protect** checked, the computer gets an error when it writes to the disk. |
| <span class="circle">3</span> | **Geometry**. Set the sector size and sectors per track. The change takes effect at once. The number of tracks follows from the size of the image. |
| <span class="circle">4</span> | **CP/M files**. Read the directory of the disk with the user area of each file. |
| <span class="circle">5</span> | **File buttons**. [Copy files](#copy-cpm-files) between the image and your computer, or delete them. |
| <span class="circle">6</span> | **Last operation**. See the drive, track, and sector that the computer read or wrote last. |
| <span class="circle">7</span> | **Always on top**. Keep the window above the other windows. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **Altair HDSK** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window.

<figure class="guide-screenshot" style="--screenshot-width: 858px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-hdsk-terminal.png" alt="Hard-disk window in the terminal version with the SIMH controller, a mounted image, its geometry, and CP/M files">
  <span class="circle" style="left: 70.5%; top: 10.7%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 4.2%; top: 33.9%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 60%; top: 28.5%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 56.8%; top: 39.3%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 88.3%; top: 76.8%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 24.2%; top: 82.2%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Buttons**. **Mount...** (<kbd>Ctrl+O</kbd>) inserts an image into the selected drive, **Unmount** removes it. **New image...** creates an empty disk, and **New CP/M image...** creates a disk with an empty CP/M file system. |
| <span class="circle">2</span> | **Drives A–P**. Select a drive with the arrow keys to see its details. <kbd>Space</kbd> in the column **Write protect** protects the disk; the computer then gets an error when it writes to it. |
| <span class="circle">3</span> | **Geometry**. Set the sector size and sectors per track. The change takes effect at once. The number of tracks follows from the size of the image. |
| <span class="circle">4</span> | **CP/M files**. Read the directory of the disk with the user area of each file. |
| <span class="circle">5</span> | **File buttons**. [Copy files](#copy-cpm-files) between the image and your computer, or delete them. |
| <span class="circle">6</span> | **Last operation**. See the drive, track, and sector that the computer read or wrote last. |

</div>
</div>

{: .note}
These letters are not the CP/M drive letters. For example, CP/M 2.2 for AltairZ80 uses A: to H: for floppy disks, so
hard-disk drive A is I: in CP/M.

### MITS drives

The MITS controller has four drives, numbered 0 to 3. Each has a **removable** and a **fixed** disk with its own image. The
geometry cannot change.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 855px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-hdsk-mits-gui.png" alt="Hard-disk window with the MITS controller and an image in the removable disk of drive 0">
  <span class="circle" style="left: 15.91%; top: 6.9%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 23.93%; top: 23.48%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 53.28%; top: 28.12%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 58.6%; top: 57.68%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 97.96%; top: 86.81%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 16.12%; top: 95.07%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 98.6%; top: 7.48%;" aria-hidden="true">7</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Toolbar**. **Mount...** inserts an image into the selected drive, **Unmount** removes it. **New image...** creates an empty disk, and **New CP/M image...** creates a disk with an empty CP/M file system. |
| <span class="circle">2</span> | **Drives 0–3**. Select the removable or fixed disk of a drive. With **Write protect** checked, the computer gets an error when it writes to the disk. |
| <span class="circle">3</span> | **Geometry**. Read the heads, sector size, sectors per track, and tracks of the disk. |
| <span class="circle">4</span> | **CP/M files**. Read the directory of the disk with the user area of each file. |
| <span class="circle">5</span> | **File buttons**. [Copy files](#copy-cpm-files) between the image and your computer, or delete them. |
| <span class="circle">6</span> | **Last operation**. Read the last command of the controller, its unit and buffer, and the resulting status. |
| <span class="circle">7</span> | **Always on top**. Keep the window above the other windows. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **Altair HDSK** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window.

<figure class="guide-screenshot" style="--screenshot-width: 957px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-hdsk-mits-terminal.png" alt="Hard-disk window in the terminal version with the MITS controller and an image in the removable disk of drive 0">
  <span class="circle" style="left: 63.2%; top: 9.3%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 5.8%; top: 38%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 65%; top: 38%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 62.2%; top: 50%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 90.4%; top: 74%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 21.8%; top: 80.1%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Buttons**. **Mount...** (<kbd>Ctrl+O</kbd>) inserts an image into the selected drive, **Unmount** removes it. **New image...** creates an empty disk, and **New CP/M image...** creates a disk with an empty CP/M file system. |
| <span class="circle">2</span> | **Drives 0–3**. Select the removable or fixed disk of a drive with the arrow keys. <kbd>Space</kbd> in the column **Write protect** protects the disk; the computer then gets an error when it writes to it. |
| <span class="circle">3</span> | **Geometry**. Read the heads, sector size, sectors per track, and tracks of the disk. |
| <span class="circle">4</span> | **CP/M files**. Read the directory of the disk with the user area of each file. |
| <span class="circle">5</span> | **File buttons**. [Copy files](#copy-cpm-files) between the image and your computer, or delete them. |
| <span class="circle">6</span> | **Last operation**. Read the last command of the controller, its unit and buffer, and the resulting status. |

</div>
</div>

### Mount a disk image {#images-and-geometry}

1. Make a copy of the image if you want to keep the original. The computer writes directly to the mounted file.
2. Select a drive and click **Mount...**, or double-click the drive, and choose the image. Its name appears in the
   **Image** column.
3. With the SIMH controller, check **Sector size** and **Sectors per track**. Most AltairZ80 images use the default
   values, 128 bytes and 32 sectors. With the MITS controller, the image must have exactly 4,988,928 bytes.

emuStudio saves the mounted images, their geometry, and write protection in the computer settings, and mounts them again
when you open the computer.

## Copy CP/M files

The window can read and write files in a CP/M file system, so you can move programs and texts to the Altair without
a terminal transfer. Each controller supports one disk format:

| Controller | Format | Example of a system |
|---|---|---|
| SIMH | 8 MiB: 2,048 tracks, 32 sectors, 128 bytes in a sector | [CP/M 2.2 for AltairZ80][simh-cpm]{:target="_blank"} |
| MITS | 4,988,928 bytes: 406 tracks, two sides, 24 sectors, 256 bytes in a sector | [CP/M 2.2 for the 88-HDSK by Mike Douglas][mits-cpm]{:target="_blank"} |

To copy files from your computer to CP/M:

1. Pause the emulation at the CP/M prompt, so the computer does not write to the disk at the same time.
2. Select the drive and click **Upload...**. For a new data disk, click **New CP/M image...** first.
3. Choose one or more files with 8.3 names, such as `HELLO.TXT`. They appear in the list in user area 0. If a
   file with the same name is on the disk, or the files do not fit, nothing is copied.
4. Run the emulation again and press <kbd>Ctrl</kbd>+<kbd>C</kbd> at the prompt. CP/M reads the directory again.
5. Use the file. For example, `TYPE I:HELLO.TXT` prints it from the first drive in CP/M 2.2 for AltairZ80.

The other buttons work with the selected files. **Download...** copies them to a directory of your computer and
**Delete** removes them after you confirm. Hold <kbd>Ctrl</kbd> or <kbd>Shift</kbd> to select more files. Downloaded files
from other user areas go to subdirectories, for example `user-3`, and existing files are never overwritten. After CP/M
changes the disk, click **Refresh** to read the directory again.

## Program the SIMH controller {#command-packet}

A program controls the SIMH hard disk through one CPU port, `FDh`. It writes a command and its parameters to the port and
reads the result from the same port. The commands are described first, then an [example](#read-example) reads a sector.

|---
| Command | Operation
|-|-
|`01h` | Reset controller
|`02h` | Read one sector into guest memory
|`03h` | Write one sector from guest memory
|`04h` | Return drive parameters
|---

### Read or write a sector

Read and write use a packet of seven bytes: command, drive number, sector number, 16-bit little-endian track number, and
16-bit little-endian DMA address. All numbers start at 0. The transfer happens when the program
**reads the port after it wrote all seven bytes**. The result is `00h` on success, or `01h` if the drive is empty, the
image is write-protected, or the file cannot be used. If the program writes another byte instead of reading the result,
the controller forgets the packet.

The controller does not report wrong numbers. It uses drive 0, sector 0, or track 0 instead of a number that is too high,
so check the values in your program. An address above `FFFFh` continues at `0000h`. Reading into ROM changes nothing.

A sector beyond the end of the image file reads as `E5h` bytes, the content of an empty CP/M disk. Writing such a sector
extends the file. An empty image has 2,048 tracks.

### Get drive parameters

Write the command `04h` and the drive number, then read 19 bytes from the port. Most of them are the CP/M disk parameter
block, so a BIOS can use them directly.

|---
| Byte offsets | Field | Meaning
|-|-|-
| 0–1 | SPT | 128-byte logical records per track, little-endian
| 2 | BSH | `5` (4 KiB allocation blocks)
| 3 | BLM | `1Fh`
| 4 | EXM | `1`
| 5–6 | DSM | Allocation block count minus 1, little-endian; derived from image capacity after six reserved tracks
| 7–8 | DRM | `03FFh` (1,024 directory entries minus 1)
| 9–10 | AL0, AL1 | `FFh`, `00h`
| 11–12 | CKS | `0000h`
| 13–14 | OFS | `0006h` reserved tracks
| 15 | PSH | `log2(sectorSize / 128)`
| 16 | PHM | `sectorSize / 128 - 1`
| 17–18 | Sector size | Physical sector size in bytes, little-endian
|---

A controller reset discards an unfinished packet. Mounted images and their geometry stay.

### Read example

This program reads sector 0 of track 0 from drive A to the address `2000h` and leaves the result in the register A:

```asm
mvi a, 2
out 0FDh
xra a
out 0FDh     ; drive 0
out 0FDh     ; sector 0
out 0FDh     ; track low
out 0FDh     ; track high
out 0FDh     ; DMA low
mvi a, 20h
out 0FDh     ; DMA high
in 0FDh      ; execute transfer and read status
hlt
```

Mount an image to drive A before you run it. When the program halts, A is 0 and the
[memory window]({{ site.baseurl }}/altair8800/byte-mem) shows the sector at `2000h`.

## MITS hard-disk mode

The MITS controller does not use the port `FDh` or the packets above. A program talks to it through the
[88-4PIO]({{ site.baseurl }}/altair8800/88-pio) board, which needs at least two PIAs. It writes commands to the
controller and exchanges data through four buffers of 256 bytes: the controller reads a sector into a buffer, and the
program then copies the buffer through the parallel port. Use software written for the MITS hard disk, for example
[Altair Hard Disk BASIC]({{ site.baseurl }}/altair8800/software).

Reset clears the state of the controller. The images stay mounted.

To use the MITS controller in your own computer:

1. Add `88-hdsk` and `88-pio` to the computer schema and connect them. Connect `88-pio` to the CPU.
2. In **Emulation → Settings...**, set **Board** of MITS 88-PIO to `88-4PIO` and **Controller** of Altair HDSK to `MITS`.
3. Open the computer again. The device window shows drives 0 to 3.

### Use the SIMH controller

The bundled computers have the MITS controller. CP/M disks made for AltairZ80 need the SIMH one:

1. Open the [computer schema]({{ site.baseurl }}/application/computer-schema) of the Altair.
2. Select `88-hdsk` and set **Controller** to `SIMH` in the **Settings** table.
3. Delete the connection between `88-hdsk` and `88-pio`. Connect `88-hdsk` to the CPU and to the memory.
4. Save the schema and open the computer. The 88-HDSK window shows drives A to P.

## Configuration

Mount images in the [device window](#images-and-geometry). To change the controller or the images mounted at start, choose
**Emulation → Settings...** and select **Altair HDSK**. The changes take effect when you open the computer next time.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 680px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-hdsk-settings.png" alt="Settings dialog with Altair HDSK selected, showing the controller, disk images and write protection">
  <span class="circle" style="left: 19%; top: 37.57%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 40.54%; top: 14%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 57.38%; top: 21.29%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 51.72%; top: 52.43%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 88.78%; top: 97%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **Altair HDSK** under **Devices**. |
| <span class="circle">2</span> | **Controller**. Choose `SIMH` or `MITS`. The controllers need different connections in the computer schema. |
| <span class="circle">3</span> | **Disk images mounted at start**. Select a drive and click **Edit...** to set its image, or **Clear** to leave the drive empty. Each row shows the SIMH drive and the MITS disk. |
| <span class="circle">4</span> | **Write-protected drives**. Set the protection of each drive the same way. |
| <span class="circle">5</span> | **Save**. Save the settings to the computer configuration file. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#change-settings-in-a-terminal), choose
**Settings** on the main screen and select **Altair HDSK** in the list. Two pictures show the settings, because they
need scrolling.

<figure class="guide-screenshot" style="--screenshot-width: 912px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-hdsk-settings-terminal.png" alt="Settings dialog in the terminal version with Altair HDSK selected and its settings on the right side">
  <span class="circle" style="left: 13.93%; top: 52.42%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 24.84%; top: 23.17%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 24.84%; top: 33.04%;" aria-hidden="true">3</span>
</figure>

<figure class="guide-screenshot" style="--screenshot-width: 912px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-hdsk-settings-terminal-2.png" alt="Settings dialog in the terminal version with Altair HDSK selected, scrolled down to the next settings">
  <span class="circle" style="left: 24.84%; top: 23.17%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 82.07%; top: 88.78%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **Altair HDSK** under **Devices**. |
| <span class="circle">2</span> | **Controller**. Choose `SIMH` or `MITS`. The controllers need different connections in the computer schema. |
| <span class="circle">3</span> | **Disk images mounted at start**. Select a drive and choose **Edit…** to set its image, or **Clear** to leave the drive empty. Each row shows the SIMH drive and the MITS disk. |
| <span class="circle">4</span> | **Write-protected drives**. Set the protection of each drive the same way. |
| <span class="circle">5</span> | **Save**. Save the settings to the computer configuration file. |

</div>
</div>

Scroll down for the sector sizes and sectors per track of SIMH drives.

### Configuration file

The same settings are in the `settings` table of the device in the computer configuration file.

|---
|Name | Type | Default value | Valid values | Description
|-|:-----|-|-|-
|`controller_type` | `string` | `"SIMH"` | `"SIMH"`, `"MITS"` | Emulated controller. The bundled computers use `"MITS"`.
|`images` | list of `string` | empty | List of up to 16 paths | Images mounted when the computer opens. An empty path leaves the drive empty. Relative paths start in the `media/` directory of emuStudio.
|`read_only` | list of `boolean` | empty | List of up to 16 `true`/`false` values | Write protection of drives. A missing item means `false`.
|`sector_sizes` | list of `integer` | empty | List of up to 16 numbers: 128, 256, 512, 1024 | Bytes in a sector (`SIMH` only). A missing item or 0 means 128.
|`sectors_per_track` | list of `integer` | empty | List of up to 16 numbers, 1–255 | Sectors in a track (`SIMH` only). A missing item or 0 means 32.
|---

The order of SIMH items is A to P. The order of MITS items is drive 0 removable, drive 0 fixed, drive 1 removable, and so
on, up to 8 items. For example, these settings mount both disks of drive 0:

```toml
[DEVICE.settings]
controller_type = "MITS"
images = ["disks/system.dsk", "disks/data.dsk"]
```

If an image cannot be mounted at start, emuStudio shows an error and leaves the drive empty.

[mits-cpm]: https://deramp.com/downloads/altair/software/hard_disk/CPM/
[simh-cpm]: https://schorn.ch/altair_4.php
[hardware-photos]: https://deramp.com/downloads/mfe_archive/010-S100%20Computers%20and%20Boards/00-MITS/30-Disk%20Storage%20Devices/25-88-HDSK%20Hard%20Disk/Images/
