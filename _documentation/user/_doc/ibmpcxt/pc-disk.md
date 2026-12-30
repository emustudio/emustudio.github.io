---
layout: default
title: Device "pc-disk"
description: "Attach PC/XT fixed disk images, install PC DOS on drive E:, watch the drives and the controller, and program the Xebec fixed disk adapter."
nav_order: 9
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/pc-disk
---

{% include analytics.html category="IBMPCXT" %}

# PC fixed disks

The `pc-disk` plugin emulates the IBM PC/XT fixed disk adapter, a Xebec controller for up to two fixed disks. Each drive
holds one raw image file. With the adapter's option ROM installed, the BIOS boots PC DOS from **Drive 0**, and DOS
keeps programs and documents on the disk between sessions.

![Opened Seagate ST-412 fixed disk with its platter, head assembly, and connectors visible]({{ site.baseurl }}/assets/ibmpcxt/pc-disk-st412-photo.jpg){: style="max-width: 520px; width: 100%; height: auto;" }

*Seagate ST-412, a 10 MB drive used in the original IBM PC/XT. Photo by [Nicolasfoster][disk-photo]{:target="_blank"},
resized and converted to JPEG. [CC0 1.0][disk-photo-license]{:target="_blank"}.*

- Two drives, **Drive 0** and **Drive 1**, each with its own image and write protection.
- Fixed disks of 5, 10, 15, and 25 MB, stored as raw images of 512-byte sectors.
- Ports `320h`–`323h`, IRQ 5, and DMA channel 3 by default. The ports work only when the Xebec option ROM is
  loaded at `C8000h`.
- Read, write, format, seek, sense, and diagnostic commands of the Xebec controller. Read Long and Write Long are not
  supported.
- No mechanical timing, ECC, or retries. Seeks finish at once, and the control byte of each command is ignored.

## Original manuals

- [IBM Personal Computer XT Technical Reference, fixed disk adapter (PDF)][ibm-fixed-disk]{:target="_blank"}
- [IBM Personal Computer XT Technical Reference, fixed disk BIOS listing (PDF)][ibm-fixed-bios]{:target="_blank"}
- [IBM Personal Computer 20MB Fixed Disk Drive Adapter (PDF)][ibm-fixed-20mb]{:target="_blank"}
- [Seagate ST-506/ST-412 OEM Manual (PDF)][seagate-st412]{:target="_blank"}

<span id="inspect-device-status"></span>

## PC fixed disks window

The window has two tabs. **Drives** lists the drives and changes their disks. **Controller** shows the registers of the
adapter, so you can watch a program that drives the hardware.

To open the window, choose **PC fixed disks** in **Emulator → Peripheral devices** and click **Show device...**. It
refreshes every 100 ms. The screenshot shows **Drive 0** after `dir e:` in PC DOS 2.00.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 559px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-disk-status.png" alt="PC fixed disks window with drive 0 selected: xt-fixed.img, 10 MB, cylinder 0, head 0, sector 9. Drive 1 is empty.">
  <span class="circle" style="left: 20.6%; top: 24.5%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 14.16%; top: 16.62%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 58.17%; top: 24.87%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 78.74%; top: 34.17%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 67.92%; top: 50.88%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 70.07%; top: 56.66%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Drives**. The name of the image in each drive. Select a drive to see its details on the right. A drive without an image has an empty name. |
| <span class="circle">2</span> | **Mount...** and **Unmount**. Put an image into the selected drive, or take it out. <kbd>Ctrl</kbd>+<kbd>O</kbd> and a double-click on a drive also mount an image. |
| <span class="circle">3</span> | **Write protect**. Cleared by default. When selected, the guest can read the disk, but every write fails. |
| <span class="circle">4</span> | **Selected drive**. The path of the image and its **Size**. An empty drive shows **No image**. |
| <span class="circle">5</span> | **Cylinder**, **Head**, and **Sector**. The position of the last sector which the controller transferred. |
| <span class="circle">6</span> | **Busy**. Lit while the drive performs a command. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **PC fixed disks** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window.

<figure class="guide-screenshot" style="--screenshot-width: 831px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-disk-status-terminal.png" alt="PC fixed disks window in the terminal version with the list of drives on the left and the selected drive on the right">
  <span class="circle" style="left: 6.52%; top: 42.84%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 34.84%; top: 21.34%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 43.5%; top: 29.94%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 87.91%; top: 50%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 68.41%; top: 71.49%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 68.41%; top: 84.39%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Drives**. The name of the image in each drive. Select a drive to see its details on the right. A drive without an image has an empty name. |
