---
layout: default
title: Device "ibm-xt-board"
description: "IBM PC/XT motherboard: status window, 8255A registers, SW1 switches, keyboard input files, memory and I/O map, and settings."
nav_order: 6
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/ibm-xt-board
---

{% include analytics.html category="IBMPCXT" %}

# IBM PC/XT motherboard

The `ibm-xt-board` plugin is the IBM 5160 system board of the virtual computer. It holds the system BIOS ROM and up
to 640 KiB of conventional RAM, decodes every memory and I/O address that the 8088 drives, and contains the chips
that the BIOS programs during POST: the 8237A DMA controller, the 8259A interrupt controller, the 8253 timer, and
the 8255A peripheral interface with the XT keyboard and the SW1 switches.

![IBM 5160 motherboard with eight expansion slots on the left and the blue eight-position SW1 switch bank above them]({{ site.baseurl }}/assets/ibmpcxt/ibm-xt-board-photo.jpg){: style="max-width: 640px; width: 100%; height: auto;" }

*IBM 5160 64–256 KiB system board. The blue switch block just above and to the right of the expansion slots is
SW1. Photo by [Mister rf][board-photo]{:target="_blank"}, resized by Wikimedia Commons.
[CC BY-SA 4.0][board-photo-license]{:target="_blank"}.*

Compared with a real 5160 board, the plugin:

- **Sets SW1 for you.** The switch byte follows the display adapter, the 8087 setting, and the RAM size.
- **Puts all conventional RAM on the board.** Choose 64–640 KiB without a memory expansion card.
- **Types text after reset.** A keyboard input file sends scan codes to the BIOS for demos and headless runs.
- **Shows its internal state.** The status window lists the switches, the port `61h` flags, the timer phase, and
  the 8255A registers.
- **Never reports hardware errors.** RAM parity and I/O channel check errors aren't emulated, so port `62h` bits 6–7
  always read 0.

<span id="inspect-motherboard-status"></span>

## Read the motherboard status window

The status window answers three questions: which hardware the board decodes, how SW1 is set, and which keyboard and
speaker control bits port `61h` holds. Open it in two steps:

1. On the **Emulator** tab, select **PC/XT Board** under **Peripheral devices**.
2. Click **Show device...**. The **IBM PC/XT motherboard status** window opens.

