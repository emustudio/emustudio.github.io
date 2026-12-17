---
layout: default
title: Device "zxspectrum-beta128"
nav_order: 12
parent: ZX Spectrum
permalink: /zxspectrum/zxspectrum-beta128
---

{% include analytics.html category="ZXSpectrum" %}

# Beta 128 Disk

The Beta 128 Disk (`zxspectrum-beta128`) is the floppy-disk interface of the **Pentagon 128K (1991)** computer.
Technology Research's original Beta 128 added an FD1793 disk controller and the TR-DOS operating system to the
Spectrum, and Pentagon boards built the same circuit in. This page first shows how to mount a disk and start TR-DOS,
then covers the disk tool, the I/O ports, and the configuration. The plugin provides:

- **Drive A.** One drive for raw TRD images. Writes go straight to the image file.
- **TR-DOS ROM paging.** The interface's 16 KiB ROM replaces the BASIC ROM while TR-DOS runs.
- **Controller ports.** The FD1793 command, track, sector, and data registers, plus the Beta system register.
- **Disk tool.** `bin/zxspectrum-beta128` creates TRD images and copies files in and out as Hobeta files.

![Beta Disk interface clone without ROM chips]({{ site.baseurl }}/assets/zxspectrum/beta-disk-interface.jpg)

