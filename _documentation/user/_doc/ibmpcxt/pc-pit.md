---
layout: default
title: Device "pc-pit"
description: "Read the 8253 PIT status window, calculate reload values, and program the PC/XT timer channels, latches, gates, and modes."
nav_order: 12
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/pc-pit
---

{% include analytics.html category="IBMPCXT" %}

# Intel 8253 PIT

The `pc-pit` plugin emulates the Intel 8253 programmable interval timer (PIT) of the PC/XT. Its three 16-bit
counters run at 1,193,250 Hz in the preset. They produce the 18.2 Hz system tick, the memory refresh requests,
and the speaker tone.

![Original IBM 5160 motherboard detail showing the AMD P8253-5 timer at U26, directly above the 8259A interrupt controller]({{ site.baseurl }}/assets/ibmpcxt/pc-pit-8253-photo.jpg){: style="max-width: 470px; width: 100%; height: auto;" }

*The AMD P8253-5 at U26 is the 8253-compatible timer on this IBM 5160 board. Photo by
[Mister rf][pit-photo]{:target="_blank"}, cropped. [CC BY-SA 4.0][pit-photo-license]{:target="_blank"}.*

The plugin implements the full 8253 programming model, wired as on the XT board:

- **Three channels** with data ports `40h`, `41h`, and `42h` and control port `43h`.
- **All six modes**, 0–5, with binary or BCD counting.
- **Latch command** for stable two-byte reads.
- **Clock from the CPU**: the board advances the counters once every 4 CPU cycles.
- **Fixed wiring**: channel 0 raises IRQ 0, channel 1 requests DMA refresh, and channel 2 drives the speaker.
- **Limits**: a new reload takes effect at once, port `43h` reads `FFh`, and 8254 read-back commands are
  ignored.

## Original manuals

- [IBM Personal Computer XT Technical Reference, system timers (PDF)][ibm-pit]{:target="_blank"}
- [IBM speaker interface (PDF)][ibm-pit-speaker]{:target="_blank"}
- [Intel 8253 and 8253-5 datasheet (PDF)][intel-pit]{:target="_blank"}
- [Intel timing diagrams (PDF)][intel-pit-timing]{:target="_blank"}

<span id="inspect-timer-status"></span>

## 8253 PIT Window

The device window shows the mode and live count of each channel. To open it:

1. On the **Emulator** tab, select **8253 PIT** under **Peripheral devices**.
2. Click **Show device...**.

The **8253 PIT** window opens. It refreshes every 100 ms while you run or step the emulator. Reading the window does not
disturb latched counts or the byte order of guest reads.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 640px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-pit-live-status.png" alt="8253 PIT window. Channel 0: mode 3: Square wave, Binary, count 37068, register 0x90CC. Channel 1: mode 2: Rate generator, Binary, count 15, register 0x000F. Channel 2: mode 3: Square wave, Binary, count 1180, register 0x049C.">
  <span class="circle" style="left: 5.02%; top: 14.56%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 27.45%; top: 14.56%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 54.09%; top: 14.56%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 64.01%; top: 14.56%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 29.32%; top: 20.87%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 63.15%; top: 26.97%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Channel**. One row per counter: 0, 1, and 2. |
| <span class="circle">2</span> | **Mode**. Channel 0 runs `3: Square wave`, the BIOS setting for the system tick. |
| <span class="circle">3</span> | **Counting**. **Binary** on all three channels. **BCD** appears after a control word with bit 0 set. |
| <span class="circle">4</span> | **Count**. The live count in decimal. **Register** and **Binary** show the same value in hexadecimal and binary. Channel 0 is at 37068 (`0x90CC`): 18,534 ticks, about 15.5 ms, before **OUT 0** changes level. |
| <span class="circle">5</span> | Channel 1 runs `2: Rate generator` and counts from 18 down to 1. At count 15, the next refresh request comes in 15 ticks, about 12.6 µs. |
| <span class="circle">6</span> | Channel 2, the speaker channel, holds 1180 (`0x049C`) in mode 3. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **8253 PIT** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window. The picture is from another run, so
the counts differ.

