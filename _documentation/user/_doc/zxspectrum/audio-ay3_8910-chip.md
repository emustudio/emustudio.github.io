---
layout: default
title: Device "audio-ay3_8910-chip"
nav_order: 9
parent: ZX Spectrum
permalink: /zxspectrum/audio-ay3_8910-chip
---

{% include analytics.html category="ZXSpectrum" %}

# AY-3-8910 sound chip

The General Instrument **AY-3-8910** is a Programmable Sound Generator (PSG): three tones, noise, and a volume
envelope under software control. Once a program sets its registers, the chip keeps playing while the CPU does other
work. The `audio-ay3_8910-chip` plugin adds this chip to the ZX Spectrum 48K + AY, 128K, +2, +2A, +2B, +3, and
Pentagon 128K computers. It provides:

- **Three tone channels** (A, B, C). Square waves with a 12-bit period.
- **One noise generator**. Shared by all channels, with a 5-bit period.
- **One envelope generator**. Shared by all channels, with a 16-bit period.
- **Volume**. A 4-bit volume of each channel, or the envelope.
- **Ports of several machines**. Sinclair, Amstrad, Didaktik Melodik, Timex, or your own.
- **Waveform**. A window with the last samples of the sound.

The I/O ports A and B of the chip are not connected to any device. A setting gives the value that programs read from them.

![General Instrument AY-3-8910 sound chip in its 40-pin package]({{ site.baseurl }}/assets/zxspectrum/ay-3-8910-chip.jpg){: width="392" }

*AY-3-8910 chip. Photo by [Joho345, via Wikimedia Commons][hardware-photo]{:target="_blank"} (public domain).*

The original 48K Spectrum only had a beeper; AY sound needed an expansion interface. The 128K and its successors
include the **AY-3-8912**, the same sound generator in a smaller package with one I/O port.

## Original manuals

[General Instrument AY-3-8910/8912/8913 datasheet (PDF)][datasheet]{:target="_blank"} covers the chip's pins,
registers, sound generation, and electrical characteristics.

