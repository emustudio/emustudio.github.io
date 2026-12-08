---
layout: default
title: Device "pc-floppy"
description: "Mount PC/XT floppy images, configure the IBM diskette adapter, and program its uPD765 registers, DMA, and IRQ."
nav_order: 8
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/pc-floppy
---

{% include analytics.html category="IBMPCXT" %}

# PC Floppy Disk

The `pc-floppy` plugin emulates the IBM PC/XT 5¼-inch diskette adapter. Its uPD765 controller exposes four
drives, **A:** through **D:**, each with its own raw image and geometry.

![Original IBM 5160 diskette adapter with the NEC uPD765 chip near the top and the external drive connector on the right]({{ site.baseurl }}/assets/ibmpcxt/pc-floppy-adapter-photo.jpg){: style="max-width: 640px; width: 100%; height: auto;" }

*IBM 5160 diskette adapter. The NEC uPD765 is the large chip near the top. Photo by
[Mister rf][floppy-photo]{:target="_blank"}, resized by Wikimedia Commons.
[CC BY-SA 4.0][floppy-photo-license]{:target="_blank"}.*

## Original manuals

- [IBM Personal Computer XT Technical Reference, diskette drive adapter (PDF)][ibm-adapter]{:target="_blank"}
- [NEC uPD765A/uPD765B data sheet (PDF)][nec-datasheet]{:target="_blank"}

<span id="inspect-device-status"></span>

## PC Floppy Disk Window

On the **Emulator** tab, select **PC Floppy Disk** and click **Show device…**. Choose a drive to inspect its state.
This selection controls the view. Guest software selects the active drive through the output register.

<figure class="guide-screenshot" style="--screenshot-width: 415px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-floppy-status.png" alt="Floppy status window showing drive A, motor state, controller registers, current position, and mounted diskette">
  <span class="circle" style="left: 51%; top: 11%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 39%; top: 38%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 94%; top: 38%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 92%; top: 75%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Disk selection**. Select a drive and check its motor state. |
| <span class="circle">2</span> | **Flags and settings**. Read the controller registers, IRQ, and DMA channel. |
| <span class="circle">3</span> | **Position**. Inspect the selected drive’s cylinder, head, and sector. |
| <span class="circle">4</span> | **Mounted image**. Check the image path, geometry, and write protection. |

| Display | Meaning |
|:--------|:--------|
| Drive lamps and motor | Green means the guest selected that drive and enabled its motor. Red means idle. The motor line describes the drive you are viewing. |
| **IRQ**, **DMA channel**, **Drive select** | Configured channels and the guest's current drive selection. |
| **Main status**, **Output register** | Current MSR and last written DOR, in hex. |
| **Command**, **Result bytes** | Low five bits of the most recently accepted command byte, in hex, and number of unread result bytes. |
| **Cylinder**, **Head**, **Sector** | Current cylinder and reported head/sector for the viewed drive. Sector is 0 after reset or seek until a data or ID command reports a sector. |
| **Next image sector** | Zero-based file-sector index after the last image access. Reads buffer the requested span before the guest transfer finishes. |
| **Mounted image** | Path, geometry, and write-protection state, or **No image mounted**. |

## How the controller works

![The 8088 accesses the uPD765 registers. The controller transfers data to guest RAM through the 8237A DMA controller, raises IRQ 6 through the 8259A PIC by default, and connects to four independent diskette images.]({{ site.baseurl }}/assets/ibmpcxt/pc-floppy-controller.svg){: style="max-width: 556px; width: 100%; height: auto;" }

The original adapter connects two internal and two external drives. In emuStudio all four drives use the same
image controls. The preset's [SW1 equipment bits]({{ site.baseurl }}/ibmpcxt/ibm-xt-board#sw1-equipment-switches)
report four drives even when some are empty.

## Supported disk sizes

The image is a headerless file of 512-byte sectors in cylinder, head, then sector order. Cylinders and heads
are zero-based. Sector IDs start at 1 on each track. An image must match the selected size exactly.