<figure class="guide-screenshot" style="--screenshot-width: 786px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-pit-live-status-terminal.png" alt="8253 PIT window in the terminal version with one row for each channel">
  <span class="circle" style="left: 4.54%; top: 40.81%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 28.58%; top: 37.04%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 55.15%; top: 40.81%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 60.88%; top: 55.89%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 32.02%; top: 52.12%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 63.17%; top: 67.2%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Channel**. One row per counter: 0, 1, and 2. |
| <span class="circle">2</span> | **Mode**. Channel 0 runs `3: Square wave`, the BIOS setting for the system tick. |
| <span class="circle">3</span> | **Counting**. **Binary** on all three channels. **BCD** appears after a control word with bit 0 set. |
| <span class="circle">4</span> | **Count**. The live count in decimal. **Register** and **Binary** show the same value in hexadecimal and binary. Channel 0 is at 46186 (`0xB46A`). |
| <span class="circle">5</span> | Channel 1 runs `2: Rate generator` and counts from 18 down to 1, here 12. |
| <span class="circle">6</span> | Channel 2, the speaker channel, holds 1180 (`0x049C`) in mode 3. |

</div>
</div>

### Check that a channel is running

Watch the **Count** column for a few refreshes. A running channel shows a new value at each refresh. A count that
stays the same means one of these:

- The channel has a control word but no reload yet.
- In modes 0, 2, 3, and 4, the gate is low. Only channel 2 has a controllable gate, `61h` bit 0.
- In modes 1 and 5, no rising gate edge has started the count yet.
- In modes 0, 1, 4, and 5, the count has expired and shows 0.

In mode 3, the count drops by 2 per tick. For an even reload `N`, it runs from `N` down to 2 twice per period: once
while **OUT** is high and once while it is low. Channel 0 therefore shows only even values.

## Calculate a reload value

Each channel divides its input clock by a reload value `N`. In modes 2 and 3, the output repeats every `N` ticks:

- Frequency = 1,193,250 Hz / `N`
- Period = `N` × 0.838 µs

The input is always one quarter of the CPU clock. At the preset CPU clock of 4,773 kHz, that is 4,773,000 / 4 =
1,193,250 Hz. The original XT derives 1,193,182 Hz from its 14.31818 MHz crystal, so the same reload gives nearly the
same timing. The BIOS programs channels 0 and 1, and software programs channel 2 for each tone:

| Channel | Use | Mode | Reload `N` | Frequency | Period |
|:--------|:----|:-----|:-----------|:----------|:-------|
| 0 | System tick, IRQ 0 | 3 | 65,536, written as `0000h` | 18.2 Hz | 54.9 ms |
| 1 | Memory refresh, DMA channel 0 | 2 | 18 | 66.3 kHz | 15.08 µs |
| 2 | Speaker, A4 tone | 3 | 2,712 = `0A98h` | 440.0 Hz | 2.27 ms |

For example, a 440 Hz tone needs `N` = 1,193,250 / 440 = 2,711.9. Round to 2,712, which is `0A98h`, and write the
low byte `98h` before the high byte `0Ah`.

## How the channels connect

The three channels share one clock but have different gates and outputs on the XT board.

![The CPU clock divided by 4 gives 1,193,250 Hz for all three channels. Channel 0 has its gate tied high and its output raises IRQ 0 every 54.9 ms. Channel 1 has its gate tied high and requests a DMA channel 0 refresh every 15.08 µs. Channel 2 has its gate on port 61h bit 0; an AND gate combines its output with port 61h bit 1 to drive the speaker and can be read back on port 62h bit 5.]({{ site.baseurl }}/assets/ibmpcxt/pc-pit-routing.svg){: style="max-width: 556px; width: 100%; height: auto;" }

