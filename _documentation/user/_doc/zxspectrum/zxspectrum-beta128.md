---
layout: default
title: Device "zxspectrum-beta128"
nav_order: 12
parent: ZX Spectrum
permalink: /zxspectrum/zxspectrum-beta128
---

{% include analytics.html category="ZXSpectrum" %}

# Beta 128 Disk Interface

The Beta 128 Disk Interface (`zxspectrum-beta128`) connects a floppy drive to the **Pentagon 128K (1991)**. The original
interface by Technology Research added an FD1793 disk controller and the TR-DOS system to the Spectrum, and the Pentagon has
the same circuit on its board. This page shows how to use a disk in TR-DOS and how to prepare disks on the host. Then it
describes the I/O ports and the settings. The plugin provides:

- **Drive A**. One drive for TRD images. TR-DOS reads them and writes to them.
- **TR-DOS ROM**. A 16 KiB ROM, which replaces the BASIC ROM when TR-DOS works.
- **Ports of the controller**. The registers of the FD1793 and the system register of the interface.
- **Disk tool**. The command `bin/zxspectrum-beta128` creates TRD images and copies files.

![Beta Disk interface clone without ROM chips]({{ site.baseurl }}/assets/zxspectrum/beta-disk-interface.jpg)

[Photo by Batareikin](https://commons.wikimedia.org/wiki/File:Beta-Disk_Interface_card.jpg), released into the public domain.

## Original manuals

- [ZX Spectrum software, disk interface, and hardware documentation](https://worldofspectrum.org/faq/resources/documents.htm)

## Beta 128 Disk Interface Window

The window shows the disk in the drive. You can change the disk when the computer runs. To open it:

1. Select the **Emulator** tab.
2. In **Peripheral devices**, select **Beta 128 Disk Interface**.
3. Click **Show device...**. The window shows drive A.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 420px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/beta128-disk-drive.png" alt="Window of the Beta 128 disk interface with a mounted TRD image">
  <span class="circle" style="left: 17.42%; top: 21.65%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 33.14%; top: 57.69%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 35.04%; top: 74.62%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Mount...** and **Unmount**. Insert a TRD image to the drive, or take it out. <kbd>Ctrl</kbd>+<kbd>O</kbd> also mounts an image. |
| <span class="circle">2</span> | **Image**. The name of the file, or **none**. Point at the name to see the whole path. |
| <span class="circle">3</span> | **Status**. **Writable**, or **Write-protected** if the file is read-only. An empty drive shows **Empty**. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **Beta 128 Disk
Interface** in **Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window.

<figure class="guide-screenshot" style="--screenshot-width: 489px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/beta128-disk-drive-terminal.png" alt="Beta 128 disk interface in the terminal version with a mounted TRD image">
  <span class="circle" style="left: 59.2%; top: 19.43%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 42.15%; top: 42.6%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 34.79%; top: 54.19%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Mount...** and **Unmount**. Insert a TRD image to the drive, or take it out. <kbd>Ctrl</kbd>+<kbd>O</kbd> also mounts an image. |
| <span class="circle">2</span> | **Image**. The name of the file, or **none**. |
| <span class="circle">3</span> | **Status**. **Writable**, or **Write-protected** if the file is read-only. An empty drive shows **Empty**. |

</div>
</div>

{: .note }
Without the TR-DOS ROM, the interface is not connected and has no window. [Set the ROM](#set-the-rom-and-startup-image) first.

<span id="mount-a-trd-image-and-start-tr-dos"></span>

### Mount a TRD image and start TR-DOS

The Pentagon needs its own ROMs, which are not a part of emuStudio. Before the first start, [install the Pentagon
ROMs]({{ site.baseurl }}/zxspectrum/models#install-the-pentagon-roms). Then:

1. Open the **Pentagon 128K (1991)** computer.
2. In the **Beta 128 Disk Interface** window, click **Mount...** and choose a TRD image. The window shows its name.
3. Open the **ZX Spectrum ULA** window and click **Run emulation**. The menu of the Pentagon appears.
4. Press <kbd>Shift</kbd>+<kbd>6</kbd> until **TR-DOS** is selected, then press <kbd>Enter</kbd>. The `A>` prompt appears.
5. List the disk by `CAT`: press <kbd>Shift</kbd>+<kbd>Ctrl</kbd>, release both keys, press <kbd>Ctrl</kbd>+<kbd>9</kbd>, and
   then <kbd>Enter</kbd>. The screen shows the label of the disk and its files.

To run a BASIC program from the disk, enter `RUN "name"`. The key <kbd>R</kbd> types `RUN`. To try a disk, follow the recipe
[Int Skip (TR-DOS disk)]({{ site.baseurl }}/zxspectrum/software#run-int-skip-trd); the disk is a part of emuStudio.

{: .warning }
A mounted image is locked. Click **Unmount** before you change the file in another program or by the
[disk tool](#create-and-manage-trd-images).

<span id="manage-a-trd-image-from-the-command-line"></span>

## Create and manage TRD images

The disk tool prepares TRD images on the host. It creates empty disks and copies files between the host and a disk image. Run
`bin/zxspectrum-beta128` from the emuStudio installation directory, or `bin\zxspectrum-beta128.bat` on Windows. Give the
image by `-i` or `--image`, then one command.

{: .warning }
TR-DOS `FORMAT` fails in emuStudio, because a TRD file stores sectors, not whole tracks. Create empty disks by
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

   Press <kbd>J</kbd> for `LOAD`, <kbd>S</kbd> for `SAVE`, and <kbd>"</kbd> for quotes. To type
   `CODE`, press <kbd>Shift</kbd>+<kbd>Ctrl</kbd>, release both keys, and press <kbd>I</kbd>. Press
   <kbd>Enter</kbd> after each command. `CAT` now lists both `probe` and `saved`.

3. Click **Unmount**, then export the new file. Quote the filename so the shell keeps the dollar sign.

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

The settings choose the TR-DOS ROM and the mounted disk. **Mount...** and **Unmount** in the window change the disk for you.
The changes in the settings take effect when you open the computer next time.

<span id="set-the-rom-and-startup-image"></span>

### Set the ROM and startup image

1. Choose **Emulation → Settings...** and select **Beta 128 Disk Interface**.
2. Choose the ROM in **TR-DOS ROM file**. The file must have 16 KiB.
3. To prepare a disk, choose a TRD image in **Disk image**.
4. Click **Save** and open the computer again. The window of the interface is available and drive A has the disk.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 693px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/beta128-disk-settings.png" alt="Settings of the Beta 128 disk interface with the TR-DOS ROM file and the disk image">
  <span class="circle" style="left: 27.73%; top: 50.72%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 49.16%; top: 23.6%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 58.75%; top: 34.78%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 49.95%; top: 49.48%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 88.99%; top: 95.65%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **Beta 128 Disk Interface** under **Devices**. |
| <span class="circle">2</span> | **TR-DOS ROM file**. The 16 KiB ROM of the interface. |
| <span class="circle">3</span> | **Disk image**. A TRD image mounted when the computer opens. Leave it empty for an empty drive. |
| <span class="circle">4</span> | **Window**. Keep the window above others, and open it with the computer. |
| <span class="circle">5</span> | **Save**. Save the settings to the computer configuration file. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#change-settings-in-a-terminal), choose
**Settings** on the main screen and select **Beta 128 Disk Interface** in the list.

<figure class="guide-screenshot" style="--screenshot-width: 894px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/beta128-disk-settings-terminal.png" alt="Settings dialog in the terminal version with Beta 128 Disk Interface selected and its settings on the right side">
  <span class="circle" style="left: 26.27%; top: 72.01%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 25.34%; top: 42.66%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 25.34%; top: 57.34%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 81.71%; top: 83.01%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **Beta 128 Disk Interface** under **Devices**. |
| <span class="circle">2</span> | **TR-DOS ROM file**. The 16 KiB ROM of the interface. |
| <span class="circle">3</span> | **Disk image**. A TRD image mounted when the computer opens. Leave it empty for an empty drive. |
| <span class="circle">4</span> | **Save**. Save the settings to the computer configuration file. |

</div>
</div>

If the ROM is missing or has another size, emuStudio shows an error and opens the computer without the interface. In
[automation]({{ site.baseurl }}/zxspectrum/automation), the computer does not start.
[Fix ROM errors]({{ site.baseurl }}/zxspectrum/models#fix-rom-errors) lists other problems with ROMs.

### Configuration file

The same settings are in the `settings` of the device `zxspectrum-beta128` in `config/Pentagon128K.toml`. Relative paths start
in `media/` of the emuStudio installation:

|---
|Name | Type | Default value | Valid values | Description
|-|:-----|-|-|-
|`rom_file` | `string` | `"zx-spectrum/trdos.rom"` | File path (16384 bytes) | TR-DOS ROM. The Pentagon uses `pentagon-128k/trdos.rom`.
|`image` | `string` | — | File path (`.trd`) | Disk mounted when the computer opens
|---

For example:

```toml
settings = { rom_file = "pentagon-128k/trdos.rom", image = "/home/me/disks/work.trd" }
```
