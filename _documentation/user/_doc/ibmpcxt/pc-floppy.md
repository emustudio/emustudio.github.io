---
layout: default
title: Device "pc-floppy"
description: "Mount PC/XT diskette images, boot PC DOS from drive A:, watch the drives and the controller, and program the IBM diskette adapter's uPD765 controller."
nav_order: 8
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/pc-floppy
---

{% include analytics.html category="IBMPCXT" %}

# PC floppy drives

The `pc-floppy` plugin emulates the IBM PC/XT 5¼-inch diskette adapter and its NEC uPD765 floppy disk controller with four
drives, **A:** through **D:**. Each drive holds one raw image file, so you can boot PC DOS from **A:** and keep
programs or data on **B:**.

![Original IBM 5160 diskette adapter with the NEC uPD765 chip near the top and the external drive connector on the right]({{ site.baseurl }}/assets/ibmpcxt/pc-floppy-adapter-photo.jpg){: style="max-width: 640px; width: 100%; height: auto;" }

*IBM 5160 diskette adapter. The NEC uPD765 is the large chip near the top. Photo by
[Mister rf][floppy-photo]{:target="_blank"}, resized by Wikimedia Commons.
[CC BY-SA 4.0][floppy-photo-license]{:target="_blank"}.*

- Four drives, **A:**–**D:**, each with its own image and write protection. The motherboard always reports
  four drives to the BIOS.
- Single-sided and double-sided 40-track diskettes of 160, 180, 320, and 360 KiB, stored as raw images of
  512-byte sectors.
- Ports `3F2h` (digital output register), `3F4h` (main status register), and `3F5h` (data). IRQ 6 and DMA
  channel 2 by default, or programmed I/O (PIO).
- Read, write, format, seek, and sense commands of the uPD765, with the result bytes of the data sheet. The Scan
  commands are not supported.
- No mechanical or data timing. Seeks finish at once, the motor bits only light the **Motor** lamps, and a slow DMA
  channel or PIO program never causes an overrun.

## Original manuals

- [IBM Personal Computer XT Technical Reference, diskette drive adapter (PDF)][ibm-adapter]{:target="_blank"}
- [NEC uPD765A/uPD765B data sheet (PDF)][nec-datasheet]{:target="_blank"}

<span id="inspect-device-status"></span>

## PC floppy drives window

The window has two tabs. **Drives** lists the drives and changes their diskettes. **Controller** shows the registers of the
uPD765, so you can watch a program that drives the hardware.

To open the window, choose **PC floppy drives** in **Emulator → Peripheral devices** and click **Show device...**. It
refreshes every 100 ms. The screenshot shows the drives while DOS reads files from **B:**.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 559px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-floppy-status.png" alt="PC floppy drives window with drive B selected: pcdos200-companion.img, 180 KiB, cylinder 18, head 0, sector 2, and the Motor lamp lit. Drive A holds pcdos200.img. Drives C and D are empty.">
  <span class="circle" style="left: 20.6%; top: 24.5%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 14.16%; top: 16.62%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 58.17%; top: 24.87%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 81.6%; top: 33.92%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 67.92%; top: 50.88%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 70.78%; top: 56.16%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Drives**. The name of the image in each drive. Select a drive to see its details on the right. A drive without an image has an empty name. |
| <span class="circle">2</span> | **Mount...** and **Unmount**. Put an image into the selected drive, or take it out. <kbd>Ctrl</kbd>+<kbd>O</kbd> and a double-click on a drive also mount an image. |
| <span class="circle">3</span> | **Write protect**. Selected by default. The guest can read the diskette, but every write fails. |
| <span class="circle">4</span> | **Selected drive**. The path of the image and its **Size**. An empty drive shows **No image**. |
| <span class="circle">5</span> | **Cylinder**, **Head**, and **Sector**. The cylinder comes from the last Seek or Recalibrate. The head and sector ID belong to the last sector transferred or reported by Read ID. |
| <span class="circle">6</span> | **Motor**. Lit while the motor bit of the drive is set in the output register. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **PC floppy drives**
in **Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window. The picture shows drive **A:**
selected.

