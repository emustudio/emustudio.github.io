---
layout: default
title: Device "pc-dma"
description: "Program the PC/XT Intel 8237A DMA controller, including page registers, transfer modes, channel masks, and terminal count."
nav_order: 13
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/pc-dma
---

{% include analytics.html category="IBMPCXT" %}

# Intel 8237A DMA

The `pc-dma` plugin emulates the PC/XT's Intel 8237A direct memory access controller. Its four 8-bit channels
transfer bytes between devices and memory while the CPU yields the bus. Channel 0 normally handles DRAM refresh.

![Original IBM 5160 motherboard detail showing the AMD P8237A-5 DMA controller at U28]({{ site.baseurl }}/assets/ibmpcxt/pc-dma-8237a-photo.jpg){: style="max-width: 470px; width: 100%; height: auto;" }

*AMD P8237A-5 at U28 on an original IBM 5160 board. Photo by [Mister rf][dma-photo]{:target="_blank"}, cropped.
[CC BY-SA 4.0][dma-photo-license]{:target="_blank"}.*

## Original manuals

- [IBM Personal Computer XT Technical Reference, DMA and refresh (PDF)][ibm-dma]{:target="_blank"}
- [IBM motherboard block diagram (PDF)][ibm-dma-board]{:target="_blank"}
- [Intel 8237A datasheet (PDF)][intel-dma]{:target="_blank"}

<span id="inspect-dma-status"></span>

## PC DMA Window

On the **Emulator** tab, select **Intel 8237A DMA** and click **Show device...**. The table refreshes every 100 ms
while open. You can run, pause, or step the emulator with the window open.

<figure class="guide-screenshot" style="--screenshot-width: 600px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-dma-status.png" alt="DMA status table showing each channel's page and offset, count register, mask, and terminal count">
  <span class="circle" style="left: 15%; top: 14%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 34%; top: 14%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 57%; top: 14%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 94%; top: 15%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Channel**. Identify a DMA channel. |
| <span class="circle">2</span> | **Page and offset**. Read the current transfer address. |
| <span class="circle">3</span> | **Count register**. Read the remaining transfer count register. |
| <span class="circle">4</span> | **Masked and terminal count**. Check whether the channel is masked and whether it reached terminal count. |

| Field | What it shows |
|:------|:--------------|
| **Page:offset** | The high address nibble and current 16-bit address. `2:8000` is physical `28000h`. |
| **Count register** | The raw current counter. While a transfer is active, it encodes the remaining byte count minus one. |
| **Masked** | Whether the channel is blocked from starting a bus grant. The controller-wide disable bit can block an unmasked channel. |
| **Terminal count** | Whether the count wrapped through zero since the last guest status read or clear. The live display leaves the flag intact. |

At emuStudio reset, the pages, addresses, counts and modes are zero, all channels are masked, and the shared byte
pointer selects the low byte. The guest BIOS normally programs DMA before using it.

## How a transfer works

![The 8088 programs the DMA registers and grants the bus. The page registers supply the high address bits. The 8237A controls RAM access for refresh, floppy and fixed disk, with channel 1 unassigned in the preset.]({{ site.baseurl }}/assets/ibmpcxt/pc-dma-routing.svg){: style="max-width: 556px; width: 100%; height: auto;" }

1. The guest sets a channel's page, address, byte count and mode, unmasks it, and starts the peripheral command.
2. The peripheral raises a DMA request. The controller selects an eligible channel and requests the bus. The CPU
   can grant the bus when it is unlocked.
3. The 8237A controls the byte transfer. It increments or decrements the 16-bit address and decrements the count
   after every byte. The page stays fixed.
4. The channel reaches terminal count (**TC**) when the count register goes from `0000h` to `FFFFh`. The peripheral
   reports its own completion and can signal its IRQ. Check the peripheral result even when TC is set.

emuStudio models five CPU clocks per data byte and four per refresh grant. [PIT channel 1]({{ site.baseurl }}/ibmpcxt/pc-pit)
requests DMA channel 0 refresh. The DMA controller advances its registers and models bus occupancy for refresh.

## Channels and page registers

The disk IRQ and DMA settings live in the disk plugins. The table shows the default routing and the fixed
register addresses in emuStudio.

| Channel / preset use | Address, count and page ports |
|:---------------------|:------------------------------|
| 0 / PIT-driven DRAM refresh | Address `00h`, count `01h`, page `87h`. |
| 1 / unassigned | Address `02h`, count `03h`, page `83h`. |
| 2 / [floppy controller]({{ site.baseurl }}/ibmpcxt/pc-floppy) | Address `04h`, count `05h`, page `81h`. |
| 3 / [Xebec fixed-disk adapter]({{ site.baseurl }}/ibmpcxt/pc-disk) | Address `06h`, count `07h`, page `82h`. |

