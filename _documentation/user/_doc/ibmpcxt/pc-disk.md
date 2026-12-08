---
layout: default
title: Device "pc-disk"
description: "Mount IBM PC/XT hard disk images and program the Xebec fixed-disk adapter, option ROM, drive switches, DMA, and IRQ."
nav_order: 9
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/pc-disk
---

{% include analytics.html category="IBMPCXT" %}

# PC Hard Disk

The `pc-disk` plugin emulates the IBM PC/XT Xebec fixed-disk adapter. The adapter has two drives, each with its
own raw image and geometry. Booting from Drive 0 requires a Xebec option ROM and a bootable image.

![Opened Seagate ST-412 fixed disk with its platter, head assembly, and connectors visible]({{ site.baseurl }}/assets/ibmpcxt/pc-disk-st412-photo.jpg){: style="max-width: 520px; width: 100%; height: auto;" }

*Seagate ST-412, a 10 MB drive used in the original IBM PC/XT. Photo by [Nicolasfoster][disk-photo]{:target="_blank"},
resized and converted to JPEG. [CC0 1.0][disk-photo-license]{:target="_blank"}.*

## Original manuals

- [IBM Personal Computer XT Technical Reference, fixed disk adapter (PDF)][ibm-fixed-disk]{:target="_blank"}
- [IBM Personal Computer XT Technical Reference, fixed disk BIOS listing (PDF)][ibm-fixed-bios]{:target="_blank"}
- [IBM Personal Computer 20MB Fixed Disk Drive Adapter (PDF)][ibm-fixed-20mb]{:target="_blank"}
- [Seagate ST-506/ST-412 OEM Manual (PDF)][seagate-st412]{:target="_blank"}

<span id="inspect-device-status"></span>

## PC Hard Disk Window

On the **Emulator** tab, select **PC Hard Disk** and click **Show device...**. Select a drive to inspect its image and
position. The controller fields are shared between the two views.

<figure class="guide-screenshot" style="--screenshot-width: 415px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-disk-status.png" alt="Hard disk status window showing drive 0, controller flags, current disk position, and the mounted 10 MB image">
  <span class="circle" style="left: 49%; top: 11%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 42%; top: 37%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 94%; top: 37%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 90%; top: 75%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Disk selection**. Choose a drive and check its activity. |
| <span class="circle">2</span> | **Flags and settings**. Read the IRQ, DMA channel, controller status, and saved sense code. |
| <span class="circle">3</span> | **Position**. Inspect the current cylinder, head, and sector. |
| <span class="circle">4</span> | **Mounted image**. Check the image path, size, and write protection. |

| Field | What it shows |
|:------|:--------------|
| **Drive select**, **active/idle** | Drive named by the last complete command packet. Its indicator is active while the controller is busy. |
| **IRQ**, **DMA channel** | Configured signal routing. |
| **Status**, **Mask**, **Sense** | Controller status at `321h`, last value written to `323h`, and the saved first sense byte. Opening this view leaves the controller state intact. |
| **DMA**, **Result bytes** | **Pending** means a data command is waiting for its DMA channel to become enabled. **Idle** also appears during an active transfer. **Result bytes** counts unread bytes at `320h`. |
| **Cylinder**, **Head**, **Sector** | Zero-based address supplied by the last disk-address command for the viewed drive. |
| **Next image sector** | Linear sector immediately after the last image read or write. Starts at zero on mount or computer reset. |
| **Mounted image** | Image path, geometry, and writable or write-protected state. |

## How the controller works

![The 8088 accesses the Xebec option ROM and controller ports. The Xebec controller uses the 8237A to transfer data to or from RAM, signals completion through the 8259A, and connects to the two fixed disk drives.]({{ site.baseurl }}/assets/ibmpcxt/pc-disk-controller.svg){: style="max-width: 556px; width: 100%; height: auto;" }