[Photo by Batareikin](https://commons.wikimedia.org/wiki/File:Beta-Disk_Interface_card.jpg), released into the public domain.

## Original manuals

- [ZX Spectrum software, disk interface, and hardware documentation](https://worldofspectrum.org/faq/resources/documents.htm)

## Beta 128 Disk window

The window shows the image in drive A and lets you swap disks while the computer runs. To open it, select
**Beta 128 Disk** in **Emulator → Peripheral devices** and click **Show device…**.

<figure class="guide-screenshot" style="--screenshot-width: 540px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/beta128-disk-drive.png" alt="Beta 128 drive A with a writable TRD image mounted">
  <span class="circle" style="left: 23%; top: 43%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 23%; top: 58%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 67%; top: 74%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 90%; top: 74%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Disk image**. The name of the mounted TRD file. Empty when the drive is empty. |
| <span class="circle">2</span> | **Status**. **Writable**, or **Write-protected** when the host file is read-only. |
| <span class="circle">3</span> | **Mount…**. Select a TRD image. It replaces the image already in the drive. |
| <span class="circle">4</span> | **Eject**. Remove the image and release the file. |

<span id="mount-a-trd-image-and-start-tr-dos"></span>

### Mount a TRD image and start TR-DOS

These steps assume the Pentagon ROMs and `trdos.rom` are set, as
[Models and ROM setup]({{ site.baseurl }}/zxspectrum/models#choose-rom-files-in-the-computer-editor) describes.

1. Open the **Pentagon 128K (1991)** computer.
2. In the **Beta 128 Disk** window, click **Mount…** and select a TRD image. The **Disk image** field shows the
   filename.
3. Open **Spectrum ULA** and click **Run**. The Pentagon boot menu appears.
4. Press <kbd>Shift</kbd>+<kbd>6</kbd> until **TR-DOS** is highlighted, then press <kbd>Enter</kbd>. The `A>`
   prompt appears.
5. Enter `CAT` to list the files on the disk. To type `CAT`, press <kbd>Shift</kbd>+<kbd>Ctrl</kbd>, release both
   keys, press <kbd>Ctrl</kbd>+<kbd>9</kbd>, then press <kbd>Enter</kbd>.

To run a BASIC program from the disk, enter `RUN "name"`. To try a ready-made disk, follow
[Int Skip (TR-DOS disk)]({{ site.baseurl }}/zxspectrum/software#run-int-skip-trd). It runs
`media/zx-spectrum/int-skip/int_skip.trd` from the emuStudio installation.

{: .note }
emuStudio locks a mounted image. Click **Eject** before you change the file with another program or with the
[disk tool](#create-and-manage-trd-images).

<span id="manage-a-trd-image-from-the-command-line"></span>

## Create and manage TRD images

The disk tool prepares TRD images on the host. Use it to create blank disks and to copy files between the host and a
disk image. Run `bin/zxspectrum-beta128` from the emuStudio installation directory, or `bin\zxspectrum-beta128.bat`
on Windows. Pass the image with `-i` or `--image`, followed by one command.

{: .warning }
TR-DOS `FORMAT` fails in emuStudio, because a TRD file stores sectors, not whole tracks. Create blank disks with
`create` instead.

| Command | What it does |
|---|---|
| `create` | Creates an empty TRD. The default is 80 cylinders and two sides. Choose 40 or 80 with `--cylinders` and one or two with `--sides`. Set a label of up to eight characters with `--label`; the default is `EMU`. |
| `info` | Shows the disk label, cylinders, sides, file count, and free sectors. |
| `list` or `ls` | Lists each file's name, type, start value, length, and sector count. |
| `copy-in SOURCE` | Imports a Hobeta file with its original name and type. To import raw bytes as a CODE file, add `--name NAME --load-address ADDRESS`. |
| `copy-out NAME DESTINATION` | Exports the named file as a Hobeta file. Add `--type C` to pick the CODE file when several files share the name. |
| `remove NAME` or `rm NAME` | Marks the named file deleted. Add `--type` the same way as for `copy-out`. |

A Hobeta file holds one TR-DOS file with a 17-byte header that keeps its name, type, and start address. Hobeta files
use extensions such as `.$C` for CODE and `.$B` for BASIC. Export with `copy-out` and import with `copy-in` to move a
file between two TRD images without losing its metadata.

### Transfer a CODE file through TR-DOS

The example takes a 259-byte host file, `probe.bin`, onto a new disk at address 32768 (8000h). TR-DOS then saves the
same bytes under a new name, and the tool exports them back to the host. Substitute your own address and length.

1. Create a disk, import the file, and list the disk. The listing shows `probe` with type `C`, start `32768`, and
   length `259`.

   {:.code-example}
   ```sh
   bin/zxspectrum-beta128 -i work.trd create --label EXAMPLE
   bin/zxspectrum-beta128 -i work.trd copy-in probe.bin --name probe --load-address 0x8000
   bin/zxspectrum-beta128 -i work.trd list
   ```

2. [Mount `work.trd` and start TR-DOS](#mount-a-trd-image-and-start-tr-dos). At the `A>` prompt, enter:

   {:.code-example}
   ```basic
   LOAD "probe" CODE
   SAVE "saved" CODE 32768,259
   ```

   Press <kbd>J</kbd> for `LOAD`, <kbd>S</kbd> for `SAVE`, and <kbd>Ctrl</kbd>+<kbd>P</kbd> for quotes. To type
   `CODE`, press <kbd>Shift</kbd>+<kbd>Ctrl</kbd>, release both keys, and press <kbd>I</kbd>. Press
   <kbd>Enter</kbd> after each command. `CAT` now lists both `probe` and `saved`.

3. Click **Eject**, then export the new file. Quote the filename so the shell keeps the dollar sign.

   {:.code-example}
   ```sh
   bin/zxspectrum-beta128 -i work.trd copy-out saved 'guest-save.$C' --type C
   ```

   `guest-save.$C` holds the 259 bytes behind a Hobeta header.

## I/O ports

The ports belong to TR-DOS. They respond only while the TR-DOS ROM is paged in, so programs reach them by calling
TR-DOS routines. Each port is decoded on the low address byte.

| Port | Read | Write |
|---|---|---|
| `1Fh` | FD1793 status | FD1793 command |
| `3Fh` | Track register | Track register |
| `5Fh` | Sector register | Sector register |
| `7Fh` | Data register | Data register |
| `FFh` | Bit 7 = INTRQ, bit 6 = DRQ | Bits 0–1 = drive, bit 2 = 0 resets the controller, bit 4 = 0 selects the second side |

The interface pages the TR-DOS ROM in over `0000h`–`3FFFh` when the CPU fetches an instruction from
`3D00h`–`3DFFh` while 48K BASIC is selected. It pages the ROM out when the CPU fetches an instruction from `4000h` or
above.

Only drive A holds a disk; drives B to D report Not Ready. The controller runs the restore, seek, step, read sector,
write sector, read address, and force interrupt commands. It fails read track and write track with Record Not
Found. A sector
transfer takes 32 µs per byte, and the disk turns five times a second, as on a real 300 RPM drive.

## Configuration

The configuration sets the TR-DOS ROM and an optional disk to mount when the computer opens.

<span id="set-the-rom-and-startup-image"></span>

### Set the ROM and startup image

You can set both paths in two places, and both store the same settings. The computer editor works before you open
the computer. The settings dialog works while the computer is open.

To use the computer editor:

1. In **Open virtual computer**, select **Pentagon 128K (1991)** and click **Edit computer**.
2. Select **Beta 128 Disk**. Under **Settings**, select the **TR-DOS ROM** row, click **Browse…**, and choose the
   16 KiB ROM.
3. To mount a disk at startup, repeat the previous step for the **Startup disk image** row.
4. Click **Save & Close**, then **Open computer**. Drive A holds the startup image, if you set one.

To use the settings dialog:

1. In **Emulator → Peripheral devices**, select **Beta 128 Disk** and click **Show settings…**.
2. Click **Browse…** next to **TR-DOS ROM** or **Startup disk image** and choose the file.
3. Click **Save**. The new paths apply the next time you open the computer.

<figure class="guide-screenshot" style="--screenshot-width: 540px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/beta128-disk-settings.png" alt="Beta 128 settings showing the TR-DOS ROM and startup disk image fields">
  <span class="circle" style="left: 22%; top: 23%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 23%; top: 49%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 91%; top: 82%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **TR-DOS ROM**. The 16 KiB interface firmware. |
| <span class="circle">2</span> | **Startup disk image**. A TRD image to mount when the computer opens. Leave it empty to start with an empty drive. |
| <span class="circle">3</span> | **Save**. Store both paths. |

{: .warning }
The Pentagon does not open without a valid TR-DOS ROM. emuStudio reports **TR-DOS ROM is missing** or
**TR-DOS ROM must be 16 KiB**. [Fix ROM errors]({{ site.baseurl }}/zxspectrum/models#fix-rom-errors) lists the
other ROM messages.

### Configuration file

To edit the file directly, find the device named `zxspectrum-beta128` in `config/Pentagon128K.toml`. Relative paths
start from the directory where you launch emuStudio.

{:.code-example}
```toml
settings = { romFileName = "roms/trdos.rom", imageFileName = "disks/work.trd" }
```

| Setting | Default | Description |
|---|---|---|
| `romFileName` | `"trdos.rom"` | TR-DOS ROM. Type is string. |
| `imageFileName` | `""` | Startup disk image. Type is string. |
