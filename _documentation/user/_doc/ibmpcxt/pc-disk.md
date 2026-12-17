---
layout: default
title: Device "pc-disk"
description: "Attach PC/XT fixed disk images, install PC DOS on drive E:, read the fixed disk status window, and program the Xebec fixed disk adapter."
nav_order: 9
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/pc-disk
---

{% include analytics.html category="IBMPCXT" %}

# PC Hard Disk

PC Hard Disk emulates the IBM PC/XT fixed disk adapter, a Xebec controller for up to two fixed disks. Each drive
holds one raw image file. With the adapter's option ROM installed, the BIOS boots PC DOS from **Drive 0**, and DOS
keeps programs and documents on the disk between sessions.

![Opened Seagate ST-412 fixed disk with its platter, head assembly, and connectors visible]({{ site.baseurl }}/assets/ibmpcxt/pc-disk-st412-photo.jpg){: style="max-width: 520px; width: 100%; height: auto;" }

*Seagate ST-412, a 10 MB drive used in the original IBM PC/XT. Photo by [Nicolasfoster][disk-photo]{:target="_blank"},
resized and converted to JPEG. [CC0 1.0][disk-photo-license]{:target="_blank"}.*

- Two drives, **Drive 0** and **Drive 1**, each with its own image, disk size, and write protection.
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

<span id="mount-or-eject-an-image"></span>

## Attach a fixed disk image

Attaching an image puts a fixed disk in the computer. The BIOS needs the Xebec option ROM to use the disk, so the
steps set the ROM first. They attach a 10 MB image as **Drive 0**, which is the state shown in the screenshot.

1. On the **Emulator** tab, select **PC Hard Disk** and click **Show settings...**. The **PC Hard Disk settings**
   window opens on the **Drive settings** tab.