At startup the system BIOS runs the Xebec option ROM, which supplies the fixed-disk `INT 13h` routines.
For direct access, the CPU sends command bytes to the controller, DMA moves the sector data, and the controller
returns a completion byte. The original card controls up to two MFM drives over a shared control cable and a
separate data cable for each drive.

## Supported disk sizes

Raw images store 512-byte sectors in cylinder, head, sector order, with no file header. For a partitioned image the
master boot record occupies the first sector. emuStudio requires the exact file length and locks the image while it
is mounted. Guest writes update the file directly.

| Disk size | Cylinders × heads × sectors per track | Total sectors | File size (bytes) | Drive type bits |
|:----------|:--------------------------------------:|--------------:|------------------:|:---------------:|
| 5 MB | 306 × 2 × 17 | 10,404 | 5,326,848 | `00` |
| 10 MB (default) | 306 × 4 × 17 | 20,808 | 10,653,696 | `11` |
| 15 MB | 306 × 6 × 17 | 31,212 | 15,980,544 | `10` |
| 25 MB | 375 × 8 × 17 | 51,000 | 26,112,000 | `01` |

**Disk size** sets the drive-type switch bits read at `322h`. Bits 3–2 describe Drive 0, and bits 1–0 describe
Drive 1, even when a drive is empty. Bits 7–4 read as `1111`. Two default 10 MB drives give `FFh`.
The table gives emuStudio's mapping. A physical adapter's ROM revision determines its drive-type table.

## I/O ports and flags

Use byte I/O. Commands and results share `320h`, with `321h` indicating which direction is valid.

| Port | Read | Write |
|:-----|:-----|:------|
| `320h` | Pop one result byte. Reading clears the controller's IRQ flag. After the last byte, status becomes `01h`. An empty result queue returns `00h`. | Send a command or parameter byte during the command phase. |
| `321h` | Read hardware status. See the flags below. | Reset the controller with any value. Clears command, result, mask, sense, DMA request, and sector buffer. Resets selected drive and both positions to zero. |
| `322h` | Read both drive-type switch settings. | Select the controller with any value. Cancels its DMA request, discards unread results, and starts a fresh command with status `0Dh`. |
| `323h` | Returns `FFh`. | Replace the DMA and interrupt enable mask. Bit 0 enables DMA, bit 1 enables IRQ, and bits 7–2 have no effect. Reset clears the mask to `00h`. |

| `321h` bit | Mask | Meaning when set |
|:-----------|:-----|:-----------------|
| 0 | `01h` | **REQ**. The controller is ready for a byte. A status read arms this bit for results and for the `0Ch` parameter block, so a first poll can return with REQ clear. |
| 1 | `02h` | **I/O**. Transfer direction is controller to CPU. Clear means CPU to controller. |
| 2 | `04h` | **C/D**. The byte is a command, parameter, or result. Sector payload uses DMA. |
| 3 | `08h` | **BUSY**. The controller is selected, executing, or holding unread results. |
| 4 | `10h` | Reads zero in emuStudio. DMA does not expose a status bit. |
| 5 | `20h` | **IRQ**. The controller has raised an interrupt for completion. Reading `320h` clears this flag. |
| 7–6 | `C0h` | Read zero. |

Common status values are `00h` after reset, `0Dh` for command output, `08h` during DMA or while waiting for it,
and `0Fh` for results after REQ is set (`2Fh` with IRQ asserted). After draining the result, `01h` is idle.

## Command packet and results

Send six bytes after selecting the controller. Only `0Ch` takes an additional eight bytes, for 14 total.