<figure class="guide-screenshot" style="--screenshot-width: 885px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-floppy-status-terminal.png" alt="PC floppy drives window in the terminal version with the list of drives on the left and the selected drive on the right">
  <span class="circle" style="left: 6.19%; top: 39.69%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 32.71%; top: 19.9%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 43.9%; top: 27.82%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 88.64%; top: 46.04%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 67.29%; top: 65.83%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 68.31%; top: 77.71%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Drives**. The name of the image in each drive. Select a drive to see its details on the right. A drive without an image has an empty name. |
| <span class="circle">2</span> | **Mount...** and **Unmount**. Put an image into the selected drive, or take it out. <kbd>Ctrl</kbd>+<kbd>O</kbd> and a double-click on a drive also mount an image. |
| <span class="circle">3</span> | **Write protect**. Selected by default. The guest can read the diskette, but every write fails. |
| <span class="circle">4</span> | **Selected drive**. The path of the image and its **Size**. An empty drive shows **No image**. |
| <span class="circle">5</span> | **Cylinder**, **Head**, and **Sector**. The cylinder comes from the last Seek or Recalibrate. The head and sector ID belong to the last sector transferred or reported by Read ID. |
| <span class="circle">6</span> | **Motor**. Lit while the motor bit of the drive is set in the output register. |

</div>
</div>

<span id="mount-or-eject-an-image"></span>

### Mount a diskette image

Mounting an image puts a diskette in a drive. You can do it at any time, and the guest sees the diskette at once.

1. Select the drive <span class="circle">1</span> and click **Mount...** <span class="circle">2</span>. The file chooser lists `.img`,
   `.dsk`, `.bin`, `.ima`, and `.raw` files.
2. Choose the image. Its name appears in the list, and **Size** shows its size, for example `180 KiB`
   <span class="circle">4</span>.
3. Clear **Write protect** <span class="circle">3</span> if the guest must write to the diskette.

To eject a diskette, select its drive and click **Unmount** <span class="circle">2</span>. The drive then shows
**No image**. To swap a diskette, click **Mount...** again: the image you choose replaces the mounted one.

