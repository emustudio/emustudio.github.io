---
layout: default
title: Device "pc-floppy"
description: "Mount PC/XT diskette images, boot PC DOS from drive A:, read the floppy status window, and program the IBM diskette adapter's uPD765 controller."
nav_order: 8
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/pc-floppy
---

{% include analytics.html category="IBMPCXT" %}

# PC Floppy

PC Floppy emulates the IBM PC/XT 5¼-inch diskette adapter and its NEC uPD765 floppy disk controller. It drives four
drives, **A:** through **D:**. Each drive holds one raw image file, so you can boot PC DOS from **A:** and keep
programs or data on **B:**.

![Original IBM 5160 diskette adapter with the NEC uPD765 chip near the top and the external drive connector on the right]({{ site.baseurl }}/assets/ibmpcxt/pc-floppy-adapter-photo.jpg){: style="max-width: 640px; width: 100%; height: auto;" }

*IBM 5160 diskette adapter. The NEC uPD765 is the large chip near the top. Photo by
[Mister rf][floppy-photo]{:target="_blank"}, resized by Wikimedia Commons.
[CC BY-SA 4.0][floppy-photo-license]{:target="_blank"}.*

- Four drives, **A:**–**D:**, each with its own image, disk size, and write protection. The motherboard always
  reports four drives to the BIOS.
- Single-sided and double-sided 40-track diskettes of 160, 180, 320, and 360 KiB, stored as raw images of
  512-byte sectors.
- Ports `3F2h` (digital output register), `3F4h` (main status register), and `3F5h` (data). IRQ 6 and DMA
  channel 2 by default, or programmed I/O (PIO).
- Read, write, format, seek, and sense commands of the uPD765. The Scan commands are not supported.
- No mechanical timing. Seeks finish at once, and the motor bits only light the drive lamps.

## Original manuals

- [IBM Personal Computer XT Technical Reference, diskette drive adapter (PDF)][ibm-adapter]{:target="_blank"}
- [NEC uPD765A/uPD765B data sheet (PDF)][nec-datasheet]{:target="_blank"}

<span id="mount-or-eject-an-image"></span>

## Mount a diskette image

Mounting an image puts a diskette in a drive. The steps below mount the PC DOS 2.00 system diskette in **A:**,
which is the state shown in the screenshot.

1. On the **Emulator** tab, select **PC Floppy** and click **Show settings...**. The **PC Floppy settings** window
   opens on the **Drive settings** tab.
2. Click drive **A:** <span class="circle">1</span>.
3. Click **Browse…** <span class="circle">3</span> and choose `pcdos200-system.img`. The path appears in
   **Image** <span class="circle">2</span>. You can also type the path.
4. Set **Disk size** <span class="circle">6</span> to the size of the file, **180 KiB** for this diskette.
5. Keep **Write-protect image** <span class="circle">7</span> selected unless the guest must write to the diskette.
6. Click **Save** <span class="circle">8</span>. The window closes, and the image is mounted in **A:**.

<figure class="guide-screenshot" style="--screenshot-width: 600px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-floppy-settings.png" alt="PC Floppy settings, Drive settings tab, with drive A selected, the PC DOS 2.00 system diskette path, Disk size 180 KiB, and Write-protect image selected">
  <span class="circle" style="left: 12.5%; top: 20.33%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 94.17%; top: 33.83%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 16.33%; top: 49.67%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 29.83%; top: 49.67%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 45.5%; top: 49.67%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 29.17%; top: 64%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 37.92%; top: 72.33%;" aria-hidden="true">7</span>
  <span class="circle" style="left: 82.92%; top: 92.67%;" aria-hidden="true">8</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Drive**. Select **A:**, **B:**, **C:**, or **D:**. A green dot on the drive icon marks a mounted image. |