| Disk size | Cylinders | Heads | Sectors per track | Total sectors | Image size (bytes) |
|:----------|----------:|------:|------------------:|--------------:|-------------------:|
| 160 KiB | 40 | 1 | 8 | 320 | 163,840 |
| 180 KiB | 40 | 1 | 9 | 360 | 184,320 |
| 320 KiB | 40 | 2 | 8 | 640 | 327,680 |
| 360 KiB (default) | 40 | 2 | 9 | 720 | 368,640 |

The controller maps `C/H/R` to file offset `((C × heads + H) × sectorsPerTrack + R − 1) × 512`.
Extract compressed downloads before mounting. For write tests or guest formatting, use a disposable image.
This command creates an empty 360 KiB image and refuses to overwrite an existing file:

```bash
python3 -c "open('blank.img', 'xb').truncate(368640)"
```

emuStudio locks the image while mounted and flushes completed writes to the host file. Unmount before editing
or replacing it on the host. A formatted image still needs boot code and system files to start DOS.

## I/O registers

The [motherboard]({{ site.baseurl }}/ibmpcxt/ibm-xt-board#io-ports-irqs-and-dma) forwards `3F0h`–`3F7h` to the
floppy controller. Use 8-bit I/O. On the 8088, load these port addresses into `DX` and use `IN AL, DX` or
`OUT DX, AL`.

| Port | Register | Read | Write |
|:-----|:---------|:-----|:------|
| `3F2h` | Digital output register (DOR) | `FFh` | Drive select, reset, IRQ/DMA enable, and motors. |
| `3F4h` | Main status register (MSR) | Current phase and transfer direction. | Ignored. |
| `3F5h` | Data register | PIO read data or result bytes. Returns `FFh` when neither is available or DMA is active. | Command and parameter bytes, or PIO write data. |
| `3F0h`, `3F1h`, `3F3h`, `3F6h`, `3F7h` | Unimplemented | `FFh` | Ignored. |

### Digital output register bits

| Bits | Mask | Function |
|:-----|:-----|:---------|
| 1–0 | `03h` | Drive select. `00` = A:, `01` = B:, `10` = C:, `11` = D:. |
| 2 | `04h` | 0 holds the FDC in reset. 1 enables it. |
| 3 | `08h` | 1 enables IRQ and DMA requests. 0 suppresses IRQ and prevents new DMA transfers. |
| 4 | `10h` | A: motor enable. |
| 5 | `20h` | B: motor enable. |
| 6 | `40h` | C: motor enable. |
| 7 | `80h` | D: motor enable. |

Writing bit 2 clear cancels in-flight DMA, clears command input and queued results, zeros cylinder, head,
and sector for all drives, and restores DMA mode. Releasing reset queues four interrupt-sense results,
`C0h 00h` through `C3h 00h`, and raises one IRQ if bit 3 is set. Use `08h` once per queued result.

On IBM hardware, the motor bit gates drive selection and software allows spin-up time. In emuStudio the motor
bits drive the status lamps. Media commands use the unit in the command packet. For portable code, set both
selectors to the same drive and turn on its motor.

### Main status register bits

| Bit | Mask | Meaning |
|----:|:-----|:--------|
| 7 | `80h` | **RQM**. The CPU may access `3F5h`. |
| 6 | `40h` | **DIO**. 1 means controller to CPU. 0 means CPU to controller. |
| 5 | `20h` | **NDMA**. Set during programmed I/O (PIO) data transfer. |
| 4 | `10h` | **CB**. A command, transfer, or result is in progress. |
| 3–0 | `0Fh` | Per-drive seek or recalibrate busy flags on the uPD765. They read as 0 in emuStudio. |

| MSR | Controller state | CPU action |
|:----|:-----------------|:-----------|
| `80h` | Idle or held in reset | Write the command byte after releasing reset. Writes while held in reset are ignored. |
| `90h` | Waiting for more command bytes | Write the remaining parameters. |
| `10h` | DMA execution | Wait for completion. |
| `B0h` | PIO write execution | Write a data byte. |
| `F0h` | PIO read execution | Read a data byte. |
| `D0h` | Result phase | Read all result bytes. Command writes are ignored until the results are drained. |

For each byte, poll `MSR & C0h`. Wait for `80h` before writing or `C0h` before reading. Use bit 5 or the
full MSR to distinguish PIO read data from results. Bound polls so a failed transfer cannot stall the caller.

## Command packets

Write the bytes in the order shown. `HU` contains the head in bit 2 and the unit in bits 1–0.
`C/H/R/N` means cylinder, head, sector ID, and sector size code. This controller accepts `N=2` (512 bytes)
for sector and format transfers. For data commands, the `H` byte sets the head. Keep it consistent with `HU`.

| Opcode | Command | Bytes after opcode | Result |
|:-------|:--------|:-------------------|:-------|
| `02h` | Read Track | `HU C H R N EOT GPL DTL` | Reads the same contiguous raw sectors as Read Data. Seven result bytes. |
| `03h` | Specify | `SRT/HUT HLT/ND` | No result. The last byte's bit 0 selects PIO (1) or DMA (0). Mechanical timing fields are accepted without timing effects. |
| `04h` | Sense Drive Status | `HU` | One byte, `ST3`. |
| `05h`, `09h` | Write Data, Write Deleted Data | `HU C H R N EOT GPL DTL` | Both write sector bytes. Seven result bytes. |
| `06h`, `0Ch` | Read Data, Read Deleted Data | `HU C H R N EOT GPL DTL` | Both read sector bytes. Seven result bytes. |
| `07h` | Recalibrate | `HU` | Sets the cylinder to 0. Signals completion through IRQ and Sense Interrupt Status. |
| `08h` | Sense Interrupt Status | None | Oldest queued `ST0 PCN`, or a single `80h` when the queue is empty. `PCN` is the current cylinder from that event. |
| `0Ah` | Read ID | `HU` | Seven result bytes. Reports sector 1 at the current cylinder and requested head if that track is available. |
| `0Dh` | Format Track | `HU N SC GPL D` | Takes `SC` four-byte `C H R N` descriptors in the data phase. Fills each described sector with byte `D`. Seven result bytes. |
| `0Fh` | Seek | `HU NCN` | Sets the current cylinder to `NCN`. Signals completion through IRQ and Sense Interrupt Status. |
| `10h` | Version | None | `80h`. The original 765 lacks the later Version command. |
| `11h`, `19h`, `1Dh` | Scan Equal, Scan Low or Equal, Scan High or Equal | Eight parameter bytes | `80h`. |
| Other | Unsupported | None | `80h`. |

The controller decodes the low five opcode bits. Bit 7 is **MT** (multi-track) for data transfers. With head 0
on double-sided media it adds sectors for the second head. Use the actual track size as `EOT` for MT transfers.
Bits 6 (**MFM**) and 5 (**SK**) are accepted. Raw images carry sector payloads only, so encoding, deleted marks,
and gaps are outside the model. `GPL` is the gap length and `DTL` is the data length field. The emulator
uses the fixed 512-byte sector size.

For data transfers, seek to cylinder `C` first. The controller checks `C/H/R/N` against the mounted geometry
and clips `EOT` to the track size. From sector `R`, it transfers `EOT − R + 1` sectors, plus `EOT` more
when MT requests the second head. The image bounds the transfer.

For Format Track, `SC` is the descriptor count and `D` is the fill byte. The controller writes descriptors
in order. A bad later descriptor can leave earlier sectors filled.

### Result bytes and flags

Read and write commands, Read ID, and Format Track return `ST0 ST1 ST2 C H R N`. After a data transfer,
`H/R` identify the last sector touched. These commands raise the configured IRQ when result bytes are ready
and DOR bit 3 permits it. Seek, recalibrate, and reset instead queue results for Sense Interrupt Status.

| Register | Bits | Meaning |
|:---------|:-----|:--------|
| `ST0` | 7–6 | Interrupt code. `00` = normal, `01` = abnormal, `10` = invalid or no pending sense, `11` = reset sense event. |
| `ST0` | 5 | Seek end. Set in queued seek and recalibrate results. |
| `ST0` | 4 | Equipment check on hardware. Always 0 here. |
| `ST0` | 3 | Not ready. Set in a seven-byte result when the drive has no mounted image. |
| `ST0` | 2, 1–0 | Head and unit. |
| `ST1` | 7, 6, 3, 0 | End of cylinder (7) and missing address mark (0) on hardware. These and reserved bits 6 and 3 read as 0 here. |
| `ST1` | 5 | Data error. Here it reports a host image I/O failure. |
| `ST1` | 4 | Overrun. Here it reports a rejected DMA request, a transfer of zero bytes, or incomplete Format Track descriptors. |
| `ST1` | 2 | No data. The media is absent or changed, or the requested address, size, or format descriptor is invalid. |
| `ST1` | 1 | Not writable. The image is write-protected. |
| `ST2` | 7–0 | Always 0 here. Hardware defines control mark (6), data error in the data field (5), wrong cylinder (4), scan equal hit (3), scan not satisfied (2), bad cylinder (1), and missing data address mark (0). Bit 7 is reserved. |
| `ST3` | 7 | Drive fault on hardware. Always 0 here. |
| `ST3` | 6, 5, 4, 3 | Write-protected, image ready, track 0, and double-sided. Ready means the image is mounted. Write protection and double-sided are reported only with an image mounted. |
| `ST3` | 2, 1–0 | Requested head and unit. |

An out-of-range seek still queues seek end. The next data command checks the geometry and can return No Data.

## Programming considerations

| Task | What to do |
|:-----|:-----------|
| Boot or access disks from DOS | Use BIOS `INT 13h`. The BIOS handles DMA, retries, and status decoding. |
| Read or write through DMA | Use Specify with `ND=0` and set DOR bit 3. Program the [8237A]({{ site.baseurl }}/ibmpcxt/pc-dma) for device-to-memory on reads or memory-to-device on writes and formats. Set the byte count minus one and unmask the channel before the command. Keep the buffer inside one 64 KiB DMA page. |
| Wait for DMA | An accepted request stays busy while the channel is masked or disabled. Check the DMA configuration if MSR stays at `10h`. Terminal count can end a data transfer early. A short write can modify part of a sector. |
| Use PIO | Set `ND=1` with Specify and poll MSR for each byte. DOR bit 3 can be clear for polling. There is no per-byte interrupt. |
| Handle IRQ | Drain the expected result bytes or send Sense Interrupt Status for seek, recalibrate, and reset. In a hardware IRQ handler, send EOI to the PIC before returning. |

### Read the first sector using PIO

Use a mounted image in A:. All values in this example are hexadecimal.

1. Write `00h`, then `14h` to `3F2h`. This resets the controller and releases it with A: selected, its
   motor enabled, and IRQ/DMA disabled.
2. Send `08` four times and read the two-byte results each time. Expect `C0 00`, `C1 00`, `C2 00`,
   and `C3 00`.
3. Send `03 DF 03` to select PIO. Send `46 00 00 00 01 02 01 2A FF` to read cylinder 0, head 0,
   sector 1. This packet sets `EOT=1`.
4. With MSR at `F0h`, read 512 bytes from `3F5h`. MSR changes to `D0h`. Read the seven result bytes
   `00 00 00 00 00 01 02`. MSR returns to `80h`.

## Configuration

### Mount or eject an image

Pause the CPU before changing media. On the **Emulator** tab, select **PC Floppy Disk**, click **Show settings…**,
and choose a drive in **Drive settings**. The disk icons show which images are mounted.

<figure class="guide-screenshot" style="--screenshot-width: 640px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-floppy-settings.png" alt="Floppy drive settings with drives A through D and a write-protected 180 KiB system diskette in drive A">
  <span class="circle" style="left: 22%; top: 20%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 37%; top: 40%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 25%; top: 64%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 91%; top: 93%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Drive**. Select drive A:, B:, C:, or D:. |
| <span class="circle">2</span> | **Image**. Choose or unmount the diskette image. |
| <span class="circle">3</span> | **Parameters**. Set disk size and write protection. |
| <span class="circle">4</span> | **Save**. Apply the drive settings. |

| Control | What it does |
|:--------|:-------------|
| **Image** and **Browse…** | Choose an existing raw image. The picker filters for `.img`, `.dsk`, `.bin`, `.ima`, and `.raw`. |
| **Disk size** | Match the image's exact capacity. Reset the guest if it needs to detect the new layout. |
| **Write-protect image** | Selected by default. Clear it to let the guest write to a writable host file. |
| **Mount** or **Unmount** | Apply the media change immediately. The button shows **Mount** for an empty drive with a path entered, and **Unmount** for a mounted drive. It is disabled when the drive and path are empty. |
| **Unmount all** | Eject all images and clear the paths in the dialog. Available when at least one drive has an image. |
| **Save** | Apply the remaining edits and close the dialog. Drive edits are applied in order. If a later image fails to mount, earlier changes have already taken effect. |

To replace a mounted image, enter its path and choose **Save**, or **Unmount** the current image before using
**Mount**. Mount and unmount save their changes immediately. <kbd>Esc</kbd> discards pending edits.
To boot, attach a bootable image in **A:** and follow
[Boot PC DOS from floppy]({{ site.baseurl }}/ibmpcxt/software#boot-pc-dos-from-floppy).

### Configure the CPU connection

Change **IRQ** (0–7) or **DMA channel** (0–3) on the **Connection with CPU** tab, save, then reopen the virtual computer.
The preset uses **IRQ 6** and **DMA channel 2**. Keep those values for a standard PC/XT BIOS or DOS driver.

<figure class="guide-screenshot" style="--screenshot-width: 640px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-floppy-connection.png" alt="Floppy CPU connection settings showing IRQ 6 and DMA channel 2">
  <span class="circle" style="left: 23%; top: 18%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 23%; top: 28%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 90%; top: 93%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **IRQ**. Set the interrupt line. |
| <span class="circle">2</span> | **DMA channel**. Set the channel used for diskette transfers. |
| <span class="circle">3</span> | **Save**. Save the controller settings. |

<span id="configuration-file"></span>

Set these keys in the `pc-floppy` device's `[DEVICE.settings]` table. Relative paths start at emuStudio's
working directory.

| Key | Default | Values |
|:----|:--------|:-------|
| `imageFileName` | Empty | Path to the raw image for A:. An empty path leaves the drive empty. |
| `sectors` | `720` | `320`, `360`, `640`, or `720` sectors for A:. |
| `readOnly` | `true` | Set to `false` to allow guest writes to A:. |
| `imageFileNameB`, `sectorsB`, `readOnlyB` | Same as A: | Drive B:. Use suffix `C` or `D` for the other drives. |
| `irq` | `6` | `0`–`7`. |
| `dmaChannel` | `2` | `0`–`3`. |

These settings also work as automation overrides. See [IBM PC/XT automation]({{ site.baseurl }}/ibmpcxt/automation).

[ibm-adapter]: https://old.vgamuseum.info/images/stories/doc/ibm/ibm5160techref.pdf#page=161
[nec-datasheet]: https://www.cpcwiki.eu/imgs/f/f3/UPD765_Datasheet_OCRed.pdf#page=9
[floppy-photo]: https://commons.wikimedia.org/wiki/File:IBM_PC_XT_Floppy_Controller_Assy.jpg
[floppy-photo-license]: https://creativecommons.org/licenses/by-sa/4.0/
