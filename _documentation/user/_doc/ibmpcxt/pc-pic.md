---
layout: default
title: Device "pc-pic"
description: "Read the 8259A PIC status window, find the IRQ and vector of each PC/XT device, send EOI, and program a timer interrupt."
nav_order: 11
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/pc-pic
---

{% include analytics.html category="IBMPCXT" %}

# Intel 8259A PIC

The `pc-pic` plugin emulates the Intel 8259A programmable interrupt controller (PIC) on the PC/XT system board.
Devices request interrupts on eight lines, IRQ 0–7. When the 8088 accepts an interrupt, the PIC returns the vector
of the highest-priority request, for example `08h` for the timer on IRQ 0.

![Intel P8259A interrupt controller chip from an IBM PC/XT, with the part number visible on top]({{ site.baseurl }}/assets/ibmpcxt/pc-pic-8259a-photo.jpg){: style="max-width: 470px; width: 100%; height: auto;" }

*Intel P8259A from a PC/XT. Photo by [Nixdorf][pic-photo]{:target="_blank"}, resized.
[CC BY-SA 3.0][pic-photo-license]{:target="_blank"}.*

The plugin covers the 8259A features that PC/XT software uses, with these limits:

- **One controller** at ports `20h`–`21h`. A cascade setup (ICW3) is accepted, but no second PIC exists.
- **Vector base** `08h` after reset, so IRQ 0–7 call `INT 08h`–`INT 0Fh` until software changes it.
- **Priority** is fixed (IRQ 0 highest) or rotating.
- **End of interrupt** is manual (nonspecific or specific) or automatic.
- **Readback and polling** return IRR, ISR, IMR, or the next pending IRQ.
- **Edge-latched requests only.** The level-trigger, buffered-mode, special fully nested, and special mask bits have
  no effect.
- **No spurious IRQ 7.** If no request is eligible when the CPU acknowledges, the PIC returns no vector.

## Original manuals

- [IBM Personal Computer XT Technical Reference, system board and interrupt routing (PDF)][ibm-pic]{:target="_blank"}
- [IBM hardware interrupt assignments (PDF)][ibm-irqs]{:target="_blank"}
- [Intel 8259A datasheet (PDF)][intel-pic]{:target="_blank"}

<span id="inspect-pic-status"></span>

## 8259A PIC Window

The device window shows which IRQs are waiting, blocked, and being handled. To open it:

1. On the **Emulator** tab, select **8259A PIC** under **Peripheral devices**.
2. Click **Show device...**.

The **8259A PIC** window opens. It refreshes every 100 ms while the emulation runs. The screenshot shows the PIC while
the CPU is paused inside the timer interrupt handler.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 527px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-pic-status.png" alt="8259A PIC window: Vectors 0x08 - 0x0F; Requested 0x02 with IRQ 1 set; Masked 0xBC with IRQ 7, 5, 4, 3, and 2 set; In service 0x01 with IRQ 0 set">
  <span class="circle" style="left: 32.67%; top: 4.78%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 96.9%; top: 19.57%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 97.66%; top: 26.18%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 96.52%; top: 32.69%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Vectors**. `0x08 - 0x0F`: IRQ 0 calls `INT 08h` and IRQ 7 calls `INT 0Fh`. |
| <span class="circle">2</span> | **Requested**. The interrupt request register (IRR). `0x02` = `0000 0010b`: IRQ 1 (keyboard) is pending. |
| <span class="circle">3</span> | **Masked**. The interrupt mask register (IMR). `0xBC` = `1011 1100b`: IRQ 7, 5, 4, 3, and 2 are masked. IRQ 6, 1, and 0 can interrupt. |
| <span class="circle">4</span> | **In service**. The in-service register (ISR). `0x01`: the IRQ 0 timer handler is running and has not sent EOI yet. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **8259A PIC** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window. The picture shows the PIC while DOS
waits for a key, so no interrupt is requested or in service.

<figure class="guide-screenshot" style="--screenshot-width: 615px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-pic-status-terminal.png" alt="8259A PIC window in the terminal version: Requested 0x00, Masked 0xBC, In service 0x00">
  <span class="circle" style="left: 32.05%; top: 21.98%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 96.83%; top: 48.19%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 96.83%; top: 64.57%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 86.59%; top: 69.66%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Vectors**. `0x08 - 0x0F`: IRQ 0 calls `INT 08h` and IRQ 7 calls `INT 0Fh`. |