| Channel | Data port | Gate | Output goes to |
|:--------|:----------|:-----|:---------------|
| 0 | `40h` | Tied high. | IRQ 0 on the [8259A PIC]({{ site.baseurl }}/ibmpcxt/pc-pic), once per period in modes 2 and 3, or when the count expires in the other modes. |
| 1 | `41h` | Tied high. | A refresh request on [DMA channel 0]({{ site.baseurl }}/ibmpcxt/pc-dma), with the same timing as channel 0. |
| 2 | `42h` | Port `61h` bit 0. Low after reset. | The [speaker]({{ site.baseurl }}/ibmpcxt/pc-speaker), through an AND gate with `61h` bit 1. Port `62h` bit 5 reads the output level directly. |

Because `62h` bit 5 reads **OUT 2** before the AND gate, software can use channel 2 as a silent timer: keep `61h`
bit 1 clear and poll bit 5.

## Program a counter

A channel starts counting after one control word and its reload bytes. For example, the BIOS starts the system
tick like this:

1. Write `36h` to `43h`. `36h` = `00 11 011 0b`: channel 0, low byte then high byte, mode 3, binary.
2. Write the reload low byte, `00h`, to `40h`.
3. Write the reload high byte, `00h`, to `40h`. The reload `0000h` means 65,536.

After the third write, the **8253 PIT** window shows channel 0 in `3: Square wave`, and IRQ 0 arrives every
54.9 ms.

```asm
mov al, 36h      ; channel 0, low/high, mode 3, binary
out 43h, al
xor al, al
out 40h, al      ; low byte
out 40h, al      ; high byte: reload 65,536
```

The control word at `43h` has four fields:

| Bits | Meaning |
|:-----|:--------|
| 7–6 | Channel: `00` = 0, `01` = 1, `10` = 2. `11` is ignored, including 8254 read-back commands. |
| 5–4 | Access: `00` = latch the count, `01` = low byte only, `10` = high byte only, `11` = low byte then high byte. |
| 3–1 | Mode `000`–`101`. `110` selects mode 2 and `111` selects mode 3. Ignored for a latch command. |
| 0 | `0` = binary, `1` = four packed BCD digits. Ignored for a latch command. |

The access field decides how the data port bytes form the reload:

| Access | What the write loads |
|:-------|:---------------------|
| Low byte only | The byte in bits 7–0, with a zero high byte. |
| High byte only | The byte in bits 15–8, with a zero low byte. For example, `10h` loads 4,096. |
| Low then high | Two bytes to the same port. The plugin applies the reload after the second byte. |
| All bytes zero | 65,536 ticks in binary, or 10,000 ticks in BCD. |

In BCD, each nibble holds one decimal digit, so `0125h` loads 125 ticks. A control word stops the channel until
its reload is complete and discards a pending latch or half-written reload. The plugin starts counting from the new
reload at once. In modes 2 and 3, the original chip finishes the current period or half-period first. Modes 1 and 5
wait for a rising gate edge after the reload.

### Read a stable count

A two-byte read can tear if a tick falls between the bytes. Latch the count first:

1. Finish any earlier read of the same channel, so the next byte read is the low byte.
2. Write `00h`, `40h`, or `80h` to `43h` to latch channel 0, 1, or 2. The channel keeps counting.
3. Read the data port twice: low byte, then high byte. Both bytes come from the same snapshot.

```asm
mov al, 00h      ; latch channel 0
out 43h, al
in al, 40h       ; low byte
mov ah, al
in al, 40h       ; high byte
xchg al, ah      ; AX = latched count
```

A second latch command is ignored until the first snapshot is read. In mode 3, the latched value is the displayed
count, which steps by 2.

## Modes and gate behavior

The six modes differ in how **OUT** behaves and in how the gate starts or pauses the count. In modes 1 and 5, load
the count first, then pulse the gate low and high to start. Only channel 2 can do that, so only channel 2 can use
modes 1 and 5. In modes 2 and 3, use a reload of at least 2.

