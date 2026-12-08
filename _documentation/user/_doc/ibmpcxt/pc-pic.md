---
layout: default
title: Device "pc-pic"
description: "Inspect PC/XT interrupt requests and program the Intel 8259A PIC, including masks, vectors, priority, polling, and EOI."
nav_order: 11
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/pc-pic
---

{% include analytics.html category="IBMPCXT" %}

# Intel 8259A PIC

The `pc-pic` plugin emulates the PC/XT's single Intel 8259A programmable interrupt controller. It latches
requests on eight IRQ lines and supplies a vector when the 8088 acknowledges an eligible interrupt.

![Intel P8259A interrupt controller chip from an IBM PC/XT, with the part number visible on top]({{ site.baseurl }}/assets/ibmpcxt/pc-pic-8259a-photo.jpg){: style="max-width: 470px; width: 100%; height: auto;" }

*Intel P8259A from a PC/XT. Photo by [Nixdorf][pic-photo]{:target="_blank"}, resized.
[CC BY-SA 3.0][pic-photo-license]{:target="_blank"}.*

## Original manuals

- [IBM Personal Computer XT Technical Reference, system board and interrupt routing (PDF)][ibm-pic]{:target="_blank"}
- [IBM hardware interrupt assignments (PDF)][ibm-irqs]{:target="_blank"}
- [Intel 8259A datasheet (PDF)][intel-pic]{:target="_blank"}

<span id="inspect-pic-status"></span>

## PC PIC Window

On the **Emulator** tab, select **Intel 8259A PIC** and click **Show device...**. The window refreshes every
100 ms while open. Each register shows its hex value and a `1` for each set IRQ bit. You can use the emulator
controls while the window is open.

<figure class="guide-screenshot" style="--screenshot-width: 630px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-pic-status.png" alt="PIC status showing the vector base, register values in hex, and individual bits from IRQ 7 through IRQ 0">
  <span class="circle" style="left: 23%; top: 11%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 21%; top: 47%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 21%; top: 62%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 21%; top: 77%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Vector base**. Read the base interrupt vector. |
| <span class="circle">2</span> | **IRR**. Inspect pending interrupt requests. |
| <span class="circle">3</span> | **IMR**. Inspect the mask bits for IRQ 0 through IRQ 7. |
| <span class="circle">4</span> | **ISR**. Inspect the interrupt levels currently in service. |

| Field | What it shows |
|:------|:--------------|
| **Vector base** | Vector for IRQ 0. The remaining IRQ vectors follow in order. |
| **Request (IRR)** | Pending requests, including masked IRQs. |
| **Mask (IMR)** | Disabled lines. A set bit blocks delivery and leaves the pending bit intact. |
| **In service (ISR)** | Acknowledged lines waiting for EOI. Automatic EOI leaves these bits clear. |

Bit `n` in IRR, IMR, or ISR corresponds to IRQ `n`. For example, `40h` marks IRQ 6. The plugin resets to base
`08h`, IRR/IMR/ISR `00h`, fixed priority starting at IRQ 0, IRR readback, and manual EOI. The BIOS can then change
these values.

## How an interrupt reaches the CPU

![PIT channel 0, the keyboard, the Xebec fixed-disk adapter, and the floppy controller feed separate IRQ lines into the 8259A. The PIC signals the 8088, which acknowledges it and uses the returned vector to look up the handler.]({{ site.baseurl }}/assets/ibmpcxt/pc-pic-routing.svg){: style="max-width: 556px; width: 100%; height: auto;" }

1. A device raises an IRQ, setting its bit in the Interrupt Request Register (**IRR**). Multiple requests on the
   same line before acknowledgement share one pending bit.
2. The PIC selects the highest-priority unmasked request. If another IRQ is in service, only a higher-priority
   request can preempt it. The default priority is IRQ 0 highest through IRQ 7 lowest.
3. When the 8088 accepts a maskable interrupt, acknowledgement clears the selected IRR bit and returns
   `vector base + IRQ`. In manual EOI mode, it also sets the corresponding In-Service Register (**ISR**) bit.
4. The CPU loads the handler address from the interrupt vector table at physical `00000h`. Each four-byte entry
   stores offset first, then segment. The handler services the device, sends End of Interrupt (**EOI**) to the PIC
   in manual EOI mode, and returns with `IRET`.

## IRQ assignments

The IBM BIOS uses vector base `08h`, so the IRQs use vectors `08h`–`0Fh`. These are the default routes in the
emuStudio PC/XT preset. The disk plugins can change their IRQ settings.