| <span class="circle">2</span> | **Requested**. The interrupt request register (IRR). `0x00`: no interrupt is pending. |
| <span class="circle">3</span> | **Masked**. The interrupt mask register (IMR). `0xBC` = `1011 1100b`: IRQ 7, 5, 4, 3, and 2 are masked. IRQ 6, 1, and 0 can interrupt. |
| <span class="circle">4</span> | **In service**. The in-service register (ISR). `0x00`: no interrupt handler is running. |

</div>
</div>

Each row has one column per line, from **IRQ 7** down to **IRQ 0**. A set bit shows a bold `1`, a clear bit a dimmed
`0`. **Value** shows the whole row as one byte.

### Predict the next interrupt

Read the three rows together to see what the CPU handles next. For the screenshot above:

1. The timer handler (IRQ 0) is in service. IRQ 1 has a lower priority, so it waits although it is unmasked.
2. The timer handler sends EOI. **In service** changes to `0x00`.
3. When the CPU next accepts an interrupt, the PIC returns vector `09h` for IRQ 1. **Requested** changes to `0x00` and
   **In service** to `0x02`.
4. If the floppy controller raises IRQ 6 while the keyboard handler runs, **Requested** changes to `0x40`. IRQ 6 waits
   until the keyboard handler sends EOI, then follows with vector `0Eh`.

{: .note }
> A masked line still records requests. If IRQ 5 were raised now, IRR bit 5 would be set, but the PIC would deliver
> it only after software clears IMR bit 5.

## Find the IRQ and vector of a device

Each device in the PC/XT preset raises one IRQ line. The PIC adds the IRQ number to the vector base `08h`, and the
CPU reads the handler address from the interrupt vector table at physical address vector × 4.

![Eight IRQ lines enter the 8259A: IRQ 0 from PIT channel 0, IRQ 1 from the keyboard, IRQ 2 free, IRQ 3 from COM2, IRQ 4 from COM1, IRQ 5 from the fixed disk, IRQ 6 from the floppy controller, and IRQ 7 from the parallel printer. They leave as vectors INT 08h to INT 0Fh, whose handler addresses are stored at 00020h to 0003Ch.]({{ site.baseurl }}/assets/ibmpcxt/pc-pic-routing.svg){: style="max-width: 556px; width: 100%; height: auto;" }