| Mode | Window label | Output and gate behavior |
|:-----|:-------------|:-------------------------|
| `0` | **0: Interrupt on terminal count** | Starts low, counts while the gate is high, goes high at zero and stays high. A low gate pauses the count. |
| `1` | **1: Hardware one-shot** | Idles high. A rising gate starts the count and drives **OUT** low until zero. Another rising edge restarts it. |
| `2` | **2: Rate generator** | Repeats every `N` ticks, with **OUT** low only while the count is 1. A low gate forces **OUT** high and stops counting. A rising gate restarts the period. |
| `3` | **3: Square wave** | Repeats every `N` ticks: high for `ceil(N/2)` ticks, low for `floor(N/2)`. A low gate forces **OUT** high and stops counting. A rising gate restarts the high phase. |
| `4` | **4: Software strobe** | Starts after the reload with **OUT** high. At zero, **OUT** goes low for one tick, then returns high. A low gate pauses the count. |
| `5` | **5: Hardware strobe** | Idles high until a rising gate starts or restarts the count. At zero, **OUT** goes low for one tick, then returns high. |

The diagram compares the two periodic modes with the same reload of 5. The count values are those the window and a
latched read show.

![Timing diagram over 10 ticks for reload 5. Mode 2 counts 5, 4, 3, 2, 1 and drives OUT low only during count 1. Mode 3 shows counts 5, 3, 1 with OUT high for 3 ticks, then 4, 2 with OUT low for 2 ticks. Both repeat every 5 ticks, 4.19 µs at 1,193,250 Hz.]({{ site.baseurl }}/assets/ibmpcxt/pc-pit-periods.svg){: style="max-width: 556px; width: 100%; height: auto;" }

For the original chip's clock-edge timing, see the Intel timing diagrams under [Original manuals](#original-manuals).

## Time an interval on channel 2

Channel 2 can time a delay without changing the system tick or memory refresh. This standalone example loads
mode 0 with reload `1000h` (4,096 ticks, 3.43 ms), latches the stopped count into `BX`, opens the gate, and polls
**OUT 2** on `62h` bit 5. The speaker stays silent because `61h` bit 1 stays clear.

```asm
org 1000h
start: in al, 61h
       and al, 0FCh                ; gate 2 low, speaker data off
       out 61h, al

       mov al, 0B0h                ; channel 2, low/high, mode 0, binary
       out 43h, al
       xor al, al
       out 42h, al
       mov al, 10h
       out 42h, al                 ; reload 1000h

       mov al, 80h                 ; latch channel 2
       out 43h, al
       in al, 42h
       mov bl, al
       in al, 42h
       mov bh, al                  ; BX = 1000h

       in al, 61h
       or al, 01h                  ; gate 2 high: start counting
       out 61h, al
       mov dx, 1
       mov cx, 0FFFFh
wait_out:
       in al, 62h
       test al, 20h                ; bit 5 = OUT 2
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

After the final `HLT`, `BX` = `1000h` and `DX` = `0000h`. `DX` = `0001h` would mean the poll loop ended before
**OUT 2** went high. For a repeating tone, see the
[speaker example]({{ site.baseurl }}/ibmpcxt/pc-speaker#program-a-440-hz-tone). For a timer interrupt handler, see the
[PIC example]({{ site.baseurl }}/ibmpcxt/pc-pic#program-a-timer-interrupt).

## Configuration

The PIT has no settings. Software sets it up through ports `40h`–`43h`, and its clock follows the CPU frequency.

[pit-photo]: https://commons.wikimedia.org/wiki/File:IBM_XT_5160_motherboard.jpg
[pit-photo-license]: https://creativecommons.org/licenses/by-sa/4.0/
[ibm-pit]: https://old.vgamuseum.info/images/stories/doc/ibm/ibm5160techref.pdf#page=14
[ibm-pit-speaker]: https://old.vgamuseum.info/images/stories/doc/ibm/ibm5160techref.pdf#page=30
[intel-pit]: https://bitsavers.trailing-edge.com/components/intel/_dataBooks/1979_Intel_Peripheral_Design_Handbook.pdf#page=46
[intel-pit-timing]: https://bitsavers.trailing-edge.com/components/intel/_dataBooks/1979_Intel_Peripheral_Design_Handbook.pdf#page=51
