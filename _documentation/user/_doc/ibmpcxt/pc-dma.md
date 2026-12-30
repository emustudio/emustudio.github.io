---
layout: default
title: Device "pc-dma"
description: "Read the 8237A DMA status window, calculate 20-bit transfer addresses, and program PC/XT DMA channels, page registers, modes, and masks."
nav_order: 13
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/pc-dma
---

{% include analytics.html category="IBMPCXT" %}

# Intel 8237A DMA

The `pc-dma` plugin emulates the Intel 8237A direct memory access (DMA) controller of the PC/XT. Its four channels
move bytes between a device and memory while the CPU yields the bus. In the preset, channel 0 handles DRAM refresh,
channel 2 serves the floppy controller, and channel 3 serves the fixed-disk adapter.

![Original IBM 5160 motherboard detail showing the AMD P8237A-5 DMA controller at U28]({{ site.baseurl }}/assets/ibmpcxt/pc-dma-8237a-photo.jpg){: style="max-width: 470px; width: 100%; height: auto;" }

*AMD P8237A-5 at U28 on an original IBM 5160 board. Photo by [Mister rf][dma-photo]{:target="_blank"}, cropped.
[CC BY-SA 4.0][dma-photo-license]{:target="_blank"}.*

The plugin implements the 8237A registers that PC/XT software uses:

- **Four 8-bit channels** with address and count registers at `00h`–`07h` and page registers at `87h`, `83h`,
  `81h`, and `82h`.
- **20-bit addresses**: a 4-bit page plus a 16-bit offset reach the full 1 MiB address space.
- **Transfer types**: verify, device to memory, and memory to device, with increment or decrement and optional
  auto-initialize.
- **Bus timing**: each data byte takes 5 CPU clocks and each refresh cycle takes 4.
- **Limits**: memory-to-memory transfers are not supported. Of the command bits, only controller disable and
  rotating priority have an effect.

## Original manuals

- [IBM Personal Computer XT Technical Reference, DMA and refresh (PDF)][ibm-dma]{:target="_blank"}
- [IBM motherboard block diagram (PDF)][ibm-dma-board]{:target="_blank"}
- [Intel 8237A datasheet (PDF)][intel-dma]{:target="_blank"}

<span id="inspect-dma-status"></span>

## 8237A DMA Window

The device window shows where each channel will put its next byte and whether its transfer is finished. To open it:

1. On the **Emulator** tab, select **8237A DMA** under **Peripheral devices**.
2. Click **Show device...**.

The **8237A DMA** window opens. It refreshes every 100 ms, and you can run, pause, or step the emulator while it is open.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 369px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-dma-status.png" alt="8237A DMA window. Channel 0: address 0x0DB93, count 0xA4EC, not masked, terminal count reached. Channel 1: 0x00202, 0x0404, masked, not reached. Channel 2: 0x053F0, 0xFFFF, masked, reached. Channel 3: 0x02020, 0x4040, masked, not reached.">
  <span class="circle" style="left: 17.8%; top: 26.97%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 51.67%; top: 26.97%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 62.24%; top: 26.97%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 85.14%; top: 26.81%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Address**. The physical address of the next byte: the page and the 16-bit offset in one number. Channel 2 shows `0x053F0`, which is page `0` and offset `53F0h`. |
| <span class="circle">2</span> | **Count**. The bytes left, minus one. `0xFFFF` after a transfer means the count wrapped past `0000h`: the channel moved every byte it was programmed for. |
| <span class="circle">3</span> | **Masked**. **Yes** means the channel ignores requests. Channel 2 masked itself at terminal count because its mode has no auto-initialize. |
| <span class="circle">4</span> | **Terminal count**. **Reached** means the count wrapped since the last guest status read at `08h`. The window itself never clears it. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **8237A DMA** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window. The picture is from another run, so
channel 0 has other values.

<figure class="guide-screenshot" style="--screenshot-width: 444px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-dma-status-terminal.png" alt="8237A DMA window in the terminal version with one row for each channel">
  <span class="circle" style="left: 17.03%; top: 58.01%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 61.15%; top: 58.01%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 61.15%; top: 74.39%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 73.31%; top: 74.39%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Address**. The physical address of the next byte: the page and the 16-bit offset in one number. Channel 2 shows `0x053F0`, which is page `0` and offset `53F0h`. |