| IRQ | Vector | IVT entry | Device in the preset |
|:----|:-------|:----------|:---------------------|
| 0 | `08h` | `00020h` | [8253 PIT]({{ site.baseurl }}/ibmpcxt/pc-pit) channel 0, 18.2 times per second. |
| 1 | `09h` | `00024h` | [XT keyboard]({{ site.baseurl }}/ibmpcxt/ibm-xt-board#xt-keyboard), once per scan code. |
| 2 | `0Ah` | `00028h` | Free. Available on the expansion bus. |
| 3 | `0Bh` | `0002Ch` | [COM2]({{ site.baseurl }}/ibmpcxt/pc-serial) at `2F8h`, while modem control `2FCh` bit 3 (OUT2) is set. |
| 4 | `0Ch` | `00030h` | [COM1]({{ site.baseurl }}/ibmpcxt/pc-serial) at `3F8h`, while modem control `3FCh` bit 3 (OUT2) is set. |
| 5 | `0Dh` | `00034h` | [Fixed disk adapter]({{ site.baseurl }}/ibmpcxt/pc-disk) at `320h`–`323h`, while mask register `323h` bit 1 is set. |
| 6 | `0Eh` | `00038h` | [Floppy controller]({{ site.baseurl }}/ibmpcxt/pc-floppy), while DOR `3F2h` bit 3 is set. |
| 7 | `0Fh` | `0003Ch` | [Parallel printer]({{ site.baseurl }}/ibmpcxt/pc-parallel), any of its three ports, while control bit 4 is set. |

The fixed disk raises its IRQ only when its option ROM is installed. To change the fixed disk or floppy IRQ, choose
**Emulation → Settings...**, select **PC fixed disks** or **PC floppy drives**, and set **Interrupt request line**. The
BIOS expects 5 and 6. The NMI uses vector `02h` and bypasses the PIC; the 8087 coprocessor reports errors there.

## Initialize the PIC like the BIOS

At power-on, the BIOS writes three initialization command words (ICWs) and then a mask. GLaBIOS in the preset and
the original IBM XT BIOS use the same values:

```asm
cli
mov al, 13h      ; ICW1: single PIC, ICW4 follows
out 20h, al
mov al, 08h      ; ICW2: vectors 08h-0Fh
out 21h, al
mov al, 09h      ; ICW4: 8088 mode, manual EOI
out 21h, al
mov al, 0FEh     ; OCW1: allow IRQ 0 only
out 21h, al
sti
```

After the last write, the **8259A PIC** window shows **Vectors** `0x08 - 0x0F` and **Masked** `0xFE`. The
plugin decodes only the bits it implements:

| Word | Value | Bits used by the plugin |
|:-----|:------|:------------------------|
| ICW1 | `13h` = `0001 0011b` | Bit 4 starts initialization and clears IRR, ISR, and IMR. Bit 1 = 1 selects a single PIC. Bit 0 = 1 announces ICW4. Bit 3 (edge or level) is ignored. |
| ICW2 | `08h` | Bits 7–3 set the vector base. Bits 2–0 are ignored, so `0Fh` would also give base `08h`. |
| ICW4 | `09h` = `0000 1001b` | Only bit 1 (automatic EOI) is used. It is 0, so handlers must send EOI. Bit 3 selects buffered mode on the IBM board and has no effect here. |

{: .warning }
> ICW1 clears the mask, so all eight lines are unmasked until the OCW1 write. Keep interrupts disabled with `CLI`
> until the mask is set.

## Send EOI from an interrupt handler

In manual EOI mode, the ISR bit of a running handler blocks its own IRQ and all lower-priority IRQs. Each handler
therefore ends with a nonspecific EOI:

```asm
mov al, 20h      ; OCW2: nonspecific EOI
out 20h, al
iret
```

The PIC clears the highest-priority set ISR bit. In the screenshot above, this would change **In service** from `0x01`
to `0x00`. Service the device before the EOI, and save any registers the handler changes.

{: .tip }
> To clear one named line instead, send `60h` + IRQ, for example `66h` for IRQ 6. With automatic EOI (ICW4 `0Bh`),
> the PIC sets no ISR bit and handlers skip the EOI.

## Program a timer interrupt

This bare-metal example routes IRQ 0 to vector `60h` and counts three timer interrupts. It replaces the PIC setup,
timer channel 0, and interrupt vector `60h`, so run it as a standalone program, not under DOS.

| Write sequence | Purpose |
|:---------------|:--------|
| `20h` ← `13h`, `21h` ← `60h`, `21h` ← `09h` | Single PIC, vectors `60h`–`67h`, 8088 mode, manual EOI. |
| `21h` ← `FEh` | Unmask IRQ 0 and mask IRQ 1–7. |
| `43h` ← `36h`, `40h` ← `00h` then `00h` | PIT channel 0, mode 3, reload 65,536: 18.2 interrupts per second. |

```asm
org 1000h
start: cli
       xor ax, ax
       mov ss, ax
       mov sp, 9000h
       mov es, ax
       mov es:[0182h], ax          ; vector 60h segment = 0000h
       mov ax, offset tick
       mov es:[0180h], ax          ; vector 60h offset

       mov al, 13h                 ; ICW1
       out 20h, al
       mov al, 60h                 ; ICW2: vectors 60h-67h
       out 21h, al
       mov al, 09h                 ; ICW4
       out 21h, al
       mov al, 0FEh                ; OCW1: IRQ 0 only
       out 21h, al

       mov al, 36h                 ; PIT channel 0, mode 3
       out 43h, al
       xor al, al
       out 40h, al                 ; reload low byte
       out 40h, al                 ; reload high byte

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
       mov al, 20h                 ; nonspecific EOI
       out 20h, al
       pop ax
       iret
end start
```

The vector entry at physical `00180h` (`60h` × 4) holds the offset of `tick`, and the entry at `00182h` holds
segment `0000h`. Because the program starts at `org 1000h`, this pair points to the handler at physical `01000h`
and up. To run it:

1. Assemble and load the program as described in
   [Assemble and run your own program]({{ site.baseurl }}/ibmpcxt/as-8086#assemble-and-run-your-own-program).
2. Click **Reset emulation**, then **Run emulation**. After three ticks, about 0.16 s of emulated time, the CPU stops
   at the final `HLT`.
3. Open the **8259A PIC** window. It shows **Vectors** `0x60 - 0x67`, **Masked** `0xFE`, and **In service** `0x00`. The
   **CPU status / registers** panel shows `BX` = `0003`.

The handler shares `BX` with the main loop to keep the example short. `IRET` restores the CPU flags, including the
interrupt flag. A software `INT 60h` calls the same handler directly and bypasses the PIC.

## Programming reference

This section lists every port and command word that the plugin implements. Use byte I/O on both ports.

### Ports

| Port | Read | Write |
|:-----|:-----|:------|
| `20h` | IRR or ISR, as selected by OCW3. After a poll command, the poll result. | ICW1 (bit 4 set), OCW2 (bits 4–3 = `00`), or OCW3 (bits 4–3 = `01`). |
| `21h` | IMR. | ICW2, ICW3, and ICW4 during initialization. OCW1 (the mask) afterward. |

After reset or ICW1, IRR, ISR, and IMR are `00h`, priority starts at IRQ 0, reads of `20h` return IRR, and EOI is
manual. Reset also sets vector base `08h`.

### Initialization command words

Write ICW1 to `20h`, then the remaining words to `21h` in order. ICW3 follows only when ICW1 bit 1 is 0, and ICW4
only when ICW1 bit 0 is 1.

| Word | Original 8259A fields | Plugin behavior |
|:-----|:----------------------|:----------------|
| **ICW1** | Bit 4 = 1 marks ICW1. Bit 3 selects level (1) or edge (0) triggering. Bit 2 selects a 4- or 8-byte call interval for MCS-80/85. Bit 1 selects single (1) or cascade (0). Bit 0 requests ICW4. Bits 7–5 are MCS-80/85 address bits. | Uses bits 4, 1, and 0. Requests are always edge-latched. |
| **ICW2** | Bits 7–3 select the vector base in 8086/8088 mode. | Base = value AND `F8h`. |
| **ICW3** | Cascade wiring: slave inputs on a master, or the ID of a slave. | Read and discarded. The plugin stays a single PIC. |
| **ICW4** | Bit 0 = 8086/8088 mode. Bit 1 = automatic EOI. Bit 3 = buffered mode, with bit 2 selecting master or slave. Bit 4 = special fully nested mode. | Uses bit 1 only. Always returns 8088 vectors. |

### Masks (OCW1)

Write the mask to `21h` after initialization. A set bit blocks its IRQ, for example `FEh` allows only IRQ 0, `00h`
allows all, and `FFh` blocks all. To change one line, read `21h`, set or clear its bit, and write the result back.
Masking a line keeps its IRR and ISR bits.

### EOI and priority commands (OCW2)

Write OCW2 to `20h`. Bits 7–5 select the command, bits 4–3 are `00`, and bits 2–0 carry the IRQ number for commands
that name a line.

| Value | Operation |
|:------|:----------|
| `20h` | Nonspecific EOI. Clears the highest-priority set ISR bit. |
| `60h` + IRQ | Specific EOI. Clears the ISR bit of the named line. |
| `A0h` | Nonspecific EOI and rotate. The cleared line becomes lowest priority. |
| `E0h` + IRQ | Specific EOI and rotate. Clears the named ISR bit and makes that line lowest priority. |
| `C0h` + IRQ | Set the named line to lowest priority without clearing any ISR bit. |
| `80h` | Enable rotation on automatic EOI. If an ISR bit is set, the plugin also rotates once, making the highest-priority in-service line lowest priority. |
| `00h` | Disable rotation on automatic EOI. |
| `40h` | No operation. |

After rotation, the line after the lowest-priority line becomes highest, wrapping from IRQ 7 to IRQ 0. For example,
`C3h` makes IRQ 3 lowest, so the order becomes IRQ 4, 5, 6, 7, 0, 1, 2, 3.

### Read registers or poll (OCW3)

Write OCW3 to `20h` with bit 3 set and bit 4 clear. Bit 1 = 1 changes the read selection to bit 0: IRR (0) or
ISR (1). Bit 2 = 1 requests a poll. Bits 6–5 (special mask mode) are ignored.

| Write to `20h` | Next read of `20h` |
|:---------------|:-------------------|
| `0Ah` | IRR. The selection stays until changed or reset. |
| `0Bh` | ISR. The selection stays until changed or reset. |
| `0Ch` | Poll once. `00h` means no eligible request. Otherwise bit 7 is set and bits 2–0 hold the IRQ. |

Reading IRR or ISR changes nothing. A poll acknowledges the request like the CPU does: it clears the IRR bit and,
with manual EOI, sets the ISR bit. Service the device and send EOI as in a handler. Keep `CLI` while polling so the
CPU does not take the same IRQ first. A read of `21h` returns the mask and leaves a pending poll armed.

## Configuration

The PIC has no settings. Software sets it up through ports `20h` and `21h`.

[pic-photo]: https://commons.wikimedia.org/wiki/File:Intel_8259A_IRQ_chip.JPG
[pic-photo-license]: https://creativecommons.org/licenses/by-sa/3.0/
[ibm-pic]: https://old.vgamuseum.info/images/stories/doc/ibm/ibm5160techref.pdf#page=16
[ibm-irqs]: https://old.vgamuseum.info/images/stories/doc/ibm/ibm5160techref.pdf#page=19
[intel-pic]: https://bitsavers.trailing-edge.com/components/intel/_dataBooks/1979_Intel_Peripheral_Design_Handbook.pdf#page=95
