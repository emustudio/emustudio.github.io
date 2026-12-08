---
layout: default
title: Device "ibm-xt-board"
description: "IBM PC/XT motherboard settings, BIOS and memory map, SW1 equipment switches, PPI flags, and keyboard programming."
nav_order: 6
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/ibm-xt-board
---

{% include analytics.html category="IBMPCXT" %}

# IBM PC/XT motherboard

The `ibm-xt-board` plugin gives the 8088 its memory map and I/O bus. It loads the system BIOS, routes port
accesses, and connects the timer, DMA controller, and XT keyboard to the rest of the virtual computer.

![IBM 5160 motherboard with eight expansion slots on the left and the blue eight-position SW1 switch bank above them]({{ site.baseurl }}/assets/ibmpcxt/ibm-xt-board-photo.jpg){: style="max-width: 640px; width: 100%; height: auto;" }

*IBM 5160 64–256 KiB system board. The blue switch block just above and to the right of the expansion slots is
SW1. Photo by [Mister rf][board-photo]{:target="_blank"}, resized by Wikimedia Commons.
[CC BY-SA 4.0][board-photo-license]{:target="_blank"}.*

## Original manuals

- [IBM Personal Computer XT Technical Reference (April 1983, PDF)][ibm-manual]{:target="_blank"}
- [System-board block diagram (PDF)][ibm-block]{:target="_blank"}
- [Board layout and SW1 location (PDF)][ibm-layout]{:target="_blank"}
- [XT keyboard interface (PDF)][ibm-keyboard]{:target="_blank"}
- [IBM 5155 and 5160 Technical Reference (March 1986, PDF)][ibm-ppi]{:target="_blank"}

<span id="inspect-motherboard-status"></span>

## IBM PC/XT motherboard Window