| <span class="circle">2</span> | **Count**. The bytes left, minus one. `0xFFFF` after a transfer means the count wrapped past `0000h`: the channel moved every byte it was programmed for. |
| <span class="circle">3</span> | **Masked**. **Yes** means the channel ignores requests. Channel 2 masked itself at terminal count because its mode has no auto-initialize. |
| <span class="circle">4</span> | **Terminal count**. **Reached** means the count wrapped since the last guest status read at `08h`. The window itself never clears it. |

</div>
</div>

### Decode the channel rows

Read each row from left to right: where the next byte goes, how many bytes are left, and whether the channel is
finished. The rows in the screenshot decode like this:

| Channel | Row | What it means |
|:--------|:----|:--------------|
| 0 | `0x0DB93`, `0xA4EC`, **No**, **Reached** | DRAM refresh is running. Each refresh adds 1 to the offset and subtracts 1 from the count, without touching memory. After 42,221 more refreshes, about 637 ms, the count wraps and auto-initialize reloads it. |
| 1 | `0x00202`, `0x0404`, **Yes**, **No** | Unused. The values are left over from the BIOS register test, and the channel stays masked. |
| 2 | `0x053F0`, `0xFFFF`, **Yes**, **Reached** | The last floppy transfer finished. Its final byte went to `053EFh`. |
| 3 | `0x02020`, `0x4040`, **Yes**, **No** | No transfer yet, because this machine has no fixed-disk adapter. The values are left over from the BIOS register test. |

{: .note }
> A channel that still shows **Masked** **No** and a count other than `0xFFFF` long after a command is waiting for
> its device. Check the device window, for example the [floppy controller]({{ site.baseurl }}/ibmpcxt/pc-floppy),
> for an error or a missing request.

## Find the registers of a channel

Each channel has its own address, count, and page register. The floppy and fixed-disk channels are the defaults and
can be changed with **DMA channel** in the settings of **PC floppy drives** and **PC fixed disks**:

| Channel | Use in the preset | Address port | Count port | Page port |
|:--------|:------------------|:-------------|:-----------|:----------|
| 0 | DRAM refresh, requested by [PIT channel 1]({{ site.baseurl }}/ibmpcxt/pc-pit) | `00h` | `01h` | `87h` |
| 1 | Unused | `02h` | `03h` | `83h` |
| 2 | [Floppy controller]({{ site.baseurl }}/ibmpcxt/pc-floppy) | `04h` | `05h` | `81h` |
| 3 | [Xebec fixed-disk adapter]({{ site.baseurl }}/ibmpcxt/pc-disk) | `06h` | `07h` | `82h` |

The page ports keep bits 3–0 of the written byte. Reads at `80h`–`87h` return `FFh`, and writes to `80h` or
`84h`–`86h` are ignored. The original IBM XT shares the `83h` page latch between channels 0 and 1. The separate
channel 0 page at `87h` is specific to the emulated board.

## Calculate the transfer address

The 8237A has only 16-bit address registers. The page register adds address bits 19–16:

- Physical address = page × `10000h` + offset
- For example, page `0` and offset `7E00h` give `07E00h`. Page `2` and offset `8000h` give `28000h`.

The page stays fixed during a transfer. If an incrementing offset passes `FFFFh`, the next byte goes to offset
`0000h` of the same page, not to the next page. For example, a transfer starting at `2FFF0h` can move at most
16 bytes before it wraps back to `20000h`. Split such a buffer into two transfers, or choose a buffer that does not
cross a 64 KiB boundary.

The count register holds the number of bytes minus one. The channel reaches terminal count (TC) when the count goes
from `0000h` to `FFFFh`:

| Bytes to transfer | Count to program |
|:------------------|:-----------------|
| 1 | `0000h` |
| 512 | `01FFh` |
| 65,536 | `FFFFh` |

## Set up channel 2 for a floppy read

A floppy read by DMA needs channel 2 ready before the controller starts the command. This example prepares a
512-byte read into `0000:0500h`, which is physical `00500h`.

![Floppy read on DMA channel 2. The floppy controller raises DRQ 2 for each byte. Channel 2 combines page register 81h, value 00h, with offset 0500h to address 00500h. After each byte the offset goes up by 1 and the count down by 1. After the 512th byte, at 006FFh, the count wraps from 0000 to FFFF hex, channel 2 masks itself, and the controller finishes the command and raises IRQ 6.]({{ site.baseurl }}/assets/ibmpcxt/pc-dma-routing.svg){: style="max-width: 556px; width: 100%; height: auto;" }

