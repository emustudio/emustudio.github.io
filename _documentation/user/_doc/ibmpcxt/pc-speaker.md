---
layout: default
title: Device "pc-speaker"
description: "Configure PC/XT speaker playback and program tones through the 8255 PPI and 8253 timer channel 2."
nav_order: 10
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/pc-speaker
---

{% include analytics.html category="IBMPCXT" %}

# PC Speaker

The `pc-speaker` plugin plays the IBM PC/XT's beeps and tones through the host audio output. Guest software
controls the speaker through the motherboard's 8255A PPI and channel 2 of the 8253 timer.

![Inside an original IBM PC/XT, with the orange-backed speaker mounted behind the front panel at the right]({{ site.baseurl }}/assets/ibmpcxt/pc-speaker-5160-photo.jpg){: style="max-width: 470px; width: 100%; height: auto;" }

*Original IBM 5160. The speaker is the orange-backed unit at the right, with two wires running to the motherboard.
Photo by [Stephen Edmonds][speaker-photo]{:target="_blank"}, cropped. [CC BY-SA 2.5][speaker-photo-license]{:target="_blank"}.*

## Original manuals

- [IBM Personal Computer XT Technical Reference, speaker interface (PDF)][ibm-speaker]{:target="_blank"}
- [IBM 5155 and 5160 Technical Reference, speaker circuit and 8255A bit map (PDF)][ibm-circuit]{:target="_blank"}
- [Intel 8253 and 8253-5 datasheet (PDF)][intel-8253]{:target="_blank"}

<span id="adjust-the-volume"></span>

## PC Speaker Window

On the **Emulator** tab, select **PC Speaker** and click **Show device...**.

<figure class="guide-screenshot" style="--screenshot-width: 550px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-speaker-status.png" alt="PC Speaker window showing host audio output and the volume slider at 100 percent">
  <span class="circle" style="left: 40%; top: 18%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 88%; top: 45%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 93%; top: 78%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Host audio output**. Check whether audio output is enabled. |
| <span class="circle">2</span> | **Volume**. Drag the slider to change the output level. |
| <span class="circle">3</span> | **Close**. Return to the emulator. |

| Control or field | What it shows or changes |
|:-----------------|:-------------------------|
| **Host audio output** | **On** means emuStudio opened a host audio line. It can show **On** while the guest is silent or the volume is 0%. **Off** means playback is disabled or the host audio line could not open. |
| **Volume** | Sets playback level immediately and saves the selected level when you release the slider. `0%` mutes playback. `100%` is the default. |
| **Close** | Closes the device window. |

## How the speaker works

![The 8088 programs the 8255A PPI and 8253 timer. PPI bit 0 drives timer GATE 2, and PPI bit 1 enables the speaker signal. The speaker plugin samples OUT 2 and sends PCM to host audio.]({{ site.baseurl }}/assets/ibmpcxt/pc-speaker-signal.svg){: style="max-width: 556px; width: 100%; height: auto;" }

On the IBM 5160, the motherboard driver and low-pass filter feed a 57 mm permanent-magnet speaker. The
keyed J19 header has four positions. The speaker uses a two-wire lead.

| J19 pin | Signal |
|:--------|:-------|
| 1 | Speaker data output |
| 2 | Key |
| 3 | Ground |
| 4 | +5 V DC |

emuStudio samples the timer output as signed 16-bit mono PCM at 48 kHz. With guest speaker data enabled,
the high and low levels become positive and negative samples. At 100% volume their magnitudes are 2,600 PCM units.
Clearing the guest speaker data bit or setting volume to 0% produces zero samples. The original driver's analog
filter and the speaker's mechanical response are outside this model, so rapidly modulated audio can sound different.

## Speaker ports and flags

