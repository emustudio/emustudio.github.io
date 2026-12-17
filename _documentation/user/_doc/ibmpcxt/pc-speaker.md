---
layout: default
title: Device "pc-speaker"
description: "Check host audio and volume in the PC Speaker window, see how port 61h and PIT channel 2 drive the PC/XT speaker, and program a 440 Hz tone."
nav_order: 10
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/pc-speaker
---

{% include analytics.html category="IBMPCXT" %}

# PC Speaker

The `pc-speaker` plugin plays the PC/XT speaker through the host audio output. Guest software drives it as on the
original board: two bits of PPI port `61h` control channel 2 of the 8253 timer and pass its output to the speaker.

![Inside an original IBM PC/XT, with the orange-backed speaker mounted behind the front panel at the right]({{ site.baseurl }}/assets/ibmpcxt/pc-speaker-5160-photo.jpg){: style="max-width: 470px; width: 100%; height: auto;" }

*Original IBM 5160. The speaker is the orange-backed unit at the right, with two wires running to the motherboard.
Photo by [Stephen Edmonds][speaker-photo]{:target="_blank"}, cropped. [CC BY-SA 2.5][speaker-photo-license]{:target="_blank"}.*

The plugin turns the speaker line into host sound:

- **Host audio** at 48,000 samples per second, 16-bit mono.
- **Fixed wiring**: port `61h` bit 0 gates PIT channel 2, and bit 1 passes **OUT 2** to the speaker.
- **Readback** of **OUT 2** and the speaker line on port `62h`.
- **Volume slider** from 0% to 100%, saved with the computer.
- **Headless runs**: the timer and ports work as usual, but no sound plays.
- **Limits**: no low-pass filter or speaker cone model. The line is sampled 48,000 times per second, so pulses
  shorter than about 21 µs can fall between samples.

## Original manuals

- [IBM Personal Computer XT Technical Reference, speaker interface (PDF)][ibm-speaker]{:target="_blank"}
- [IBM 5155 and 5160 Technical Reference, speaker circuit and 8255A bit map (PDF)][ibm-circuit]{:target="_blank"}
- [Intel 8253 and 8253-5 datasheet (PDF)][intel-8253]{:target="_blank"}

<span id="adjust-the-volume"></span>

## PC Speaker Window

The window shows whether host audio is open and sets the volume. To open it:

1. On the **Emulator** tab, select **PC Speaker** in the peripheral devices list.
2. Click **Show device...**.

The **PC Speaker** window opens. It can stay open while the emulator runs, so you can change the volume during a
tone.

<figure class="guide-screenshot" style="--screenshot-width: 361px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-speaker-status.png" alt="PC Speaker window: Host audio output On; Volume slider at the right end with the label 100%; Close button">
  <span class="circle" style="left: 40.2%; top: 19.4%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 29.8%; top: 42.9%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 73.1%; top: 77.6%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Host audio output**. **On** means emuStudio opened a host audio line. It does not mean that the guest is playing a tone. **Off** means the line could not open, so the guest runs silently. |
| <span class="circle">2</span> | **Volume**. Drag the slider to set the level from `0%` to `100%`. The level changes at once, and emuStudio saves it as `volumePercent` when you release the slider. `0%` mutes the speaker. Here it is at the default, `100%`. |
| <span class="circle">3</span> | **Close**. Closes the window. The volume stays as set. |

### Find out why the speaker is silent

A silent speaker has one of three causes: the host, the volume, or the guest program. Check them in this order:

1. In the **PC Speaker** window, check that **Host audio output** reads **On**. If it reads **Off**, check the host
   sound device, then open the computer again.
