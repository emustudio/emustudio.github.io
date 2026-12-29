---
layout: default
title: Device "zxspectrum-plus3-disk"
nav_order: 11
parent: ZX Spectrum
permalink: /zxspectrum/zxspectrum-plus3-disk
---

{% include analytics.html category="ZXSpectrum" %}

# ZX Spectrum +3 Disk

The ZX Spectrum +3 Disk (`zxspectrum-plus3-disk`) is the 3-inch floppy drive of the **Amstrad ZX Spectrum +3**. The computer
has a uPD765A floppy controller and the +3DOS system in its ROM, so its menu can start software from a disk. This page shows
how to load a disk. Then it describes the I/O ports and the settings. The plugin provides:

- **Drive A**. One drive for standard and extended DSK images, the usual formats of +3 software.
- **Read-only disks**. Programs cannot change the image.
- **Copy protection**. Programs see the sector numbers, deleted sectors, and errors stored in the image.
- **Ports of the controller**. The status and data registers, and the motor.

![ZX Spectrum +3 with built-in disk drive]({{ site.baseurl }}/assets/zxspectrum/spectrum-plus3-hardware.jpg)

[Photo by Nerika](https://commons.wikimedia.org/wiki/File:Zxspectrumplus3.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Original manuals

- [Amstrad ZX Spectrum +3 user and service manuals](https://worldofspectrum.org/faq/resources/documents.htm)

## ZX Spectrum +3 Disk Window

The window shows the disk in the drive and the state of the drive. To open it:

1. Select the **Emulator** tab.
2. In **Peripheral devices**, select **ZX Spectrum +3 Disk**.
3. Click **Show device...**. The window shows drive A.

![Window of the +3 disk drive with a mounted DSK image]({{ site.baseurl }}/assets/zxspectrum/plus3-disk-drive.png){: style="max-width: 431px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Mount...** and **Unmount**. Insert a DSK image to the drive, or take it out. <kbd>Ctrl</kbd>+<kbd>O</kbd> also mounts an image. |
| <span class="circle">2</span> | **Image**. The name of the file, or **none**. Point at the name to see the whole path. |
| <span class="circle">3</span> | **Format**. **Standard DSK** or **Extended DSK**, always write-protected. An empty drive shows **Empty**. |
| <span class="circle">4</span> | **Cylinder** and **Motor**. The position of the head. The lamp lights when the motor is on. |

<span id="mount-and-load-a-disk"></span>

### Mount and load a disk

The **Loader** of the +3 starts a disk without typing any commands. To load a disk:

1. Open the **Amstrad ZX Spectrum +3** computer.
2. In the **ZX Spectrum +3 Disk** window, click **Mount...** and choose a `.dsk` or `.edsk` file. The window shows its name
   and format.
3. Open the **ZX Spectrum ULA** window and click **Run emulation**. The menu of the +3 appears with **Loader** selected.
4. Press <kbd>Enter</kbd>. The **Motor** lamp lights and the program loads.

Some disks cannot start by themselves. For them, choose **+3 BASIC** in the menu:

1. Type `cat` and press <kbd>Enter</kbd>. The screen lists the files on the disk.
2. Type `load "name"` with a name from the list and press <kbd>Enter</kbd>.

To try a disk, follow the recipe [Donkey Kong (+3 disk)]({{ site.baseurl }}/zxspectrum/software#run-donkey-kong-plus3).

{: .note }
emuStudio reads the whole image when you mount it, and mounts it again when you open the computer next time. If another
program changes the file, mount it again.

### Save to disk

The drive cannot save. The +3 reports `Disk is write protected` for every write and format. If you need a writable disk, use
the [Beta 128 Disk]({{ site.baseurl }}/zxspectrum/zxspectrum-beta128) of the Pentagon.

## I/O ports

The +3 decodes the disk ports on address lines A1 and A12–A15, so each port answers at many addresses. The table
lists the usual ones.

| Port | Read | Write |
|---|---|---|
| `2FFDh` | uPD765A main status | — |
| `3FFDh` | uPD765A data | uPD765A data |
| `1FFDh` | — | Bit 3 = drive motor. The [ZX Spectrum bus]({{ site.baseurl }}/zxspectrum/zxspectrum-bus) uses the other bits for paging. Ignored after a program locks paging. |

The controller transfers data by polling, as on the +3, and reports not ready until the motor is on. Units 0 and 2
select drive A. Units 1 and 3 select drive B, which always reports not ready.

## Configuration

The only setting of the drive is the mounted disk. **Mount...** and **Unmount** in the window change it for you, so you need
the settings only to prepare a disk in advance. The change takes effect when you open the computer next time.

<span id="mount-an-image-at-startup"></span>

### Mount an image at startup

1. Choose **Emulation → Settings...** and select **ZX Spectrum +3 Disk**.
2. Choose the DSK image in **Disk image mounted at start**.
3. Click **Save** and open the computer again. Drive A has the disk.

![Settings of the +3 disk drive with the disk image mounted at start]({{ site.baseurl }}/assets/zxspectrum/plus3-disk-settings.png){: style="max-width: 771px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **ZX Spectrum +3 Disk** under **Devices**. |
| <span class="circle">2</span> | **Disk image mounted at start**. A DSK image. Leave it empty for an empty drive. |
| <span class="circle">3</span> | **Window**. Keep the window above others, and open it with the computer. |
| <span class="circle">4</span> | **Save**. Save the settings to the computer configuration file. |

If the image is missing or is not a DSK file, emuStudio shows an error and the drive stays empty. In
[automation]({{ site.baseurl }}/zxspectrum/automation), the computer does not start.

### Configuration file

The same setting is in the `settings` of the device `zxspectrum-plus3-disk` in `config/ZxSpectrumPlus3.toml`. Relative paths
start in `media/` of the emuStudio installation:

|---
|Name | Default value | Valid values | Description
|-|-|-|-
|`image` | — | File path (`.dsk`, `.edsk`) | Disk mounted when the computer opens
|---

For example:

```toml
settings = { image = "/home/me/disks/game.dsk" }
```