2. Set the **Option ROM** to `xebec-5000059.rom` on the **Connection with CPU** tab, as described in
   [Configure the option ROM and CPU connection](#configure-the-option-rom-and-cpu-connection). Then return to
   **Drive settings**.
3. Click **Drive 0** <span class="circle">1</span>.
4. Click **Browse…** <span class="circle">3</span> and choose `xt-fixed-10mb.img`. The path appears in
   **Image** <span class="circle">2</span>. You can also type the path.
5. Set **Disk size** <span class="circle">6</span> to the size of the file, **10 MB** for this image.
6. Keep **Write-protect image** <span class="circle">7</span> cleared, so that DOS can write to the disk.
7. Click **Save** <span class="circle">8</span>. The window closes, and the image is mounted in **Drive 0**.
8. Close and reopen the virtual computer, for example by exiting emuStudio and opening **IBM PC/XT (5160)** again.
   The motherboard loads the option ROM only when the computer opens.

<figure class="guide-screenshot" style="--screenshot-width: 600px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-disk-settings.png" alt="PC Hard Disk settings, Drive settings tab, with Drive 0 selected, the path of a 10 MB image, Disk size 10 MB, and Write-protect image cleared">
  <span class="circle" style="left: 16.67%; top: 20.33%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 94.17%; top: 33.83%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 16.33%; top: 49.67%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 29.83%; top: 49.67%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 45.5%; top: 49.67%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 28.75%; top: 64%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 37.92%; top: 72.33%;" aria-hidden="true">7</span>
  <span class="circle" style="left: 70%; top: 92.67%;" aria-hidden="true">8</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Drive**. Select **Drive 0** or **Drive 1**. A green dot on the drive icon marks a mounted image. |
| <span class="circle">2</span> | **Image**. Path of the raw image file for the selected drive. |
| <span class="circle">3</span> | **Browse…**. Choose an image file. The file chooser lists `.img`, `.dsk`, `.bin`, `.ima`, and `.raw` files. |
| <span class="circle">4</span> | **Mount** or **Unmount**. Mount the path in **Image**, or eject the mounted image, at once. The button reads **Mount** for an empty drive with a path entered. |
| <span class="circle">5</span> | **Unmount all**. Eject the images from both drives at once and clear their paths. |
| <span class="circle">6</span> | **Disk size**. 5, 10, 15, or 25 MB. It must match the file length, see [Supported disk sizes](#supported-disk-sizes). |
| <span class="circle">7</span> | **Write-protect image**. Cleared by default. When selected, the guest can read the image but every write fails. |
| <span class="circle">8</span> | **Close** and **Save**. **Save** applies the changed drives and the **Connection with CPU** settings, then closes the window. **Close** discards edits that were not applied. |

When you click **Run**, the GLaBIOS start-up screen lists the disk with `ROM [ C800 ]`, `HDD [ 1 ]`,
`C: [ 10 MB ]`, and `CHS [ 305 4 17 ]`. The **Mounted image** box of the [PC Hard Disk Window](#pc-hard-disk-window)
shows the path and `10 MB · 306 cylinders, 4 heads, 17 sectors/track`.

{: .warning }
> Set the option ROM before you save an image path, or in the same **Save**. A computer configuration with an image
> but no option ROM fails to open with `Set firmwareFileName for the Xebec adapter`. To recover, set
> `firmwareFileName` or clear `imageFileName` as described in [Set the configuration keys](#set-the-configuration-keys).

**Mount**, **Unmount**, and **Unmount all** take effect immediately and are saved in the computer configuration.
Other edits take effect when you click **Save**. Guest writes go straight to the image file. emuStudio locks a mounted
image, so unmount it before you edit or replace the file on the host.

{: .tip }
> Pause the emulation before you change a disk under a running program. A command that runs while the image changes
> fails, and Request Sense returns `84h` or `A0h`.

### Create a blank fixed disk image

A new disk starts as a file of zeros with the exact size of a [supported disk size](#supported-disk-sizes). The plugin
checks only the file length, so the BIOS and DOS see a disk with no partition and no file system. This command creates a 10 MB image of
20,808 × 512 = 10,653,696 bytes and refuses to overwrite an existing file:

```bash
python3 -c "open('xt-fixed.img', 'xb').truncate(10653696)"
```

[Attach](#attach-a-fixed-disk-image) the file as **Drive 0** with **Disk size** set to **10 MB** and
**Write-protect image** cleared.

### Install PC DOS on the disk

A blank disk needs a DOS partition, a file system, and the system files before it can boot. The PC DOS 2.00 system
diskette has the tools for all three: `FDISK` and `FORMAT`.

1. [Mount the PC DOS 2.00 system diskette]({{ site.baseurl }}/ibmpcxt/pc-floppy#mount-a-diskette-image) in **A:**.
2. Click **Reset**, then **Run**. Press <kbd>Enter</kbd> at the date and time prompts.
3. At `A>`, enter `FDISK`. Select **1. Create DOS Partition**, then enter **Y** to give the whole disk to DOS.
   FDISK also marks the partition active.
4. Leave the diskette in **A:** and press a key when FDISK asks for it. If the screen stays at FDISK, click
   **Reset**, then **Run**.
5. Press <kbd>Enter</kbd> at the date and time prompts. At `A>`, enter `FORMAT E: /S` and press <kbd>Enter</kbd>
   to begin. Wait for **System transferred** and the `A>` prompt.
6. Enter `dir e:`. The listing shows `COMMAND.COM`, as in the screenshot in
   [Find the fixed disk as drive E:](#find-the-fixed-disk-as-drive-e).

The disk now boots on its own. Unmount the diskette from **A:**, click **Reset**, then **Run**, and DOS starts with
the `E>` prompt. The same procedure, with screenshots of `FDISK` and `FORMAT`, is in
[Install PC DOS on a fixed disk]({{ site.baseurl }}/ibmpcxt/software#install-pc-dos-on-a-fixed-disk).

## Find the fixed disk as drive E:

GLaBIOS lists the disk as `C: [ 10 MB ]`, but PC DOS 2.00 calls it **E:**. DOS 2.00 gives the first drive letters
to diskette drives, one for each drive in the BIOS equipment word. The PC/XT Board always reports four diskette drives
in its [SW1 switches]({{ site.baseurl }}/ibmpcxt/ibm-xt-board#sw1-equipment-switches), so **A:** through **D:** are
diskettes and the first fixed disk becomes **E:**. No setting changes this, and **C:** is the third diskette drive.

1. Boot PC DOS 2.00 from **A:** with the fixed disk attached.
2. At `A>`, enter `dir e:`.

The listing shows the root directory of the fixed disk:

![PC DOS 2.00 on the CGA monitor after dir e: reports Volume in drive E has no label, Directory of E:\, COMMAND.COM of 17664 bytes dated 3-08-83, and 1 File(s) 10543104 bytes free]({{ site.baseurl }}/assets/ibmpcxt/pc-disk-dos-e.png){: style="max-width: 680px; width: 100%; height: auto;" }

`COMMAND.COM` is the only visible file, because `FORMAT /S` also copied the hidden system files. The disk has
10,543,104 bytes free.

## Supported disk sizes

The four sizes are the drive types of the Xebec adapter. All have 17 sectors of 512 bytes per track, and they differ
in the number of cylinders and heads.

| Disk size | Cylinders | Heads | Sectors per track | Total sectors | Image size (bytes) | Switch bits |
|:----------|----------:|------:|------------------:|--------------:|-------------------:|:-----------:|
| 5 MB | 306 | 2 | 17 | 10,404 | 5,326,848 | `00` |
| 10 MB (default) | 306 | 4 | 17 | 20,808 | 10,653,696 | `11` |
| 15 MB | 306 | 6 | 17 | 31,212 | 15,980,544 | `10` |
| 25 MB | 375 | 8 | 17 | 51,000 | 26,112,000 | `01` |

An image is a plain file of sectors in cylinder, head, sector order, with no header. A partitioned image holds the
master boot record in its first sector. Cylinder `C`, head `H`, and sector `S` all count from 0 in Xebec commands,
so the image sector, counted from 0, is

`(C × heads + H) × 17 + S`

and its byte offset is that number times 512. The file length must match the table exactly.

The BIOS sees one cylinder less. The option ROM reports the number of cylinders minus 2 as the highest cylinder, so
GLaBIOS shows `CHS [ 305 4 17 ]` for the 10 MB disk. DOS never uses the last cylinder, which IBM reserved for
diagnostics. Direct Xebec commands can still address it.

**Disk size** also sets the drive-type switch bits that the option ROM reads at `322h`. Bits 3–2 describe
**Drive 0** and bits 1–0 describe **Drive 1**, even when a drive is empty. Bits 7–4 read as `1111`, so two 10 MB drives
give `FFh`. The ROM reads the bits when the computer starts, so reset the computer after you change a disk size. The
table gives the mapping of emuStudio. On a physical adapter, the ROM revision determines the drive types.

<span id="inspect-device-status"></span>

## PC Hard Disk Window

The **PC Hard Disk** window shows the controller registers and the position of one drive. It refreshes every 150 ms,
so you can watch a running guest. To open it, select **PC Hard Disk** on the **Emulator** tab and click
**Show device...**. The screenshot shows **Drive 0** after `dir e:` in PC DOS 2.00.

<figure class="guide-screenshot" style="--screenshot-width: 378px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-disk-status.png" alt="PC Hard Disk window with Drive 0 idle, IRQ 5, DMA channel 3, drive select 0, status 01h, mask 00h, sense 00h, DMA Idle, cylinder 0, head 0, sector 5, next image sector 6, and the mounted writable 10 MB image">
  <span class="circle" style="left: 31.75%; top: 16.33%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 40.34%; top: 33.77%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 40.34%; top: 42.34%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 40.34%; top: 46.57%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 40.34%; top: 50.81%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 40.34%; top: 55.04%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 40.34%; top: 59.27%;" aria-hidden="true">7</span>
  <span class="circle" style="left: 89.95%; top: 33.77%;" aria-hidden="true">8</span>
  <span class="circle" style="left: 89.95%; top: 42.34%;" aria-hidden="true">9</span>
  <span class="circle" style="left: 81.35%; top: 83.47%;" aria-hidden="true">10</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Disk selection**. Click a drive to view it. A lamp is green while the controller is busy with that drive and red otherwise. **Drive 0 idle** reports the lamp of the viewed drive. |
| <span class="circle">2</span> | **IRQ**, **DMA channel**, **Drive select**. IRQ 5 and DMA channel 3 are the configured lines. **Drive select** is the drive named by the last command block. |
| <span class="circle">3</span> | **Status**. The status register at `321h`. `01h` means idle: only REQ is set. |
| <span class="circle">4</span> | **Mask**. The last value written to `323h`. `00h` disables DMA and IRQ requests. |
| <span class="circle">5</span> | **Sense**. The saved error code that Request Sense returns. `00h` means no error. |
| <span class="circle">6</span> | **DMA**. **Pending** while a data command waits for its DMA channel to be unmasked, otherwise **Idle**. |
| <span class="circle">7</span> | **Result bytes**. Unread result bytes at `320h`. 0 means the guest read the completion byte. |
| <span class="circle">8</span> | **Cylinder**, **Head**, **Sector**. The address in the last command block for the viewed drive, counted from 0. |
| <span class="circle">9</span> | **Next image sector**. The image sector after the last span read, written, or formatted. 0 after mounting or a reset of the virtual computer. |
| <span class="circle">10</span> | **Mounted image**. Image path, disk size, geometry, and **Write-protected** or **Writable**. An empty drive shows **No image mounted**. |

### Decode the registers

The **Flags and settings** box shows the controller after a completed command. Each value comes from the last
steps of that command:

| Field | Value | Meaning |
|:------|:------|:--------|
| **Status** | `01h` | REQ set; BUSY, C/D, I/O, and IRQ clear. The guest read the completion byte, so the controller waits for the next command. |
| **Mask** | `00h` | The option ROM writes `00h` to `323h` when a command ends, which disables DMA and IRQ requests. |
| **Sense** | `00h` | The command ended without error. |
| **DMA** | **Idle** | No data command waits for DMA channel 3. |
| **Result bytes** | 0 | The completion byte was read. |

Because BUSY is clear, both lamps are red and the window reads **Drive 0 idle**.

### Find the image sector

The **Position** box locates the last command in the image file. A 10 MB disk has 4 heads and 17 sectors per track,
so cylinder 0, head 0, sector 5 is image sector `(0 × 4 + 0) × 17 + 5 = 5`, at byte offset 5 × 512 = 2,560.
**Next image sector** is 6, one more than 5, so the last read or write moved one sector.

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
   512 bytes of image sector 0 to `0000:7C00h`. Until the channel is unmasked, the status is `08h` and the
   [PC Hard Disk Window](#pc-hard-disk-window) shows **DMA** **Pending**.
5. **Take the completion interrupt.** The status changes to `2Eh` (IRQ, BUSY, C/D, and I/O), and the controller raises
   IRQ 5, which calls `INT 0Dh`. The ROM's handler sends EOI `20h` to port `20h`, then masks DMA channel 3 and IRQ 5
   again.
6. **Read the completion byte.** `IN 320h` returns `00h`: bit 5 is the drive (0) and bit 1 is clear, so there is no
   error. The status returns to `01h`. Finally, the ROM writes `00h` to `323h`.

After this read, the PC Hard Disk Window shows the same registers as in the screenshot, with **Sector** 0 and
**Next image sector** 1.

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
| `0Ch` | Initialize Drive Characteristics | Accepts the eight parameter bytes. The geometry comes from **Disk size**. |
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

The **PC Hard Disk settings** window has two tabs. **Drive settings** holds the images, described in
[Attach a fixed disk image](#attach-a-fixed-disk-image), and **Connection with CPU** holds the IRQ, the DMA channel,
and the option ROM. Both are stored as keys in the computer configuration.

### Configure the option ROM and CPU connection

The option ROM is the BIOS extension of the adapter. It adds the fixed disk functions of `INT 13h` and lets the BIOS
boot from **Drive 0**. Without a ROM, the motherboard leaves ports `320h`–`323h` unconnected: reads return `FFh` and
writes are ignored. The BIOS then finds no fixed disk, and DOS can't use it.

1. On the **Emulator** tab, select **PC Hard Disk** and click **Show settings...**.
2. Open the **Connection with CPU** tab <span class="circle">1</span>.
3. Keep **IRQ** <span class="circle">2</span> at 5 and **DMA channel** <span class="circle">3</span> at 3. The IBM
   option ROM uses these lines.
4. Next to **Option ROM** <span class="circle">4</span>, click **Browse…** and choose `xebec-5000059.rom`. The file
   chooser lists `.bin` and `.rom` files.
5. Click **Save** <span class="circle">6</span>. A value out of range shows **Enter IRQ 0–7 and DMA channel 0–3.**
6. Close and reopen the virtual computer, as the note <span class="circle">5</span> says. The motherboard maps the ROM
   at `C8000h`, and the GLaBIOS start-up screen shows `ROM [ C800 ]` and `Size [ 8 KB ]`.

<figure class="guide-screenshot" style="--screenshot-width: 600px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-disk-connection.png" alt="PC Hard Disk settings, Connection with CPU tab, with IRQ 5, DMA channel 3, the path of xebec-5000059.rom, and the note Reopen the computer to apply controller settings">
  <span class="circle" style="left: 44.17%; top: 5.33%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 30.42%; top: 18.33%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 30.42%; top: 27%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 79.17%; top: 35.83%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 49.58%; top: 46.33%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 70%; top: 92.67%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Connection with CPU**. The tab with the interrupt, DMA, and option ROM settings. |
| <span class="circle">2</span> | **IRQ**. Interrupt line of the [8259A PIC]({{ site.baseurl }}/ibmpcxt/pc-pic), 0–7. Default 5, which the BIOS maps to `INT 0Dh`. |
| <span class="circle">3</span> | **DMA channel**. Channel of the [8237A DMA]({{ site.baseurl }}/ibmpcxt/pc-dma) controller, 0–3. Default 3. |
| <span class="circle">4</span> | **Option ROM** and **Browse…**. Path of the raw Xebec option ROM. Empty by default. |
| <span class="circle">5</span> | **Reopen the computer to apply controller settings.** The ROM, IRQ, and DMA channel take effect when the computer opens. |
| <span class="circle">6</span> | **Close** and **Save**. **Save** stores the settings and closes the window. |

The ROM file must be a raw option ROM of 512 bytes to 32 KiB, in steps of 512 bytes. It starts with `55h AAh`, byte 2
gives its length in 512-byte blocks, and its bytes add up to `00h`. A file that fails a check stops the computer from
opening with `Xebec firmware:` and the reason, for example `invalid option ROM checksum`. The IBM ROM
`xebec-5000059.rom` has 8 KiB.

<span id="configuration-file"></span>

### Set the configuration keys

Set these keys in the `pc-disk` device's `[DEVICE.settings]` table. Relative paths start at the working directory of
emuStudio.

| Key | Default | Values |
|:----|:--------|:-------|
| `firmwareFileName` | Empty | Path to the raw Xebec option ROM. Required when an image is configured. |
| `imageFileName` | Empty | Path to the raw image for **Drive 0**. Empty means no disk. |
| `sectors` | `20808` | `10404`, `20808`, `31212`, or `51000` sectors for **Drive 0** (5, 10, 15, or 25 MB). |
| `readOnly` | `false` | `true` write-protects the image of **Drive 0**. |
| `imageFileName1`, `sectors1`, `readOnly1` | Same as **Drive 0** | **Drive 1**. |
| `irq` | `5` | `0`–`7`. |
| `dmaChannel` | `3` | `0`–`3`. |

The same keys work as overrides in automation runs. See
[IBM PC/XT automation]({{ site.baseurl }}/ibmpcxt/automation).

[disk-photo]: https://commons.wikimedia.org/wiki/File:Seagate-Technologies-Model-ST-412-Teardown-1.png
[disk-photo-license]: https://creativecommons.org/publicdomain/zero/1.0/
[ibm-fixed-disk]: https://old.vgamuseum.info/images/stories/doc/ibm/ibm5160techref.pdf#page=189
[ibm-fixed-bios]: https://old.vgamuseum.info/images/stories/doc/ibm/ibm5160techref.pdf#page=411
[ibm-fixed-20mb]: https://minuszerodegrees.net/oa/OA%20-%20IBM%20PC%2020MB%20Fixed%20Disk%20Drive%20Adapter.pdf#page=7
[seagate-st412]: https://bitsavers.trailing-edge.com/pdf/seagate/mfm/ST-412/ST412_OEMmanual_Apr82.pdf