2. Check that **Volume** is above `0%`.
3. Open the [8253 PIT window]({{ site.baseurl }}/ibmpcxt/pc-pit#inspect-timer-status) and watch channel 2. A tone
   needs a changing **Count**. A frozen count means that the program has not set port `61h` bit 0.

If the count changes and the speaker is still silent, the program has not set port `61h` bit 1. The next section
explains both bits.

## How the speaker makes sound

Two signals reach the speaker: the square wave of PIT channel 2 and an enable bit of port `61h`. This section shows
how they combine, how a program reads them back, and how the plugin turns them into samples.

![Signal path and timeline. Port 61h bit 0 drives GATE 2 of PIT channel 2, which runs mode 3 with reload 2712. OUT 2 and port 61h bit 1 enter an AND gate whose output is the speaker line. Port 62h bit 5 reads OUT 2 and bit 4 reads the inverted line. In the timeline, OUT 2 toggles every 1.136 ms. Clearing bit 1 at 4.55 ms mutes the speaker while OUT 2 keeps running, and the host sample changes from plus or minus 2600 to 0.]({{ site.baseurl }}/assets/ibmpcxt/pc-speaker-signal.svg){: style="max-width: 556px; width: 100%; height: auto;" }

### Enable the speaker with port 61h

Port `61h` bit 0 drives **GATE 2**, and bit 1 enables the speaker line. The speaker line is high only while
**OUT 2** and bit 1 are both `1`. The table lists the four combinations for channel 2 in mode 2 or 3:

| `61h` bits 1–0 | Channel 2 | Speaker |
|:---------------|:----------|:--------|
| `00` | Holds its count. **OUT 2** stays high. | Silent. |
| `01` | Counts. **OUT 2** toggles. | Silent. |
| `10` | Holds its count. **OUT 2** stays high. | Steady high level, no tone. Toggle bit 1 to make clicks. |
| `11` | Counts. **OUT 2** toggles. | Tone at the channel 2 frequency. |

When bit 0 rises, a mode 3 channel reloads and starts a new period with **OUT 2** high. Each tone therefore starts
with a full high half-period. In modes 0, 1, 4, and 5, a low gate does not force **OUT 2** high.

{: .note }
> The other bits of port `61h` select the switch bank and control the keyboard and parity checks. Read the port,
> change bits 0 and 1, and write it back. The [8255 PPI registers]({{ site.baseurl }}/ibmpcxt/ibm-xt-board#8255-ppi-registers)
> list every bit.

### Read the signal on port 62h

Port `62h` returns two copies of the signal, which let a program check the timer without listening:

- **Bit 5** reads **OUT 2** directly, whatever the state of `61h` bit 1. A program can time an interval on channel 2
  with the speaker muted, as in
  [Time an interval on channel 2]({{ site.baseurl }}/ibmpcxt/pc-pit#time-an-interval-on-channel-2).
- **Bit 4** reads the speaker line after the inverting driver on the board. It reads `0` while **OUT 2** and `61h`
  bit 1 are both `1`, and `1` otherwise.

### Convert the line into host samples

The plugin samples the line 48,000 times per second. Each sample takes one of three values, with a peak of
2600 × volume / 100, about 8% of the 16-bit range:

| `61h` bit 1 | **OUT 2** | Sample at 100% volume |
|:------------|:----------|:----------------------|
| `1` | `1` | +2600 |
| `1` | `0` | −2600 |
| `0` | any | 0 |

A tone therefore swings between +2600 and −2600, and a muted speaker outputs silence. The `10` state from the
previous table holds +2600, a constant level that the host does not play as sound.

### Original speaker connection

On the IBM 5160, the motherboard driver and a low-pass filter feed a 57 mm permanent-magnet speaker. The keyed J19
header has four positions. The speaker uses a two-wire lead.

| J19 pin | Signal |
|:--------|:-------|
| 1 | Speaker data output |
| 2 | Key |
| 3 | Ground |
| 4 | +5 V DC |

## Program a 440 Hz tone

The program below plays an A4 tone, 440 Hz, for about 0.9 s. It needs neither a BIOS nor DOS. The reload value
comes from the PIT input clock of 1,193,250 Hz: 1,193,250 / 440 = 2711.9, rounded to 2712 (`0A98h`). Channel 2 then
runs at 439.99 Hz with a period of 2.27 ms.

The program works in five steps:

1. It clears port `61h` bits 0 and 1, which silences the speaker and stops channel 2.
2. It writes control word `B6h` to port `43h`: channel 2, low byte then high byte, mode 3, binary.
3. It writes the reload to port `42h`: low byte `98h`, then high byte `0Ah`.
4. It sets port `61h` bits 0 and 1. The gate rises, channel 2 restarts, and the tone starts.
5. After a delay loop, it clears bits 0 and 1 again and stops the CPU.

```asm
; Play 440 Hz on the PC speaker for about 0.9 s
org 1000h
start: cli
       in al, 61h
       and al, 0FCh                ; gate 2 and speaker data off
       out 61h, al

       mov al, 0B6h                ; channel 2, low/high byte, mode 3, binary
       out 43h, al
       mov ax, 2712                ; 1,193,250 / 440 = 2711.9
       out 42h, al                 ; low byte 98h
       mov al, ah
       out 42h, al                 ; high byte 0Ah

       in al, 61h
       or al, 03h                  ; bit 0 = gate 2, bit 1 = speaker data
       out 61h, al

       mov dx, 4                   ; 4 x 65,536 LOOP passes
delay: xor cx, cx
spin:  loop spin
       dec dx
       jnz delay

       in al, 61h
       and al, 0FCh                ; speaker off
       out 61h, al
       hlt
end start
```

To run it:

1. Assemble and load the program as described in
   [Assemble and run your own program]({{ site.baseurl }}/ibmpcxt/as-8086#assemble-and-run-your-own-program).
2. Click **Run**. The speaker plays the tone, and then the CPU stops at the final `HLT`.
3. Open the [8253 PIT window]({{ site.baseurl }}/ibmpcxt/pc-pit#inspect-timer-status). Channel 2 shows
   `3 · Square wave`, and its count stays frozen because gate 2 is low again.

Each taken `LOOP` costs about 17 clock cycles. The delay therefore lasts about 4 × 65,536 × 17 / 4,773,000 Hz =
0.93 s of emulated time, about 410 periods of the tone.

You can adapt the program in four ways:

- **Change the pitch.** Use reload = 1,193,250 / frequency. For example, 1 kHz needs 1193 (`04A9h`).
- **Mute without stopping the timer.** Clear only bit 1. **OUT 2** keeps toggling, and `62h` bit 5 follows it.
- **Restart the period.** Clear bit 0 and set it again. Channel 2 reloads and starts with **OUT 2** high.
- **Make clicks in software.** Keep bit 0 clear so that **OUT 2** stays high, and toggle bit 1 at timed
  intervals. Each change of bit 1 moves the sample between 0 and +2600.

## Programming reference

This section lists the ports and control word fields that the speaker uses. The
[8253 PIT page]({{ site.baseurl }}/ibmpcxt/pc-pit) covers the other modes and channels.

### Speaker ports

| Port and field | Speaker function |
|:---------------|:-----------------|
| `61h` bit 0 (`01h`) | Drives **GATE 2**. In modes 2 and 3, `0` holds the count and forces **OUT 2** high, and a change to `1` restarts the period. |
| `61h` bit 1 (`02h`) | Speaker data. `1` passes **OUT 2** to the speaker line. `0` silences the speaker while the timer keeps running. |
| `62h` bit 4 (`10h`) | Reads the inverted speaker line: `0` while **OUT 2** and `61h` bit 1 are both `1`. |
| `62h` bit 5 (`20h`) | Reads **OUT 2**. |
| `42h` | Reads the channel 2 count or writes its reload value in the byte order selected at `43h`. |
| `43h` | Writes the PIT control word. Reads return `FFh`. |

### Control word B6h

The tone example writes `B6h` (`1011 0110b`) to port `43h`. The table splits it into fields:

| Bits of `B6h` | Meaning |
|:--------------|:--------|
| 7–6 = `10` | Select channel 2. |
| 5–4 = `11` | Transfer the low byte, then the high byte. `01` selects the low byte only, `10` the high byte only, and `00` latches the count. |
| 3–1 = `011` | Mode 3, square wave. Values `000`–`101` select modes 0–5. Values `110` and `111` act as modes 2 and 3. |
| 0 = `0` | Binary count. `1` selects BCD. A reload of 0 means 65,536 in binary or 10,000 in BCD. |

## Configuration

The speaker has no settings window, so **Show settings...** does nothing. The **Volume** slider in the
[PC Speaker window](#pc-speaker-window) stores `volumePercent`.

<figure class="guide-screenshot" style="--screenshot-width: 361px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-speaker-status.png" alt="PC Speaker window with the Volume slider at 100%">
  <span class="circle" style="left: 29.8%; top: 42.9%;" aria-hidden="true">1</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Volume**. Sets `volumePercent` when you release the slider. |

| Key | Type | Default | Description |
|:----|:-----|:--------|:------------|
| `volumePercent` | Integer | `100` | Volume from 0 to 100 percent. Values outside this range are clamped when the device is created. |

Headless automation runs the guest timer and the PPI as usual, but it opens no host audio line, so no sound plays.

[speaker-photo]: https://computers.popcorn.cx/ibm/pc-xt/pc-xt-04.jpg
[speaker-photo-license]: https://creativecommons.org/licenses/by-sa/2.5/
[ibm-speaker]: https://old.vgamuseum.info/images/stories/doc/ibm/ibm5160techref.pdf#page=30
[ibm-circuit]: https://www.minuszerodegrees.net/manuals/IBM/IBM_5155_5160_Technical_Reference_6280089_MAR86.pdf#page=48
[intel-8253]: https://bitsavers.trailing-edge.com/components/intel/_dataBooks/1979_Intel_Peripheral_Design_Handbook.pdf#page=46