| Byte | Bits | Value |
|:-----|:-----|:------|
| 0 | 7–5, 4–0 | Command class and opcode. The command table gives the combined byte. |
| 1 | 7–6, 5, 4–0 | Reserved (zero), drive (`0` or `1`), head. |
| 2 | 7–6, 5–0 | Cylinder bits 9–8, zero-based sector (`0`–`16`). |
| 3 | 7–0 | Cylinder bits 7–0. |
| 4 | 7–0 | Sector count for verify, read and write (`00h` means 256). On original format commands this byte carries the interleave. |
| 5 | 7, 6, 5–3, 2–0 | IBM control byte. Bit 7 disables retries, bit 6 disables ECC rereads on reads, bits 5–3 are reserved, and bits 2–0 specify the step option. emuStudio ignores this byte. |

All commands return a completion byte. Bit 5 echoes the drive, bit 1 indicates an error, and all other bits are
zero. Thus Drive 0 returns `00h` or `02h`, and Drive 1 returns `20h` or `22h`. Read any command-specific result
bytes before the completion byte. A new controller-select write discards unread results.

| Command | Operation | emuStudio behavior |
|:--------|:----------|:-------------------|
| `00h` | Test Drive Ready | Succeeds with a mounted image and in-range address. |
| `01h` | Recalibrate | Send cylinder, head, and sector zero. Address validation completes without a simulated recalibration delay. |
| `03h` | Request Sense | Returns four sense bytes, then completion. Clears the saved sense code and leaves the saved address bytes. |
| `04h` | Format Drive | Fills every sector of a writable image with `F6h`. |
| `05h` | Read Verify | Checks the address and sector count without reading the image or requesting DMA. |
| `06h`, `07h` | Format Track, Format Bad Track | Both fill the addressed track with `F6h` on a writable image. There is no bad-track mapping or interleave. |
| `08h`, `0Ah` | Read, Write | Transfer `count × 512` bytes by DMA. A successful transfer leaves its final sector in the controller buffer. |
| `0Bh` | Seek | Validates and records the supplied address without a simulated seek delay. |
| `0Ch` | Initialize Drive Characteristics | Accepts the eight parameter bytes and completes. Geometry comes from the drive settings. |
| `0Dh` | Read ECC Burst Error Length | Returns `00h`, then completion. |
| `0Eh`, `0Fh` | Read Sector Buffer, Write Sector Buffer | Transfer 512 bytes by DMA between RAM and the controller's buffer, even with both drives empty. |
| `E0h`, `E4h` | RAM Diagnostic, Controller Diagnostic | Complete successfully without testing physical hardware. |
| `E3h` | Drive Diagnostic | Checks that an image is mounted and the address is in range, without testing the media. |
| `E5h`, `E6h` | Read Long, Write Long | Unsupported. IBM's long transfers include four extra ECC bytes per sector. |
| Other | Unsupported | Returns a command error for a mounted drive and valid address. Other address or media errors can take precedence. |

IBM's eight `0Ch` parameter bytes are cylinder count (2), head count (1), first reduced-write-current cylinder (2),
first write-precompensation cylinder (2), and maximum ECC burst length (1), in that order. Send eight bytes even
though emuStudio ignores their values.

The original adapter implements ECC, retries, step timing, interleave and physical diagnostics. Its documented
step options are `100b` for 200 µs, `101b` for 70 µs, and `000b`, `110b`, or `111b` for 3 ms. Options `001b`–`011b`
are unused. IBM reserves the last cylinder for diagnostics. Direct commands in emuStudio can address it as part of
the raw image.

### Request Sense

After an error, send `03h` with the drive bit set for the drive being queried and other parameters zero. The emulator
keeps one controller-wide saved error. Bytes 1–3 echo the failed packet's drive/head, cylinder-high/sector, and
cylinder-low bytes. Before any failure these bytes are zero. Test bit 7 of byte 0 before using the address.

| Sense byte 0 | What caused it in emuStudio |
|:-------------|:----------------------------|
| `00h` | No saved error. |
| `83h` | Write-protected image, or image I/O failure. |
| `84h` | Drive empty or media changed before the command could execute. |
| `94h` | Verify, read, or write would extend past the end of the image. |
| `A0h` | Unsupported command, DMA disabled or refused, short DMA transfer, or media replaced during DMA. |
| `A1h` | Cylinder, head, or starting sector out of range. |