<figure class="guide-screenshot" style="--screenshot-width: 526px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/ibm-xt-board-status.png" alt="Motherboard status with the GLaBIOS ROM, CGA ports 3D0h to 3DFh, SW1 byte EF hex, port B flags, PIT phase 3 of 4, and the 8255A registers button">
  <span class="circle" style="left: 30.4%; top: 3.5%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 94.6%; top: 10.6%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 74.1%; top: 38.5%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 12.4%; top: 55.6%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 79.4%; top: 51.5%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 19%; top: 84.1%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 56.1%; top: 96%;" aria-hidden="true">7</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Connected hardware**. Each board chip and card with its I/O ports and state. The ports match the [I/O map](#io-ports-irqs-and-dma). |
| <span class="circle">2</span> | **System BIOS**. The loaded ROM file, here `glabios-0.4.2-8x.rom`. **No BIOS loaded** means that the board runs an idle placeholder ROM. [Set the system BIOS](#set-the-system-bios). |
| <span class="circle">3</span> | **Display adapter**. `3D0h–3DFh` **CGA** here, `3B0h–3BFh` **MDA** with the monochrome adapter. In the same table, **PC speaker** reads **Muted** until a program sets port `61h` bit 1, and **Fixed disk adapter** reads **Installed** only with the Xebec option ROM. |
| <span class="circle">4</span> | **DIP switches (SW1)**. The switch byte `EFh`, then each switch as **Open** (bit 1) or **Closed** (bit 0) with its meaning. [Read the SW1 equipment switches](#sw1-equipment-switches). |
| <span class="circle">5</span> | **PPI port B flags**. The last byte written to port `61h`, one bit per row. [The bits are decoded](#decode-port-b-4ch) in the next section. |
| <span class="circle">6</span> | **PIT timing**. The 8253 counts once every 4 CPU clocks. **Phase 3 / 4 CPU cycles** shows the clocks collected toward the next count, sampled when the window opened. **Channel 2 output High** is timer 2 OUT, also readable at port `62h` bit 5. |
| <span class="circle">7</span> | **8255A registers…**. Opens the live register view. [Inspect the 8255A registers](#inspect-the-8255a-registers). |

{: .note }
> The window is a snapshot, as its footer says: **Snapshot taken when opened**. Close and reopen it to see new values.

## Inspect the 8255A registers

The 8255A peripheral interface owns ports `60h`–`63h`. Its register window shows what a program would read from each
port now, next to the last byte the program wrote. This section opens the window and decodes the two control bytes
that the BIOS leaves there.

1. In the motherboard status window, click **8255A registers…**. The **Intel 8255A status** window opens and
   refreshes every 100 ms.
2. Compare the columns. **Value** is what an `IN` instruction would return. **Output latch** is the last byte
   written to the port.

<figure class="guide-screenshot" style="--screenshot-width: 472px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/ibm-xt-board-ppi.png" alt="8255A registers: port A 00h direct input, port B 4Ch direct output, port C 3Eh upper and lower input, control 99h with group A and group B in mode 0">
  <span class="circle" style="left: 48.2%; top: 33.5%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 48.2%; top: 43.4%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 48.2%; top: 53.2%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 48.2%; top: 63%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Port A** (`60h`), **Direct input**. The keyboard scan-code latch. `00h` means that no scan code is waiting. Port A is an input, so writes to `60h` change nothing. |
| <span class="circle">2</span> | **Port B** (`61h`), **Direct output**. `4Ch` is the last byte written. Reading `61h` returns it. |
| <span class="circle">3</span> | **Port C** (`62h`), **Upper input / lower input**. `3Eh` is `0011 1110b`: the low nibble `Eh` is SW1 switches 5–8, bit 4 = 1 means that the speaker line is high, bit 5 = 1 is timer 2 OUT, and bits 6–7 are 0. The output latch stays `00h` because no port C bit is an output. |
| <span class="circle">4</span> | **Control** (`63h`), `99h`. The mode word that the board writes at reset. Reading `63h` returns `FFh`. |

### Decode control word 99h

`99h` is `1001 1001b`. It sets both groups to mode 0, simple I/O, with port B as the only output:

| Bit | Value | Meaning |
|----:|:-----:|:--------|
| 7 | 1 | Mode set, not a port C bit set/reset command |
| 6–5 | `00` | Group A (port A and port C upper) in mode 0 |
| 4 | 1 | Port A input: keyboard scan codes |
| 3 | 1 | Port C upper input: timer 2 OUT, speaker line, error flags |
| 2 | 0 | Group B (port B and port C lower) in mode 0 |
| 1 | 0 | Port B output: keyboard, speaker, and switch-bank control |
| 0 | 1 | Port C lower input: one SW1 nibble |

### Decode port B 4Ch

`4Ch` is `0100 1100b`. Each bit matches one row of **PPI port B flags** in the status window:

| Bit | Value | Status window row | Effect |
|----:|:-----:|:------------------|:-------|
| 0 | 0 | **PIT channel 2 gate** · **Low** | Timer 2 is gated off. |
| 1 | 0 | **Speaker data** · **Disabled** | Timer 2 OUT doesn't reach the speaker. |
| 2 | 1 | **Unused** | Stored and read back only. |
| 3 | 1 | **SW1 bank at port C** · **5–8** | Port `62h` returns switches 5–8. |
| 4 | 0 | **RAM parity check** · **Enabled** | 0 enables the check. No parity errors occur. |
| 5 | 0 | **I/O channel check** · **Enabled** | 0 enables the check. No channel errors occur. |
| 6 | 1 | **Keyboard clock** · **Released** | The keyboard may send. |
| 7 | 0 | **Keyboard latch** · **Enabled** | Scan codes may enter the latch. |

In short, the BIOS left the keyboard enabled, the speaker silent, and the upper SW1 bank selected after its last
switch read.

<span id="send-keystrokes"></span>

## Send keystrokes from a file

A keyboard input file types text after reset, as if someone pressed the keys. The following steps boot PC DOS 2.00,
answer its date and time prompts, and list the diskette:

1. Create a text file named `dir.txt` with one line:

   ```text
   \r\rdir\r
   ```

   Each `\r` presses Enter. The first two answer **Enter new date:** and **Enter new time:**. The rest types the
   `dir` command.
2. On the **Emulator** tab, select **PC/XT Board** and click **Show settings...**.
3. Next to **Input file name**, click **Browse…** and choose `dir.txt`. Keep **Input delay** at **2,500** ms.
4. Click **Save**. The dialog checks the file and rejects it if it contains an unsupported character.
5. [Mount the PC DOS 2.00 system diskette]({{ site.baseurl }}/ibmpcxt/software#get-the-bios-and-system-diskette)
   in drive **A:**, click **Reset**, then **Run**.

After POST, DOS starts and the keys appear at its prompts. The board sends the scan codes
`1C 9C 1C 9C 20 A0 17 97 13 93 1C 9C`, and the listing ends with `23 File(s)` and the `A>` prompt.

### Write the input file

The file is ASCII text. Each character becomes a key press followed by its release:

| Write | Types | Scan codes sent |
|:------|:------|:----------------|
| A printable character from space to `~` | The key. Uppercase letters and shifted symbols add Shift. | `a` → `1E 9E`, `A` → `2A 1E 9E AA` |
| A line break (CR, LF, or CR LF) | Enter | `1C 9C` |
| `\r` or `\n` | Enter | `1C 9C` |
| `\t` | Tab | `0F 8F` |
| `\b` | Backspace | `0E 8E` |
| `\e` | Esc | `01 81` |
| `\\` | Backslash | `2B AB` |
| `\xHH` | One raw scan code byte, without a release | `\x3B` → `3B`, the F1 press |

A final line break also counts as Enter. Any other character or escape makes **Save** fail with a message such as
`dir.txt at character 4 - unknown escape \q`.

### Time the input

Three rules decide when each byte arrives:

- **Input delay** counts emulated milliseconds from reset, measured in CPU clocks. A fast or slow host doesn't
  change when typing starts.
- The keyboard sends one byte at a time, at least 20 emulated ms apart. Each byte also waits until the BIOS has
  taken the previous one: the latch must be empty, the keyboard clock released, and port `61h` bit 7 clear.
- Keys typed in the monitor go first. Script bytes follow when no typed key is waiting.

Each reset re-reads the file and starts again from its first byte.

{: .warning }
> Keep the delay longer than the keyboard part of POST. When the BIOS resets the keyboard, it clears a byte that is
> waiting in the latch, and that keystroke is lost.

{: .tip }
> For headless runs, pass the same file with `--set`. See [send keystrokes in automation]({{ site.baseurl }}/ibmpcxt/automation#send-keystrokes).

<span id="sw1-equipment-switches"></span>

## Read the SW1 equipment switches

SW1 is a bank of eight DIP switches that tells the BIOS what is installed. The board derives the switches from the
configuration, so the byte changes when you swap the display adapter or remove the 8087. This section compares two
configurations, decodes each field, and shows how a program reads the byte.

### Compare CGA with MDA and the 8087

The preset, CGA with the 8087, reads `EFh`. After you
[switch the adapter to MDA]({{ site.baseurl }}/ibmpcxt/pc-video#switch-the-adapter-to-mda), exit emuStudio, and open
the computer again. The status window then shows `FFh`:

<figure class="guide-screenshot" style="--screenshot-width: 519px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/ibm-xt-board-status-mda.png" alt="Motherboard status with MDA and the 8087: SW1 byte FF hex, switch 2 open for the installed 8087, switches 5 and 6 open for MDA 80x25, display adapter 3B0h to 3BFh">
  <span class="circle" style="left: 12.5%; top: 55.6%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 20.8%; top: 61.8%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 20.8%; top: 68%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 75.1%; top: 38.5%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | `FFh`. All eight switches are open. |
| <span class="circle">2</span> | **2 · 8087 · Open · Installed**. The installed 8087 opens switch 2, bit 1. Without it, the row reads **Closed · Absent**. |
| <span class="circle">3</span> | **5–6 · Display · Open / Open · MDA 80×25**. MDA opens switch 5, bit 4. With CGA, the row reads **Closed / Open · CGA 80×25**. |
| <span class="circle">4</span> | **Display adapter**. The board now decodes the MDA ports `3B0h–3BFh` instead of the CGA ports. |

The two bytes differ in bit 4 only:

| Bit | Switch | Field | `EFh`: CGA and 8087 | `FFh`: MDA and 8087 |
|----:|-------:|:------|:----------:|:-------------------:|
| 0 | 1 | Boot | 1 | 1 |
| 1 | 2 | 8087 | 1 | 1 |
| 2 | 3 | Planar RAM, low bit | 1 | 1 |
| 3 | 4 | Planar RAM, high bit | 1 | 1 |
| 4 | 5 | Display, low bit | **0** | **1** |
| 5 | 6 | Display, high bit | 1 | 1 |
| 6 | 7 | Floppy drives, low bit | 1 | 1 |
| 7 | 8 | Floppy drives, high bit | 1 | 1 |

Without the 8087, switch 2 closes: CGA reads `EDh`, and MDA reads `FDh`.

### Decode each switch field

On a physical 5160 board, a closed switch (**ON**) reads as 0 and an open switch (**OFF**) reads as 1. The fields
mean:

| Bits | Switches | IBM meaning | emuStudio value |
|:-----|:---------|:------------|:----------------|
| 0 | 1 | 0 = loop on POST, 1 = normal boot | Always 1. |
| 1 | 2 | 0 = no 8087, 1 = 8087 installed | 1 only when the Intel 8087 is installed. |
| 3–2 | 4, 3 | Planar RAM for `00`, `01`, `10`, `11`. Early board: 64, 128, 192, 256 KiB. Later board: 256, 512, 576, 640 KiB. | From **Conventional RAM**. 64–192 KiB use the early codes. 256–448 KiB report 256 KiB on the board, and the rest counts as expansion memory. 512–640 KiB use the later codes. |
| 5–4 | 6, 5 | `00` = no adapter or EGA, `01` = CGA 40×25, `10` = CGA 80×25, `11` = MDA 80×25 | `10` with CGA, `11` with MDA. |
| 7–6 | 8, 7 | `00` = 1, `01` = 2, `10` = 3, `11` = 4 diskette drives | Always `11`. Drives A: through D: are reported even when empty. |

### Read SW1 from a program

Port `62h` returns one half of SW1 at a time. Bit 3 of port `61h` selects the half. This routine reads both halves,
combines them, and restores port `61h`:

```asm
; Run with exclusive access to port 61h. Returns SW1 in AL.
; Uses BL, BH and CL.
in  al, 61h
mov bl, al
and al, 0F7h        ; bit 3 = 0: switches 1-4
out 61h, al
in  al, 62h
and al, 0Fh
mov bh, al
mov al, bl
or  al, 08h         ; bit 3 = 1: switches 5-8
out 61h, al
in  al, 62h
and al, 0Fh
mov cl, 4
shl al, cl
or  bh, al
mov al, bl
out 61h, al         ; restore port B
mov al, bh
```

With the preset, the routine returns `AL` = `EFh`. Port `60h` always returns the keyboard latch, never SW1.

## Programming reference

This section lists what a program sees on the bus: the memory map, the I/O ports with their IRQ and DMA lines, the
8255A port bits, and the keyboard protocol. The diagram shows all of them at once.

[![IBM PC/XT bus map: the 8088 and 8087 with the board chips on the left, the system bus in the center, and the expansion cards with their I/O ports, IRQs, and DMA channels on the right, above a memory map from 00000h to FFFFFh]({{ site.baseurl }}/assets/ibmpcxt/ibm-xt-board-bus.svg)]({{ site.baseurl }}/assets/ibmpcxt/ibm-xt-board-bus.svg)

### Memory map

The board stores writable memory in a 1 MiB `byte-mem` backing store. The bundled CPU starts at `FFFF:0000`,
physical `FFFF0h`, where the BIOS begins POST. Before it boots a disk, the BIOS scans for option ROMs such as the
Xebec fixed-disk ROM.

| Physical range | Access | Use |
|:---------------|:-------|:----|
| `00000h` to the configured RAM limit | Read/write | Conventional RAM. With 640 KiB, the last byte is at `9FFFFh`. The interrupt vector table starts at `00000h`, and the BIOS data area starts at `00400h`. |
| `B0000h`–`B0FFFh` | Read/write with MDA | 4 KiB of monochrome display RAM. |
| `B8000h`–`BBFFFh` | Read/write with CGA | 16 KiB of color/graphics display RAM. |
| `C8000h`–`C8000h` + ROM size − 1 | Read-only when installed | Xebec fixed-disk option ROM, usually 8 KiB, ending at `C9FFFh`. |
| System ROM start–`FFFFFh` | Read-only | System firmware, aligned to the top of memory. An 8 KiB ROM such as GLaBIOS fills `FE000h`–`FFFFFh`. |
| All other addresses | Read `FFh`, writes ignored | Unmapped space, including the inactive video window. |

The system ROM can have one of five sizes. Each size starts at a different address and needs reset code at a
different file offset:

| System ROM size | First physical address | Offset of the reset instruction in the file |
|----------------:|:-----------------------|:--------------------------------------------|
| 8 KiB | `FE000h` | `1FF0h` |
| 16 KiB | `FC000h` | `3FF0h` |
| 32 KiB | `F8000h` | `7FF0h` |
| 40 KiB | `F6000h` | `9FF0h` |
| 64 KiB | `F0000h` | `FFF0h` |

For split dumps, form one raw image in ascending address order. For example, place 32 KiB of BASIC before the
8 KiB BIOS to map BASIC at `F6000h` and BIOS at `FE000h`. The loader checks only the size, so check that your image
contains valid reset code at the listed offset.

The Xebec ROM accepts 512-byte multiples from 512 bytes through 32 KiB. It starts with `55h AAh`. Byte 2 declares
its size in 512-byte units, and the sum of the declared bytes modulo 256 must be zero. An installed ROM enables the
adapter's ports. Configuring a fixed-disk image without its ROM prevents startup.

### I/O ports, IRQs, and DMA

The board decodes the ports below. Unmapped reads return `FFh`, and writes to them are ignored. The 8088 has an
8-bit external data bus, so use byte I/O for registers. Word I/O accesses the low byte at the given port and the
high byte at the next port.

| Ports | Device | Connection |
|:------|:-------|:-----------|
| `00h`–`0Fh` | [8237A DMA]({{ site.baseurl }}/ibmpcxt/pc-dma) | DMA registers. Channel 0 services memory-refresh requests. |
| `20h`–`21h` | [8259A PIC]({{ site.baseurl }}/ibmpcxt/pc-pic) | Command and data. The PIC supplies the vector when the CPU acknowledges an interrupt. |
| `40h`–`43h` | [8253 PIT]({{ site.baseurl }}/ibmpcxt/pc-pit) | Channels 0, 1, 2 and control. Channel 0 raises IRQ 0, channel 1 requests DMA refresh, and channel 2 drives the speaker. |
| `60h`–`63h` | 8255A PPI | Keyboard, SW1, speaker control, and mode. See [8255 PPI registers](#8255-ppi-registers). |
| `81h`, `82h`, `83h`, `87h` | DMA page registers | Write-only. They hold the high address nibble for channels 2, 3, 1, and 0. Reads in `80h`–`87h` return `FFh`. |
| `A0h`–`AFh` | NMI mask | Write bit 7 = 1 to enable NMI. Reset masks NMI. |
| `278h`–`27Ah`, `378h`–`37Ah`, `3BCh`–`3BEh` | [Parallel printer]({{ site.baseurl }}/ibmpcxt/pc-parallel) | Three printer ports, each enabled by default. IRQ 7 when a port's control bit 4 is set. |
| `2F8h`–`2FFh` | [COM2]({{ site.baseurl }}/ibmpcxt/pc-serial) | IRQ 3. |
| `320h`–`323h` | [Xebec fixed disk]({{ site.baseurl }}/ibmpcxt/pc-disk) | Active with a valid option ROM. Default IRQ 5, DMA 3. |
| `3B0h`–`3BFh` | [MDA]({{ site.baseurl }}/ibmpcxt/pc-video) | Decoded when MDA is selected, except `3BCh`–`3BEh`, which belong to the printer port. |
| `3D0h`–`3DFh` | [CGA]({{ site.baseurl }}/ibmpcxt/pc-video) | Decoded when CGA is selected. |
| `3F0h`–`3F7h` | [uPD765 floppy]({{ site.baseurl }}/ibmpcxt/pc-floppy) | Default IRQ 6, DMA 2. |
| `3F8h`–`3FFh` | [COM1]({{ site.baseurl }}/ibmpcxt/pc-serial) | IRQ 4. |

The 8259A has eight interrupt lines. The BIOS maps them to vectors `08h`–`0Fh`:

| IRQ | Vector | Device |
|----:|:------:|:-------|
| 0 | `08h` | PIT channel 0, the system timer |
| 1 | `09h` | XT keyboard |
| 2 | `0Ah` | Free |
| 3 | `0Bh` | COM2 |
| 4 | `0Ch` | COM1 |
| 5 | `0Dh` | Xebec fixed disk |
| 6 | `0Eh` | Floppy controller |
| 7 | `0Fh` | Parallel printer |

The 8237A has four channels. Each one has its own page register:

| Channel | Page register | Device |
|--------:|:-------------:|:-------|
| 0 | `87h` | Memory refresh, requested by PIT channel 1 |
| 1 | `83h` | Free |
| 2 | `81h` | Floppy controller |
| 3 | `82h` | Xebec fixed disk |

The timing follows the 5160:

- The PIT counts once per four CPU clocks, or 1.19325 MHz at the preset frequency.
- Each I/O bus cycle takes 5 CPU clocks, one wait state more than a memory cycle.
- DMA can take a bus cycle when the bus is unlocked, and devices advance during DMA cycles too. Form a DMA address
  as `(page & 0Fh) << 16 | offset` and keep each transfer inside its 64 KiB page. The 16-bit offset wraps within
  that page.

The disk plugins hold their IRQ and DMA settings. An installed 8087 raises NMI when its interrupt request rises while
port `A0h` bit 7 permits it.

### 8255 PPI registers

The board sets the 8255A to control word `99h` at reset: port A and port C are inputs, and port B is an output. A
later mode-set write to `63h` clears the port latches.

| Port | Read | Write |
|:-----|:-----|:------|
| `60h` · A | The keyboard latch. `00h` when it is empty. | Ignored while port A is an input. |
| `61h` · B | The last byte written. | Sets all bits and updates the keyboard, the speaker, and the timer 2 gate. |
| `62h` · C | SW1 half, speaker line, and timer 2 OUT. See below. | Changes only bits programmed as outputs. With `99h`, none. |
| `63h` · Control | `FFh` | Mode set when bit 7 is 1. Port C bit set/reset when bit 7 is 0. |

#### Port 61h bits

| Bit | Mask | Function |
|----:|:-----|:---------|
| 0 | `01h` | PIT channel 2 gate. 0 closes the gate, 1 opens it. The timer mode decides how the gate affects counting. |
| 1 | `02h` | Speaker data. 1 passes timer 2 OUT to the speaker, 0 mutes it. |
| 2 | `04h` | Unused. Stored and read back. |
| 3 | `08h` | SW1 half at `62h`. 0 selects switches 1–4, 1 selects switches 5–8. |
| 4 | `10h` | RAM parity check. 0 enables it on IBM hardware. Stored and read back. |
| 5 | `20h` | I/O channel check. 0 enables it on IBM hardware. Stored and read back. |
| 6 | `40h` | Keyboard clock. 0 holds it low, 1 releases it. Holding it low for at least 6 ms and then releasing it resets the keyboard. |
| 7 | `80h` | 1 clears the keyboard latch and blocks new bytes. 0 lets the keyboard deliver data while its clock is released. |

#### Port 62h bits

| Bits | Value |
|:-----|:------|
| 3–0 | SW1 switches 1–4 or 5–8, selected by port `61h` bit 3. |
| 4 | Speaker line after the board's inverting driver. Reads 0 only while port `61h` bit 1 is 1 and timer 2 OUT is high. |
| 5 | Timer 2 OUT, whatever port `61h` bit 1 holds. |
| 6 | 0. I/O channel check on IBM hardware. |
| 7 | 0. RAM parity check on IBM hardware. |

#### Port 63h control word

| Bits | Mode set (bit 7 = 1) | Port C bit set/reset (bit 7 = 0) |
|:-----|:---------------------|:---------------------------------|
| 6–5 | Group A mode: `00` = 0, `01` = 1, `1x` = 2 | Ignored |
| 4 | Port A: 0 = output, 1 = input | Ignored |
| 3 | Port C upper: 0 = output, 1 = input | Bit number, high bit |
| 2 | Group B mode: 0 = 0, 1 = 1 | Bit number |
| 1 | Port B: 0 = output, 1 = input | Bit number, low bit |
| 0 | Port C lower: 0 = output, 1 = input | 1 sets the bit, 0 clears it |

The plugin models all three 8255A modes, but XT software uses mode 0. A bit set/reset command changes only port C bits
that are outputs, so it has no visible effect with `99h`.

### XT keyboard

The physical 5160 uses a 5-pin DIN connector for its XT keyboard. The keyboard sends one scan code per key event:
a make code on press and the same code with bit 7 set on release. The diagram follows the **A** key from the
keyboard to the BIOS keyboard buffer:

![XT keyboard path: pressing A sends make code 1Eh into the port 60h latch, IRQ 1 makes the BIOS INT 9 handler read 60h, pulse port 61h bit 7, send EOI, and store ASCII 61h with scan code 1Eh in the keyboard buffer; releasing A sends 9Eh]({{ site.baseurl }}/assets/ibmpcxt/ibm-xt-board-keyboard.svg){: style="max-width: 556px; width: 100%; height: auto;" }

The emulated keyboard reacts to these events:

| Event | Emulator behavior |
|:------|:------------------|
| Focused host key | Queues a set 1 make code. Release queues the same code with bit 7 set. Host key repeat may send several make codes. Losing focus releases held keys. |
| Queue full | The host queue holds 64 pending bytes, plus the latch. New host bytes are dropped when the queue is full. |
| Clock released and latch empty | Delivers the next byte and raises IRQ 1. Reading `60h` leaves the latch intact. |
| Port `61h` bit 7 set | Clears the latch. No new byte arrives until bit 7 is 0 again. |
| Clock held low for at least 6 emulated ms, then released | Clears the latch. About 2 emulated ms later, the self-test byte `AAh` goes ahead of pending keys. |
| Input delay expires | Bytes from the [keyboard input file](#send-keystrokes) can enter the empty latch after pending host bytes. |

The monitor maps the following host keys. Ranges list consecutive make codes in the order shown.

| Host keys | Make codes (hex) |
|:----------|:-----------------|
| Esc, Backspace, Tab, Enter, Space | `01`, `0E`, `0F`, `1C`, `39` |
| `1234567890`, minus, equals | `02`–`0D` |
| `QWERTYUIOP`, left bracket, right bracket | `10`–`1B` |
| `ASDFGHJKL`, semicolon, apostrophe | `1E`–`28` |
| Backtick, backslash | `29`, `2B` |
| `ZXCVBNM`, comma, period, slash | `2C`–`35` |
| Left Shift, right Shift, Control, Alt or `AltGr`, Caps Lock | `2A`, `36`, `1D`, `38`, `3A` |
| F1–F10, `Num Lock`, Scroll Lock | `3B`–`44`, `45`, `46` |
| Keypad 0–9, in digit order | `52 4F 50 51 4B 4C 4D 47 48 49` |
| Home, ↑, Page Up, ←, →, End, ↓, Page Down, Insert, Delete | `47 48 49 4B 4D 4F 50 51 52 53` |
| Keypad multiply or Print Screen, subtract, add, decimal | `37`, `4A`, `4E`, `53` |

Unmapped host keys stay with the host.

### Programming considerations

| When writing… | Do this |
|:--------------|:--------|
| A DOS or BIOS application | Use `INT 11h` for the BIOS equipment word, `INT 16h` for keyboard input, and `INT 13h` for disks. The equipment word has its own layout. |
| A bare-metal IRQ 1 handler | Keep port A an input and release the keyboard clock. Read `60h`, pulse port `61h` bit 7 high then low, and send the PIC a nonspecific EOI by writing `20h` to port `20h`. With PIC base `08h`, IRQ 1 uses vector `09h`. Install the handler before enabling interrupts. |
| An update to port `61h` | Read, change only the required bits, and write back. Coordinate with any IRQ handler that also writes the port. Setting bit 7 clears the current scan code. |
| A speaker tone | Program PIT channel 2 through `43h` and `42h`, then set bits 0 and 1 of `61h`. Clear them to silence it. Preserve the other bits. |
| A ROM or boot sector | Put valid reset code at physical `FFFF0h` for a ROM. Boot sectors use the BIOS bootstrap path. [Assemble and run your own program]({{ site.baseurl }}/ibmpcxt/as-8086#assemble-and-run-your-own-program). |

## Configuration

<span id="set-the-system-bios"></span>

The settings window selects the system BIOS, the RAM size, and the keyboard input file. Change them in four steps:

1. On the **Emulator** tab, select **PC/XT Board** under **Peripheral devices** and click **Show settings...**. The
   **IBM PC/XT motherboard settings** window opens.
2. Edit the fields. [Get a compatible BIOS]({{ site.baseurl }}/ibmpcxt/software#get-the-bios-and-system-diskette)
   first if you have none.
3. Click **Save**. The window checks the ROM size, the input file, and the delay.
4. Click **Reset**. The board applies the new RAM size, input file, and delay, and loads a ROM from a new path.

<figure class="guide-screenshot" style="--screenshot-width: 601px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/ibm-xt-board-settings.png" alt="Motherboard settings: BIOS ROM path to glabios-0.4.2-8x.rom, conventional RAM 640 KiB, empty input file name, input delay 2,500 ms, Cancel and Save buttons">
  <span class="circle" style="left: 18.5%; top: 19.7%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 41.6%; top: 30.3%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 23.3%; top: 58.5%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 41.6%; top: 68.9%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 70.7%; top: 91.3%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **BIOS ROM**. Path to the system ROM. **Browse…** filters for `.bin` and `.rom` files. |
| <span class="circle">2</span> | **Conventional RAM**. 64–640 KiB in 64 KiB steps. SW1 switches 3–4 follow this value. |
| <span class="circle">3</span> | **Input file name**. The optional [keyboard input file](#send-keystrokes). Empty means no typing. **Browse…** filters for `.txt` files. |
| <span class="circle">4</span> | **Input delay**. Emulated milliseconds from reset before typing starts. The spinner steps by 100 ms. |
| <span class="circle">5</span> | **Cancel** discards the edits. **Save** checks and stores them. |

The settings are stored under `[DEVICE.settings]` in the computer configuration:

| Setting | Key | Default | Values |
|:--------|:----|:--------|:-------|
| **BIOS ROM** | `firmwareFileName` | `"xt-bios.bin"` | Path to one raw 8, 16, 32, 40, or 64 KiB system ROM. |
| **Conventional RAM** | `conventionalRamKiB` | `640` | 64–640 in steps of 64. |
| **Input file name** | `inputFileName` | Empty | Path to an ASCII keyboard input file. |
| **Input delay** | `inputDelayMillis` | `2500` | `0`–`2147483647` ms. |

Some changes need more than a reset:

- Relative paths start at the emuStudio working directory.
- To load new ROM bytes from the **same path**, exit emuStudio and open the computer again. Reset loads the ROM again
  only when the path changes to an existing file.
- If the BIOS file is missing at startup, the GUI opens with an idle ROM so that you can set a path. Headless
  initialization fails instead. A blank BIOS setting or an unsupported size is a configuration error.
- Set the fixed-disk ROM in
  [PC Hard Disk settings]({{ site.baseurl }}/ibmpcxt/pc-disk#configure-the-option-rom-and-cpu-connection). After
  changing the option ROM, the [display adapter]({{ site.baseurl }}/ibmpcxt/pc-video#switch-the-adapter-to-mda), or
  the 8087, exit emuStudio and open the computer again.

## Original manuals

- [IBM Personal Computer XT Technical Reference (April 1983, PDF)][ibm-manual]{:target="_blank"}
- [System-board block diagram (PDF)][ibm-block]{:target="_blank"}
- [Board layout and SW1 location (PDF)][ibm-layout]{:target="_blank"}
- [XT keyboard interface (PDF)][ibm-keyboard]{:target="_blank"}
- [IBM 5155 and 5160 Technical Reference (March 1986, PDF)][ibm-ppi]{:target="_blank"}

[ibm-manual]: https://minuszerodegrees.net/manuals/IBM_5160_Technical_Reference_APR83.pdf
[ibm-block]: https://old.vgamuseum.info/images/stories/doc/ibm/ibm5160techref.pdf#page=17
[ibm-layout]: https://old.vgamuseum.info/images/stories/doc/ibm/ibm5160techref.pdf#page=23
[ibm-ppi]: https://www.minuszerodegrees.net/manuals/IBM/IBM_5155_5160_Technical_Reference_6280089_MAR86.pdf#page=50
[ibm-keyboard]: https://minuszerodegrees.net/manuals/IBM_5160_Technical_Reference_APR83.pdf#page=79
[board-photo]: https://commons.wikimedia.org/wiki/File:IBM_XT_5160_motherboard.jpg
[board-photo-license]: https://creativecommons.org/licenses/by-sa/4.0/