Click **Show device…** to see the loaded BIOS path or **No BIOS loaded**, the configured conventional memory, and
keyboard **IRQ 1**. To type, [focus the monitor]({{ site.baseurl }}/ibmpcxt/pc-video#open-the-monitor-and-use-the-keyboard).

<figure class="guide-screenshot" style="--screenshot-width: 520px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/ibm-xt-board-status.png" alt="Motherboard status showing the loaded BIOS, 640 KiB of conventional memory, and keyboard IRQ 1">
  <span class="circle" style="left: 16%; top: 24%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 35%; top: 54%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 28%; top: 69%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 90%; top: 84%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **System BIOS**. Check which firmware ROM is loaded. |
| <span class="circle">2</span> | **Conventional memory**. Read the amount of RAM available to programs. |
| <span class="circle">3</span> | **XT keyboard**. Check the keyboard interrupt line. |
| <span class="circle">4</span> | **Close**. Return to the emulator. |

## How the motherboard works

[![IBM 5160 wiring showing the shared system buses, 8255A, keyboard, speaker, expansion cards, and external devices]({{ site.baseurl }}/assets/ibmpcxt/ibm-xt-board-bus.svg)]({{ site.baseurl }}/assets/ibmpcxt/ibm-xt-board-bus.svg)

The IBM 5160 has eight 62-contact expansion slots. A card in slot J8 must assert **Card Selected** when addressed.

## Memory and ROM map

The board uses a 1 MiB Byte-Mem backing store for writable memory. The bundled CPU starts at
`FFFF:0000`, physical `FFFF0h`.
The BIOS begins POST there and, when available, can discover the Xebec option ROM before it boots a disk.

| Physical range | Access | Use |
|:---------------|:-------|:----|
| `00000h` to the configured RAM limit | Read/write | Conventional RAM. The last byte is at `9FFFFh` with 640 KiB. The interrupt vector table starts at `00000h`, and the BIOS data area starts at `00400h`. |
| `B0000h`–`B0FFFh` | Read/write with MDA | 4 KiB of monochrome display RAM. |
| `B8000h`–`BBFFFh` | Read/write with CGA | 16 KiB of color/graphics display RAM. |
| `C8000h`–`C8000h + ROM size − 1` | Read-only when installed | Xebec fixed-disk option ROM. The plugin maps the complete image. |
| System ROM start–`FFFFFh` | Read-only | System firmware, aligned to the top of memory. |
| All other addresses | Read `FFh`, writes ignored | Unmapped space, including the inactive video window. |

| System ROM size | First physical address | Offset of the reset instruction in the file |
|----------------:|:-----------------------|:--------------------------------------------|
| 8 KiB | `FE000h` | `1FF0h` |
| 16 KiB | `FC000h` | `3FF0h` |
| 32 KiB | `F8000h` | `7FF0h` |
| 40 KiB | `F6000h` | `9FF0h` |
| 64 KiB | `F0000h` | `FFF0h` |

For split dumps, form one raw image in ascending address order. For example, place 32 KiB of BASIC before the
8 KiB BIOS to map BASIC at `F6000h` and BIOS at `FE000h`. The loader accepts sizes, so check that your image
contains valid reset code at the listed offset.

The Xebec ROM accepts 512-byte multiples from 512 bytes through 32 KiB. It starts with `55h AAh`.
Byte 2 declares its size in 512-byte units. The sum of the declared bytes modulo 256 must be zero.
An installed ROM enables the adapter's ports. Configuring a fixed-disk image without its ROM prevents startup.
Booting from the adapter requires a bootable disk image.

## I/O ports, IRQs, and DMA

The board routes only the ports below. Unmapped reads return `FFh` and writes are ignored. The 8088 has an
8-bit external data bus. Use byte I/O for registers. Word I/O accesses the low byte at the given port and
the high byte at the next port.

| Ports | Device | Connection |
|:------|:-------|:-----------|
| `00h`–`0Fh` | [8237A DMA]({{ site.baseurl }}/ibmpcxt/pc-dma) | DMA registers. Channel 0 services memory-refresh requests. |
| `20h`–`21h` | [8259A PIC]({{ site.baseurl }}/ibmpcxt/pc-pic) | Command and data. The PIC supplies the vector when the CPU acknowledges an interrupt. |
| `40h`–`43h` | [8253 PIT]({{ site.baseurl }}/ibmpcxt/pc-pit) | Channels 0, 1, 2 and control. Channel 0 raises IRQ 0. Channel 1 requests DMA refresh. Channel 2 drives the speaker path. |
| `60h`–`63h` | 8255 PPI | Keyboard, SW1, speaker controls, and mode. See the [PPI registers](#8255-ppi-registers). |
| `81h`, `82h`, `83h`, `87h` | DMA page registers | Write the high address nibble for channels 2, 3, 1, and 0, respectively. All reads in `80h`–`87h` return `FFh`. Other writes in that range are ignored. |
| `A0h`–`AFh` | NMI enable | Write bit 7 to enable NMI. Reset masks NMI and clears both error latches. |
| `320h`–`323h` | [Xebec fixed disk]({{ site.baseurl }}/ibmpcxt/pc-disk) | Active with a valid option ROM. Default IRQ 5, DMA 3. |
| `3B0h`–`3BFh` | [MDA]({{ site.baseurl }}/ibmpcxt/pc-video) | Decoded when MDA is selected. |
| `3D0h`–`3DFh` | [CGA]({{ site.baseurl }}/ibmpcxt/pc-video) | Decoded when CGA is selected. |
| `3F0h`–`3F7h` | [uPD765 floppy]({{ site.baseurl }}/ibmpcxt/pc-floppy) | Default IRQ 6, DMA 2. |

The PIT advances once per four CPU clocks, or 1.19325 MHz at the preset frequency. DMA can take a bus cycle
when the bus is unlocked. Devices advance during DMA cycles too. Form a DMA address as
`(page & 0Fh) << 16 | offset` and keep each transfer inside its 64 KiB page. The 16-bit offset wraps within
that page. Disk IRQ and DMA settings live in the disk plugins. At the defaults, DMA channel 1 and IRQs 2–4
and 7 have no device attached. The board does not insert READY wait states.

The motherboard latches reported RAM parity and I/O channel errors. A pending error raises NMI when the
global mask permits it. The bundled memory and peripherals do not generate these faults during normal
operation. Plugins and test devices can report them through `XtCheckContext`.

## SW1 equipment switches

On a physical 5160 board, **ON** reads as 0 and **OFF** reads as 1. The emulator generates these bits
from the preset and exposes them through the PPI. There is no separate SW1 setting.
The physical RAM switches report on-board memory. Expansion cards can add conventional RAM.

| Byte bit | Physical switch | IBM logical values | emuStudio |
|:---------|:----------------|:-------------------|:----------|
| 0 | SW1‑1 | 0 = loop on POST, 1 = normal boot | 1 |
| 1 | SW1‑2 | 0 = no 8087, 1 = 8087 installed | 0 |
| 3–2 | SW1‑4, SW1‑3 | On-board RAM for `00`, `01`, `10`, `11` respectively. Early board: 64, 128, 192, 256 KiB. Later board: 256, 512, 576, 640 KiB. | The configured size determines these bits. With 320–448 KiB, the switches report 256 KiB on-board. The rest is expansion memory. |
| 5–4 | SW1‑6, SW1‑5 | `00` = reserved in IBM's tables, `01` = CGA 40×25, `10` = CGA 80×25, `11` = MDA 80×25 | `10` for CGA or `11` for MDA. |
| 7–6 | SW1‑8, SW1‑7 | `00` = 1, `01` = 2, `10` = 3, `11` = 4 diskette drives | `11`. A: through D: are reported even when empty. |

| Adapter | Low nibble (SW1‑1–4) | High nibble (SW1‑5–8) | Full byte | Equivalent ON positions |
|:--------|:-------------------:|:--------------------:|:---------:|:------------------------|
| CGA | `Dh` | `Eh` | `EDh` | SW1‑2 and SW1‑5 |
| MDA | `Dh` | `Fh` | `FDh` | SW1‑2 |

For code that also runs on IBM hardware, select each nibble with bit 3 of port `61h` and mask port
`62h` with `0Fh`. Preserve the other `61h` bits and restore the original byte.

```asm
; Run with exclusive access to port 61h. Returns SW1 in AL.
; Uses BL, BH and CL.
in  al, 61h
mov bl, al
and al, 0F7h
out 61h, al
in  al, 62h
and al, 0Fh
mov bh, al
mov al, bl
or  al, 08h
out 61h, al
in  al, 62h
and al, 0Fh
mov cl, 4
shl al, cl
or  bh, al
mov al, bl
out 61h, al
mov al, bh
```

## 8255 PPI registers

At reset, port A's latch and port B are zero, and the control word is `99h` (mode 0, A and C input, B output).

| Port | Read | Write |
|:-----|:-----|:------|
| `60h` · A | The output latch when control bit 4 is 0. Otherwise, keyboard data if B7 is 0 or the full SW1 byte if B7 is 1. | Save the byte in A's output latch. |
| `61h` · B | Last written control byte. | Set all B bits and update the keyboard and timer gate. |
| `62h` · C | SW1 nibble and timer output, below. | Ignored. |
| `63h` · Control | `FFh`. | Store the mode word if bit 7 is 1. Bit-set/reset commands (bit 7 clear) are ignored. |

The full SW1 read from `60h` is an emuStudio behavior. IBM documents the alternate port A inputs as diagnostic
outputs. For portable code, use the two-nibble read via port `62h`.

### Port 61h bits

| Bit | Mask | Function |
|----:|:-----|:---------|
| 0 | `01h` | PIT channel 2 gate. 0 closes the gate, 1 opens it. The timer mode determines how the gate affects counting. |
| 1 | `02h` | Speaker data. 1 passes timer 2 output to the speaker path, 0 mutes it. |
| 2 | `04h` | Spare. Stored and read back. |
| 3 | `08h` | SW1 bank at `62h`. 0 selects switches 1–4, 1 selects switches 5–8. |
| 4 | `10h` | 1 inhibits RAM parity checks and clears the error latch. |
| 5 | `20h` | 1 inhibits I/O channel checks and clears the error latch. |
| 6 | `40h` | Keyboard clock. 0 holds it low, 1 releases it. A long low hold followed by release requests the keyboard self-test. |
| 7 | `80h` | 1 clears the keyboard latch and inhibits new bytes. 0 lets the keyboard deliver data when its clock is released. |

### Port 62h bits

| Bits | emuStudio readback | IBM 5160 |
|:-----|:-------------------|:---------|
| 3–0 | SW1 bank selected by port `61h` bit 3 | Same bank select. |
| 4 | PIT 2 OUT if port `61h` bit 1 is 0, otherwise 0 | Spare. |
| 5 | PIT 2 OUT if port `61h` bit 1 is 1, otherwise 0 | PIT 2 OUT. |
| 6 | Latched I/O channel check | I/O channel check. |
| 7 | Latched RAM parity error | RAM parity check. |

### Port 63h control word

| Bits | 8255 mode-set meaning | emuStudio effect |
|:-----|:----------------------|:-----------------|
| 7 | 1 = mode set, 0 = bit set/reset | Accept mode-set writes. |
| 6–5 | Group A mode, `00` = 0, `01` = 1, `1x` = 2 | Stored. |
| 4 | Port A direction, 0 = output, 1 = input | Selects the latch or input for reads from `60h`. |
| 3 | Port C upper direction, 0 = output, 1 = input | Stored. |
| 2 | Group B mode, 0 = 0, 1 = 1 | Stored. |
| 1 | Port B direction, 0 = output, 1 = input | Stored. |
| 0 | Port C lower direction, 0 = output, 1 = input | Stored. |

Use mode 0 for normal XT code. The PPI stores mode settings and implements the port A direction bit.

## XT keyboard

The physical 5160 uses a 5-pin DIN connector for its XT keyboard.

![XT keyboard schematic showing scan codes entering a latch, IRQ 1 through the PIC, and the guest reading port 60h, pulsing port 61h bit 7, and sending EOI]({{ site.baseurl }}/assets/ibmpcxt/ibm-xt-board-keyboard.svg){: style="max-width: 460px; width: 100%; height: auto;" }

| Event | Emulator behavior |
|:------|:------------------|
| Focused host key | Queues a set‑1 make byte. Release queues the same code with bit 7 set. Host key repeat may send multiple make bytes. Losing focus releases held keys. |
| Queue full | The host queue holds 64 pending bytes, plus the separate latch. New host bytes are dropped when the queue is full. |
| Clock released and latch empty | Delivers the next byte and raises IRQ 1. Reading `60h` leaves the latch intact. |
| Hold clock low for at least 6 emulated ms, then release | Clears the latch. After about 2 emulated ms with the clock released, the self-test byte `AAh` goes ahead of pending keys. |
| Input delay expires | The next scan code from the keyboard input file can enter an empty latch after pending host bytes. The script sends scan codes at least 20 emulated ms apart and restarts on reset. |

The monitor maps the following host keys. Ranges list consecutive make codes in the order shown.

| Host keys | Make codes (hex) |
|:----------|:-----------------|
| Esc, Backspace, Tab, Enter, Space | `01`, `0E`, `0F`, `1C`, `39` |
| `1234567890`, minus, equals | `02`–`0D` |
| `QWERTYUIOP`, left bracket, right bracket | `10`–`1B` |
| `ASDFGHJKL`, semicolon, apostrophe | `1E`–`28` |
| Backtick, backslash | `29`, `2B` |
| `ZXCVBNM`, comma, period, slash | `2C`–`35` |
| Left Shift, right Shift, Ctrl, Alt or AltGr, Caps Lock | `2A`, `36`, `1D`, `38`, `3A` |
| F1–F10, Num Lock, Scroll Lock | `3B`–`44`, `45`, `46` |
| Keypad 0–9, in digit order | `52 4F 50 51 4B 4C 4D 47 48 49` |
| Home, ↑, Page Up, ←, →, End, ↓, Page Down, Insert, Delete | `47 48 49 4B 4D 4F 50 51 52 53` |
| Keypad multiply or Print Screen, subtract, add, decimal | `37`, `4A`, `4E`, `53` |

Unmapped host keys stay with the host. For a minimal replay file, Enter is `1C 9C` (press, release).
See [send keystrokes in automation]({{ site.baseurl }}/ibmpcxt/automation#send-keystrokes) for the command.

## Programming considerations

| When writing… | Do this |
|:--------------|:--------|
| A DOS or BIOS application | Use `INT 11h` for the BIOS equipment word, `INT 16h` for keyboard input, and `INT 13h` for disks. The equipment word has its own layout. |
| A bare-metal IRQ 1 handler | Set port A to input and release the keyboard clock. Read `60h`, pulse port `61h` bit 7 high then low, and send the PIC a nonspecific EOI by writing `20h` to port `20h`. With PIC base `08h`, IRQ 1 uses vector `09h`. Install the handler before enabling interrupts. |
| An update to port `61h` | Read, modify only the required bits, and write back. Coordinate with any IRQ handler that also writes the port. Deselecting the keyboard with bit 7 clears the current byte. |
| A speaker tone | Program PIT channel 2 through `43h`/`42h`, then set bits 0 and 1 of `61h`. Clear them to silence it. Preserve all other port bits. |
| A ROM or boot sector | Put valid reset code at physical `FFFF0h` for a ROM. Boot sectors use the BIOS bootstrap path. [Run from the editor or boot from a diskette]({{ site.baseurl }}/ibmpcxt/software#assemble-and-run-your-own-program). |

## Configuration

<span id="set-the-system-bios"></span>

On the **Emulator** tab, select **IBM PC/XT motherboard**, then **Show settings…**. Save the settings and
**Reset** the virtual computer to apply them. [Get a compatible BIOS]({{ site.baseurl }}/ibmpcxt/software#get-the-bios-and-system-diskette).

<figure class="guide-screenshot" style="--screenshot-width: 650px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/ibm-xt-board-settings.png" alt="Motherboard settings with fields for the system BIOS ROM, keyboard input file, and keyboard delay">
  <span class="circle" style="left: 22%; top: 14%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 22%; top: 31%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 38%; top: 49%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 89%; top: 85%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **System BIOS ROM**. Select the firmware image. |
| <span class="circle">2</span> | **Keyboard input file**. Choose a scripted input file if the run needs one. |
| <span class="circle">3</span> | **Keyboard delay**. Set the time before scripted input begins. |
| <span class="circle">4</span> | **Save**. Save the settings and apply them as described below. |

| Setting | TOML key under `[DEVICE.settings]` | Default | What it controls |
|:--------|:-----------------------------------|:--------|:-----------------|
| **System BIOS ROM** | `firmwareFileName` | `"xt-bios.bin"` | Path to one raw 8, 16, 32, 40, or 64 KiB system ROM. **Browse…** filters for `.bin` and `.rom`. |
| **Conventional RAM** | `conventionalRamKiB` | `640` | Installed conventional memory in KiB. Choose 64–640 in 64 KiB steps. |
| **Input file name** | `inputFileName` | Empty | Optional [ASCII keyboard input file]({{ site.baseurl }}/ibmpcxt/automation#send-keystrokes). **Browse…** filters for `.txt`. |
| **Input delay** | `inputDelayMillis` | `2500` | Emulated milliseconds from reset before typing starts. Range `0`–`2147483647`. Spinner step `100` ms. |

- Relative paths start at emuStudio's working directory. **Save** validates the ROM size, the keyboard input file, and the delay. **Cancel** discards edits.
- To reload different ROM bytes at the **same path**, reopen the virtual computer. Reset reloads the system ROM when its configured path changes to an existing file, and reloads the keyboard script each time.
- If the BIOS file is missing at startup, the GUI opens with an idle reset vector so you can set a ROM. Headless initialization fails. A blank BIOS setting or unsupported size is a configuration error.
- Set the fixed-disk ROM in [PC Hard Disk settings]({{ site.baseurl }}/ibmpcxt/pc-disk#configure-the-option-rom-and-cpu-connection). Reopen the virtual computer after changing the option ROM or the [display adapter]({{ site.baseurl }}/ibmpcxt/pc-video#switch-the-adapter-to-mda).

[ibm-manual]: https://minuszerodegrees.net/manuals/IBM_5160_Technical_Reference_APR83.pdf
[ibm-block]: https://old.vgamuseum.info/images/stories/doc/ibm/ibm5160techref.pdf#page=17
[ibm-layout]: https://old.vgamuseum.info/images/stories/doc/ibm/ibm5160techref.pdf#page=23
[ibm-ppi]: https://www.minuszerodegrees.net/manuals/IBM/IBM_5155_5160_Technical_Reference_6280089_MAR86.pdf#page=50
[ibm-keyboard]: https://minuszerodegrees.net/manuals/IBM_5160_Technical_Reference_APR83.pdf#page=79
[board-photo]: https://commons.wikimedia.org/wiki/File:IBM_XT_5160_motherboard.jpg
[board-photo-license]: https://creativecommons.org/licenses/by-sa/4.0/