| <span class="circle">2</span> | **Image**. Path of the raw image file for the selected drive. |
| <span class="circle">3</span> | **Browse…**. Choose an image file. The file chooser lists `.img`, `.dsk`, `.bin`, `.ima`, and `.raw` files. |
| <span class="circle">4</span> | **Mount** or **Unmount**. Mount the path in **Image**, or eject the mounted image, at once. The button reads **Mount** for an empty drive with a path entered. |
| <span class="circle">5</span> | **Unmount all**. Eject the images from all four drives at once and clear their paths. |
| <span class="circle">6</span> | **Disk size**. 160, 180, 320, or 360 KiB. It must match the file length, see [Supported disk sizes](#supported-disk-sizes). |
| <span class="circle">7</span> | **Write-protect image**. Selected by default. The guest can read the image but every write fails. |
| <span class="circle">8</span> | **Save**. Apply the changed drives and the **Connection with CPU** settings, then close the window. |

To check the result, click **Show device...**. The **Mounted image** box of the [PC Floppy Window](#pc-floppy-window)
shows the path and `180 KiB · 40 cylinders, 1 head, 9 sectors/track`.

{: .warning }
> The image file must have exactly the selected size. Otherwise the mount fails with **Could not change image for A:**
> and a message such as `pcdos200-system.img must contain exactly 368640 bytes`. Pick the matching **Disk size**.
> The same image can't be mounted in two drives at once (**Image already mounted**).

**Mount**, **Unmount**, and **Unmount all** take effect immediately and are saved in the computer configuration.
Other edits take effect when you click **Save**. Close the window without saving to discard them. emuStudio locks a
mounted image, so unmount it before you edit or replace the file on the host.

{: .tip }
> Pause the emulation before you change a diskette under a running program. A command that runs while the image
> changes ends with the No data error (`ST1` = `04h`).

## Boot PC DOS from floppy

The IBM PC/XT starts from drive **A:**, just like the original. These steps boot PC DOS 2.00 with the GLaBIOS ROM. Get both files as described in
[Get the BIOS and system diskette]({{ site.baseurl }}/ibmpcxt/software#get-the-bios-and-system-diskette).

1. [Mount](#mount-a-diskette-image) `pcdos200-system.img` in **A:** with **Disk size** set to **180 KiB**.
2. On the **Emulator** tab, click **Run**. If the virtual computer has already run, click **Reset** first.
3. Watch the display. GLaBIOS shows its start-up screen with `FDD [ 4 ]` and then reads the boot sector from **A:**.
   The **A:** lamp in the [PC Floppy Window](#pc-floppy-window) turns green while the motor runs.
4. DOS asks for the date with `Current date is Tue  1-01-1980` and `Enter new date:`. Press <kbd>Enter</kbd>, then
   press <kbd>Enter</kbd> again at the time prompt. The `A>` prompt appears.

The BIOS part of this boot, from motor start to the first 512 bytes at `0000:7C00h`, is drawn in
[Read the boot sector like the BIOS](#read-the-boot-sector-like-the-bios).

## Supported disk sizes

The four sizes are the 5¼-inch formats of PC DOS 1.x and 2.x. All have 40 cylinders and 512-byte sectors, and they
differ in the number of heads and sectors per track.

| Disk size | Cylinders | Heads | Sectors per track | Total sectors | Image size (bytes) |
|:----------|----------:|------:|------------------:|--------------:|-------------------:|
| 160 KiB | 40 | 1 | 8 | 320 | 163,840 |
| 180 KiB | 40 | 1 | 9 | 360 | 184,320 |
| 320 KiB | 40 | 2 | 8 | 640 | 327,680 |
| 360 KiB (default) | 40 | 2 | 9 | 720 | 368,640 |

An image is a plain file of sectors in cylinder, head, sector order, with no header. Cylinder `C` and head `H` count from 0,
and sector `R` counts from 1 on each track. The image sector of an address, counted from 0, is

`(C × heads + H) × sectors per track + (R − 1)`

and its byte offset is that number times 512. The file length must match the table exactly.

To get a blank 360 KiB diskette for the guest to format, create a file of zeros. This command refuses to overwrite an
existing file:

```bash
python3 -c "open('blank.img', 'xb').truncate(368640)"
```

Mount the file with **Write-protect image** cleared, then run `FORMAT B:` in DOS. A formatted image still needs
boot code and system files to start DOS.

<span id="inspect-device-status"></span>

## PC Floppy Window

The **PC Floppy** window shows the controller registers and the position of one drive. It refreshes every 150 ms, so
you can watch a running guest. To open it, select **PC Floppy** on the **Emulator** tab and click
**Show device...**. The screenshot shows drive **A:** after PC DOS 2.00 has read its system diskette.

<figure class="guide-screenshot" style="--screenshot-width: 378px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-floppy-status.png" alt="PC Floppy window with drive A selected and its lamp green, IRQ 6, DMA channel 2, main status 80h, output register 1Ch, command 06h, cylinder 0, head 0, sector 7, next image sector 9, and the mounted 180 KiB PC DOS image">
  <span class="circle" style="left: 31.75%; top: 17.05%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 40.34%; top: 35.26%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 40.34%; top: 44.21%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 40.34%; top: 48.63%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 40.34%; top: 53.05%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 40.34%; top: 57.47%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 89.95%; top: 35.26%;" aria-hidden="true">7</span>
  <span class="circle" style="left: 89.95%; top: 44.21%;" aria-hidden="true">8</span>
  <span class="circle" style="left: 79.37%; top: 82.74%;" aria-hidden="true">9</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Disk selection**. Click a drive to view it. A lamp is green while the output register selects that drive and turns on its motor. **A: motor on** reports the motor bit of the viewed drive. |
| <span class="circle">2</span> | **IRQ**, **DMA channel**, **Drive select**. IRQ 6 and DMA channel 2 are the configured lines. **A:** is the drive selected by output register bits 1–0. |
| <span class="circle">3</span> | **Main status**. The main status register at `3F4h`. `80h` means idle: the controller waits for a command. |
| <span class="circle">4</span> | **Output register**. The last value written to `3F2h`. `1Ch` is decoded in [Decode the output register](#decode-the-output-register). |
| <span class="circle">5</span> | **Command**. Low five bits of the last command byte. `06h` is Read Data. |
| <span class="circle">6</span> | **Result bytes**. Unread result bytes at `3F5h`. 0 means the guest read all seven bytes of the last result. |
| <span class="circle">7</span> | **Cylinder**, **Head**, **Sector**. The cylinder of the last Seek or Recalibrate, and the head and sector ID of the last sector transferred. |
| <span class="circle">8</span> | **Next image sector**. The image sector after the last span read from or written to the image file. 0 after mounting or a reset of the virtual computer. |
| <span class="circle">9</span> | **Mounted image**. Image path, disk size, geometry, and **Write-protected** or **Writable**. An empty drive shows **No image mounted**. |

### Decode the output register

The output register controls the drive motors, the drive selection, and the reset line. Reading `1Ch` bit by bit
gives the state that GLaBIOS sets before it reads drive **A:**.

| Bits | Value in `1Ch` | Meaning |
|:-----|:---------------|:--------|
| 7–5 | `000` | Motors of **D:**, **C:**, and **B:** off. |
| 4 | `1` | Motor of **A:** on. Together with bits 1–0, it turns the **A:** lamp green. |
| 3 | `1` | IRQ and DMA requests enabled. |
| 2 | `1` | Controller running, not held in reset. |
| 1–0 | `00` | Drive **A:** selected. |

### Find the image sector

The **Position** box locates the last transferred sector in the image file. A 180 KiB diskette has 1 head and 9
sectors per track, so cylinder 0, head 0, sector 7 is image sector `(0 × 1 + 0) × 9 + (7 − 1) = 6`, at byte offset
6 × 512 = 3,072.

**Next image sector** shows 9 instead of 7 because a Read Data command loads every sector from `R` through the
end-of-track sector `EOT` before the DMA transfer starts. The last command named sector 9 as `EOT`, so the controller
read the track up to image sector 8 and set **Next image sector** to 9. The DMA channel then ended the transfer in
sector 7, which is why **Sector** shows 7.

## Programming reference

This section is for programs that drive the controller directly instead of through BIOS `INT 13h`. It starts with the
boot read of the BIOS as a worked example, then lists the ports, registers, commands, and result bytes.

### Read the boot sector like the BIOS

GLaBIOS loads the boot sector of **A:** in six steps. The diagram shows the bytes it sends, and the list below
explains each step.

![Six numbered steps of the BIOS boot read: reset and specify, start the motor of drive A with 1Ch, recalibrate, program DMA channel 2 for 512 bytes at 0000:7C00h, send Read Data for cylinder 0, head 0, sector 1, and read seven result bytes after IRQ 6]({{ site.baseurl }}/assets/ibmpcxt/pc-floppy-controller.svg){: style="max-width: 556px; width: 100%; height: auto;" }

1. **Reset and specify.** Write `08h`, then `0Ch` to `3F2h`. The controller leaves reset and raises IRQ 6. Send
   Sense Interrupt `08h` and read `C0h 00h`. Then send Specify `03h CFh 02h`. Bit 0 of `02h` is 0, so data moves by
   DMA.
2. **Start the motor.** `OUT 3F2h, 1Ch` turns on the motor of **A:**, enables IRQ and DMA, and selects **A:**.
3. **Recalibrate.** Send `07h 00h`. Drive **A:** returns to cylinder 0 and the controller raises IRQ 6. Sense
   Interrupt `08h` returns `ST0` and the present cylinder `00h`. Cylinder 0 needs no Seek.
4. **Program DMA channel 2.** Write mode `46h` (single transfer, device to memory, channel 2) to `0Bh`, any byte to
   `0Ch` to clear the byte flip-flop, page `00h` to `81h`, address `00h 7Ch` to `04h`, and count `FFh 01h` (512 − 1)
   to `05h`. Then write `02h` to `0Ah` to unmask the channel. See [PC DMA]({{ site.baseurl }}/ibmpcxt/pc-dma).
5. **Read Data.** Send `E6h 00h 00h 00h 01h 02h 08h 2Ah FFh`. `E6h` is Read Data (`06h`) with the MT, MFM, and SK
   bits set. The parameters select unit 0, head 0, cylinder 0, head 0, sector 1, 512-byte sectors (`N` = 2), `EOT` = 8,
   gap length `2Ah`, and data length `FFh`. The controller loads image sectors 0–7, and DMA channel 2 moves the
   first 512 bytes to `0000:7C00h`.
6. **Read the result.** The terminal count of DMA channel 2 ends the transfer, and the controller raises IRQ 6 with
   the main status register at `D0h`. Read seven bytes from `3F5h`: `00h 00h 00h 00h 00h 01h 02h`, that is `ST0`,
   `ST1`, `ST2`, `C`, `H`, `R`, `N`. The main status register returns to `80h`.

{: .note }
> After a transfer that ends on terminal count, a real uPD765 reports the next sector in `R` (`02h` here).
> emuStudio reports the last sector transferred (`01h`).

### Ports

The [motherboard]({{ site.baseurl }}/ibmpcxt/ibm-xt-board#io-ports-irqs-and-dma) forwards `3F0h`–`3F7h` to the
controller. Use 8-bit `IN AL, DX` and `OUT DX, AL`. Only three ports are active.

| Port | Register | Read | Write |
|:-----|:---------|:-----|:------|
| `3F2h` | Digital output register (DOR) | `FFh` | Drive select, reset, IRQ and DMA enable, and motors. |
| `3F4h` | Main status register (MSR) | Controller phase and transfer direction. | Ignored. |
| `3F5h` | Data | PIO read data or the next result byte. `FFh` when neither is available or DMA is active. | Command and parameter bytes, or PIO write data. Ignored during reset, a pending result, or DMA. |
| `3F0h`, `3F1h`, `3F3h`, `3F6h`, `3F7h` | Not implemented | `FFh` | Ignored. |

### Digital output register bits

| Bits | Mask | Function |
|:-----|:-----|:---------|
| 1–0 | `03h` | Drive select. `00` = **A:**, `01` = **B:**, `10` = **C:**, `11` = **D:**. |
| 2 | `04h` | 0 holds the controller in reset. 1 lets it run. |
| 3 | `08h` | 1 enables IRQ and DMA requests. 0 suppresses the IRQ and prevents new DMA transfers. |
| 4 | `10h` | Motor of **A:**. |
| 5 | `20h` | Motor of **B:**. |
| 6 | `40h` | Motor of **C:**. |
| 7 | `80h` | Motor of **D:**. |

Writing bit 2 clear cancels a running DMA transfer, clears command input and queued results, sets cylinder, head,
and sector of all drives to 0, and restores DMA mode. Setting bit 2 again queues four Sense Interrupt results,
`C0h 00h` through `C3h 00h`, and raises one IRQ if bit 3 is set. Send `08h` once per queued result.

On IBM hardware, the motor bit gates drive selection and software waits for the motor to spin up. In emuStudio the
motor bits only light the lamps, and media commands use the unit in the command bytes. For portable code, select
the drive and turn on its motor anyway.

### Main status register

| Bit | Mask | Meaning |
|----:|:-----|:--------|
| 7 | `80h` | **RQM**. The CPU may access `3F5h`. |
| 6 | `40h` | **DIO**. 1 means controller to CPU. 0 means CPU to controller. |
| 5 | `20h` | **NDMA**. Set during a PIO data transfer. |
| 4 | `10h` | **CB**. A command, transfer, or result is in progress. |
| 3–0 | `0Fh` | Per-drive seek flags on the uPD765. They read as 0 in emuStudio. |

| MSR | Controller state | CPU action |
|:----|:-----------------|:-----------|
| `80h` | Idle or held in reset | Write a command byte after releasing reset. |
| `90h` | Waiting for more command bytes | Write the remaining parameters. |
| `10h` | DMA transfer | Wait for the IRQ. |
| `B0h` | PIO write | Write a data byte. |
| `F0h` | PIO read | Read a data byte. |
| `D0h` | Result phase | Read all result bytes. Command writes are ignored until then. |

Before each byte, poll `MSR & C0h`: wait for `80h` before a write and `C0h` before a read. Bit 5 tells PIO data from
result bytes. Limit the number of polls so that a failed transfer can't stall the program.

### Commands

The controller decodes the low five bits of the first byte. Bit 7 is **MT** (multi-track), bit 6 **MFM**, and bit 5
**SK** (skip deleted data). `HU` holds the head in bit 2 and the unit in bits 1–0. `C`, `H`, `R`, and `N` are
cylinder, head, sector ID, and sector size code. Only `N` = 2 (512 bytes) is accepted.

| Opcode | Command | Bytes after the opcode | Result |
|:-------|:--------|:-----------------------|:-------|
| `02h` | Read Track | `HU C H R N EOT GPL DTL` | Reads the same sectors as Read Data. Seven result bytes. |
| `03h` | Specify | `SRT/HUT HLT/ND` | No result. Bit 0 of the last byte selects PIO (1) or DMA (0). The timing fields have no effect. |
| `04h` | Sense Drive Status | `HU` | One byte, `ST3`. |
| `05h`, `09h` | Write Data, Write Deleted Data | `HU C H R N EOT GPL DTL` | Both write sector data. Seven result bytes. |
| `06h`, `0Ch` | Read Data, Read Deleted Data | `HU C H R N EOT GPL DTL` | Both read sector data. Seven result bytes. |
| `07h` | Recalibrate | `HU` | Sets the cylinder to 0 and raises the IRQ. Read the status with Sense Interrupt. |
| `08h` | Sense Interrupt | None | The oldest queued `ST0 PCN` pair, or a single `80h` when none is queued. |
| `0Ah` | Read ID | `HU` | Seven result bytes for sector 1 at the current cylinder. |
| `0Dh` | Format Track | `HU N SC GPL D` | Takes `SC` four-byte `C H R N` IDs in the data phase and fills each sector with byte `D`. Seven result bytes. |
| `0Fh` | Seek | `HU NCN` | Sets the cylinder to `NCN` and raises the IRQ. Read the status with Sense Interrupt. |
| `10h` | Version | None | `80h`. The original uPD765 has no Version command. |
| `11h`, `19h`, `1Dh` | Scan Equal, Scan Low or Equal, Scan High or Equal | Eight parameter bytes | `80h`. |
| Other | Not supported | None | `80h`. |

A data command needs a mounted image, `C` equal to the current cylinder of the drive, and `H`, `R`, and `N` valid for
the disk size. The `H` byte selects the head. From sector `R`, the controller transfers `EOT − R + 1` sectors, plus
`EOT` more on head 1 when MT is set on a double-sided diskette. `EOT` is limited to the track size.

Format Track writes its IDs in order. An invalid ID stops the command, and the sectors before it stay filled.

### Result and status bytes

Data commands, Read ID, and Format Track return seven bytes, `ST0 ST1 ST2 C H R N`, and raise the IRQ when DOR bit 3
is set. `C`, `H`, and `R` name the last sector transferred. Seek, Recalibrate, and reset queue their status for
Sense Interrupt instead.

| Register | Bits | Meaning |
|:---------|:-----|:--------|
| `ST0` | 7–6 | Interrupt code. `00` = normal end, `01` = error, `10` = invalid command or nothing queued, `11` = reset. |
| `ST0` | 5 | Seek end. Set after Seek and Recalibrate. |
| `ST0` | 4 | Equipment check on hardware. Always 0 here. |
| `ST0` | 3 | Not ready. Set when the drive has no image. |
| `ST0` | 2, 1–0 | Head and unit. |
| `ST1` | 5 | Data error. Here it reports a host file I/O error. |
| `ST1` | 4 | Overrun. Here it reports a refused or empty DMA transfer, or missing Format Track IDs. |
| `ST1` | 2 | No data. No image, a changed image, or an invalid address, size, or format ID. |
| `ST1` | 1 | Not writable. The image is write-protected. |
| `ST1` | 7, 6, 3, 0 | End of cylinder (7) and missing address mark (0) on hardware. Always 0 here. |
| `ST2` | 7–0 | Always 0 here. On hardware it reports data field, cylinder, and scan errors. |
| `ST3` | 7 | Drive fault on hardware. Always 0 here. |
| `ST3` | 6, 5, 4, 3 | Write-protected, ready (image mounted), track 0, and double-sided. Write-protected and double-sided need a mounted image. |
| `ST3` | 2, 1–0 | Head and unit from the command. |

A Seek outside the disk still ends normally. The next data command then fails with No data.

### Programming considerations

| Task | What to do |
|:-----|:-----------|
| Read or write from DOS programs | Use BIOS `INT 13h`. The BIOS handles DMA, retries, and status bytes. |
| Transfer by DMA | Send Specify with `ND` = 0 and set DOR bit 3. Program the [8237A]({{ site.baseurl }}/ibmpcxt/pc-dma) with mode device to memory for reads, or memory to device for writes and formats. Set the byte count minus one and unmask the channel before the command. Keep the buffer inside one 64 KiB DMA page. |
| Wait for DMA | A transfer waits while the channel is masked. If the main status register stays at `10h`, check the DMA setup. A terminal count can end a transfer early, so a short write can change part of a sector. |
| Transfer by PIO | Send Specify with `ND` = 1 and poll the main status register for each byte. DOR bit 3 can stay clear. There is no interrupt per byte, and no terminal count, so set `EOT` to the last sector you want to move. |
| Handle the IRQ | Read the result bytes, or send Sense Interrupt after Seek, Recalibrate, and reset. Send EOI to the [8259A PIC]({{ site.baseurl }}/ibmpcxt/pc-pic) before the handler returns. |

### Read the first sector using PIO

This example reads cylinder 0, head 0, sector 1 of **A:** without DMA or interrupts. All values are hexadecimal.

1. Write `00`, then `14` to `3F2`. The controller resets and starts with **A:** selected, its motor on, and IRQ and DMA
   disabled.
2. Send `08` four times and read two bytes each time. Expect `C0 00`, `C1 00`, `C2 00`, and `C3 00`.
3. Send Specify `03 DF 03` to select PIO. Next, send Read Data `46 00 00 00 01 02 01 2A FF`, which sets `EOT` = 1.
4. The main status register shows `F0`. Read 512 bytes from `3F5`. The main status register changes to `D0`.
5. Read the seven result bytes `00 00 00 00 00 01 02`. The main status register returns to `80`, and the sector is in
   your buffer.

## Configuration

The **PC Floppy settings** window has two tabs. **Drive settings** holds the images, described in
[Mount a diskette image](#mount-a-diskette-image), and **Connection with CPU** holds the IRQ and DMA channel. Both
are stored as keys in the computer configuration.

### Change the IRQ or DMA channel

The IBM BIOS and DOS expect IRQ 6 and DMA channel 2. Change them only for software that uses other lines.

1. On the **Emulator** tab, select **PC Floppy** and click **Show settings...**.
2. Open the **Connection with CPU** tab <span class="circle">1</span>.
3. Enter the **IRQ** <span class="circle">2</span>, from 0 to 7, and the **DMA channel**
   <span class="circle">3</span>, from 0 to 3.
4. Click **Save** <span class="circle">4</span>. A value out of range shows **Enter IRQ 0–7 and DMA channel 0–3.**
5. Close and reopen the virtual computer. The controller now uses the new lines.

<figure class="guide-screenshot" style="--screenshot-width: 600px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-floppy-connection.png" alt="PC Floppy settings, Connection with CPU tab, with IRQ 6 and DMA channel 2">
  <span class="circle" style="left: 44.17%; top: 5.33%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 30.42%; top: 18.33%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 30.42%; top: 27%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 82.92%; top: 92.67%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Connection with CPU**. The tab with the interrupt and DMA settings. |
| <span class="circle">2</span> | **IRQ**. Interrupt line of the [8259A PIC]({{ site.baseurl }}/ibmpcxt/pc-pic), 0–7. Default 6. |
| <span class="circle">3</span> | **DMA channel**. Channel of the [8237A DMA]({{ site.baseurl }}/ibmpcxt/pc-dma) controller, 0–3. Default 2. |
| <span class="circle">4</span> | **Save**. Store the settings and close the window. They take effect after the computer is reopened. |

<span id="configuration-file"></span>

### Set the configuration keys

Set these keys in the `pc-floppy` device's `[DEVICE.settings]` table. Relative paths start at the working directory
of emuStudio.

| Key | Default | Values |
|:----|:--------|:-------|
| `imageFileName` | Empty | Path to the raw image for **A:**. Empty means no diskette. |
| `sectors` | `720` | `320`, `360`, `640`, or `720` sectors for **A:** (160, 180, 320, or 360 KiB). |
| `readOnly` | `true` | `false` lets the guest write to **A:**. |
| `imageFileNameB`, `sectorsB`, `readOnlyB` | Same as **A:** | Drive **B:**. Use the suffix `C` or `D` for the other drives. |
| `irq` | `6` | `0`–`7`. |
| `dmaChannel` | `2` | `0`–`3`. |

The same keys work as overrides in automation runs. See
[IBM PC/XT automation]({{ site.baseurl }}/ibmpcxt/automation).

[ibm-adapter]: https://old.vgamuseum.info/images/stories/doc/ibm/ibm5160techref.pdf#page=161
[nec-datasheet]: https://www.cpcwiki.eu/imgs/f/f3/UPD765_Datasheet_OCRed.pdf#page=9
[floppy-photo]: https://commons.wikimedia.org/wiki/File:IBM_PC_XT_Floppy_Controller_Assy.jpg
[floppy-photo-license]: https://creativecommons.org/licenses/by-sa/4.0/