Write the registers in this order:

1. Mask channel 2 so that a stray request cannot start a transfer: write `06h` to `0Ah`.
2. Reset the byte pointer, so the next address or count write is the low byte: write any value to `0Ch`.
3. Set the mode: write `46h` to `0Bh`. `46h` = `01 0 0 01 10b`: single transfer, increment, no auto-initialize,
   device to memory, channel 2.
4. Set the offset: write `00h`, then `05h`, to `04h`.
5. Set the page: write `00h` to `81h`.
6. Set the count to 512 − 1: write `FFh`, then `01h`, to `05h`.
7. Unmask channel 2: write `02h` to `0Ah`.

```asm
mov al, 06h
out 0Ah, al          ; mask channel 2
out 0Ch, al          ; reset the byte pointer (any value)
mov al, 46h
out 0Bh, al          ; single, increment, device to memory, channel 2
xor al, al
out 04h, al          ; offset low byte
mov al, 05h
out 04h, al          ; offset high byte: 0500h
xor al, al
out 81h, al          ; page 0
mov al, 0FFh
out 05h, al          ; count low byte
mov al, 01h
out 05h, al          ; count high byte: 01FFh = 512 - 1
mov al, 02h
out 0Ah, al          ; unmask channel 2
```

Next, send a Read Data command to the [floppy controller]({{ site.baseurl }}/ibmpcxt/pc-floppy) with DMA enabled in
its digital output register (bit 3 of `3F2h`). The controller requests one byte at a time on DRQ 2. After the
512th byte, the **8237A DMA** window shows channel 2 with address `0x00700`, count `0xFFFF`, **Masked** **Yes**, and
**Terminal count** **Reached**. The sector occupies `00500h`–`006FFh`, and the controller raises IRQ 6 when it has
written its result bytes.

{: .warning }
> Use mode `4Ah` (memory to device) for a write command. If the channel's transfer type does not match the
> command's direction, the channel rejects the transfer. The controller then ends the command without moving data
> and reports an overrun: `40h` in the first result byte and `10h` in the second.

## Read a fixed-disk sector by DMA

The fixed-disk adapter uses channel 3 in the same way. With the Xebec option ROM installed, a mounted image in
**Drive 0**, and DMA enabled, this example reads the first sector into physical `28000h`: page `02h`, offset `8000h`,
and a 512-byte buffer within one page.

| Write in this order | Purpose |
|:--------------------|:--------|
| `0Ah` ← `07h` | Mask channel 3. |
| `0Ch` ← `00h` | Select the low byte for the next address write. |
| `0Bh` ← `47h` | Channel 3, single, device to memory, increment, no auto-initialize. |
| `82h` ← `02h` | Set the page. |
| `06h` ← `00h`, `80h` | Write the offset low byte, then high byte. |
| `07h` ← `FFh`, `01h` | Write the count minus one. |
| `0Ah` ← `03h` | Unmask channel 3. |