For error values, bit 7 marks the saved address, bit 6 is clear, bits 5–4 are the error type, and bits 3–0 are the
code. The original hardware can return additional types and codes documented in the adapter manual.

## Program a sector read

For a BIOS read, call `INT 13h` with `AH=02h`, `AL` set to the sector count, and `ES:BX` pointing to the buffer.
Use `DL=80h` for Drive 0 or `DL=81h` for Drive 1. Put the head in `DH`, the low cylinder byte in `CH`, and the two
high cylinder bits in bits 7–6 of `CL`. Put the **1-based** sector number in bits 5–0 of `CL`. Check the carry flag
and `AH` for the result. `AH=03h` writes sectors using the same address and buffer fields.

Direct Xebec commands use **0-based** sectors. The byte offset in the raw image is
`((cylinder × heads + head) × 17 + sector) × 512`. Read and write advance through successive image sectors,
including across track boundaries.

Use the following sequence to read Drive 0, cylinder 0, head 0, sector 0 into physical RAM `08000h` with default
routing and polling.

1. Write any byte to `321h` to reset the controller. Program [DMA channel 3]({{ site.baseurl }}/ibmpcxt/pc-dma)
   using the port writes below. Keep each DMA buffer within one 64 KiB physical page. Split larger requests as needed.
2. Write `01h` to `323h` to enable DMA with IRQ disabled. Write any byte to `322h` to start the packet.
3. Before each write to `320h`, poll `321h` until `(status & 0Fh) == 0Dh`. Send `08 00 00 00 01 00` in hex.
4. Poll `321h` until `(status & 0Fh) == 0Fh`, then read `320h`. `00h` means the 512 bytes are ready at `08000h`.
   If bit 1 is set, issue Request Sense. Set a timeout on each wait.

| DMA setup | Port | Value(s), in order |
|:----------|:-----|:-------------------|
| Mask channel 3 | `0Ah` | `07h` |
| Reset the address/count byte pointer | `0Ch` | `00h` |
| Set single mode, device to RAM | `0Bh` | `47h` |
| Set physical page | `82h` | `00h` |
| Set address low byte, then high byte | `06h` | `00h`, `80h` |
| Set count minus one | `07h` | `FFh`, `01h` |
| Unmask channel 3 | `0Ah` | `03h` |

For a sector write, use command `0Ah` and DMA mode `4Bh` for RAM to device. For interrupt-driven DMA, write `03h`
to `323h`, unmask the IRQ on the [8259A PIC]({{ site.baseurl }}/ibmpcxt/pc-pic), drain the result, and send PIC EOI
(`20h` to port `20h` in the BIOS configuration). Draining the result clears the adapter flag, while the PIC still
needs its own acknowledgement and EOI.

## Configuration

### Mount or eject an image

On the **Emulator** tab, select **PC Hard Disk**, click **Show settings...**, and open **Drive settings**.

<figure class="guide-screenshot" style="--screenshot-width: 640px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-disk-settings.png" alt="Hard disk drive settings with a mounted 10 MB image in drive 0 and controls for drive selection, image size, and write protection">
  <span class="circle" style="left: 29%; top: 19%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 38%; top: 39%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 25%; top: 65%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 91%; top: 92%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Drive**. Select drive 0 or drive 1. |
| <span class="circle">2</span> | **Image**. Choose or unmount the drive image. |
| <span class="circle">3</span> | **Parameters**. Set capacity and write protection. |
| <span class="circle">4</span> | **Save**. Apply the drive settings. |

