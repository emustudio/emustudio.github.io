---
layout: default
title: Device "88-floppy"
nav_order: 8
parent: MITS Altair8800
permalink: /altair8800/88-floppy
---
{% include analytics.html category="Altair8800" %}

# Altair floppy disk controllers (88-DCDD and 88-MDS)

The `88-floppy` plugin emulates both floppy disk systems that MITS made for the Altair 8800, with up to 16 drives. The
88-DCDD uses 8-inch diskettes. The 88-MDS came later as a smaller, cheaper system with 5.25-inch minidisks.

The [Altair floppy disk][disk]{:target="_blank"} (88-DCDD) offered permanent storage with relatively fast access to data.
It transferred data serially, byte after byte, at 250 Kbit/s. The plugin does not emulate this speed.

![Altair disk]({{ site.baseurl }}/assets/altair8800/altair-disk.jpg)

(The image was borrowed from [deramp.com][deramp]{:target="_blank"}).

The 88-DCDD hardware contained three parts:

- a [Pertec FD400][pertec]{:target="_blank"} drive for 8-inch hard-sectored diskettes
- two boards connected to S-100 bus
    - the first one performed communication operations between the bus and CPU
    - the second one performed communication with the disk drives

The 88-MDS combined an external 5.25-inch drive with controller boards inside the computer. The single-sided,
single-density disks had 35 tracks and held about 70 KB. Altair BASIC and Altair DOS were available for this system.

![Original MITS Altair minidisk drive in its blue cabinet, with drive-address and write-protect indicators]({{ site.baseurl }}/assets/altair8800/88-mds-minidisk.jpg){: style="max-width: 640px; width: 100%;" }