In emuStudio the page ports store bits 3–0 of the written byte. Reads at `80h`–`87h` return `FFh` and writes to
`80h` or `84h`–`86h` are ignored. The original IBM XT shares the `83h` page latch between channels 0 and 1.
The independent channel 0 page at `87h` is specific to the emulated board's mapping.

### Address and count

Compute the physical address as `(page & 0Fh) << 16 | offset`. The page holds address bits 19–16, and the
offset holds bits 15–0. If an increment crosses `FFFFh`, the next offset is `0000h` in the same page. A decrement
from `0000h` likewise goes to `FFFFh` in the same page. For an incrementing transfer starting at `2FFF0h`, move at
most 16 bytes before starting a separate transfer at `30000h`.

| Bytes to transfer | Initial count register |
|:------------------|:-----------------------|
| 1 | `0000h` |
| 512 | `01FFh` |
| 65,536 | `FFFFh` |

For `N` bytes, program `N − 1`. Use byte I/O and write any byte to port `0Ch` to start with the low byte. The
pointer is shared across all four channels and flips on every address or count read or write. Access low byte
first, then high byte, at the same port. Reads return the **current** address or count. Writes update both the
**base** and current register. Mask the channel during setup and coordinate access with any IRQ handler that
programs DMA.

## Control and status ports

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

### Status read at `08h`

| Bits | Meaning |
|:-----|:--------|
| 3–0 | Latched TC bits for channels 3–0. Reading `08h` clears all four TC bits. |
| 7–4 | Request bits for channels 3–0, including masked requests. Reading leaves these bits intact. |

For example, `08h` in the status byte means channel 3 reached TC. `80h` means channel 3 has a request.
A peripheral can end a transfer before TC. In emuStudio this leaves the residual count and mask in place.

### Command write at `08h`

emuStudio uses bits 2 and 4. The other fields below describe the physical 8237A.

| Bit | Meaning |
|:----|:--------|
| 0 | Enable memory-to-memory transfers. |
| 1 | Hold the channel 0 address during memory-to-memory transfers. |
| 2 | Disable the controller (`1`) or allow requests (`0`). The channel mask still applies. |
| 3 | Select compressed timing (`1`) or normal timing (`0`). |
| 4 | Rotate priority after a service grant (`1`) or keep the current priority order (`0`). Reset starts with channel 0 highest. |
| 5 | When set in normal timing, extend the write strobe. |
| 6 | DREQ polarity. `0` = active high, `1` = active low. |
| 7 | DACK polarity. `0` = active low, `1` = active high. |

With rotation on, the channel after the one just serviced has highest priority, wrapping from 3 to 0.
Single transfers rotate after each byte grant. A continuous transfer rotates when it finishes.

### Mode write at `0Bh`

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

## Read a fixed-disk sector by DMA

With the default Xebec adapter, a mounted image in Drive 0, and DMA enabled, read the first sector into physical
`28000h`. This uses page `02h`, offset `8000h`, and a 512-byte buffer within one page.

| Write in this order | Purpose |
|:--------------------|:--------|
| `0Ah` ← `07h` | Mask channel 3. |
| `0Ch` ← `00h` | Select the low byte for the next address write. |
| `0Bh` ← `47h` | Channel 3, single, device → RAM, increment, manual reload. |
| `82h` ← `02h` | Set the page. |
| `06h` ← `00h`, `80h` | Write the offset low byte, then high byte. |
| `07h` ← `FFh`, `01h` | Write the count minus one. |
| `0Ah` ← `03h` | Unmask channel 3. |

Enable Xebec DMA by writing `01h` to `323h`, select the controller with a write to `322h`, then send
`08 00 00 00 01 00` to `320h` using its command handshake. Wait for the result and read the completion byte.
See the [Xebec sector read]({{ site.baseurl }}/ibmpcxt/pc-disk#program-a-sector-read) for the polling sequence.

On success the sector occupies `28000h`–`281FFh`. DMA channel 3 shows `2:8200`, count `FFFFh` and **Masked**.
The first status read at `08h` has bit 3 set. Clear any earlier TC flags before a new operation if a driver
uses status to identify completion. To write the sector, use mode `4Bh` (RAM → device) and Xebec command `0Ah`.

## Configuration

This plugin has no plugin-specific configuration keys.

[dma-photo]: https://commons.wikimedia.org/wiki/File:IBM_XT_5160_motherboard.jpg
[dma-photo-license]: https://creativecommons.org/licenses/by-sa/4.0/
[ibm-dma]: https://old.vgamuseum.info/images/stories/doc/ibm/ibm5160techref.pdf#page=14
[ibm-dma-board]: https://old.vgamuseum.info/images/stories/doc/ibm/ibm5160techref.pdf#page=17
[intel-dma]: https://www.pcjs.org/documents/datasheets/intel/INTEL_8237A_DMA.pdf