| Control | What it does |
|:--------|:-------------|
| **Drive 0**, **Drive 1** | Select a drive to edit. The disk icon shows whether it has a mounted image. |
| **Image**, **Browse…** | Enter or choose an existing raw image. Clear the path and save to eject it. |
| **Disk size** | Select the geometry that matches the file exactly. Reset after changing geometry so the BIOS reads the new type. |
| **Write-protect image** | Open the image read-only. Clear the checkbox to allow writes and formatting, for example when installing DOS. |
| **Mount**, **Unmount** | Apply the action for the selected drive immediately. To replace a mounted image in one step, enter the new path and click **Save**. |
| **Unmount all** | Eject both images immediately and clear both paths. |
| **Save**, **Close** | **Save** applies edited paths, sizes, and write-protection flags for both drives, then saves controller settings. **Close** discards edits that have yet to be applied. |

Pause the CPU before changing media. To boot from a prepared fixed disk, unmount the floppy image in drive
**A:**, then reset and run the virtual computer. [Install PC DOS on a fixed disk]({{ site.baseurl }}/ibmpcxt/software#install-pc-dos-on-a-fixed-disk).

### Configure the option ROM and CPU connection

Open **Connection with CPU**, save the settings, and reopen the virtual computer. The IBM option ROM expects IRQ 5 and
DMA channel 3. Changing either setting requires guest software that uses the new routing.

<figure class="guide-screenshot" style="--screenshot-width: 640px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-disk-connection.png" alt="Hard disk CPU connection settings showing IRQ 5, DMA channel 3, and the Xebec option ROM path">
  <span class="circle" style="left: 19%; top: 18%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 19%; top: 27%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 82%; top: 38%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 91%; top: 93%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **IRQ**. Choose the interrupt line. |
| <span class="circle">2</span> | **DMA channel**. Choose the channel used for disk transfers. |
| <span class="circle">3</span> | **Option ROM**. Choose the Xebec firmware image. |
| <span class="circle">4</span> | **Save**. Apply settings after reopening the computer. |

| Setting | Plugin key | Values and defaults |
|:--------|:-----------|:--------------------|
| **Option ROM** | `firmwareFileName` | Path to a raw Xebec option ROM. Empty by default. |
| **IRQ** | `irq` | `0`–`7`, default `5`. With the XT PIC's BIOS vector base `08h`, IRQ 5 uses `INT 0Dh`. |
| **DMA channel** | `dmaChannel` | `0`–`3`, default `3`. |
| **Image** | `imageFileName`, `imageFileName1` | Drive 0 and Drive 1 paths, respectively. Empty means ejected. |
| **Disk size** | `sectors`, `sectors1` | Drive 0 and Drive 1 total sector counts from the geometry table. Default `20808` per drive. |
| **Write-protect image** | `readOnly`, `readOnly1` | Drive 0 and Drive 1 flags. Default `false` per drive. |

The ROM file must be 512 bytes to 32 KiB in 512-byte increments and begin with `55h AAh`. Byte 2 declares its
length in 512-byte blocks. The declared length must be nonzero and fit in the file, and the declared bytes must
sum to `00h` modulo 256. The motherboard maps the ROM at `C8000h` and enables ports `320h`–`323h` when a ROM
is loaded. Without a ROM, those ports read `FFh` and ignore writes. A configured image without a ROM prevents the
computer from opening.

[disk-photo]: https://commons.wikimedia.org/wiki/File:Seagate-Technologies-Model-ST-412-Teardown-1.png
[disk-photo-license]: https://creativecommons.org/publicdomain/zero/1.0/
[ibm-fixed-disk]: https://old.vgamuseum.info/images/stories/doc/ibm/ibm5160techref.pdf#page=189
[ibm-fixed-bios]: https://old.vgamuseum.info/images/stories/doc/ibm/ibm5160techref.pdf#page=411
[ibm-fixed-20mb]: https://minuszerodegrees.net/oa/OA%20-%20IBM%20PC%2020MB%20Fixed%20Disk%20Drive%20Adapter.pdf#page=7
[seagate-st412]: https://bitsavers.trailing-edge.com/pdf/seagate/mfm/ST-412/ST412_OEMmanual_Apr82.pdf