*Altair minidisk drive. Photo from [deramp.com's Altair collection][deramp]{:target="_blank"}.*

<span id="original-manual"></span>

## Original manuals

- [MITS Altair Floppy Disk Documentation (88-DCDD, PDF)][manual]{:target="_blank"}
- [MITS Altair 88-MDS Minidisk Documentation, preliminary (PDF)][manual-mds]{:target="_blank"}
- [MITS 88-MDS manuals and disk software][manuals-mds]{:target="_blank"}

## Choose the controller

The `controller_type` setting selects the emulated system:

|---
| Value | Controller | Diskettes | Tracks | Sectors per track | Sector size
|-|-|-|-|-|-
| `DCDD` (default) | MITS 88-DCDD | 8-inch | Given by the image size. The original has 77. | 32, adjustable for each drive | 137 bytes, adjustable for each drive
| `MDS` | MITS 88-MDS | 5.25-inch minidisks | 35 | 16 | 137 bytes
|---

Choose the controller that your guest software expects. Both use ports `08h`–`0Ah`, but a boot ROM or an operating
system written for one does not work with the other. To run published disk images step by step, follow the
[Altair software guide]({{ site.baseurl }}/altair8800/software).

{: .note}
Before emuStudio 0.52, the two controllers were separate plugins, `88-dcdd` and `88-mds`. If your computer still uses
one of them, see [Replace the older plugins](#replace-the-older-plugins).

## Diskette formats

IBM introduced [diskettes in 1971][diskette-history]{:target="_blank"} to load programs into its mainframes.
Personal computers soon brought them into the world of microcomputers.

![IBM diskette]({{ site.baseurl }}/assets/altair8800/altair-diskette.png)

Image from the [Pertec FD400 manual][pertec]{:target="_blank"}.

The two Altair diskettes have the following parameters:

{:.table-responsive}
{:.table .table-stripped}
| Description | 8-inch (88-DCDD) | 5.25-inch (88-MDS) |
|--------------------|-----------------------|-----------------------|
| Raw sector capacity | 337,568 bytes (about 330 KiB) | 76,720 bytes (about 75 KiB) |
| Sector payload capacity before filesystem overhead | 315,392 bytes (308 KiB) | 71,680 bytes (70 KiB) |
| Tracks | 77 | 35 |
| Sectors per track | 32 | 16 |
| Sector size | 137 raw bytes, including 128 payload bytes | 137 raw bytes, including 128 payload bytes |

(8-inch values from the [Pertec FD400][pertec]{:target="_blank"} manual,
[this blogpost][programming-history]{:target="_blank"} and the [simh][simh-disk]{:target="_blank"} emulator)

<span id="open-and-use-the-device"></span>

## 88-floppy Window

In **Emulator → Peripheral devices**, select **Altair Floppy** and choose **Show device...**. The window title shows the
emulated controller. The **Drives** tab works with disk images and the CP/M files on them. The **Controller** tab
shows what the computer does with the drives.

<span id="drives"></span>

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 795px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-floppy-drives.png" alt="Drives tab with two mounted images, the details of drive A and its CP/M files">
  <span class="circle" style="left: 14.07%; top: 13.66%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 5.15%; top: 30.91%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 51.31%; top: 30.15%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 53.57%; top: 50.33%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 97.15%; top: 87.09%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 98.48%; top: 97.07%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Toolbar**. **Mount...** inserts an image into the selected drive, **Unmount** ejects it, and **New CP/M image...** creates a blank data disk. |
| <span class="circle">2</span> | **Drives A–P**. Select a drive to see its details on the right. The drive that the computer uses now is highlighted. With **Write protect** checked, the computer can read the disk, but the data it writes are ignored. |
| <span class="circle">3</span> | **Format and geometry of the selected drive**. The CP/M format controls the file list. The sector size and sectors per track apply to the computer, too. |
| <span class="circle">4</span> | **CP/M files**. Read the directory of the selected drive with the user area of each file. Hold <kbd>Ctrl</kbd> or <kbd>Shift</kbd> to select more files. |
| <span class="circle">5</span> | **File buttons**. **Upload...** copies host files to user area 0, **Download...** copies the selected files to the host, **Delete** removes them, and **Refresh** reads the directory again. |
| <span class="circle">6</span> | **Always on top**. Keep the window above the other windows. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **Altair Floppy** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window. <kbd>Left</kbd> and <kbd>Right</kbd> on
a tab switch the tabs.

<figure class="guide-screenshot" style="--screenshot-width: 885px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-floppy-drives-terminal.png" alt="Drives tab in the terminal version with two mounted images, the details of drive A, and its CP/M files">
  <span class="circle" style="left: 53%; top: 10.6%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 4.2%; top: 31%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 54.1%; top: 26.7%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 58.1%; top: 37.3%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 87.6%; top: 90.2%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Buttons**. **Mount...** (<kbd>Ctrl+O</kbd>) inserts an image into the selected drive, **Unmount** ejects it, and **New CP/M image...** creates a blank data disk. |
| <span class="circle">2</span> | **Drives A–P**. Select a drive with the arrow keys to see its details on the right. <kbd>Space</kbd> in the column **Write protect** protects the disk. |
| <span class="circle">3</span> | **Format and geometry of the selected drive**. The CP/M format controls the file list. The sector size and sectors per track apply to the computer, too. |
| <span class="circle">4</span> | **CP/M files**. Read the directory of the selected drive with the user area of each file. |
| <span class="circle">5</span> | **File buttons**. **Upload...** copies a host file to user area 0, **Download...** copies the selected file to the host, **Delete** removes it, and **Refresh** reads the directory again. |

</div>
</div>

### Mount a disk image

1. Make a copy of the disk image if you want to keep the original. The computer writes directly to the mounted file.
2. Select a drive. Most systems boot from drive **A**.
3. Click **Mount...**, press <kbd>Ctrl</kbd>+<kbd>O</kbd>, or double-click the drive, and choose the image. Its name
   appears in the **Image** column.
4. With the 88-DCDD, check **Sector size** and **Sectors per track**. A standard 8-inch image has 137 bytes and
   32 sectors. If you change a value, the head returns to track 0 and the computer must select the drive again. The
   88-MDS has a fixed geometry.

emuStudio saves the mounted images, their geometry, and write protection in the computer settings, and mounts them
again when you open the computer. A file that is read-only on the host is mounted write-protected.

### Choose the CP/M format

The **CP/M format** list controls how the window reads files on the disk. It does not affect the computer.
With **(auto)** after its name, the format is the first one in the [format file](#disk-formats) that matches the drive
geometry. If the file list looks wrong, choose another format. Choose the **(auto)** item to return to the automatic
choice.

{: .warning}
Several formats share the same geometry, and a directory can look valid with the wrong one. Download a file and check
its content before you upload or delete anything.

### Exchange files with a running CP/M

The file buttons work with one or more files at once:

- **Upload...** copies files to user area 0. If a file with the same name is on the disk, or the files do not fit, nothing
  is copied.
- **Download...** copies the selected files to a directory of your computer. Files from other user areas go to its
  subdirectories, for example `user-3`. Existing files are never overwritten.
- **Delete** removes the selected files after you confirm.

The file list does not follow changes made by the computer. Click **Refresh** to see them. CP/M also remembers the
directory of a disk it uses, so press <kbd>Ctrl</kbd>+<kbd>C</kbd> at the CP/M prompt after you upload or delete a
file.

### Watch the controller

The **Controller** tab shows the state of the drive that the computer uses.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 795px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-floppy-controller.png" alt="Controller tab with the drive used by the computer, status lamps, interrupt options and CPU ports">
  <span class="circle" style="left: 25.03%; top: 12.36%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 9.93%; top: 38.72%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 9.68%; top: 76.9%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 12.45%; top: 53.25%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 41.75%; top: 25.7%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Drive used by the computer**. Read the head position: track, sector, and offset of the next byte in the sector. |
| <span class="circle">2</span> | **Status 1**. Read the value of [Port 1](#port-1-default-address-0x08) in binary. A lamp is on when its bit is 0, which means that the state is active. |
| <span class="circle">3</span> | **Status 2**. Read the value of [Port 2](#port-2-default-address-0x09). The lamp is on when the sector can be read. |
| <span class="circle">4</span> | **Interrupts**. Allow the controller to send interrupts when the program enables them, and choose the `RST` instruction sent to the CPU. The change takes effect at once. |
| <span class="circle">5</span> | **CPU ports**. Read the port numbers. Change them in [settings](#cpu-ports-settings). |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **Altair Floppy** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window. <kbd>Left</kbd> and <kbd>Right</kbd> on
a tab switch the tabs.

<figure class="guide-screenshot" style="--screenshot-width: 570px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-floppy-controller-terminal.png" alt="Controller tab in the terminal version with the drive used by the computer, status lamps, interrupts, and CPU ports">
  <span class="circle" style="left: 45.6%; top: 13%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 17.2%; top: 39.3%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 17.2%; top: 82.2%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 66.6%; top: 13%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 65%; top: 25.1%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Drive used by the computer**. Read the head position: track, sector, and offset of the next byte in the sector. |
| <span class="circle">2</span> | **Status 1**. Read the value of [Port 1](#port-1-default-address-0x08) in binary. A lamp `●` is on when its bit is 0, which means that the state is active. |
| <span class="circle">3</span> | **Status 2**. Read the value of [Port 2](#port-2-default-address-0x09). The lamp is on when the sector can be read. |
| <span class="circle">4</span> | **Interrupts**. Press <kbd>Space</kbd> to allow or forbid interrupts, and choose the `RST` instruction from the list. The change takes effect at once. |
| <span class="circle">5</span> | **CPU ports**. Read the port numbers. Change them in [settings](#cpu-ports-settings). |

</div>
</div>

The Status 1 lamps show these bits:

- **Read data** (`R`, bit 7): data is available on Port 3.
- **Track 0** (`Z`, bit 6): the head is at track 0.
- **Interrupts** (`I`, bit 5): the program enabled interrupts of the drive.
- **Head loaded** (`H`, bit 2): the head is on the disk surface.
- **Head movable** (`M`, bit 1): the head can step to another track.
- **Write ready** (`W`, bit 0): the drive accepts write data on Port 3.

## Configuration

Mount images in the [device window](#mount-a-disk-image). To change the controller, CPU ports, or the images mounted at
start, choose **Emulation → Settings...** and select **Altair Floppy**. The changes take effect when you open the
computer next time.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 680px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-floppy-settings.png" alt="Settings dialog with Altair Floppy selected, showing the controller choice and disk images mounted at start">
  <span class="circle" style="left: 19.58%; top: 25%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 41.13%; top: 16.29%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 57.38%; top: 23.57%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 51.72%; top: 52.14%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 88.78%; top: 97%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **Altair Floppy** under **Devices**. |
| <span class="circle">2</span> | **Controller**. Choose `DCDD` or `MDS`. |
| <span class="circle">3</span> | **Disk images mounted at start**. Select a drive and click **Edit...** to set or replace its image, or **Clear** to leave the drive empty. |
| <span class="circle">4</span> | **Write-protected drives**. Set the protection of each drive the same way. |
| <span class="circle">5</span> | **Save**. Save the settings to the computer configuration file. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#change-settings-in-a-terminal), choose
**Settings** on the main screen and select **Altair Floppy** in the list. Two pictures show the settings, because they
need scrolling.

<figure class="guide-screenshot" style="--screenshot-width: 894px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-floppy-settings-terminal.png" alt="Settings dialog in the terminal version with Altair Floppy selected and its settings on the right side">
  <span class="circle" style="left: 16.2%; top: 25.77%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 25.34%; top: 28.19%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 25.34%; top: 37.88%;" aria-hidden="true">3</span>
</figure>

<figure class="guide-screenshot" style="--screenshot-width: 894px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-floppy-settings-terminal-2.png" alt="Settings dialog in the terminal version with Altair Floppy selected, scrolled down to the next settings">
  <span class="circle" style="left: 25.34%; top: 23.12%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 81.71%; top: 88.78%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **Altair Floppy** under **Devices**. |
| <span class="circle">2</span> | **Controller**. Choose `DCDD` or `MDS`. |
| <span class="circle">3</span> | **Disk images mounted at start**. Select a drive and choose **Edit…** to set or replace its image, or **Clear** to leave the drive empty. |
| <span class="circle">4</span> | **Write-protected drives**. Set the protection of each drive the same way. |
| <span class="circle">5</span> | **Save**. Save the settings to the computer configuration file. |

</div>
</div>

Scroll down for the sector sizes, sectors per track, CP/M formats, CPU ports, and interrupts.

### Configuration file

The same settings are in the `settings` table of the device in the computer configuration file.

|---
|Name | Type | Default value | Valid values | Description
|-|:-----|-|-|-
|`controller_type`      | `string` | `"DCDD"` | `"DCDD"`, `"MDS"` | Emulated controller
|`images`               | list of `string` | empty | List of up to 16 paths | Images mounted when the computer opens. An empty path leaves the drive empty. Relative paths start in the `media/` directory of emuStudio.
|`read_only`            | list of `boolean` | empty | List of up to 16 `true`/`false` values | Write protection of drives. A missing item means `false`.
|`sector_sizes`         | list of `integer` | empty | List of up to 16 numbers, 1–65535 | Bytes in a sector (`DCDD` only). A missing item or 0 means 137.
|`sectors_per_track`    | list of `integer` | empty | List of up to 16 numbers, 1–32 | Sectors in a track (`DCDD` only). A missing item or 0 means 32.
|`cpm_formats`          | list of `string` | empty | List of up to 16 format IDs | CP/M formats of drives. An empty or missing item means the automatic choice.
|`cpm_format_catalog`   | `string` | `"config/88-floppy/cpm-formats.yaml"` | Path to a file | [CP/M format file](#disk-formats)
|`status_port`          | `integer` | 0x08 | 0–255 | Port 1: drive selection and status
|`control_port`         | `integer` | 0x09 | 0–255 | Port 2: control and sector position
|`data_port`            | `integer` | 0x0A | 0–255 | Port 3: data
|`interrupts_supported` | `boolean` | `true` | `true`/`false` | Whether the controller can send interrupts
|`interrupt_vector`     | `integer` | 7 | 0–7 | Number of the `RST` instruction sent to the CPU
|---

For example, the following settings emulate the 88-MDS with a protected system disk in drive A and a data disk in
drive B:

```toml
[DEVICE.settings]
controller_type = "MDS"
images = ["disks/system.dsk", "disks/data.dsk"]
read_only = [true, false]
```

If an image cannot be mounted at start, emuStudio shows an error and leaves the drive empty.

### CPU ports {#cpu-ports-settings}

The three ports must differ and must not be used by another device in the computer. Keep the default values unless
your guest software expects other ones. Altair software usually has the numbers built in.

### Replace the older plugins

emuStudio 0.52 replaced the `88-dcdd` and `88-mds` plugins with `88-floppy`. A computer that still uses one of them
does not open. To update its configuration file:

1. In the `[[DEVICE]]` table of the old plugin, set `path` to `"88-floppy.jar"` and `name` to `"88-floppy"`.
   Keep `id`, so the connections stay valid.
2. Replace the content of its `settings` table. Set `controller_type = "MDS"` if the computer used `88-mds`, and list
   the disk images in `images`.
3. Open the computer and check the mounted disks in the device window.

## Programming

Select a drive, step to the desired track, and poll for the sector before transferring data. The emulator uses the
sector size and sectors per track to calculate the byte position in the raw image. The two controllers share the
protocol. The [last part of this section](#differences-of-the-88-mds) lists where the 88-MDS departs from the
description below.

For historical context on disk geometry, see [Sectors, Tracks and Bytes][programming-history]{:target="_blank"}.

### Setting the position

On the original drive, disk rotation determines the current sector. In emuStudio, reads of Port 2 advance the sector
on every other poll while the head is loaded. Poll until the result has bit 0 clear and bits 5–1 contain the desired
sector number. Then use Port 3 to transfer the sector bytes in order. Poll Port 1 for readiness during the transfer.
Reading Port 2 again can move to another sector.

To reach an offset for reading, discard the preceding bytes from Port 3. Each read advances the byte position.
Count bytes during the transfer. Further reads after the last byte start the same sector again. An extra write is
discarded and sets the write-ready bit to 1.

Keep the track number within the image. A standard 77-track image has tracks 0–76. Reads outside the image return 0.

### CPU Ports

The plugin uses the same three I/O ports as the controller. The details below describe the emulator, with hardware
timing and signaling differences called out where they affect guest programs.

|---
|Port | Address | Input | Output
|-|-|-|-
|1 | `0x08`    | Disk and controller status | Select disk
|2 | `0x09`    | Get number of sector | Disk settings
|3 | `0x0A`    | Read data | Write data
|---

Now, detailed description of the ports follow. Bits are ordered in a byte as follows:

    D7 D6 D5 D4 D3 D2 D1 D0

where `D7` is the most significant bit, and `D0` the least significant bit.

### Port 1 (default address: 0x08)

*WRITE*:

Select a drive with a mounted image. Control writes and data transfers target the drive addressed most recently.
To deselect the current drive explicitly before selecting another, write `80h`.

- `D7`         : if the value is 1, disable the drive. If the value is 0, select and enable the drive.
- `D6 D5 D4`   : unused bits
- `D3 D2 D1 D0`: index of the drive to be selected. From 0-15.

*READ*:

Read disk status of the selected drive.

- `D7` is 0 when data is available on Port 3. The emulator clears this bit on head load and sets it on head unload.
  The original hardware sets it after each byte is read while it waits for the next byte.
- `D6` : _Track 0_. Indicates if the head is positioned at track 0 (value=0).
- `D5` is 0 when interrupts of the drive are enabled.
- `D4 D3` are unused and read as 0 when a drive is selected.
- `D2` : _Head Status_. Indicates the correctness of the head setting. If the value is 0, reading sector number from
  Port 2 will be valid.
- `D1` is 0 when head movement is allowed. The emulator clears it when a mounted drive is selected.
- `D0` is 0 when the device is ready for write data on Port 3.

With no drive selected, Port 1 returns `FFh`. A boot loader can test `D3` to find out whether it must select a drive.

### Port 2 (default address: 0x09)

*WRITE*:

Control the disk head, and other settings if a disk drive is selected.

- `D7` starts a write to the current sector at byte offset 0 and clears Port 1 bit `D0`. The emulator writes raw
  bytes up to the configured sector size and accepts them without hardware timing or sync-bit checks. On the original
  controller, software sets bit 7 of the first byte as the sync bit and sends a zero after the sector bytes.
- `D6` : _Head Current Switch_. On real disks the bit should be set to 1 when a program is writing data to tracks from
  43-76. The plugin ignores this bit.
- `D5` disables interrupts for the addressed drive.
- `D4` enables interrupts for the addressed drive. With **Interrupts supported** enabled and a CPU that supports
  interrupts, the emulator sends the configured `RST` opcode on the Port 2 poll that advances the sector.
- `D3` : _Head unload_. Removes head from the disk surface. Reading sector number will now become invalid. In addition,
  value of bit `D7` from Port 1 (_New read data available_) become 1 (no new data).
- `D2` loads the head. Sector polling becomes active and Port 1 bit `D7` clears, indicating that data can be read.
- `D1` : _Step Out_. Move the disk head back by 1 track (the track number is decremented). It is required to check
  bit `D1` of Port 1 (_Move head_) to have value 0.
- `D0` : _Step In_. Move the disk head ahead by 1 track (the track number is incremented). It is required to check
  bit `D1` of Port 1 (_Move head_) to have value 0.

*READ*:

With a drive selected and its head loaded, Port 2 reports the sector and the sector-true signal. It returns `FFh`
with the head unloaded or with no drive selected.

- `D7 D6` : Unused bits; they are always 1.
- `D5 D4 D3 D2 D1`: Number of the sector, counted from 0.
- `D0` is _Sector True_, an active-low pulse that lasts about 30 microseconds on the original controller. In the
  emulator it alternates on successive polls. The poll that advances the sector reports 1, and the next reports 0
  for that same sector.

### Port 3 (default address: 0x0A)

*WRITE*:

Write `80h` to Port 2 to start a write sequence. Then send the sector bytes to Port 3 while Port 1 bit `D0` is 0.

*READ*:

Load the head with Port 2 bit `D2`, find the sector, and read its bytes from Port 3 while Port 1 bit `D7` is 0.

### Program example

Mount a disposable, writable 8-inch image in drive **A** with the default ports and geometry. Assemble and run this
program from `0000h` on the Altair 8800. Make sure the stack below `FF00h` and the result address `0200h` are writable.

The program writes `41h` (ASCII `A`) at track 1, sector 18, byte offset 20 and reads it back into memory at `0200h`.
After it halts, check that `0200h` contains `41h`. The example relies on the emulator's shared read and write byte
position to update one byte. Use a scratch image because the raw write can damage filesystem data or its checksum.

{:.code-example}

```
disk0  equ 0    ; disk number
track  equ 1    ; track number
sector equ 18   ; sector number
offset equ 20   ; offset within the sector
data   equ 41h  ; ASCII 'A'

lxi sp, 0FF00h  ; initialize stack in writable RAM

mvi a, disk0    ; select disk
out 08h

call ltrack     ; set track number

call lsector    ; set sector number
call we         ; set 'write enable' sequence after sector selection
call loffset    ; set sector offset
call write      ; write data

call lsector    ; set sector number (for clearing the offset)
call loffset    ; set sector offset
call read       ; read data

lxi h, readdata ; load address for reading the data
mov m, a        ; move the data there

hlt             ; end

ltrack0:        ; the procedure will set track number to 0
in 08h          ; read disk status
ani 1000000b    ; track 0 ?
rz              ; yes, return
mvi a, 1000b    ; head unload
out 09h
call movetrk    ; wait until the disk head can be moved
mvi a, 10b      ; step out, decrement track number
out 09h
jmp ltrack0

ltrack:         ; procedure sets a track number
call ltrack0    ; at first, set track number to 0
mvi b, track+1  ; b = track + 1
stepin:         ; stepin: {
dcr b           ;   b--;
rz              ;   if (b == 0) return;
call movetrk    ;   wait until the disk head can be moved
mvi a, 1        ;   step in, increment track number
out 09h
jmp stepin      ;   goto stepin;
                ; }

movetrk:        ; procedure waits until the disk head can be moved
in 08h          ; read disk status
ani 10b         ; can the disk head be moved?
jnz movetrk     ; nope, try again...
ret             ; yes, return

lsector:        ; procedure sets a sector number
mvi a, 100b     ; head load
out 09h
waits:
in 09h          ; read sector number
ani 3Fh         ; clear unused bits
rrc
cpi sector      ; is the number what is requested?
jnz waits       ; nope, try again
ret             ; yes, return

loffset:        ; procedure sets a sector offset
mvi b, offset+1 ; b = offset + 1
stepoff:        ; stepoff: {
dcr b           ;   b--;
rz              ;   if (b == 0) return;
call read       ;   read data; the offset is incremented
jmp stepoff     ;   goto stepoff;
                ; }

read:           ; procedure reads data from the disk
in 08h          ; read disk status
ani 100b        ; check if the disk head is loaded on the disk surface
rnz             ; if not, return
waitr:
in 08h          ; read disk status
ani 10000000b   ; New read data available ?
jnz waitr       ; nope, try again...
in 0Ah          ; yes, read data
ret             ; return

we:             ; procedure enables 'write enable' sequence
mvi a, 10000000b ; write enable
out 09h
ret

write:          ; procedure writes data to the disk
in 08h          ; read disk status
ani 100b        ; check if the disk head is loaded on the disk surface
rnz             ; if not, return
waitw:
in 08h          ; read disk status
ani 1           ; enter new write data ?
jnz waitw       ; nope, try again...
mvi a, data     ; yes, write data
out 0Ah
ret

org 200h
readdata: db 0
```

### Differences of the 88-MDS

The 88-MDS uses the same ports and bits, with these differences:

|---
| Behavior | 88-DCDD | 88-MDS
|-|-|-
| Head load | The program loads and unloads the head with Port 2 bits `D2` and `D3`. | Selecting a drive loads the head. Head unload is ignored.
| Last track | Stepping in has no fixed limit. | Stepping in stops at track 34.
| Sector number | 0–31, bits `D5`–`D1` of Port 2 | 0–15, bits `D4`–`D1` of Port 2
| Port 1 with a drive selected | Depends on the head. | `21h` at track 0, `61h` at other tracks. Bit `D0` is 0 during a write.
|---

After you select a drive or step to another track, poll Port 2 until it returns the sector you need. Do not assume
which sector comes first.

## Work with CP/M disks {#experimental-cpm-support}

emuStudio can read and write files on disks with the CP/M file system in three ways:

- The [device window](#drives) works with disks mounted in the running computer.
- [**Load to CP/M disk**](#save-to-cpm-disk) in the source editor saves a compiled program to a mounted disk.
- The [`bin/88-floppy` command](#example-files-readingwriting) works with image files outside emuStudio.

All of them read disk formats from the [format file](#disk-formats). Choose a format for the specific image, since
disks running the same version of CP/M can use different layouts.

| Image | Format |
|:--|:--|
| `cpm22.dsk` bundled with emuStudio, Schorn's `cpm2.dsk` | `cpm2-simh` |
| `altcpm.dsk` from the original SIMH kit | `cpm2-simh-77` |
| Schorn's CP/M 1.4 system disk `cpm1.dsk` | `cpm1-simh` |
| Schorn's `cpm3.dsk` and most Schorn application disks | `cpm3-simh` |
| DeRamp's 8-inch CP/M 3 system images | `cpm3-altair8-deramp` |
| DeRamp's 5.25-inch CP/M 2.2 minidisk `CPM56K-1.DSK` | `cpm2-altair-minidisk-deramp` |

You can also use [`cpmtools`](https://www.moria.de/~michael/cpmtools/) with a matching disk definition or use [R]({{ site.baseurl }}/altair8800/software#run-simh-read) and [W]({{ site.baseurl }}/altair8800/software#run-simh-write) from CP/M.

### Save a compiled program to a CP/M disk {#save-to-cpm-disk}

**Load to CP/M disk** in the source editor saves a compiled program as a CP/M `.COM` file in user area 0 of a mounted
image. The button appears when both conditions hold:

- The program starts at `0100h`. Begin the source with `org 0100h`.
- A drive holds a CP/M disk that is not write-protected.

1. Compile the program.
2. Click **Load to CP/M disk**. If more than one drive is available, choose the drive.
3. Confirm or change the file name. emuStudio suggests the name of the compiled file, shortened to eight characters,
   with the `.COM` extension. It asks before it replaces an existing file.
4. In CP/M, press <kbd>Ctrl</kbd>+<kbd>C</kbd> before you write to the disk, so CP/M reads the changed directory.
   Then run the program by its name.

Saving to the disk leaves the CPU and memory unchanged.

### Create a blank CP/M disk {#create-cpm-image}

1. In the device window, select an empty drive. With the 88-DCDD, set its geometry.
2. Select the **CP/M format** that your CP/M system expects, or keep the automatic choice.
3. Click **New CP/M image...** and enter a new file name. emuStudio refuses to overwrite an existing file. The new
   image is mounted in the drive.

The new image is a data disk without a system. Boot CP/M from a separate system disk, or
[make the new disk bootable](#write-cpm-system).

### Use the command line {#example-files-readingwriting}

The `bin/88-floppy` command lists, copies, and removes files on disk images, creates blank data disks, and makes them
bootable. Run it from any working directory. On Windows, use `bin\88-floppy.bat`.

{: .warning}
Unmount the image in emuStudio before you edit it with the command, and work on a copy. The command opens images for
reading and writing, even when it only lists files.

For a copy of the bundled `cpm22.dsk`, the following commands list the directory, display a text file, copy a host
file in, copy it back out, and remove it from the image:

```sh
bin/88-floppy -f cpm2-simh -i cpm22-work.dsk cpmfs ls
bin/88-floppy -f cpm2-simh -i cpm22-work.dsk cpmfs cat DUMP.ASM
bin/88-floppy -f cpm2-simh -i cpm22-work.dsk cpmfs copy ./HELLO.TXT cpm://HELLO.TXT
bin/88-floppy -f cpm2-simh -i cpm22-work.dsk cpmfs copy cpm://HELLO.TXT ./HELLO-exported.TXT
bin/88-floppy -f cpm2-simh -i cpm22-work.dsk cpmfs rm HELLO.TXT
```

The `cpm://` prefix identifies the end of a copy that is inside the image. Use CP/M filenames of up to eight characters
with an optional three-character extension; the tool rejects longer names. Files are read from any user area. If the
same name exists in more than one user area, `cat` and copying out fail, because each of those is a different file.

Copy supports files spanning multiple directory extents. It checks free allocation blocks and directory entries
before writing. A failed copy returns a nonzero exit status.

To create a blank data disk, choose the format your guest expects and give the command a new filename. The tool
refuses to overwrite an existing file:

```sh
bin/88-floppy -f cpm2-simh -i blank.dsk cpmfs format
```

A blank disk cannot boot until you [write a system to it](#write-cpm-system).

Other useful options:

- `bin/88-floppy -l` lists the format IDs.
- `-F FILE` or `--format-file FILE` reads formats from another file.
- `--help` after `cpmfs` shows all file commands. `cpm` is an alias for `cpmfs`.

### Make a disk bootable {#write-cpm-system}

CP/M boots from the system tracks, which are outside the file system. The `cpmfs sysgen` command writes CP/M 2.2 to
the system tracks of an existing image. It replaces the system that was there and keeps the files.

The command needs three files:

|---
|Argument | Example | Content
|-|-|-
|`BOOT_HEX` | `boot.hex` | Boot sector in Intel HEX format. It runs at address 0.
|`CPM_SYS`  | `CPM.SYS`  | Binary file that starts with the CCP and BDOS (5632 bytes). The rest of the file is ignored.
|`BIOS_HEX` | `bios.hex` | BIOS in Intel HEX format. It starts at the lowest address in the file.
|---

The sources of the boot sector and the BIOS of the bundled `cpm22.dsk` are in `media/altair8800/cpm22`. To write the
same system to `blank.dsk`, run these steps in the emuStudio directory:

1. Get `CPM.SYS` from [cpm22-b.zip](http://www.cpm.z80.de/download/cpm22-b.zip){:target="_blank"}.
2. Compile the boot sector and the BIOS:

   ```sh
   bin/as-8080 -o boot.hex media/altair8800/cpm22/boot.asm
   bin/as-8080 -o bios.hex media/altair8800/cpm22/bios.asm
   ```

3. Write the system tracks:

   ```sh
   bin/88-floppy -f cpm2-simh -i blank.dsk cpmfs sysgen boot.hex CPM.SYS bios.hex
   ```

4. Mount `blank.dsk` in drive A: and run the boot loader `mdbl.bin` at `0xFF00`. CP/M shows the `A>` prompt.

{: .note}
The boot loader `mdbl.bin` sets where the system is on the disk, so `sysgen` accepts only formats with 32 sectors per
track and at least 6 system tracks, such as `cpm2-simh`. It refuses other formats, for example those for minidisks,
and leaves the image unchanged.

### Disk formats

Each format describes how the tool maps CP/M records to raw sectors. The formats are in
`config/88-floppy/cpm-formats.yaml` in the emuStudio installation. The order matters: a drive without its own format
uses the first one with the same `sectorSize` and `driveSpt`.

This is the format of the bundled `cpm22.dsk`:

```yaml
format:
  - id: cpm2-simh
    sectorSize: 137
    sectorSkew: 17
    sectorOps: altair-floppy-mits
    bcInterpretsAsUnused: false
    dateFormat: NOT_USED
    dpb:
      driveSpt: 32
      spt: 32
      bsh: 4          # or blm: 15
      dsm: 495
      drm: 255
      al0: 0xF0
      al1: 0
      ofs: 6
```

Each item of the `format` list has its own parameters and a `dpb` section with the CP/M disk parameter block.

A format supports the following parameters:

|---
|Name | Default value | Valid values | Description
|-|-|-|-
|`id`        | | any string without spaces | Disk format ID
|`sectorSize`        | | > 0 | Raw sector size in bytes
|`sectorSkew`        | 1 | optional; > 0 | Sector interleave factor, not a byte offset. Omit when supplying a nonempty `sectorSkewTable`.
|`sectorSkewTable`   | | optional, one entry per logical sector | Translates each of the `spt` logical sectors to a number from 0 to `driveSpt - 1`. The sector layout may apply further track-specific skew. Supplying both a nonempty table and `sectorSkew` is an error.
|`sectorOps`         | `dummy` | `altair-floppy-mits`, `altair-floppy-deramp`, `altair-minidisk-deramp`, `dummy` | Sector operations - how to extract data from raw sector when reading, or how to encode data to raw sector when writing. Any other value is an error. See below for more information.
|`bcInterpretsAsUnused`| false | true/false | `BC` is a value in a CP/M file record saying number of used bytes in the last data record for the file (`false`) or number of unused bytes in the record (`true`).
|`dateFormat`        | `NOT_USED` | `NOT_USED`, `NATIVE`, `NATIVE2`, `DATE_STAMPER` | What type of date format this CP/M filesystem uses. See a description below.
|---

In `dpb`, `driveSpt` is the number of raw sectors per track, `spt` is the number of logical CP/M
records per track, and `ofs` is the number of reserved tracks. The optional `exm` sets the CP/M extent mask.
The default derives from `bsh` and `dsm`.
The mask must be zero or a contiguous run of low bits within the derived maximum. A directory entry covers
`(exm + 1) × 16 KiB`. For example, `cpm3-altair8-deramp` sets `exm = 0`, so each directory entry covers up to
16 KiB using eight 2 KiB blocks.

### Sector operations (`sectorOps`)

In CP/M, data records are usually prefixed and/or appended with additional data like checksum to obtain a full
sector. A CP/M data record has 128 bytes (this is fixed for all CP/M versions). But standard Altair 8" diskette had
capacity
of 137 bytes, thus still having available space of 9 bytes.

Sector layouts place the 128-byte payload at different offsets. The tool extracts it from the offset defined by
the profile. The Altair layouts generate headers and checksums when writing and extract the payload without
validating the checksum when reading.

This section will describe sector operations supported by emuStudio. There are more possibilities of sector
arrangement, but currently only the following are supported.

**Dummy**

Value: `dummy`

Record is not manipulated at all. Sector size is respected, so the 128-byte record is placed in the beginning
of the sector, padding the rest of available sector space with 0.

**Altair Floppy: MITS**

Value: `altair-floppy-mits`

This layout is used by the [SIMH Altair][altair-schorn]{:target="_blank"} profiles and requires 137-byte raw
sectors. Byte offsets start at zero.

|---
|Byte | Description
|-|-
|0| Track number + 0x80
|1| Header sector number `(logical sector × 17) mod 32`. The configured translation determines the slot in the image.
|2| 0
|3 - 130| Data (128 bytes)
|131| 0xFF ("stop byte")
|132| Data checksum (sum of bytes 3-130)
|133| 0
|134| 0
|135| 0
|136| 0
|---

**Altair Floppy: DeRamp**

Value: `altair-floppy-deramp`

Use the packaged `cpm3-altair8-deramp` profile for DeRamp's 8-inch CP/M 3 images. Its BIOS translation table maps
logical sectors to translated sectors. On tracks 0–5, including the directory, the translated sector is the slot
in the image. On tracks 6–76, the slot is `(translated sector × 17) mod 32`. Byte 1 on those tracks stores the
translated sector before that multiplication.

**Altair Minidisk: DeRamp**

Value: `altair-minidisk-deramp`

Use `cpm2-altair-minidisk-deramp` for DeRamp's 5.25-inch CP/M 2.2 images, such as `CPM56K-1.DSK`. The profile uses
35 tracks, 16 sectors per track, and a sector interleave of 2. Byte 1 on data tracks stores the physical sector
number after interleave.

Both DeRamp layouts use 137-byte sectors. Byte 0 stores the track number with bit 7 set. The checksum is the low
byte of the sum of the 128 payload bytes. Byte offsets start at zero.

| Layout | Tracks | Bytes 1–2 | Payload | Stop byte `FFh` | Checksum |
|:--|:--|:--|:--|--:|--:|
| 8-inch system | 0–5 | `00h 01h` | 3–130 | 131 | 132 |
| 8-inch data | 6–76 | Translated sector, `00h` | 7–134 | 135 | 4 |
| Minidisk system | 0–3 | `00h 01h` | 3–130 | 131 | 132 |
| Minidisk data | 4–34 | Physical sector, `00h` | 7–134 | 135 | 4 |

### Date formats (`dateFormat`)

Date formats are partially described in various manuals: [CP/M tools manual][cpm-tools]{:target="_blank"},
[BDOS replacements for CP/M 2 and 3][bdos-replacements]{:target="_blank"}, 
[CP/M 2.2 file format][cpm-2.2]{:target="_blank"},
[CP/M 3.1 file format][cpm-3.1]{:target="_blank"} and [CP/M 4.1 file format][cpm-4.1]{:target="_blank"}.

**Native 1**

Value: `NATIVE`

This layout stores a creation date and separate modification and access timestamps. Each fourth directory entry
holds timestamps for the preceding three entries:

    21 00 C1 C1 M1 M1 M1 M1 A1 A1 A1 A1 C2 C2 M2 M2
    M2 M2 A2 A2 A2 A2 C3 C3 M3 M3 M3 M3 A3 A3 A3 A3

- `C1` = File 1 Create date
- `M1` = File 1 Modify date/time
- `A1` = File 1 Access date/time
- `C2` = File 2 Create date
- `M2` = File 2 Modify date/time
- `A2` = File 2 Access date/time
- `C3` = File 3 Create date
- `M3` = File 3 Modify date/time
- `A3` = File 3 Access date/time

**Native 2**

Value: `NATIVE2`

P2DOS and CP/M Plus use this layout. Each fourth directory entry holds timestamps for the preceding three entries:

    21 C1 C1 C1 C1 M1 M1 M1 M1 00 00 C2 C2 C2 C2 M2
    M2 M2 M2 00 00 C3 C3 C3 C3 M3 M3 M3 M3 00 00 00

- `C1` = File 1 Create date/time
- `M1` = File 1 Modify date/time
- `C2` = File 2 Create date/time
- `M2` = File 2 Modify date/time
- `C3` = File 3 Create date/time
- `M3` = File 3 Modify date/time

Each timestamp has three fields:

- 2 bytes (little-endian) days starting with 1 at 01-01-1978
- 1 byte hour in BCD format
- 1 byte minute in BCD format

The tool shows day 0 as no timestamp. A timestamp whose hour or minute is not a valid BCD time is shown as
`invalid` and is written back unchanged.

CP/M Plus can use the first timestamp for access time. The tool always reads and writes that field as creation
time.

**Date stamper**

Value: `DATE_STAMPER`

File date/times are saved in a special file called `!!!TIME&.DAT` in the CP/M filesystem. The file during CP/M runtime
is managed by the special software called DateStamper, which must be installed to BDOS manually (
described [here][cpm-tools2]{:target="_blank"},
[here][cpm-filesystem]{:target="_blank"} and [here][zsdos-pdf]{:target="_blank"}).

The tool skips the first entry of each directory sector when allocating entries under `DATE_STAMPER`. It does
not read or update timestamps in `!!!TIME&.DAT`.

[manual]: https://deramp.com/downloads/altair/hardware/8_inch_floppy/Altair%20Floppy%20(88-DCDD)%20Manual.pdf
[manual-mds]: https://deramp.com/downloads/altair/hardware/minidisk/88-MDS%20Minidisk%20Manual.pdf
[manuals-mds]: https://altairclone.com/altair_manuals.htm
[pertec]: http://cini.classiccmp.org/pdf/iCOM/FD400-5x0-5x1_Mar77.pdf
[simh]: http://simh.trailing-edge.com/
[altair-schorn]: https://schorn.ch/altair_3.php
[deramp]: https://deramp.com/altair.html
[disk]: http://vtda.org/docs/computing/MITS/MITS_AltairFloppyDisk88-DCDD_Specs.pdf
[ibm-diskette]: https://en.wikipedia.org/wiki/List_of_floppy_disk_formats#IBM_8-inch_formats
[diskette-history]: https://en.wikipedia.org/wiki/History_of_the_floppy_disk
[simh-disk]: https://github.com/open-simh/simh/blob/master/AltairZ80/altairz80_dsk.c
[programming-history]: https://sectordisk.pw/?doc/sectorstracksbytes
[bdos-replacements]: https://www.seasip.info/Cpm/dosses.html
[cpm-tools]: https://linux.die.net/man/5/cpm
[cpm-tools2]: https://manpages.debian.org/testing/cpmtools/cpm.5.en.html
[cpm-2.2]: https://www.seasip.info/Cpm/format22.html
[cpm-3.1]: https://www.seasip.info/Cpm/format31.html
[cpm-4.1]: https://www.seasip.info/Cpm/format41.html
[zsdos]: https://github.com/wwarthen/RomWBW/tree/master/Source/ZSDOS
[cpm-filesystem]: https://deramp.com/downloads/digital_research/Manuals/CPM%20File%20System.pdf
[zsdos-pdf]: https://github.com/wwarthen/RomWBW/blob/master/Source/ZSDOS/zsdos.pdf
