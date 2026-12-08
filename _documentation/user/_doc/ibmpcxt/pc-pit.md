---
layout: default
title: Device "pc-pit"
description: "Program the PC/XT Intel 8253 timer, including counter ports, latch commands, gate inputs, and all six timing modes."
nav_order: 12
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/pc-pit
---

{% include analytics.html category="IBMPCXT" %}

# Intel 8253 PIT

The `pc-pit` plugin emulates the PC/XT's Intel 8253 programmable interval timer. Its three independent 16-bit
counters drive the system tick, DMA refresh, and speaker. Each channel has its own reload value, gate and output.

![Original IBM 5160 motherboard detail showing the AMD P8253-5 timer at U26, directly above the 8259A interrupt controller]({{ site.baseurl }}/assets/ibmpcxt/pc-pit-8253-photo.jpg){: style="max-width: 470px; width: 100%; height: auto;" }

*The AMD P8253-5 at U26 is the 8253-compatible timer on this IBM 5160 board. Photo by
[Mister rf][pit-photo]{:target="_blank"}, cropped. [CC BY-SA 4.0][pit-photo-license]{:target="_blank"}.*

## Original manuals

- [IBM Personal Computer XT Technical Reference, system timers (PDF)][ibm-pit]{:target="_blank"}
- [IBM speaker interface (PDF)][ibm-pit-speaker]{:target="_blank"}
- [Intel 8253 and 8253-5 datasheet (PDF)][intel-pit]{:target="_blank"}
- [Intel timing diagrams (PDF)][intel-pit-timing]{:target="_blank"}

<span id="inspect-timer-status"></span>

## PC PIT Window

On the **Emulator** tab, select **Intel 8253 PIT** and click **Show device...**. The window refreshes every
100 ms and stays open while you run or step the emulator.

<figure class="guide-screenshot" style="--screenshot-width: 600px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-pit-live-status.png" alt="PIT status window showing decimal, hexadecimal, and binary counts stacked for each channel">
  <span class="circle" style="left: 15%; top: 8%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 39%; top: 24%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 63%; top: 24%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 94%; top: 24%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Channel**. Identify the counter on each row. |
| <span class="circle">2</span> | **Mode**. Read the programmed timer mode. |
| <span class="circle">3</span> | **Counting**. Check whether the channel counts in binary or BCD. |
| <span class="circle">4</span> | **Count**. Read the live counter in decimal, hexadecimal, or binary. |

| Field | What it shows |
|:------|:--------------|
| **Channel** | Counter 0, 1, or 2. |
| **Mode** | Active mode, `0`–`5`. Encodings 6 and 7 display as 2 and 3. |
| **Counting** | Binary or packed BCD, as programmed by the guest. |
| **Count** | **Dec** shows the numeric count. **Hex** and **Bin** show the 16-bit register value, with packed digits in BCD mode. |

The status window leaves guest latches and the byte-read sequence intact.

At emuStudio reset, the counters start unloaded in mode 0, with binary low-byte-then-high-byte access and no
latched values. The BIOS can reprogram them before guest software starts.

## How the timer connects

![The motherboard supplies the PIT clock to all three counters. Channel 0 drives PIC IRQ 0, channel 1 requests DMA channel 0 refresh, and channel 2 feeds the speaker. PPI port 61h bit 0 controls the channel 2 gate.]({{ site.baseurl }}/assets/ibmpcxt/pc-pit-routing.svg){: style="max-width: 556px; width: 100%; height: auto;" }

emuStudio advances all three channels once per four CPU clocks, including clocks spent on DMA bus cycles. At the
preset's 4.773 MHz this gives a PIT input of **1,193,250 Hz**, about **0.838 µs per tick**. The original XT's input
is about **1,193,182 Hz**, derived from the motherboard crystal.