Use byte I/O and preserve bits 7–2 when writing `61h`. Those bits share the port with other motherboard functions.
See the [full PPI bit map]({{ site.baseurl }}/ibmpcxt/ibm-xt-board#8255-ppi-registers).

| Port and field | Speaker function |
|:---------------|:-----------------|
| `61h` bit 0 (`01h`) | Drives **GATE 2**. In PIT modes 2 and 3, clearing this bit stops the count and forces **OUT 2** high. A rising edge restarts the period. |
| `61h` bit 1 (`02h`) | Passes **OUT 2** to the speaker path when set. Clearing this bit silences the speaker while the timer can keep running. |
| `62h` bits 4–5 (`30h`) | In emuStudio, bit 4 reflects **OUT 2** when `61h` bit 1 is clear, and bit 5 reflects it when that bit is set. The other bit reads zero. On the IBM 5160, bit 5 always reflects **OUT 2**. |
| `42h` | Reads the channel 2 count or writes its reload value using the byte order selected at `43h`. |
| `43h` | Writes the PIT control word. Reads return `FFh` in emuStudio. |

In mode 3, the gate controls the timer while the speaker data bit controls audibility.

| `61h` bits 1–0 | Result |
|:---------------|:-------|
| `00` | Silent, timer stopped. |
| `01` | Silent, timer running with a loaded count. |
| `10` | Steady high level. Toggle bit 1 in software to generate pulses. |
| `11` | Timer output drives the speaker. A loaded count produces a repeating tone. |

### Channel 2 control word

Write `B6h` for a binary square wave with a two-byte reload. The same fields can select other channel 2 modes.

| `43h` field in `B6h` | Meaning |
|:---------------------|:--------|
| Bits 7–6 = `10` | Select channel 2. |
| Bits 5–4 = `11` | Transfer low byte, then high byte. `01` selects low only, `10` selects high only, and `00` latches the count for reading with the existing byte order. |
| Bits 3–1 = `011` | Mode 3, square wave. Modes 0–5 select terminal count, one-shot, rate generator, square wave, software strobe, and hardware strobe, respectively. Encodings `110` and `111` alias modes 2 and 3. |
| Bit 0 = `0` | Binary count. `1` selects packed BCD. A reload of zero represents 65,536 in binary or 10,000 in BCD. |

The channel 2 clock is one tick per four CPU clocks, or **1,193,250 Hz** at the emuStudio preset's 4.773 MHz.
IBM specifies about 1,193,180 Hz for the original PC/XT. In mode 3, `frequency = timer clock / reload`.
Use a binary reload of at least 2 for a repeating square wave. For odd reloads, the high phase lasts one timer
tick longer than the low phase. See the [8253 timer guide]({{ site.baseurl }}/ibmpcxt/pc-pit).

## Program a 440 Hz tone

Run this example in the PC/XT editor. It stops the speaker, programs mode 3 with reload `0A98h`, plays about
440 Hz, then clears both speaker bits. The busy loop gives a short delay whose duration depends on CPU timing.

```asm
org 100h
start: in al, 61h
       and al, 0FCh
       out 61h, al

       mov al, 0B6h
       out 43h, al
       mov al, 98h
       out 42h, al
       mov al, 0Ah
       out 42h, al

       in al, 61h
       or al, 03h
       out 61h, al
       mov cx, 0FFFFh
hold:  loop hold

       in al, 61h
       and al, 0FCh
       out 61h, al
       cli
       hlt
end start
```

- To mute a tone while keeping its phase running, clear only bit 1. To restart in mode 3, lower and raise bit 0.
- To generate pulses in software, select mode 3, keep bit 0 clear so **OUT 2** stays high, and toggle bit 1 at
  timed intervals. Short pulses can fall between host audio samples.
- To check that the timer is running with the guest speaker enabled, poll `62h` bit 5 for changes. With the
  speaker muted, use bit 4 for this check in emuStudio.

## Configuration

<span id="turn-speaker-audio-on-or-off"></span>

On the **Emulator** tab, select **PC Speaker** and click **Show settings...**. Set **Enabled** and click
**Save**. Reopen the virtual computer to apply the change. Press <kbd>Esc</kbd> to discard unsaved changes.

<figure class="guide-screenshot" style="--screenshot-width: 320px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-speaker-settings.png" alt="PC Speaker settings with Enabled checked and a Save button">
  <span class="circle" style="left: 15%; top: 26%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 88%; top: 70%;" aria-hidden="true">2</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Enabled**. Turn speaker audio on or off. |
| <span class="circle">2</span> | **Save**. Apply the setting. |

| Plugin key | Values and defaults |
|:-----------|:--------------------|
| `enabled` | `true` by default. Opens host audio when the virtual computer starts with a GUI, if the host provides an audio line. |
| `volumePercent` | `0`–`100`, default `100`. Out-of-range values are clamped when the device is created. |

Headless automation runs the guest timer and PPI normally with host audio off. With the GUI, check **Enabled** and
the **Host audio output** indicator first if a program produces no sound.

| Setting | Default | Description |
| --- | --- | --- |
| `enabled` | `true` | Enabled. Type is boolean. |
| `volumePercent` | `100` | Volume from 0 to 100 percent. Type is integer. |

[speaker-photo]: https://computers.popcorn.cx/ibm/pc-xt/pc-xt-04.jpg
[speaker-photo-license]: https://creativecommons.org/licenses/by-sa/2.5/
[ibm-speaker]: https://old.vgamuseum.info/images/stories/doc/ibm/ibm5160techref.pdf#page=30
[ibm-circuit]: https://www.minuszerodegrees.net/manuals/IBM/IBM_5155_5160_Technical_Reference_6280089_MAR86.pdf#page=48
[intel-8253]: https://bitsavers.trailing-edge.com/components/intel/_dataBooks/1979_Intel_Peripheral_Design_Handbook.pdf#page=46