emuStudio finds the disk size from the length of the file, see [Supported disk sizes](#supported-disk-sizes). It saves
the images and write protection in the computer configuration and mounts them again when you open the computer next
time.

{: .warning }
> With **Write protect** cleared, guest writes go straight to the image file, and there is no undo. Make a copy of an
> image that you want to keep. Unmount an image before you edit or replace its file on the host.

{: .tip }
> Pause the emulation before you change a diskette or its write protection under a running program. A command that runs
> during the change ends with the No data error (`ST1` = `04h`).

If emuStudio can't mount an image, it shows **Cannot mount** with the path and the reason, and the drive keeps its
diskette. These are the usual reasons:

| Message | Solution |
|:--------|:---------|
| `... must contain exactly 160, 180, 320 or 360 KiB` | The file has another length. Convert the image to a raw file of a [supported size](#supported-disk-sizes). |
| `Image already mounted: ...` | The image is in another drive, or another program has locked the file. Unmount it there first. |

<span id="read-the-controller-line"></span>

### Read the Controller tab

The **Controller** tab shows what the controller did last. A lit lamp is a bit with the value 1. In the screenshot, the
last command, which read from **B:**, is complete:

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 559px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-floppy-controller-tab.png" alt="Controller tab: main status 0x80, digital output 0x2D, selected drive B, command 0x06, no unread result bytes, IRQ 6, DMA channel 2">
  <span class="circle" style="left: 39.92%; top: 14.11%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 39.92%; top: 47.24%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 79.28%; top: 19.6%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 82.5%; top: 25.13%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 78.21%; top: 30.65%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 68.46%; top: 39.2%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Main status**. The [main status register](#main-status-register) at `3F4h`. `0x80`: the controller is idle and waits for a command. |
| <span class="circle">2</span> | **Digital output**. The [digital output register](#digital-output-register-bits), the last value written to `3F2h`, with its bits. |
| <span class="circle">3</span> | **Selected drive**. Bits 1 and 0 of the digital output register. |
| <span class="circle">4</span> | **Command**. The low five bits of the last command byte. `06h` is Read Data. |
| <span class="circle">5</span> | **Unread result bytes**. The result bytes which wait at `3F5h`. The guest read all seven bytes of the last result. |
| <span class="circle">6</span> | **Connection**. The interrupt line and the DMA channel from the [settings](#configuration). |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **PC floppy drives**
in **Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window. Select the **Controller** tab with
the arrow keys. The picture shows
drive **A:** after its motor stopped, so the digital output is `0x0C`.

<figure class="guide-screenshot" style="--screenshot-width: 606px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-floppy-controller-tab-terminal.png" alt="Controller tab in the terminal version with the registers of the controller">
  <span class="circle" style="left: 34.01%; top: 14.59%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 25.1%; top: 50%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 80.45%; top: 20.61%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 82.67%; top: 26.62%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 87.13%; top: 39.48%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 74.5%; top: 40.98%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Main status**. The [main status register](#main-status-register) at `3F4h`. `0x80`: the controller is idle and waits for a command. |
| <span class="circle">2</span> | **Digital output**. The [digital output register](#digital-output-register-bits), the last value written to `3F2h`, with its bits. |
| <span class="circle">3</span> | **Selected drive**. Bits 1 and 0 of the digital output register. |
| <span class="circle">4</span> | **Command**. The low five bits of the last command byte. `06h` is Read Data. |
| <span class="circle">5</span> | **Unread result bytes**. The result bytes which wait at `3F5h`. The guest read all seven bytes of the last result. |
| <span class="circle">6</span> | **Connection**. The interrupt line and the DMA channel from the [settings](#configuration). |

</div>
</div>

The output register controls the motors, the drive selection, and the reset line. Its two lowest bits select the drive.
`2Dh` is `0010 1101` in binary, so the motor of **B:** runs, IRQ and DMA requests are enabled, the controller is not in
reset, and drive **B:** (`01`) is selected.

### Find the image sector

The position of a drive leads to a place in the image file. A 180 KiB diskette has 1 head and 9 sectors per track, and
sectors count from 1. The position of **B:** in the screenshot is cylinder 18, head 0, and sector 2:

```text
image sector = (18 × 1 + 0) × 9 + (2 − 1) = 163
byte offset  = 163 × 512 = 83,456
```

[Supported disk sizes](#supported-disk-sizes) has the formula for all diskettes.

## Boot PC DOS from floppy

The IBM PC/XT starts from drive **A:**, just like the original. These steps boot PC DOS 2.00 with the bundled GLaBIOS
ROM. Get the diskette image as described in
[Get the BIOS and system diskette]({{ site.baseurl }}/ibmpcxt/software#get-the-bios-and-system-diskette).

1. [Mount](#mount-a-diskette-image) `pcdos200.img` in **A:**. **Size** shows `180 KiB`.
2. Click **Reset emulation**, then **Run emulation**.
3. Watch the display. GLaBIOS shows its start-up screen with `FDD [ 4 ]` and then reads the boot sector from **A:**.
   The **Motor** lamp of **A:** is lit while the motor runs.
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
| 360 KiB | 40 | 2 | 9 | 720 | 368,640 |

An image is a plain file of sectors in cylinder, head, sector order, with no header. Cylinder `C` and head `H` count from 0,
and sector `R` counts from 1 on each track. The image sector of an address, counted from 0, is

`(C × heads + H) × sectors per track + (R − 1)`

and its byte offset is that number times 512. The file length must match the table exactly, because
emuStudio uses it to find the disk size.

To get a blank 360 KiB diskette for the guest to format, create a file of zeros. This command refuses to overwrite an
existing file:

```bash
python3 -c "open('blank.img', 'xb').truncate(368640)"
```

emuStudio never creates an image, so run the command before you mount the file. Mount it in **B:** with
**Write-protected** cleared, then run `FORMAT B:` in DOS. A formatted image still needs
boot code and system files to start DOS.

## Programming reference

This section is for programs that drive the controller directly instead of through BIOS `INT 13h`. It starts with the
boot read of the BIOS as a worked example, then lists the ports, registers, commands, and result bytes.

### Read the boot sector like the BIOS

GLaBIOS loads the boot sector of **A:** in six steps. The diagram shows the bytes it sends, and the list below
explains each step.

![Six numbered steps of the BIOS boot read: reset and specify, start the motor of drive A with 1Ch, recalibrate, program DMA channel 2 for 512 bytes at 0000:7C00h, send Read Data for cylinder 0, head 0, sector 1, and read seven result bytes after IRQ 6]({{ site.baseurl }}/assets/ibmpcxt/pc-floppy-controller.svg){: style="max-width: 556px; width: 100%; height: auto;" }

1. **Reset and specify.** With all motors off, write `08h`, then `0Ch` to `3F2h`. The controller leaves reset and raises IRQ 6. Send
   Sense Interrupt `08h` and read `C0h 00h`. Then send Specify `03h CFh 02h`. Bit 0 of `02h` is 0, so data moves by
   DMA.
2. **Start the motor.** `OUT 3F2h, 1Ch` turns on the motor of **A:**, enables IRQ and DMA, and selects **A:**.
3. **Recalibrate.** Send `07h 00h`. Drive **A:** returns to cylinder 0 and the controller raises IRQ 6. GLaBIOS sends
   Sense Interrupt `08h` once and reads `C1h 00h`. The reset in step 1 queued one result for each drive, and this is the
   second one. GLaBIOS accepts it, because it doesn't report a failed seek. Cylinder 0 needs no Seek. To get the result of
   Recalibrate itself, `20h 00h`, read all four reset results before you send it.
4. **Program DMA channel 2.** Write mode `46h` (single transfer, device to memory, channel 2) to `0Bh`, any byte to
   `0Ch` to clear the byte flip-flop, page `00h` to `81h`, address `00h 7Ch` to `04h`, and count `FFh 01h` (512 − 1)
   to `05h`. Then write `02h` to `0Ah` to unmask the channel. See [PC DMA]({{ site.baseurl }}/ibmpcxt/pc-dma).
5. **Read Data.** Send `E6h 00h 00h 00h 01h 02h 08h 2Ah FFh`. `E6h` is Read Data (`06h`) with the MT, MFM, and SK
   bits set. The parameters select unit 0, head 0, cylinder 0, head 0, sector 1, 512-byte sectors (`N` = 2), `EOT` = 8,
   gap length `2Ah`, and data length `FFh`. The controller loads image sectors 0–7, and DMA channel 2 moves the
   first 512 bytes to `0000:7C00h`.
6. **Read the result.** The terminal count of DMA channel 2 ends the command after sector 1, and the controller
   raises IRQ 6 with the main status register at `D0h`. Read seven bytes from `3F5h`: `00h 00h 00h 00h 00h 02h 02h`,
   that is `ST0`, `ST1`, `ST2`, `C`, `H`, `R`, `N`. `R` = 2 names the sector after the one transferred. The main
   status register returns to `80h`.

### Ports

The [motherboard]({{ site.baseurl }}/ibmpcxt/ibm-xt-board#io-ports-irqs-and-dma) forwards `3F0h`–`3F7h` to the
controller. Use 8-bit `IN AL, DX` and `OUT DX, AL`. Only three ports are active.

| Port | Register | Read | Write |
|:-----|:---------|:-----|:------|
| `3F2h` | Digital output register (DOR) | `FFh` | Drive select, reset, IRQ and DMA enable, and motors. |
| `3F4h` | Main status register (MSR) | Controller phase and transfer direction. | Ignored. |
| `3F5h` | Data | PIO read data or the next result byte. `FFh` when neither is available or DMA is active. | Command and parameter bytes, or PIO write data. Ignored during reset, a pending result, DMA, or a command that waits for a diskette. |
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

Writing bit 2 clear cancels a running DMA transfer or a command that waits for a diskette, clears command input and
queued results, sets cylinder, head, and sector of all drives to 0, and restores DMA mode. Setting bit 2 again queues four Sense Interrupt results,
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
| `10h` | DMA transfer, or a media command on an empty drive | Wait for the IRQ. Reset the controller if it doesn't come, see [Empty drives](#empty-drives). |
| `B0h` | PIO write | Write a data byte. |
| `F0h` | PIO read | Read a data byte. |
| `D0h` | Result phase | Read all result bytes. Command writes are ignored until then. |

Before each byte, poll `MSR & C0h`: wait for `80h` before a write and `C0h` before a read. Bit 5 tells PIO data from
result bytes. Limit the number of polls so that a failed transfer can't stall the program.

### Commands

The controller decodes the low five bits of the first byte. Bit 7 is **MT** (multi-track), bit 6 **MFM**, and bit 5
**SK** (skip deleted data). `HU` holds the head in bit 2 and the unit in bits 1–0. `C`, `H`, `R`, and `N` are
cylinder, head, sector ID, and sector size code. Every sector of an image has `N` = 2 (512 bytes).

| Opcode | Command | Bytes after the opcode | Result |
|:-------|:--------|:-----------------------|:-------|
| `02h` | Read Track | `HU C H R N EOT GPL DTL` | Reads the data of `EOT` sectors in track order, starting with sector 1 after the index hole. Seven result bytes. |
| `03h` | Specify | `SRT/HUT HLT/ND` | No result. Bit 0 of the last byte selects PIO (1) or DMA (0). The timing fields have no effect. |
| `04h` | Sense Drive Status | `HU` | One byte, `ST3`. |
| `05h`, `09h` | Write Data, Write Deleted Data | `HU C H R N EOT GPL DTL` | Both write sector data. Seven result bytes. |
| `06h` | Read Data | `HU C H R N EOT GPL DTL` | Reads sector data. Seven result bytes. |
| `0Ch` | Read Deleted Data | `HU C H R N EOT GPL DTL` | Finds only normal sectors, see [Read deleted data](#read-deleted-data). Seven result bytes. |
| `07h` | Recalibrate | `HU` | Sets the cylinder to 0 and raises the IRQ. Read the status with Sense Interrupt. |
| `08h` | Sense Interrupt | None | The oldest queued `ST0 PCN` pair, or a single `80h` when none is queued. |
| `0Ah` | Read ID | `HU` | Seven result bytes with the ID of the next sector under the head. After a recalibrate it is sector 1, then 2, and so on. |
| `0Dh` | Format Track | `HU N SC GPL D` | Takes `SC` four-byte `C H R N` IDs in the data phase and fills each sector with byte `D`. Seven result bytes. |
| `0Fh` | Seek | `HU NCN` | Sets the cylinder to `NCN` and raises the IRQ. Read the status with Sense Interrupt. |
| `10h` | Version | None | `80h`. The original uPD765 has no Version command. |
| `11h`, `19h`, `1Dh` | Scan Equal, Scan Low or Equal, Scan High or Equal | Eight parameter bytes | `80h`. |
| Other | Not supported | None | `80h`. |

Format Track writes its IDs in order. An invalid ID stops the command, and the sectors before it stay filled. The
uPD765 increments `R` after each sector, so the result `R` is the `R` of the last ID plus 1.

### Sector search and sequencing

A data command reads or writes sectors one after another, as the uPD765 does. It works in three steps:

1. **Select the head.** Bit 2 of `HU` selects the head. The `H` byte doesn't move the head, it only takes part in the
   ID comparison.
2. **Find the sector.** The controller searches the track at the present cylinder of the drive for the ID `C H R N`.
   Each sector of an image has the ID of its own position: the present cylinder, the selected head, `R` from 1 to the
   number of sectors per track, and `N` = 2.
3. **Move to the next sector.** After each sector, the controller increments `R`. After sector `EOT` it ends the
   command, or with MT set on head 0 it continues with sector 1 on head 1.

`EOT` can be above the last sector of the track, and `R` can start above `EOT`. In both cases the controller reads on
until the next `R` isn't on the track and then ends with No data.

The command also ends at terminal count, which the DMA channel signals with its last byte. The controller ends the
command after the sector in progress, with a normal result. PIO has no terminal count, so a PIO command always runs
to `EOT`.

### Read a whole track

Read Track starts at the index hole and returns the data of each sector in track order, from sector 1 on. After the
last sector it continues with sector 1 again. The command ends at terminal count, or after `EOT` sectors with End of
cylinder. The index hole doesn't end it, so an `EOT` above the number of sectors per track reads the track more than
once. `EOT` = 0 reads 256 sectors. `R` doesn't change, MT and SK are ignored, and
`N` sets the bytes taken from each sector: 128 for `N` = 0, 256 for `N` = 1, and 512 otherwise. A real uPD765 reads
on past the data field for `N` above 2.

The controller compares the ID of each sector with `C H R N`. If none matches, it sets No data, but it still
transfers the data.

### Read deleted data

A raw image has no place for the deleted-data address mark, so every sector is a normal sector, and Write Deleted
Data writes normal sectors. Read Deleted Data handles normal sectors as the uPD765 does, depending on the SK bit:

- **SK = 0.** The controller transfers the first sector, sets Control mark (`ST2` = `40h`), and ends the command.
  `R` stays at that sector.
- **SK = 1.** The controller skips every sector up to `EOT` without transferring data and ends with Control mark and
  End of cylinder.

### Result and status bytes

Data commands, Read ID, and Format Track return seven bytes, `ST0 ST1 ST2 C H R N`, and raise the IRQ when DOR bit 3
is set. Seek, Recalibrate, and reset queue their status for Sense Interrupt instead.

After a data command, `C`, `H`, and `R` name the sector after the last one transferred, as in Table 2 of the data
sheet. A failed search leaves them at the sector the controller looked for. The table assumes that `H` equals the
selected head:

| How the command ends | `C` | `H` | `R` | `ST0` and `ST1` |
|:---------------------|:----|:----|:----|:----------------|
| Terminal count before sector `EOT` | `C` | `H` | `R` + 1 | Normal end |
| Terminal count in sector `EOT`, MT clear | `C` + 1 | `H` | 1 | Normal end |
| Terminal count in sector `EOT` of head 0, MT set | `C` | 1 | 1 | Normal end |
| Terminal count in sector `EOT` of head 1, MT set | `C` + 1 | 0 | 1 | Normal end |
| Sector `EOT` done without terminal count, MT clear | `C` | `H` | `EOT` | `40h`, End of cylinder `80h` |
| Sector `EOT` of head 1 done without terminal count, MT set | `C` | 0 | 1 | `44h`, End of cylinder `80h` |

The status bytes report these conditions:

| Register | Bits | Meaning |
|:---------|:-----|:--------|
| `ST0` | 7–6 | Interrupt code. `00` = normal end, `01` = error, `10` = invalid command or nothing queued, `11` = reset. |
| `ST0` | 5 | Seek end. Set after Seek and Recalibrate. |
| `ST0` | 4 | Equipment check on hardware. Always 0 here. |
| `ST0` | 3 | Not ready. Always 0, because the adapter ties the READY input of the uPD765 high. |
| `ST0` | 2, 1–0 | Head and unit. The head is 1 after a multi-track command moved to head 1. |
| `ST1` | 7 | End of cylinder. The command transferred sector `EOT`, or Read Track `EOT` sectors, without terminal count. |
| `ST1` | 5 | Data error. Here it reports a host file I/O error. |
| `ST1` | 4 | Overrun. Here it reports a refused DMA transfer or missing Format Track IDs. |
| `ST1` | 2 | No data. The sector wasn't found, the image changed during the command, or a format ID doesn't fit the image. |
| `ST1` | 1 | Not writable. The image is write-protected. |
| `ST1` | 0 | Missing address mark. The track has no sectors: a cylinder above 39, or head 1 of a single-sided diskette. Comes with No data. |
| `ST1` | 6, 3 | Not used. Always 0. |
| `ST2` | 6 | Control mark. Read Deleted Data found a normal sector. |
| `ST2` | 4 | Wrong cylinder. `C` differs from the cylinder of the track. Comes with No data. |
| `ST2` | 7, 5, 3–0 | Always 0 here. On hardware they report data field and scan errors. |
| `ST3` | 7 | Drive fault on hardware. Always 0 here. |
| `ST3` | 6, 5, 4, 3 | Write-protected, ready, track 0, and double-sided. Ready is always 1. Write-protected and double-sided need a mounted image. |
| `ST3` | 2, 1–0 | Head and unit from the command. |

A Seek outside the disk still ends normally. The next data command then fails with Missing address mark and No data
(`ST1` = `05h`).

### Empty drives

The IBM adapter ties the READY input of the uPD765 high, so the controller can't tell that a drive is empty. A Read,
Write, Read Track, Read ID, or Format Track command for an empty drive waits for a sector that never passes under
the head:

1. The main status register stays at `10h`. No result comes, and the controller raises no IRQ.
2. The program times out and resets the controller with DOR bit 2. BIOS `INT 13h` does this after about two seconds.
3. The reset ends the command. Mount an image before you send the command again. Mounting an image while the command
   waits doesn't resume it.

Sense Drive Status still answers for an empty drive, with Ready set.

### Programming considerations

| Task | What to do |
|:-----|:-----------|
| Read or write from DOS programs | Use BIOS `INT 13h`. The BIOS handles DMA, retries, and status bytes. |
| Transfer by DMA | Send Specify with `ND` = 0 and set DOR bit 3. Program the [8237A]({{ site.baseurl }}/ibmpcxt/pc-dma) with mode device to memory for reads, or memory to device for writes and formats. Set the byte count minus one and unmask the channel before the command. Keep the buffer inside one 64 KiB DMA page. |
| Wait for DMA | A transfer waits while the channel is masked. If the main status register stays at `10h`, check the DMA setup and whether the drive has a diskette. A terminal count can end a write inside a sector. The controller then fills the rest of that sector with zeros. |
| Transfer by PIO | Send Specify with `ND` = 1 and poll the main status register for each byte. With DOR bit 3 set, the controller also raises the IRQ for each byte. PIO has no terminal count, so set `EOT` to the last sector you want to move. A PIO command that reaches `EOT` ends with End of cylinder, which is its normal end. |
| Handle the IRQ | Read the result bytes, or send Sense Interrupt after Seek, Recalibrate, and reset. Send EOI to the [8259A PIC]({{ site.baseurl }}/ibmpcxt/pc-pic) before the handler returns. |

### Read the first sector using PIO

This example reads cylinder 0, head 0, sector 1 of **A:** without DMA or interrupts. All values are hexadecimal.

1. Write `00`, then `14` to `3F2`. The controller resets and starts with **A:** selected, its motor on, and IRQ and DMA
   disabled.
2. Send `08` four times and read two bytes each time. Expect `C0 00`, `C1 00`, `C2 00`, and `C3 00`.
3. Send Specify `03 DF 03` to select PIO. Next, send Read Data `46 00 00 00 01 02 01 2A FF`, which sets `EOT` = 1.
4. The main status register shows `F0`. Read 512 bytes from `3F5`. The main status register changes to `D0`.
5. Read the seven result bytes `40 80 00 00 00 01 02`. `40` and `80` report End of cylinder, the normal end of a PIO
   read, and `R` stays at `EOT`. The main status register returns to `80`, and the sector is in your buffer.

## Configuration

The settings hold the diskettes for the start of the computer, the interrupt line, and the DMA channel. To change them,
choose **Emulation → Settings...** and select **PC floppy drives**. The changes take effect when you open the computer
next time. To change a diskette at once, [mount it in the window](#mount-a-diskette-image) instead.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 724px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-floppy-settings.png" alt="Settings dialog with PC floppy drives selected. Drive A has the image ibm-pc-xt/pcdos200.img and drive B ibm-pc-xt/pcdos200-companion.img. Drives C and D have no image. All four drives are write-protected. The interrupt request line is 6 and the DMA channel is 2.">
  <span class="circle" style="left: 21.57%; top: 31.95%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 60.59%; top: 17.22%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 55.69%; top: 23.43%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 49.61%; top: 66.89%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 43.81%; top: 72.19%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 89.46%; top: 96.52%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Plugin**. Select **PC floppy drives** under **Devices**. |
| <span class="circle">2</span> | **Disk image of drive A mounted at start**. Type the path or click **Browse...**. An empty field means no diskette. Drives **B** to **D** have the same field. |
| <span class="circle">3</span> | **Drive A is write-protected**. Clear it if the guest must write to the diskette. Drives **B** to **D** have the same option. |
| <span class="circle">4</span> | **Interrupt request line**. Line of the [8259A PIC]({{ site.baseurl }}/ibmpcxt/pc-pic). The BIOS and DOS expect 6. |
| <span class="circle">5</span> | **DMA channel**. Channel of the [8237A DMA]({{ site.baseurl }}/ibmpcxt/pc-dma) controller. The BIOS and DOS expect 2. |
| <span class="circle">6</span> | **Save**. Store the settings of all plugins. **Cancel** discards the changes. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#change-settings-in-a-terminal), choose
**Settings** on the main screen and select **PC floppy drives** in the list.

<figure class="guide-screenshot" style="--screenshot-width: 831px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-floppy-settings-terminal.png" alt="Settings dialog in the terminal version with PC floppy drives selected and its settings on the right side">
  <span class="circle" style="left: 20.6%; top: 21.73%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 63%; top: 16.88%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 60.83%; top: 25.77%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 25.09%; top: 76.66%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 41.34%; top: 81.51%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 80.32%; top: 88.78%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **PC floppy drives** under **Devices**. |
| <span class="circle">2</span> | **Disk image of drive A mounted at start**. Type the path or choose **Browse…**. An empty field means no diskette. Drives **B** to **D** have the same field. |
| <span class="circle">3</span> | **Drive A is write-protected**. Clear it if the guest must write to the diskette. Drives **B** to **D** have the same option. |
| <span class="circle">4</span> | **Interrupt request line**. Line of the [8259A PIC]({{ site.baseurl }}/ibmpcxt/pc-pic). The BIOS and DOS expect 6. |
| <span class="circle">5</span> | **DMA channel**. Channel of the [8237A DMA]({{ site.baseurl }}/ibmpcxt/pc-dma) controller. The BIOS and DOS expect 2. |
| <span class="circle">6</span> | **Save**. Store the settings of all plugins. **Cancel** discards the changes. |

</div>
</div>

Change the interrupt line or the DMA channel only for software that uses other lines.

{: .note }
> If an image is missing or has a wrong size, the computer still opens. An error dialog names the setting, for example
> `image_a`, and the drive stays empty. In automation, the run fails instead.

<span id="configuration-file"></span>

### Edit the configuration file

The same settings are in the `settings` table of the `pc-floppy` device in `config/IBMPCXT5160.toml`. Close the computer
before you edit the file. This example starts with a protected system diskette in **A:** and a writable diskette in **B:**:

```toml
settings = { image_a = "ibm-pc-xt/pcdos200.img", image_b = "ibm-pc-xt/work.img", read_only_b = false }
```

| Setting | Type | Default | Valid values | Description |
|:--------|:-----|:--------|:-------------|:------------|
| `image_a`, `image_b`, `image_c`, `image_d` | `string` | None | Path to a raw image of a [supported size](#supported-disk-sizes) | Diskette in the drive when the computer opens. |
| `read_only_a`, `read_only_b`, `read_only_c`, `read_only_d` | `boolean` | `true` | `true`, `false` | Write protection of the drive. With `false`, the guest can write to the image. |
| `irq` | `integer` | `6` | `0`–`7` | Interrupt request line. |
| `dma_channel` | `integer` | `2` | `0`–`3` | DMA channel. |

If the file has a `[DEVICE.settings]` table for this device instead of the `settings = { }` line, put each setting on its own
line in that table. A relative path starts in the `media/` directory of the emuStudio installation.

In automation, set the same names with `--set`, for example
`--set 'device:pc-floppy.image_a="ibm-pc-xt/pcdos200.img"'`. See
[IBM PC/XT automation]({{ site.baseurl }}/ibmpcxt/automation).

[ibm-adapter]: https://old.vgamuseum.info/images/stories/doc/ibm/ibm5160techref.pdf#page=161
[nec-datasheet]: https://www.cpcwiki.eu/imgs/f/f3/UPD765_Datasheet_OCRed.pdf#page=9
[floppy-photo]: https://commons.wikimedia.org/wiki/File:IBM_PC_XT_Floppy_Controller_Assy.jpg
[floppy-photo-license]: https://creativecommons.org/licenses/by-sa/4.0/
