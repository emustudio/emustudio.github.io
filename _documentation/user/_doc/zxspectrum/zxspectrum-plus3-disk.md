---
layout: default
title: Device "zxspectrum-plus3-disk"
nav_order: 11
parent: ZX Spectrum
permalink: /zxspectrum/zxspectrum-plus3-disk
---

{% include analytics.html category="ZXSpectrum" %}

# ZX Spectrum +3 Disk

The ZX Spectrum +3 Disk (`zxspectrum-plus3-disk`) is the built-in 3-inch floppy drive of the
**Amstrad ZX Spectrum +3** computer. Amstrad put a uPD765A floppy controller and the +3DOS ROM into the +3, so the
boot menu can start software from disk. This page first shows how to mount and load a disk, then covers the I/O ports
and the configuration. The plugin provides:

- **Drive A.** One drive for standard and extended DSK images, the formats most +3 software ships in.
- **Read-only disks.** Every image is write-protected, so programs can't change the file.
- **Copy-protection details.** Sector IDs, deleted-data marks, and error flags stored in the image reach the program
  as they would from the original disk.
- **Controller ports.** The uPD765A status and data registers, plus the drive motor bit.

![ZX Spectrum +3 with built-in disk drive]({{ site.baseurl }}/assets/zxspectrum/spectrum-plus3-hardware.jpg)

[Photo by Nerika](https://commons.wikimedia.org/wiki/File:Zxspectrumplus3.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Original manuals

- [Amstrad ZX Spectrum +3 user and service manuals](https://worldofspectrum.org/faq/resources/documents.htm)

## ZX Spectrum +3 Disk window

The window shows the image in drive A and the state of the drive. To open it, select **ZX Spectrum +3 Disk** in
**Emulator → Peripheral devices** and click **Show device…**.

<figure class="guide-screenshot" style="--screenshot-width: 500px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/plus3-disk-drive.png" alt="ZX Spectrum +3 drive A with a standard write-protected DSK mounted">
  <span class="circle" style="left: 31%; top: 39%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 35%; top: 58%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 33%; top: 71%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 62%; top: 71%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Mounted disk image**. The name of the DSK file, or **No disk image mounted**. |
| <span class="circle">2</span> | **Drive status**. The format (**Standard DSK** or **Extended DSK**) with **Write-protected**, then **Motor on** or **Motor off** and the current cylinder. |
| <span class="circle">3</span> | **Mount…**. Select a DSK image. It replaces the image already in the drive. |
| <span class="circle">4</span> | **Eject**. Remove the image. |

<span id="mount-and-load-a-disk"></span>

### Mount and load a disk

These steps assume the four +3 ROMs are set, as
[Models and ROM setup]({{ site.baseurl }}/zxspectrum/models#choose-rom-files-in-the-computer-editor) describes.

1. Open the **Amstrad ZX Spectrum +3** computer.
2. In the **ZX Spectrum +3 Disk** window, click **Mount…** and select a `.dsk` or `.edsk` file. The window shows the
   filename and format.
3. Open **Spectrum ULA** and click **Run**. The +3 boot menu appears with **Loader** highlighted.
4. Press <kbd>Enter</kbd>. The drive status changes to **Motor on** while the disk loads.

**Loader** starts disks made to boot on the +3. For other disks, choose **+3 BASIC** instead. Enter `CAT` to list
the files, then `LOAD "name"` with a name from the list. To try a ready-made disk, follow
[Donkey Kong (+3 disk)]({{ site.baseurl }}/zxspectrum/software#run-donkey-kong-plus3).

{: .note }
emuStudio reads the whole image when you mount it. If the file changes on the host, mount it again to see the change.

### Save to disk

The drive does not save. Every write or format command reports a write-protected disk, so +3DOS stops with a write
protect error. Use [Tape Player]({{ site.baseurl }}/zxspectrum/audiotape-player) to save from the +3, or use the
[Pentagon's Beta 128 Disk]({{ site.baseurl }}/zxspectrum/zxspectrum-beta128) for a writable disk.

## I/O ports

The +3 decodes the disk ports on address lines A1 and A12–A15, so each port answers at many addresses. The table
lists the usual ones.

| Port | Read | Write |
|---|---|---|
| `2FFDh` | uPD765A main status | — |
| `3FFDh` | uPD765A data | uPD765A data |
| `1FFDh` | — | Bit 3 = drive motor. The [Spectrum Bus]({{ site.baseurl }}/zxspectrum/zxspectrum-bus) uses the other bits for paging. Ignored after a program locks paging. |

The controller transfers data by polling, as on the +3, and reports not ready until the motor is on. Units 0 and 2
select drive A. Units 1 and 3 select drive B, which always reports not ready.

## Configuration

The configuration sets an optional disk to mount when the computer opens. **Mount…** and **Eject** change only the
current disk and leave this setting alone.

<span id="mount-an-image-at-startup"></span>

### Mount an image at startup

You can set the startup image in two places, and both store the same setting. The computer editor works before you
open the computer. The settings dialog works while the computer is open.

To use the computer editor:

1. In **Open virtual computer**, select **Amstrad ZX Spectrum +3** and click **Edit computer**.
2. Select **ZX Spectrum +3 Disk**. Under **Settings**, select the **Startup disk image** row, click **Browse…**, and
   choose a DSK image.
3. Click **Save & Close**, then **Open computer**. Drive A holds the image.

To use the settings dialog:

1. In **Emulator → Peripheral devices**, select **ZX Spectrum +3 Disk** and click **Show settings…**.
2. Click **Browse…** and choose a DSK image.
3. Click **Save**. The image mounts the next time you open the computer.

<figure class="guide-screenshot" style="--screenshot-width: 500px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/plus3-disk-settings.png" alt="ZX Spectrum +3 settings with the startup image field and Browse button">
  <span class="circle" style="left: 21%; top: 56%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 84%; top: 55%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 70%; top: 76%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Startup disk image**. The path to the DSK image. Leave it empty to start with an empty drive. |
| <span class="circle">2</span> | **Browse…**. Choose the image in a file picker. |
| <span class="circle">3</span> | **Save**. Store the path. |

{: .warning }
If the startup image is missing or isn't a DSK file, the computer does not open. emuStudio reports
**Cannot mount the +3 startup disk image** with the reason. Fix or clear the path in the computer editor.

### Configuration file

To edit the file directly, find the device named `zxspectrum-plus3-disk` in `config/ZxSpectrumPlus3.toml`. Relative
paths start from the directory where you launch emuStudio.

{:.code-example}
```toml
settings = { imageFileName = "disks/game.dsk" }
```

| Setting | Default | Description |
|---|---|---|
| `imageFileName` | `""` | Startup disk image. Type is string. |