| <span class="circle">2</span> | **Mount...** and **Unmount**. Put an image into the selected drive, or take it out. <kbd>Ctrl</kbd>+<kbd>O</kbd> and a double-click on a drive also mount an image. |
| <span class="circle">3</span> | **Write protect**. Cleared by default. When selected, the guest can read the disk, but every write fails. |
| <span class="circle">4</span> | **Selected drive**. The path of the image and its **Size**. An empty drive shows **No image**. |
| <span class="circle">5</span> | **Cylinder**, **Head**, and **Sector**. The position of the last sector which the controller transferred. |
| <span class="circle">6</span> | **Busy**. Lit while the drive performs a command. |

</div>
</div>

<span id="mount-or-eject-an-image"></span>

### Attach a fixed disk image

Attaching an image puts a fixed disk in the computer. The first time, attach it in the settings together with the option
ROM of the adapter. Later, you can change disks in the window.

**In the settings.** These steps attach a 10 MB image as **Drive 0**. If you have no image yet,
[create a blank one](#create-a-blank-fixed-disk-image) first.

1. Copy the Xebec option ROM to `media/ibm-pc-xt/xebec.rom` and the disk image to `media/ibm-pc-xt/xt-fixed.img` in the
   emuStudio installation.
2. Choose **Emulation → Settings...** and select **PC fixed disks**. The dialog is shown in
   [Configuration](#configuration).
3. Set **Option ROM of the adapter** to `ibm-pc-xt/xebec.rom`.
4. Set **Disk image of drive 0 mounted at start** to `ibm-pc-xt/xt-fixed.img`, and keep **Drive 0 is write-protected**
   cleared, so that DOS can write to the disk.
5. Click **Save**, then exit emuStudio and open **IBM PC/XT (5160)** again. The adapter and its ROM are installed only
   when the computer opens.
6. Click **Run emulation**. The GLaBIOS start-up screen lists the disk with `ROM [ C800 ]`, `HDD [ 1 ]`, `C: [ 10 MB ]`,
   and `CHS [ 305 4 17 ]`.

**In the window.** These steps change a disk when the option ROM is already installed.

1. Select the drive <span class="circle">1</span> and click **Mount...** <span class="circle">2</span>. The file chooser lists `.img`,
   `.dsk`, `.bin`, `.ima`, and `.raw` files.
2. Choose the image. Its name appears in the list, and **Size** shows its size, for example `10 MB`
   <span class="circle">4</span>.
3. Click **Reset emulation**, then **Run emulation**. The BIOS finds the size of the disk only when the computer starts.

To remove a disk, select its drive and click **Unmount** <span class="circle">2</span>. The drive then shows
**No image**.

emuStudio finds the disk size from the length of the file, see [Supported disk sizes](#supported-disk-sizes). Changes in
the window apply at once. emuStudio saves them in the computer configuration and mounts the images again when you open
the computer next time.

{: .warning }
> Set the option ROM before you mount an image in the window. The window accepts an image without the ROM and saves it, but
> the BIOS can't use the disk. The next time you open the computer, an error dialog shows
> `option_rom: is required if there is a disk image`. To stop it, [install the option ROM](#install-the-option-rom) or
> unmount the image.

{: .warning }
> Unless the drive is write-protected, guest writes go straight to the image file, and there is no undo. Make a copy of an
> image that you want to keep. Unmount an image before you edit or replace its file on the host.

{: .tip }
> Pause the emulation before you change a disk or its write protection under a running program. A command that runs during
> the change fails, and Request Sense returns `84h` or `A0h`.

If emuStudio can't mount an image, it shows **Cannot mount** with the path and the reason, and the drive keeps its
disk. These are the usual reasons:

| Message | Solution |
|:--------|:---------|
| `... must contain exactly 5, 10, 15 or 25 MB` | The file has another length. Use a raw image with one of the exact lengths in [Supported disk sizes](#supported-disk-sizes). |
| `Image already mounted: ...` | The image is in the other drive, or another program has locked the file. Unmount it there first. |

<span id="read-the-controller-line"></span>

### Read the Controller tab

The **Controller** tab shows the adapter. A lit lamp is a bit with the value 1. The values in the screenshot remain after
a completed command:

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 559px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-disk-controller-tab.png" alt="Controller tab: status 0x01, DMA and IRQ mask 0x00, selected drive 0, sense 0x00, no unread result bytes, IRQ 5, DMA channel 3">
  <span class="circle" style="left: 36.52%; top: 14.11%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 36.52%; top: 52.76%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 74.09%; top: 19.6%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 78.38%; top: 25.13%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 74.09%; top: 30.65%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 64.34%; top: 39.2%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Status**. The [status register](#status-register-bits) at `321h`. Only REQ is set. The guest read the completion byte, so the controller waits for the next command. |
| <span class="circle">2</span> | **DMA and IRQ mask**. The last value written to `323h`. The option ROM writes `00h` when a command ends, which disables DMA and IRQ requests. |
| <span class="circle">3</span> | **Selected drive**. The drive of the last command. |
| <span class="circle">4</span> | **Sense**. The saved error code that [Request Sense](#request-sense) returns. The command ended without error. |
| <span class="circle">5</span> | **Unread result bytes**. The result bytes which wait at `320h`. The completion byte was read. |
| <span class="circle">6</span> | **Connection**. The interrupt line and the DMA channel from the [settings](#configuration). Without an option ROM, the tab shows **Not installed (set the option ROM)**. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **PC fixed disks** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window. Select the **Controller** tab with
the arrow keys.

<figure class="guide-screenshot" style="--screenshot-width: 579px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-disk-controller-tab-terminal.png" alt="Controller tab in the terminal version with the registers of the controller">
  <span class="circle" style="left: 13.84%; top: 19.64%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 29.38%; top: 68.34%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 79.53%; top: 25.14%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 81.87%; top: 32.48%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 86.53%; top: 48.17%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 73.32%; top: 50%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Status**. The [status register](#status-register-bits) at `321h`. Only REQ is set. The guest read the completion byte, so the controller waits for the next command. |
| <span class="circle">2</span> | **DMA and IRQ mask**. The last value written to `323h`. The option ROM writes `00h` when a command ends, which disables DMA and IRQ requests. |
| <span class="circle">3</span> | **Selected drive**. The drive of the last command. |
| <span class="circle">4</span> | **Sense**. The saved error code that [Request Sense](#request-sense) returns. The command ended without error. |
| <span class="circle">5</span> | **Unread result bytes**. The result bytes which wait at `320h`. The completion byte was read. |
| <span class="circle">6</span> | **Connection**. The interrupt line and the DMA channel from the [settings](#configuration). Without an option ROM, the tab shows **Not installed (set the option ROM)**. |

</div>
</div>

## Prepare a fixed disk

A disk for DOS starts as a blank image. These sections create the image and then install PC DOS 2.00 on it.

### Create a blank fixed disk image

A new disk starts as a file of zeros with the exact length of a [supported disk size](#supported-disk-sizes).
emuStudio never creates an image, and it checks only the length, so the BIOS and DOS see a disk with no partition and no
file system. This command creates a 10 MB image of 20,808 × 512 = 10,653,696 bytes and refuses to overwrite an existing
file:

```bash
python3 -c "open('xt-fixed.img', 'xb').truncate(10653696)"
```

[Attach](#attach-a-fixed-disk-image) the file as **Drive 0** without write protection. The window shows `10 MB`.

### Install PC DOS on the disk

A blank disk needs a DOS partition, a file system, and the system files before it can boot. The PC DOS 2.00 system
diskette has the tools for all three: `FDISK` and `FORMAT`.

1. [Mount the PC DOS 2.00 system diskette]({{ site.baseurl }}/ibmpcxt/pc-floppy#mount-a-diskette-image) in **A:**.
2. Click **Reset emulation**, then **Run emulation**. Press <kbd>Enter</kbd> at the date and time prompts.
3. At `A>`, enter `FDISK`. Select **1. Create DOS Partition**, then enter **Y** to give the whole disk to DOS.
   FDISK also marks the partition active.
4. Leave the diskette in **A:** and press a key when FDISK asks for it. If the screen stays at FDISK, click
   **Reset emulation**, then **Run emulation**.
5. Press <kbd>Enter</kbd> at the date and time prompts. At `A>`, enter `FORMAT E: /S` and press <kbd>Enter</kbd>
   to begin. Wait for **System transferred** and the `A>` prompt.
6. Enter `dir e:`. The listing shows `COMMAND.COM`, as in the screenshot in
   [Find the fixed disk as drive E:](#find-the-fixed-disk-as-drive-e).

The disk now boots on its own. Unmount the diskette from **A:**, click **Reset emulation**, then **Run emulation**, and
DOS starts with the `E>` prompt. The same procedure, with screenshots of `FDISK` and `FORMAT`, is in
[Install PC DOS on a fixed disk]({{ site.baseurl }}/ibmpcxt/software#install-pc-dos-on-a-fixed-disk).

## Find the fixed disk as drive E:

GLaBIOS lists the disk as `C: [ 10 MB ]`, but PC DOS 2.00 calls it **E:**. DOS 2.00 gives the first drive letters
to diskette drives, one for each drive in the BIOS equipment word. The motherboard always reports four diskette drives
in its [SW1 switches]({{ site.baseurl }}/ibmpcxt/ibm-xt-board#sw1-equipment-switches), so **A:** through **D:** are
diskettes and the first fixed disk becomes **E:**. No setting changes this, and **C:** is the third diskette drive.

1. Boot PC DOS 2.00 from **A:** with the fixed disk attached.
2. At `A>`, enter `dir e:`.

The listing shows the root directory of the fixed disk:

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 1051px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-disk-dos-e.png" alt="CGA display of PC DOS 2.00. The ver command prints IBM Personal Computer DOS Version 2.00. The dir e: command prints Volume in drive E has no label, Directory of E:\, COMMAND.COM of 17664 bytes dated 3-08-83 12:00p, and 1 File(s) 10543104 bytes free">
</figure>

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **PC display** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>F12</kbd> returns to the main screen.

<figure class="guide-screenshot" style="--screenshot-width: 759px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-disk-dos-e-terminal.png" alt="PC display in the terminal version after dir e:, which lists COMMAND.COM on drive E">
</figure>

</div>
</div>

`COMMAND.COM` is the only visible file, because `FORMAT /S` also copied the hidden system files. The disk has
10,543,104 bytes free.

## Supported disk sizes

The four sizes are the drive types of the Xebec adapter. All have 17 sectors of 512 bytes per track, and they differ
in the number of cylinders and heads.

| Disk size | Cylinders | Heads | Sectors per track | Total sectors | Image size (bytes) | Switch bits |
|:----------|----------:|------:|------------------:|--------------:|-------------------:|:-----------:|
| 5 MB | 306 | 2 | 17 | 10,404 | 5,326,848 | `00` |
| 10 MB | 306 | 4 | 17 | 20,808 | 10,653,696 | `11` |
| 15 MB | 306 | 6 | 17 | 31,212 | 15,980,544 | `10` |
| 25 MB | 375 | 8 | 17 | 51,000 | 26,112,000 | `01` |

An image is a plain file of sectors in cylinder, head, sector order, with no header. A partitioned image holds the
master boot record in its first sector. Cylinder `C`, head `H`, and sector `S` all count from 0 in Xebec commands,
so the image sector, counted from 0, is

`(C × heads + H) × 17 + S`

and its byte offset is that number times 512. The file length must match the table exactly, because
emuStudio uses it to find the disk size.

The BIOS sees one cylinder less. The option ROM reports the number of cylinders minus 2 as the highest cylinder, so
GLaBIOS shows `CHS [ 305 4 17 ]` for the 10 MB disk. DOS never uses the last cylinder, which IBM reserved for
diagnostics. Direct Xebec commands can still address it.

The size of each image also sets the drive-type switch bits that the option ROM reads at `322h`. Bits 3–2 describe
**Drive 0** and bits 1–0 describe **Drive 1**. A drive that has had no image reports `11` (10 MB), and an unmounted drive
keeps the bits of its last image. Bits 7–4 read as `1111`, so two 10 MB drives give `FFh`. The ROM reads the bits when
the computer starts, so reset the computer after you mount an image of another size. The table gives the mapping of
emuStudio. On a physical adapter, the ROM revision determines the drive types.

## Programming reference

This section is for programs that drive the controller directly instead of through BIOS `INT 13h`. It starts with the
boot read of the option ROM as a worked example, then lists the ports, the status bits, the command block, and the
commands.

### Read the boot sector like the option ROM

At boot, GLaBIOS calls `INT 13h` to read the first sector of **Drive 0** to `0000:7C00h`, and the Xebec option ROM
does the work in six steps. The diagram shows the bytes it sends, and the list below explains each step.

![Six numbered steps of the Xebec boot read: program DMA channel 3 for 512 bytes at 0000:7C00h, select the controller with 03h at 322h and 323h, send the command block 08h 00h 00h 00h 01h 05h to 320h, unmask DMA channel 3 and IRQ 5, take IRQ 5 with status 2Eh, and read the completion byte 00h]({{ site.baseurl }}/assets/ibmpcxt/pc-disk-controller.svg){: style="max-width: 556px; width: 100%; height: auto;" }

1. **Program DMA channel 3.** Write to `0Ch` to clear the byte flip-flop. The ROM reuses the mode byte, but any value
   works. Next, write mode `47h` (single transfer, device to memory, channel 3) to `0Bh`, address `00h 7Ch` to `06h`,
   page `00h` to `82h`, and count `FFh 01h` (512 − 1) to `07h`. See [PC DMA]({{ site.baseurl }}/ibmpcxt/pc-dma).
2. **Select the controller.** Write `03h` to `322h` to select it, and `03h` to `323h` to enable DMA (bit 0) and IRQ
   (bit 1) requests. Poll `321h` until `(status AND 0Fh)` is `0Dh`: REQ, C/D, and BUSY.
3. **Send the command block.** Write `08h 00h 00h 00h 01h 05h` to `320h`: Read, drive 0 and head 0, sector 0 and
   cylinder bits 9–8, cylinder bits 7–0, one sector, and control byte `05h`. The BIOS sector 1 becomes Xebec sector
   0. The ROM checks bit 0 of `321h` after the block.
4. **Unmask and transfer.** Write `03h` to `0Ah` to unmask DMA channel 3, and clear bit 5 of the
   [8259A PIC]({{ site.baseurl }}/ibmpcxt/pc-pic) mask at port `21h` to unmask IRQ 5. DMA channel 3 moves the
   512 bytes of image sector 0 to `0000:7C00h`. Until the channel is unmasked, the status is
   `08h`: only BUSY is set.
5. **Take the completion interrupt.** The status changes to `2Eh` (IRQ, BUSY, C/D, and I/O), and the controller raises
   IRQ 5, which calls `INT 0Dh`. The ROM's handler sends EOI `20h` to port `20h`, then masks DMA channel 3 and IRQ 5
   again.
6. **Read the completion byte.** `IN 320h` returns `00h`: bit 5 is the drive (0) and bit 1 is clear, so there is no
   error. The status returns to `01h`. Finally, the ROM writes `00h` to `323h`.

After this read, the **Controller** tab shows the same values as in the screenshot, and **Drive 0** shows cylinder 0,
head 0, sector 0.

### Ports

The [motherboard]({{ site.baseurl }}/ibmpcxt/ibm-xt-board#io-ports-irqs-and-dma) forwards `320h`–`323h` to the
controller only when an option ROM is loaded. Use 8-bit `IN AL, DX` and `OUT DX, AL`. Commands and results share
`320h`, and the status at `321h` tells which direction is valid.

| Port | Read | Write |
|:-----|:-----|:------|
| `320h` | Next result byte. Reading clears the IRQ flag of the controller. After the last byte, the status becomes `01h`. An empty result queue returns `00h`. | Command block byte. |
| `321h` | Status, see [Status register bits](#status-register-bits). | Any value resets the controller. Clears command, result, mask, sense, DMA request, and sector buffer, and sets the selected drive and both positions to 0. |
| `322h` | Drive-type switches of both drives, see [Supported disk sizes](#supported-disk-sizes). | Any value selects the controller. Cancels a DMA request, discards unread results, and starts a new command with status `0Dh`. |
| `323h` | `FFh` | DMA and IRQ mask. Bit 0 enables DMA, bit 1 enables the IRQ, and bits 7–2 have no effect. Reset clears the mask to `00h`. |

### Status register bits

| Bit | Mask | Meaning when set |
|----:|:-----|:-----------------|
| 0 | `01h` | **REQ**. The controller is ready for a byte. A status read sets this bit for results and for the parameters of command `0Ch`, so the first poll can return with REQ clear. |
| 1 | `02h` | **I/O**. The byte goes from the controller to the CPU. Clear means CPU to controller. |
| 2 | `04h` | **C/D**. The byte is a command, parameter, or result. Sector data moves by DMA. |
| 3 | `08h` | **BUSY**. The controller is selected, executing, or holding unread results. |
| 4 | `10h` | Reads 0 in emuStudio. |
| 5 | `20h` | **IRQ**. The controller raised its interrupt. Reading `320h` clears this flag. |
| 7–6 | `C0h` | Read 0. |

| Status | Controller state | CPU action |
|:-------|:-----------------|:-----------|
| `00h` | After reset | Write `322h` to select the controller. |
| `0Dh` | Waiting for command bytes | Write the next byte to `320h`. |
| `08h` | Executing, or waiting for the DMA channel | Wait. Unmask the DMA channel if needed. |
| `0Fh`, `2Fh` | Result ready, without or with IRQ. The first poll can return `0Eh` or `2Eh`, before REQ is set. | Read `320h`. |
| `01h` | Idle after the result | Select the controller for the next command. |

### Command block

Send six bytes after selecting the controller. Only command `0Ch` takes eight more bytes, 14 in total.

| Byte | Bits | Value |
|:-----|:-----|:------|
| 0 | 7–5, 4–0 | Command class and opcode. The command table gives the whole byte. |
| 1 | 7–6, 5, 4–0 | Reserved (0), drive (0 or 1), head. |
| 2 | 7–6, 5–0 | Cylinder bits 9–8, sector counted from 0 (`0`–`16`). |
| 3 | 7–0 | Cylinder bits 7–0. |
| 4 | 7–0 | Sector count for Read Verify, Read, and Write. `00h` means 256. Format commands use it for the interleave on hardware. |
| 5 | 7, 6, 5–3, 2–0 | Control byte. Bit 7 disables retries, bit 6 disables ECC rereads, and bits 2–0 select the step rate. The option ROM sends `05h` for the 10 MB disk, the 70 µs step rate. emuStudio ignores this byte. |

Every command ends with a completion byte. Bit 5 repeats the drive and bit 1 flags an error, and the other bits are
0. **Drive 0** returns `00h` or `02h`, and **Drive 1** returns `20h` or `22h`. Read any data result bytes before the
completion byte.

### Commands

| Command | Operation | emuStudio behavior |
|:--------|:----------|:-------------------|
| `00h` | Test Drive Ready | Succeeds with a mounted image and a valid address. |
| `01h` | Recalibrate | Checks the address and completes at once. |
| `03h` | Request Sense | Returns four sense bytes, then the completion byte. Clears the saved error. |
| `04h` | Format Drive | Fills every sector of a writable image with `F6h`. |
| `05h` | Read Verify | Checks the address and sector count without reading the image or using DMA. |
| `06h`, `07h` | Format Track, Format Bad Track | Both fill the addressed track of a writable image with `F6h`. No bad-track mapping or interleave. |
| `08h`, `0Ah` | Read, Write | Move `count × 512` bytes by DMA. The last sector stays in the sector buffer. |
| `0Bh` | Seek | Checks and records the address and completes at once. |
| `0Ch` | Initialize Drive Characteristics | Accepts the eight parameter bytes. The geometry comes from the image size. |
| `0Dh` | Read ECC Burst Error Length | Returns `00h`, then the completion byte. |
| `0Eh`, `0Fh` | Read Sector Buffer, Write Sector Buffer | Move 512 bytes by DMA between RAM and the sector buffer, even with both drives empty. |
| `E0h`, `E4h` | RAM Diagnostic, Controller Diagnostic | Succeed without a test. |
| `E3h` | Drive Diagnostic | Checks that an image is mounted and the address is valid. |
| `E5h`, `E6h` | Read Long, Write Long | Not supported. On hardware they move four ECC bytes after each sector. |
| Other | Not supported | Fail with a command error. |

The eight parameter bytes of `0Ch` are, in order: cylinders (2 bytes), heads (1), first reduced-write-current cylinder
(2), first write-precompensation cylinder (2), and maximum ECC burst length (1). Send all eight even though emuStudio
ignores them.

### Request Sense

After an error, send `03h` with the drive bit set for the failing drive and the other bytes 0. The controller saves one
error for both drives. Sense bytes 1–3 repeat bytes 1–3 of the failed command block and are 0 before any failure.
Bit 7 of byte 0 tells that the address is valid.

| Sense byte 0 | Cause in emuStudio |
|:-------------|:-------------------|
| `00h` | No saved error. |
| `83h` | The image is write-protected, or the host file failed. |
| `84h` | The drive is empty, or the image changed before the command ran. |
| `94h` | Read Verify, Read, or Write runs past the end of the image. |
| `A0h` | Command not supported, DMA disabled or refused, a short DMA transfer, or the image changed during DMA. |
| `A1h` | Cylinder, head, or first sector out of range. |

Bits 5–4 of an error code give the error type and bits 3–0 the code. The adapter manual lists more codes that only
physical hardware returns.

### Program a sector read

DOS programs read the disk through BIOS `INT 13h`, and the option ROM handles the controller. Call `INT 13h` with:

- `AH` = `02h` to read, or `03h` to write, and `AL` = the sector count.
- `ES:BX` = the buffer.
- `DL` = `80h` for **Drive 0** or `81h` for **Drive 1**, and `DH` = the head.
- `CH` = cylinder bits 7–0, and `CL` = cylinder bits 9–8 in bits 7–6 and the sector, counted from **1**, in bits 5–0.

On return, the carry flag is clear and `AH` is `00h` on success.

Direct Xebec commands count sectors from **0**. Read and Write continue through the next image sectors, across track
boundaries. The following sequence reads **Drive 0**, cylinder 0, head 0, sector 0 into physical RAM `08000h` by
polling, without an interrupt.

1. Write any byte to `321h` to reset the controller. Program [DMA channel 3]({{ site.baseurl }}/ibmpcxt/pc-dma) with
   the port writes in the table below. Keep each buffer within one 64 KiB DMA page.
2. Write `01h` to `323h` to enable DMA with the IRQ disabled. Next, write any byte to `322h` to select the controller.
3. Before each write to `320h`, poll `321h` until `(status AND 0Fh)` is `0Dh`. Send `08h 00h 00h 00h 01h 00h`.
4. Poll `321h` until `(status AND 0Fh)` is `0Fh`, then read `320h`. `00h` means the 512 bytes are at `08000h`. If bit 1
   is set, send Request Sense. Limit the number of polls in each wait.

| DMA setup | Port | Values, in order |
|:----------|:-----|:-----------------|
| Mask channel 3 | `0Ah` | `07h` |
| Clear the byte flip-flop | `0Ch` | `00h` |
| Single transfer, device to memory | `0Bh` | `47h` |
| Page | `82h` | `00h` |
| Address, low byte first | `06h` | `00h`, `80h` |
| Count minus one | `07h` | `FFh`, `01h` |
| Unmask channel 3 | `0Ah` | `03h` |

To write a sector, use command `0Ah` and DMA mode `4Bh` (memory to device). To use the interrupt, write `03h` to
`323h` and unmask IRQ 5 on the [8259A PIC]({{ site.baseurl }}/ibmpcxt/pc-pic). The handler reads the completion byte,
which clears the IRQ flag of the controller, and sends EOI `20h` to port `20h`.

## Configuration

The settings hold the option ROM, the disks for the start of the computer, the interrupt line, and the DMA channel. To
change them, choose **Emulation → Settings...** and select **PC fixed disks**. The changes take effect when you open the
computer next time.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 724px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-disk-settings.png" alt="Settings dialog with PC fixed disks selected. The option ROM of the adapter is ibm-pc-xt/xebec.rom. Drive 0 has the image ibm-pc-xt/xt-fixed.img and drive 1 has none. Neither drive is write-protected. The interrupt request line is 5 and the DMA channel is 3.">
  <span class="circle" style="left: 19.64%; top: 41.47%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 54.51%; top: 19.84%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 60.31%; top: 30.95%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 55.55%; top: 38.69%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 49.61%; top: 60.32%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 43.81%; top: 66.67%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 89.46%; top: 95.83%;" aria-hidden="true">7</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Plugin**. Select **PC fixed disks** under **Devices**. |
| <span class="circle">2</span> | **Option ROM of the adapter**. Type the path or click **Browse...**, which lists `.bin` and `.rom` files. Without the ROM, the adapter is not installed. |
| <span class="circle">3</span> | **Disk image of drive 0 mounted at start**. An empty field means no disk. **Drive 1** has the same field. |
| <span class="circle">4</span> | **Drive 0 is write-protected**. Select it to keep the guest from writing to the disk. **Drive 1** has the same option. |
| <span class="circle">5</span> | **Interrupt request line**. Line of the [8259A PIC]({{ site.baseurl }}/ibmpcxt/pc-pic). The IBM option ROM uses 5, which the BIOS maps to `INT 0Dh`. |
| <span class="circle">6</span> | **DMA channel**. Channel of the [8237A DMA]({{ site.baseurl }}/ibmpcxt/pc-dma) controller. The IBM option ROM uses 3. |
| <span class="circle">7</span> | **Save**. Store the settings of all plugins. **Cancel** discards the changes. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#change-settings-in-a-terminal), choose
**Settings** on the main screen and select **PC fixed disks** in the list.

<figure class="guide-screenshot" style="--screenshot-width: 858px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-disk-settings-terminal.png" alt="Settings dialog in the terminal version with PC fixed disks selected and its settings on the right side">
  <span class="circle" style="left: 17.89%; top: 32.99%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 25.35%; top: 26.93%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 62.06%; top: 38.66%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 59.97%; top: 47.16%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 25.35%; top: 72.69%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 41.08%; top: 78.36%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 80.94%; top: 86.87%;" aria-hidden="true">7</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **PC fixed disks** under **Devices**. |
| <span class="circle">2</span> | **Option ROM of the adapter**. Type the path or choose **Browse…**, which lists `.bin` and `.rom` files. Without the ROM, the adapter is not installed. |
| <span class="circle">3</span> | **Disk image of drive 0 mounted at start**. An empty field means no disk. **Drive 1** has the same field. |
| <span class="circle">4</span> | **Drive 0 is write-protected**. Select it to keep the guest from writing to the disk. **Drive 1** has the same option. |
| <span class="circle">5</span> | **Interrupt request line**. Line of the [8259A PIC]({{ site.baseurl }}/ibmpcxt/pc-pic). The IBM option ROM uses 5, which the BIOS maps to `INT 0Dh`. |
| <span class="circle">6</span> | **DMA channel**. Channel of the [8237A DMA]({{ site.baseurl }}/ibmpcxt/pc-dma) controller. The IBM option ROM uses 3. |
| <span class="circle">7</span> | **Save**. Store the settings of all plugins. **Cancel** discards the changes. |

</div>
</div>

{: .note }
> If an image is missing or has a wrong size, the computer still opens. An error dialog names the setting, for example
> `image_0`, and the drive stays empty. In automation, the run fails instead.

<span id="configure-the-option-rom-and-cpu-connection"></span>

### Install the option ROM

The option ROM is the BIOS extension of the adapter. It adds the fixed disk functions of `INT 13h` and lets the BIOS
boot from **Drive 0**. Without a ROM, the motherboard leaves ports `320h`–`323h` unconnected: reads return `FFh` and
writes are ignored. The BIOS then finds no fixed disk, and DOS can't use it.

1. Copy the ROM file to `media/ibm-pc-xt/` in the emuStudio installation, for example as `xebec.rom`. The IBM ROM
   5000059 has 8 KiB.
2. In the settings, set **Option ROM of the adapter** <span class="circle">2</span> to `ibm-pc-xt/xebec.rom`.
3. Keep **Interrupt request line** <span class="circle">5</span> at 5 and **DMA channel** <span class="circle">6</span> at 3.
4. Click **Save** <span class="circle">7</span>, then exit emuStudio and open **IBM PC/XT (5160)** again. The motherboard maps
   the ROM at `C8000h`, and the GLaBIOS start-up screen shows `ROM [ C800 ]` and `Size [ 8 KB ]`.

If the ROM file is missing or invalid, an error dialog names `option_rom` and the reason, and the computer opens without
the adapter. The file must meet these rules:

| Rule | Message |
|:-----|:--------|
| The file has 512 bytes to 32 KiB, in steps of 512 bytes. | `must be a raw option ROM of up to 32 KiB` |
| It starts with `55h AAh`. Byte 2 gives the ROM length in 512-byte blocks, at least 1 and no more than the file has. | `has an invalid header of an option ROM` |
| The bytes of that length add up to `00h`. | `has an invalid checksum` |

<span id="configuration-file"></span>

### Edit the configuration file

The same settings are in the `settings` table of the `pc-disk` device in `config/IBMPCXT5160.toml`. Close the computer
before you edit the file. This example installs the adapter with one disk:

```toml
settings = { option_rom = "ibm-pc-xt/xebec.rom", image_0 = "ibm-pc-xt/xt-fixed.img" }
```

| Setting | Type | Default | Valid values | Description |
|:--------|:-----|:--------|:-------------|:------------|
| `option_rom` | `string` | None | Path to a raw option ROM | ROM of the adapter. Required when an image is set. |
| `image_0`, `image_1` | `string` | None | Path to a raw image of a [supported size](#supported-disk-sizes) | Disk in the drive when the computer opens. |
| `read_only_0`, `read_only_1` | `boolean` | `false` | `true`, `false` | Write protection of the drive. With `true`, every write fails. |
| `irq` | `integer` | `5` | `0`–`7` | Interrupt request line. |
| `dma_channel` | `integer` | `3` | `0`–`3` | DMA channel. |

If the file has a `[DEVICE.settings]` table for this device instead of the `settings = { }` line, put each setting on its own
line in that table. A relative path starts in the `media/` directory of the emuStudio installation.

In automation, set the same names with `--set`, for example `--set 'device:pc-disk.option_rom="ibm-pc-xt/xebec.rom"'`. See
[IBM PC/XT automation]({{ site.baseurl }}/ibmpcxt/automation).

[disk-photo]: https://commons.wikimedia.org/wiki/File:Seagate-Technologies-Model-ST-412-Teardown-1.png
[disk-photo-license]: https://creativecommons.org/publicdomain/zero/1.0/
[ibm-fixed-disk]: https://old.vgamuseum.info/images/stories/doc/ibm/ibm5160techref.pdf#page=189
[ibm-fixed-bios]: https://old.vgamuseum.info/images/stories/doc/ibm/ibm5160techref.pdf#page=411
[ibm-fixed-20mb]: https://minuszerodegrees.net/oa/OA%20-%20IBM%20PC%2020MB%20Fixed%20Disk%20Drive%20Adapter.pdf#page=7
[seagate-st412]: https://bitsavers.trailing-edge.com/pdf/seagate/mfm/ST-412/ST412_OEMmanual_Apr82.pdf