| Channel / data port | Gate and output in the PC/XT |
|:--------------------|:-----------------------------|
| 0 / `40h` | Gate tied high. Timer events raise IRQ 0 through the [8259A PIC]({{ site.baseurl }}/ibmpcxt/pc-pic). The IBM BIOS uses mode 3 with a reload of 65,536, about 18.2 ticks per second. |
| 1 / `41h` | Gate tied high. Timer events request RAM refresh on [DMA channel 0]({{ site.baseurl }}/ibmpcxt/pc-dma). The IBM BIOS uses mode 2 with a reload of 18, one request about every 15.1 µs. |
| 2 / `42h` | Port `61h` bit 0 drives the gate. **OUT 2** goes to the [speaker path]({{ site.baseurl }}/ibmpcxt/pc-speaker), which `61h` bit 1 enables. Guest software chooses the timer mode and reload. |

For channels 0 and 1, emuStudio routes a terminal-count event at the end of each period in modes 2 and 3, or when
the count first expires in a one-shot or strobe mode. The channel 2 speaker and port readback use the output level
itself. The same channel 2 output can change while the speaker is muted.

## Program a counter

Use byte I/O. Write a control word to `43h`, then write the reload at the channel's data port (`40h`, `41h`, or
`42h`). Read the current count from the same data port using the configured byte order. In emuStudio, reads of
`43h` return `FFh`.

| Bits at `43h` | Meaning |
|:--------------|:--------|
| 7–6 | Channel select. `00` = 0, `01` = 1, `10` = 2. `11` is reserved on the 8253. emuStudio ignores that selection, including 8254 read-back commands. |
| 5–4 | Access format. `00` = latch the current count, `01` = low byte only, `10` = high byte only, `11` = low byte then high byte. |
| 3–1 | Operating mode (`000`–`101`). `110` selects mode 2 and `111` selects mode 3. These bits are ignored for a latch command. |
| 0 | `0` = binary, `1` = four packed BCD digits. Ignored for a latch command. |

| Reload format | What the write loads |
|:--------------|:---------------------|
| Low byte only | Supplied byte in bits 7–0, with a zero high byte. |
| High byte only | Supplied byte in bits 15–8, with a zero low byte. |
| Low then high | Both bytes to the same port. The first is buffered and the second applies the combined reload. |
| All written bytes zero | 65,536 ticks in binary or 10,000 ticks in BCD. |

For example, packed BCD `0125h` represents 125 ticks. Use decimal digits `0`–`9` in each nibble. emuStudio installs
the reload on the final byte write. Modes 1 and 5 then wait for a fresh gate edge. The physical timer synchronizes
writes to its clock. A reload written during a running period in modes 2 or 3 normally takes effect at the next period.

### Read a stable count

1. Finish any previous read of the same counter. With two-byte access, read both bytes in each transaction.
2. Write `00h`, `40h`, or `80h` to `43h` to latch channel 0, 1, or 2 respectively. The counter keeps running.
3. Read the channel's data port in the configured byte order. With two-byte access, the low and high bytes
   come from the same snapshot. A second latch command is ignored until the earlier snapshot is consumed.

In emuStudio a new mode control word discards a pending latch and partial write, resets byte order to the first
byte, and leaves the channel waiting for a complete reload. Coordinate access if another routine uses the same
channel. Two live reads can return a mixed value if a timer tick falls between them.

Mode 3 reads show the count within the current half-period. With a reload of five, emuStudio reads `5, 3, 1` while
**OUT** is high and `4, 2` while it is low. Use mode 0 or 2 for a count that drops by one per tick.

## Modes and gate behavior

The table gives emuStudio's timer behavior. In modes 1 and 5, load the count before pulsing the gate low then high
to trigger the countdown. In modes 2 and 3, use a reload of at least two ticks.