Next, enable Xebec DMA by writing `01h` to `323h`, select the controller with a write to `322h`, and send
`08 00 00 00 01 00` to `320h` using its command handshake. Wait for the result and read the completion byte.
See the [Xebec sector read]({{ site.baseurl }}/ibmpcxt/pc-disk#program-a-sector-read) for the polling sequence.

On success, the sector occupies `28000h`–`281FFh`, and channel 3 shows address `0x28200`, count `0xFFFF`, and
**Masked** **Yes**. The first status read at `08h` has bit 3 set. To write the sector instead, use mode `4Bh` (memory to
device) and Xebec command `0Ah`.

## Programming reference

This section lists every DMA port and bit field. It covers the byte pointer, the control and status ports, and the
command and mode bytes.

### Address and count registers

Ports `00h`–`07h` hold the address and count of each channel: channel `n` uses port `2n` for the address and
`2n + 1` for the count. Each register takes two byte accesses at the same port, low byte first:

- One byte pointer is shared by all four channels. It flips on every address or count read or write, and a write to
  `0Ch` resets it to the low byte.
- Reads return the **current** address or count.
- Writes set both the **base** register, used by auto-initialize, and the current register.

Mask the channel during setup and coordinate access with any interrupt handler that also programs DMA.

At emuStudio reset, the pages, addresses, counts, and modes are zero, all channels are masked, and the byte pointer
selects the low byte.

### Control and status ports

| Port | Operation in emuStudio |
|:-----|:-----------------------|
| `08h` | Read status or write the controller-wide command. |
| `09h` | Write software request. Bits 1–0 select the channel and bit 2 sets (`1`) or clears (`0`) its request bit. It appears in status. Device and refresh requests drive bus arbitration. |
| `0Ah` | Write one mask bit. Bits 1–0 select the channel and bit 2 masks (`1`) or unmasks (`0`) it. |
| `0Bh` | Write the selected channel's mode. |
| `0Ch` | Write any byte to select the low byte for the next address or count access. |
| `0Dh` | Write any byte for Master Clear. Clears command, TC flags, software requests, pending refresh and the byte pointer. Resets priority and masks all channels. Page, address, count and mode registers are retained. Queued device requests can resume after unmasking. |
| `0Eh` | Write any byte to unmask all four channels. |
| `0Fh` | Write all mask bits. Bits 3–0 correspond to channels 3–0. A set bit masks its channel. |

Reads of `09h`–`0Fh` return `FFh`. On the real 8237A, `0Dh` reads the temporary register used for
memory-to-memory transfers. The real chip can also service a software request in block mode.

#### Status read at `08h`

| Bits | Meaning |
|:-----|:--------|
| 3–0 | Latched TC bits for channels 3–0. Reading `08h` clears all four TC bits. |
| 7–4 | Request bits for channels 3–0, including masked requests. Reading leaves these bits intact. |

For example, `08h` in the status byte means channel 3 reached TC. `80h` means channel 3 has a request.
A peripheral can end a transfer before TC. In emuStudio this leaves the residual count and mask in place.

#### Command write at `08h`

emuStudio uses bits 2 and 4. The other fields below describe the physical 8237A.

| Bit | Meaning |
|:----|:--------|
| 0 | Enable memory-to-memory transfers. emuStudio ignores this bit. |
| 1 | Hold the channel 0 address during memory-to-memory transfers. |
| 2 | Disable the controller (`1`) or allow requests (`0`). The channel mask still applies. |
| 3 | Select compressed timing (`1`) or normal timing (`0`). |
| 4 | Rotate priority after a service grant (`1`) or keep the current priority order (`0`). Reset starts with channel 0 highest. |
| 5 | When set in normal timing, extend the write strobe. |
| 6 | DREQ polarity. `0` = active high, `1` = active low. |
| 7 | DACK polarity. `0` = active low, `1` = active high. |

With rotation on, the channel after the one just serviced has highest priority, wrapping from 3 to 0.
Single transfers rotate after each byte grant. A continuous transfer rotates when it finishes.

#### Mode write at `0Bh`

| Bits | Meaning |
|:-----|:--------|
| 1–0 | Select channel `0`–`3`. |
| 3–2 | `00` = verify, `01` = **DMA write** (device → RAM), `10` = **DMA read** (RAM → device), `11` = reserved. Verify advances the registers without accessing RAM. A transfer with the wrong direction or reserved type is rejected. |
| 4 | Auto-initialize on TC. `1` reloads the base address and count. `0` masks the channel when TC is reached. |
| 5 | `0` increments the address each byte. `1` decrements it. |
| 7–6 | `00` = demand, `01` = single, `10` = block, `11` = cascade. See the grant behavior below. |

**Single** returns the bus after each byte. **Demand** and **Block** hold it for the device transfer until the
buffer ends or TC is reached. A peripheral can withdraw its request. The **Cascade** encoding follows the same
continuous service path in emuStudio. On the physical chip, demand mode pauses when DREQ drops and block mode
continues after DACK until TC or an external end-of-process signal. Auto-initialization prepares the registers for
the next request, which the peripheral still has to raise.

## Configuration

The DMA controller has no settings. Software sets it up through its ports.

[dma-photo]: https://commons.wikimedia.org/wiki/File:IBM_XT_5160_motherboard.jpg
[dma-photo-license]: https://creativecommons.org/licenses/by-sa/4.0/
[ibm-dma]: https://old.vgamuseum.info/images/stories/doc/ibm/ibm5160techref.pdf#page=14
[ibm-dma-board]: https://old.vgamuseum.info/images/stories/doc/ibm/ibm5160techref.pdf#page=17
[intel-dma]: https://www.pcjs.org/documents/datasheets/intel/INTEL_8237A_DMA.pdf