- [General Instrument AY-3-8910 data sheet archive](https://www.bitsavers.org/components/generalInstrument/)

<span id="gui"></span>

## AY-3-8910 Window

The window shows the sound of the chip and sets its volume. To open it:

1. Select the **Emulator** tab.
2. In **Peripheral devices**, select **AY-3-8910**.
3. Click **Show device...**. The line moves when a program plays.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 532px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/ay-waveform.png" alt="Window of the AY-3-8910 with the waveform of three voices and the volume slider">
  <span class="circle" style="left: 92%; top: 12%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 50%; top: 87.5%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 89.5%; top: 94.5%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Waveform**. The last samples of all three channels together. A flat line means silence. |
| <span class="circle">2</span> | **Volume**. The volume of the chip. It does not change the volume of the speaker, which is in the [ULA window]({{ site.baseurl }}/zxspectrum/zxspectrum-ula#toolbar). |
| <span class="circle">3</span> | **Always on top**. Keep the window above the other windows. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **AY-3-8910** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>F12</kbd> returns to the main screen.

<figure class="guide-screenshot" style="--screenshot-width: 993px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/ay-waveform-terminal.png" alt="AY-3-8910 window in the terminal version with the waveform drawn with characters and the volume slider">
  <span class="circle" style="left: 96.22%; top: 41.54%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 65.41%; top: 85.97%;" aria-hidden="true">2</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Waveform**. The last samples of all three channels together. A flat line means silence. |
| <span class="circle">2</span> | **Volume**. The volume of the chip. It does not change the volume of the speaker, which is in the [ULA window]({{ site.baseurl }}/zxspectrum/zxspectrum-ula#toolbar). |

</div>
</div>

## I/O ports

A program talks to the chip in two steps: it writes a register number (0–15) to the register-select port, then
writes the value to the data port. A read from a readback port returns the selected register. With the Sinclair
wiring, the ports are:

|---
| Port | Address | Description
|-|-|-
| Register select and read | `0xFFFD` | Write a register number (0–15); read the selected register
| Data write | `0xBFFD` | Write a value to the selected register
|---

The chip compares only the address bits set in the mask. An address matches when `(port & mask) == (address & mask)`.
With the Sinclair mask `0xC002`, bits A15, A14, and A1 decide the match. For example, `0xC001` selects or reads a
register and `0x8001` writes it. With this wiring, the chip ignores reads at `0xBFFD`. The Amstrad wiring also
returns the selected register at `0xBFFD`.

The [ZX Spectrum bus]({{ site.baseurl }}/zxspectrum/zxspectrum-bus#io-port-dispatch) combines reads when the AY
and another device answer the same port.

## Registers

The chip has 16 registers. Programs usually set the tone periods and volumes, then enable channels in R7:

|---
| Register | Name | Bits used | Description
|-|-|-|-
| R0 | Channel A fine tune | 7–0 | Low 8 bits of the channel A tone period
| R1 | Channel A coarse tune | 3–0 | High 4 bits of the channel A tone period
| R2 | Channel B fine tune | 7–0 | Low 8 bits of the channel B tone period
| R3 | Channel B coarse tune | 3–0 | High 4 bits of the channel B tone period
| R4 | Channel C fine tune | 7–0 | Low 8 bits of the channel C tone period
| R5 | Channel C coarse tune | 3–0 | High 4 bits of the channel C tone period
| R6 | Noise period | 4–0 | Noise period (0–31)
| R7 | Mixer control | 7–0 | Tone and noise enable per channel (active low), I/O port direction
| R8 | Channel A amplitude | 4–0 | Bit 4 = envelope mode; bits 3–0 = fixed volume (0–15)
| R9 | Channel B amplitude | 4–0 | Bit 4 = envelope mode; bits 3–0 = fixed volume (0–15)
| R10 | Channel C amplitude | 4–0 | Bit 4 = envelope mode; bits 3–0 = fixed volume (0–15)
| R11 | Envelope fine tune | 7–0 | Low 8 bits of the envelope period
| R12 | Envelope coarse tune | 7–0 | High 8 bits of the envelope period
| R13 | Envelope shape | 3–0 | Envelope shape and cycle control
| R14 | I/O port A | 7–0 | Port A data. See [I/O ports A and B](#io-ports-a-and-b).
| R15 | I/O port B | 7–0 | Port B data. See [I/O ports A and B](#io-ports-a-and-b).
|---

### Mixer control (R7)

R7 selects the sources of each channel. A **0** bit enables tone or noise on that channel. Bits 6 and 7 set the
direction of the two I/O ports:

```
Bit:  7   6   5   4   3   2   1   0
    +---+---+---+---+---+---+---+---+
    |IOB|IOA| NC| NB| NA| TC| TB| TA|
    +---+---+---+---+---+---+---+---+
```

|---
| Bit | Name | Description
|-|-|-
| 0 | TA | Channel A tone enable (0 = enabled)
| 1 | TB | Channel B tone enable (0 = enabled)
| 2 | TC | Channel C tone enable (0 = enabled)
| 3 | NA | Channel A noise enable (0 = enabled)
| 4 | NB | Channel B noise enable (0 = enabled)
| 5 | NC | Channel C noise enable (0 = enabled)
| 6 | IOA | I/O port A direction (0 = input, 1 = output)
| 7 | IOB | I/O port B direction (0 = input, 1 = output)
|---

### Envelope shapes (R13)

Writing R13 restarts the envelope generator. Bits 3–0 select the shape:

```
Bit:  3      2         1         0
    +------+---------+---------+------+
    | CONT | ATTACK  |  ALT    | HOLD |
    +------+---------+---------+------+
```

|---
| Shape (R13) | Pattern | Description
|-|-|-
| 0–3 | `\___` | Decay, then silence
| 4–7 | `/___` | Attack, then silence
| 8 | `\\\\` | Repeated decay (sawtooth down)
| 9 | `\___` | Decay, then silence (same as 0–3)
| 10 | `\/\/` | Decay-attack triangle
| 11 | `\‾‾‾` | Decay, then hold high
| 12 | `////` | Repeated attack (sawtooth up)
| 13 | `/‾‾‾` | Attack, then hold high
| 14 | `/\/\` | Attack-decay triangle
| 15 | `/___` | Attack, then silence (same as 4–7)
|---

### I/O ports A and B

On the 128K models, port A of the real chip drives the RS-232 and MIDI lines. In emuStudio, nothing is connected to the
ports, so the setting [Input of the port A](#configuration) decides what programs read:

| Setting | Read R14 | Read R15 |
|---|---|---|
| Empty | The last value written | The last value written |
| 0–255, port in input mode | The setting | `0xFF` |
| 0–255, port in output mode | The last value written AND the setting | The last value written |

R7 bit 6 sets the direction of port A and bit 7 the direction of port B. The bundled 128K and +2 use 191 (`0xBF`), and the
+2A, +2B, +3, and Pentagon use 255. On the 48K + AY, the setting is empty.

## Sound

The chip runs at half of the CPU clock, and makes 48 kHz, 16-bit samples. The three channels have the same volume in the left
and right speaker. The 16 volume levels are logarithmic, as on the real chip.

The pitch depends on the CPU clock of the Spectrum. If you [speed up the computer]({{ site.baseurl }}/zxspectrum/z80-cpu#speed-up-the-computer),
the music is faster too.

The sound goes to the speakers of the host. To save it to a WAV file instead, set the
[audio output file](#configuration). This works also in [automation]({{ site.baseurl }}/zxspectrum/automation#save-the-screen-and-sound).

## Play a note from assembly

This example plays a short note on channel A with the Sinclair wiring. It combines R0 and R1 into a tone period of
249, which gives about 439 Hz at the 3.5 MHz clock of **ZX Spectrum 48K + AY**. R7 enables the channel A tone and
disables the other sources.

```asm
org 8000h

AY_SELECT equ 0FFFDh
AY_DATA   equ 0BFFDh

    di
    ld sp, 0FF00h

    ld a, 0             ; R0: low byte of the period
    ld e, 0F9h
    call write_ay
    ld a, 1             ; R1: high bits of the period
    ld e, 0
    call write_ay

    ld a, 7             ; R7: enable channel A tone only
    ld e, 3Eh
    call write_ay
    ld a, 8             ; R8: channel A fixed volume
    ld e, 10
    call write_ay

    ld hl, 0FFFFh
wait_note:
    dec hl
    ld a, h
    or l
    jr nz, wait_note

    ld a, 8             ; Mute channel A before halting
    ld e, 0
    call write_ay
    halt

write_ay:              ; A = register, E = value
    ld bc, AY_SELECT
    out (c), a
    ld bc, AY_DATA
    out (c), e
    ret
```

To run the example:

1. Open **ZX Spectrum 48K + AY**. Save the example as `ay-tone.asm` and open it in the **Source code** tab.
2. Click **Save & Compile source file**, then **Load to memory**. The program is in the memory at `0x8000`.
3. In the **Emulator** tab, select **AY-3-8910** and click **Show device...**.
4. Click **Reset emulation**, then **Run emulation**.

The note plays for half a second and the waveform moves. Then the CPU stops at `HALT`. The bundled
[Ode to Joy example]({{ site.baseurl }}/zxspectrum/software#ayodetojoyasm) plays three voices at once.

## Configuration

The settings save the sound to a file and choose the ports of the chip. To change them, choose **Emulation → Settings...** and
select **AY-3-8910**. The changes take effect when you open the computer next time.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 676px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/ay-settings.png" alt="Settings of the AY-3-8910 with the audio file, the input of port A, and the section with ports">
  <span class="circle" style="left: 17.92%; top: 28.91%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 46.11%; top: 14.74%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 58.01%; top: 21.22%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 47.81%; top: 30.37%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 57.87%; top: 44.22%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 58.16%; top: 48.41%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 58.46%; top: 55.4%;" aria-hidden="true">7</span>
  <span class="circle" style="left: 52.84%; top: 69.38%;" aria-hidden="true">8</span>
  <span class="circle" style="left: 88.71%; top: 97.33%;" aria-hidden="true">9</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **AY-3-8910** under **Devices**. |
| <span class="circle">2</span> | **Audio output file**. A WAV file written instead of playing the sound. |
| <span class="circle">3</span> | **Input of the port A of the chip**. The value from [I/O ports A and B](#io-ports-a-and-b). |
| <span class="circle">4</span> | **Ports of the chip**. The machine whose ports the chip uses. `automatic` follows the model of the computer. |
| <span class="circle">5</span> | **Port which selects a register**. Used only with `custom`. |
| <span class="circle">6</span> | **Port which writes the register**. Used only with `custom`. |
| <span class="circle">7</span> | **Ports which read the register**. Used only with `custom`. |
| <span class="circle">8</span> | **Decoded address bits**. The mask of the port address. Used only with `custom`. |
| <span class="circle">9</span> | **Save**. Save the settings to the computer configuration file. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#change-settings-in-a-terminal), choose
**Settings** on the main screen and select **AY-3-8910** in the list. Three pictures show the settings, because they
need scrolling.

<figure class="guide-screenshot" style="--screenshot-width: 930px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/ay-settings-terminal.png" alt="Settings dialog in the terminal version with AY-3-8910 selected and its settings on the right side">
  <span class="circle" style="left: 11.75%; top: 42.73%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 25.32%; top: 28.19%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 25.32%; top: 37.88%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 26.29%; top: 52.42%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 26.29%; top: 81.51%;" aria-hidden="true">5</span>
</figure>

<figure class="guide-screenshot" style="--screenshot-width: 930px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/ay-settings-terminal-2.png" alt="Settings dialog in the terminal version with AY-3-8910 selected, scrolled down to the next settings">
  <span class="circle" style="left: 26.29%; top: 66.96%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 26.29%; top: 76.66%;" aria-hidden="true">7</span>
</figure>

<figure class="guide-screenshot" style="--screenshot-width: 930px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/ay-settings-terminal-3.png" alt="Settings dialog in the terminal version with AY-3-8910 selected, scrolled down to the next settings">
  <span class="circle" style="left: 26.29%; top: 71.81%;" aria-hidden="true">8</span>
  <span class="circle" style="left: 82.42%; top: 88.78%;" aria-hidden="true">9</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **AY-3-8910** under **Devices**. |
| <span class="circle">2</span> | **Audio output file**. A WAV file written instead of playing the sound. |
| <span class="circle">3</span> | **Input of the port A of the chip**. The value from [I/O ports A and B](#io-ports-a-and-b). |
| <span class="circle">4</span> | **Ports of the chip**. The machine whose ports the chip uses. `automatic` follows the model of the computer. |
| <span class="circle">5</span> | **Port which selects a register**. Used only with `custom`. |
| <span class="circle">6</span> | **Port which writes the register**. Used only with `custom`. |
| <span class="circle">7</span> | **Ports which read the register**. Used only with `custom`. |
| <span class="circle">8</span> | **Decoded address bits**. The mask of the port address. Used only with `custom`. |
| <span class="circle">9</span> | **Save**. Save the settings to the computer configuration file. |

</div>
</div>

### Configure AY ports

The bundled computers use `automatic`, which is right for their models. Change the ports only for an extension that uses other
ones. Each machine has these ports:

| Ports of the chip | Machine | Select register | Write | Read | Mask |
|---|---|---|---|---|---|
| `spectrum` | Spectrum 128K, grey +2, 48K with Didaktik Melodik | `0xFFFD` | `0xBFFD` | `0xFFFD` | `0xC002` |
| `amstrad` | +2A, +2B, +3 | `0xFFFD` | `0xBFFD` | `0xFFFD`, `0xBFFD` | `0xC002` |
| `timex` | Timex TS2068 | `0x00F5` | `0x00F6` | `0x00F6` | `0x00FF` |

To use your own ports:

1. In **Ports of the chip**, choose the machine with the closest ports. The fields below it fill in.
2. Choose `custom`.
3. Change the ports. You can type a number as `0xFFFD`, `FFFDh`, or `65533`.
4. Click **Save** and open the computer again.

{: .warning }
The ports for selecting and writing must differ in the bits of the mask. If they are the same, emuStudio reports an error and the chip
does not work.

<span id="configuration-file"></span>

### Configuration file

The same settings are in the `settings` of the device `audio-ay3_8910-chip` in the computer configuration file:

|---
|Name | Type | Default value | Valid values | Description
|-|:-----|-|-|-
|`audio_file` | `string` | — | File path (`.wav`) | WAV file (48 kHz, 16-bit, stereo) written instead of playing the sound
|`io_port_a_input` | `integer` | — | 0–255 | Input of port A. Without it, both I/O ports only remember values.
|`port_wiring` | `string` | `"automatic"` | `"automatic"`, `"spectrum"`, `"amstrad"`, `"timex"`, `"custom"` | Machine whose ports the chip uses
|`select_port` | `integer` | `0xFFFD` | 0–65535 | With `"custom"`, port which selects a register
|`data_port` | `integer` | `0xBFFD` | 0–65535 | With `"custom"`, port which writes the register
|`read_ports` | list of `integer` | `[0xFFFD]` | List of 0–65535 | With `"custom"`, ports which read the register
|`port_mask` | `integer` | `0xC002` | 0–65535 | With `"custom"`, address bits which the chip decodes
|---

For example, these settings connect the chip to the ports 31 and 63, decoded by the low byte of the address:

```toml
[DEVICE.settings]
port_wiring = "custom"
select_port = 0x1F
data_port = 0x3F
read_ports = [0x1F]
port_mask = 0xFF
```

To add the chip to another computer, connect it to the **ZX Spectrum bus** in the
[Schema Editor]({{ site.baseurl }}/application/computer-schema#connect-plugins).

[datasheet]: https://amigan.yatho.com/AY-3-8910.pdf
[hardware-photo]: https://commons.wikimedia.org/wiki/File:AY-3-8910.jpg