| IRQ / vector | Source in the preset |
|:-------------|:---------------------|
| 0 / `08h` | System tick from [8253 PIT channel 0]({{ site.baseurl }}/ibmpcxt/pc-pit). |
| 1 / `09h` | [XT keyboard]({{ site.baseurl }}/ibmpcxt/ibm-xt-board#xt-keyboard). |
| 2 / `0Ah` | Unassigned. |
| 3 / `0Bh` | Unassigned. |
| 4 / `0Ch` | Unassigned. |
| 5 / `0Dh` | [Xebec fixed-disk adapter]({{ site.baseurl }}/ibmpcxt/pc-disk), present when its option ROM is loaded. |
| 6 / `0Eh` | [Floppy controller]({{ site.baseurl }}/ibmpcxt/pc-floppy). |
| 7 / `0Fh` | Unassigned. |

The original PC/XT also makes IRQ 2–7 available on the expansion bus. A typical serial adapter uses IRQ 3 or 4,
and the IBM printer adapter uses IRQ 7 when its interrupt is enabled. NMI uses CPU vector `02h` and bypasses the PIC.

## I/O ports and initialization

Use byte I/O. Initialization Command Words (**ICWs**) set up the controller. Operation Command Words (**OCWs**)
change the mask, acknowledge completion, set priority, and select status reads during operation.

| Port | Reads and writes |
|:-----|:-----------------|
| `20h` | Reads the selected IRR or ISR, or consumes a poll request. Writes ICW1, OCW2, or OCW3. |
| `21h` | Reads the IMR. Writes the remaining ICWs during initialization and the IMR (OCW1) afterward. |

Starting ICW1 clears the pending and in-service bits, resets priority, clears the mask, and selects IRR reads.
With CPU interrupts disabled, write the required ICWs in order and set the intended IMR before enabling the CPU's
interrupt flag.

| Word / port | Fields and behavior |
|:------------|:--------------------|
| **ICW1** / `20h` | Bit 4 (`10h`) starts initialization. Bit 3 selects level (`1`) or edge (`0`) on the real chip. Bit 2 selects the MCS-80/85 call address interval of four (`1`) or eight (`0`) bytes. Bit 1 selects single (`1`) or cascade (`0`). Bit 0 requests ICW4. Bits 7–5 are MCS-80/85 address bits. emuStudio uses bits 4, 1, and 0 and latches edge-style requests. |
| **ICW2** / `21h` | Bits 7–3 select the base in 8088 mode. Bits 2–0 are ignored in that mode, so the base is aligned to eight vectors. |
| **ICW3** / `21h` | Present if ICW1 bit 1 is clear. On real cascaded hardware, a master uses bits 7–0 to identify slave inputs and a slave uses bits 2–0 for its ID. emuStudio consumes this byte and keeps a single controller. |
| **ICW4** / `21h` | Present if ICW1 bit 0 is set. Bit 0 selects 8086/8088 (`1`) or MCS-80/85 (`0`). Bit 1 enables automatic EOI. Bit 3 enables buffered operation, in which bit 2 selects master (`1`) or slave (`0`). Bit 4 enables special fully nested mode. Bits 7–5 are reserved. emuStudio uses bit 1 and always returns an 8088 vector. |

The IBM PC/XT BIOS initializes with `13h` to `20h`, followed by `08h` and `09h` to `21h`. This gives a single
edge-triggered controller, vectors `08h`–`0Fh`, and manual EOI. `09h` requests buffered operation on the IBM board.

## Masks, EOI, and priority

Write OCW1 at `21h` to replace the entire mask. `00h` unmasks every line. `FFh` masks every line. To change one
line while preserving the others, read the mask, set its bit to block it or clear its bit to allow it, and write
the result back. Masking a line leaves its IRR and ISR bits intact.

Write OCW2 at `20h`. Bits 7–5 choose rotation, level selection, and EOI. Bits 4–3 are zero. Bits 2–0 carry the IRQ
number for commands that select a level.

| Value | Operation |
|:------|:----------|
| `00h` | Disable rotation on automatic EOI. Keep the current priority order. |
| `20h` | Nonspecific EOI. Clear the highest-priority active ISR bit. |
| `40h` | No operation. |
| `60h` + IRQ | Specific EOI. Clear the ISR bit for the named line. |
| `80h` | Enable rotation on automatic EOI. In emuStudio, if an ISR bit is already set, this also moves the highest-priority in-service line to lowest priority immediately. |
| `A0h` | Nonspecific EOI and rotate. Move the cleared interrupt to lowest priority. |
| `C0h` + IRQ | Set the named line to lowest priority, without clearing its ISR bit. |
| `E0h` + IRQ | Specific EOI and rotate. Clear the named ISR bit and make that line lowest priority. |

After rotation, the line following the lowest-priority line is highest, wrapping from IRQ 7 to IRQ 0. In
automatic EOI mode, an acknowledgement leaves no ISR bit and the handler can omit EOI. Use manual EOI when an
active handler must block its own line and lower-priority lines until it finishes.

## Read registers or poll for an IRQ

Write OCW3 at `20h`. Bit 3 is set and bit 4 is clear. Bit 2 requests a poll. Bit 1 enables changing the ordinary
read selection, using bit 0 for IRR (`0`) or ISR (`1`). On the real chip, set bit 6 to update special mask mode
using bit 5 (`1` enables it, `0` disables it). emuStudio ignores bits 6–5. Bit 7 is unused.

| Write to `20h` | Read from `20h` afterward |
|:---------------|:---------------------------|
| `0Ah` | IRR. Selection persists until changed or reset. |
| `0Bh` | ISR. Selection persists until changed or reset. |
| `0Ch` | Poll once. `00h` means no eligible request. Otherwise bit 7 is set and bits 2–0 contain the acknowledged IRQ. |

Reading IRR or ISR leaves interrupts pending. Polling acknowledges one eligible request, so it clears its IRR
bit and sets its ISR bit in manual EOI mode. Service the device and issue EOI as for a CPU acknowledgement.
Subsequent reads return to the selected IRR or ISR. Reading `21h` still returns the mask and leaves a pending
poll armed. Use `CLI` while polling to keep the CPU from taking the same IRQ first.

On the physical 8259A, an acknowledgement sequence with a missing request can return a spurious IRQ 7. In
emuStudio an acknowledgement with no eligible IRQ supplies no vector.

## Program a timer interrupt

This bare-metal example routes IRQ 0 to vector `60h` and counts three timer interrupts. It replaces the running
configuration of the PIC, timer channel 0, and interrupt vector `60h`, so run it as a standalone PC/XT program.

| Write sequence | Purpose |
|:---------------|:--------|
| `20h` ← `13h`, `21h` ← `60h`, `21h` ← `09h` | Single PIC, vectors `60h`–`67h`, 8088 mode, manual EOI. |
| `21h` ← `FEh` | Unmask IRQ 0 and mask IRQ 1–7. |
| `43h` ← `36h`, `40h` ← `00h` then `00h` | PIT channel 0, mode 3, 65,536 ticks per period, about 18.2 interrupts per second. |

```asm
org 1000h
start: cli
       xor ax, ax
       mov ss, ax
       mov sp, 9000h
       mov es, ax
       mov es:[0182h], ax
       mov ax, offset tick
       mov es:[0180h], ax

       mov al, 13h
       out 20h, al
       mov al, 60h
       out 21h, al
       mov al, 09h
       out 21h, al
       mov al, 0FEh
       out 21h, al

       mov al, 36h
       out 43h, al
       xor al, al
       out 40h, al
       out 40h, al

       xor bx, bx
       sti
wait_tick:
       hlt
       cmp bx, 3
       jb wait_tick
       cli
       hlt

tick:  push ax
       inc bx
       mov al, 20h
       out 20h, al
       pop ax
       iret
end start
```

The editor loads the example at physical `01000h`. The vector stores segment `0000h` and the assembled offset
of `tick`. The handler shares `BX` with the main loop. In a general-purpose handler, preserve registers the
interrupted code owns and acknowledge the device before sending PIC EOI. `IRET` restores the CPU flags,
including the interrupt flag. A software `INT 60h` calls the handler directly and bypasses PIC acknowledgement.

## Configuration

This plugin has no plugin-specific configuration keys.

[pic-photo]: https://commons.wikimedia.org/wiki/File:Intel_8259A_IRQ_chip.JPG
[pic-photo-license]: https://creativecommons.org/licenses/by-sa/3.0/
[ibm-pic]: https://old.vgamuseum.info/images/stories/doc/ibm/ibm5160techref.pdf#page=16
[ibm-irqs]: https://old.vgamuseum.info/images/stories/doc/ibm/ibm5160techref.pdf#page=19
[intel-pic]: https://bitsavers.trailing-edge.com/components/intel/_dataBooks/1979_Intel_Peripheral_Design_Handbook.pdf#page=95