| Mode | Output and gate behavior |
|:-----|:-------------------------|
| `0` — Terminal count | Starts low, counts while **GATE** is high, then goes high at zero and stays high. A low gate pauses the count. |
| `1` — Hardware one-shot | Idles high. A rising gate starts counting from the reload value and drives **OUT** low until zero. A falling gate leaves the countdown running and another rising edge restarts it. |
| `2` — Rate generator | Repeats with **OUT** low for the final tick of each period. A low gate forces **OUT** high and stops counting. A rising gate restarts the period. |
| `3` — Square wave | Repeats high then low, with `ceil(N/2)` high ticks and `floor(N/2)` low ticks for reload `N`. A low gate stops counting and forces **OUT** high. A rising gate restarts the high phase. |
| `4` — Software strobe | A completed reload starts the countdown with **OUT** high. At zero, **OUT** goes low for one tick while the gate is high, then returns high. A low gate pauses the timer. |
| `5` — Hardware strobe | Idles high until a rising gate starts or restarts the countdown. At zero, **OUT** goes low for one tick, then returns high. The gate can fall while counting. |

![Timing diagram comparing mode 2 with its one-tick low pulse and mode 3 with three high ticks and two low ticks, both using a reload of five]({{ site.baseurl }}/assets/ibmpcxt/pc-pit-periods.svg){: style="max-width: 556px; width: 100%; height: auto;" }

In modes 2 and 3 the period is `N / PIT input frequency` and the output frequency is `PIT input frequency / N`.
In emuStudio, counts in the other modes display zero after expiry. For the original chip's clock-edge timing, see
the Intel diagrams under **Original manuals**.

## Time an interval on channel 2

Use channel 2 for a local delay so the BIOS tick and DMA refresh keep their configured rates. This standalone
emuStudio example latches a stopped count of `1000h` into `BX`, opens the gate, then polls **OUT 2** in mode 0.
The interval is about **3.43 ms** at the preset clock. `DX=0` means the timer expired and `DX=1` means the poll
timed out. The example changes only bits 0–1 of `61h` and leaves the speaker muted.

```asm
org 1000h
start: in al, 61h
       and al, 0FCh
       out 61h, al

       mov al, 0B0h
       out 43h, al
       xor al, al
       out 42h, al
       mov al, 10h
       out 42h, al

       mov al, 80h
       out 43h, al
       in al, 42h
       mov bl, al
       in al, 42h
       mov bh, al

       in al, 61h
       or al, 01h
       out 61h, al
       mov dx, 1
       mov cx, 0FFFFh
wait_out:
       in al, 62h
       test al, 10h
       jnz elapsed
       loop wait_out
       jmp stop
elapsed:
       xor dx, dx
stop:  in al, 61h
       and al, 0FCh
       out 61h, al
       cli
       hlt
end start
```

emuStudio exposes **OUT 2** on `62h` bit 4 while the speaker data bit is clear, and on bit 5 while it is set.
On the original IBM 5160, use bit 5 in either case. For a repeating tone, see the
[speaker example]({{ site.baseurl }}/ibmpcxt/pc-speaker#program-a-440-hz-tone). For a timer interrupt handler, see the
[PIC example]({{ site.baseurl }}/ibmpcxt/pc-pic#program-a-timer-interrupt).

## Configuration

This plugin has no plugin-specific configuration keys.

[pit-photo]: https://commons.wikimedia.org/wiki/File:IBM_XT_5160_motherboard.jpg
[pit-photo-license]: https://creativecommons.org/licenses/by-sa/4.0/
[ibm-pit]: https://old.vgamuseum.info/images/stories/doc/ibm/ibm5160techref.pdf#page=14
[ibm-pit-speaker]: https://old.vgamuseum.info/images/stories/doc/ibm/ibm5160techref.pdf#page=30
[intel-pit]: https://bitsavers.trailing-edge.com/components/intel/_dataBooks/1979_Intel_Peripheral_Design_Handbook.pdf#page=46
[intel-pit-timing]: https://bitsavers.trailing-edge.com/components/intel/_dataBooks/1979_Intel_Peripheral_Design_Handbook.pdf#page=51
