---
layout: default
title: Device "audio-ay3_8910-chip"
nav_order: 9
parent: ZX Spectrum
permalink: /zxspectrum/audio-ay3_8910-chip
---

{% include analytics.html category="ZXSpectrum" %}

# AY-3-8910 Programmable Sound Generator

The General Instrument **AY-3-8910** is a Programmable Sound Generator (PSG): three tones, noise, and a volume
envelope under software control. Once a program sets its registers, the chip keeps playing while the CPU does other
work. The `audio-ay3_8910-chip` plugin adds this chip to the ZX Spectrum 48K + AY, 128K, +2, +2A, +2B, +3, and
Pentagon 128K computers. It provides:

- **Three tone channels** (A, B, C). Square waves with a 12-bit period.
- **One noise generator.** Shared by all channels, with a 5-bit period.
- **One envelope generator.** Shared by all channels, with a 16-bit period and 8 shapes.
- **Volume control.** A 4-bit fixed volume per channel, or the envelope.
- **Configurable port wiring.** Presets for the Sinclair, Amstrad, Melodik, and Timex interfaces.
- **Stereo output.** 48 kHz, 16-bit PCM to the host speakers or a file.

The I/O ports A and B (R14 and R15) aren't connected to any device. The `ioPortAInput` setting controls what a
program reads from them.

![General Instrument AY-3-8910 sound chip in its 40-pin package]({{ site.baseurl }}/assets/zxspectrum/ay-3-8910-chip.jpg){: width="392" }

*AY-3-8910 chip. Photo by [Joho345, via Wikimedia Commons][hardware-photo]{:target="_blank"} (public domain).*

The original 48K Spectrum only had a beeper; AY sound needed an expansion interface. The 128K and its successors
include the **AY-3-8912**, the same sound generator in a smaller package with one I/O port.

## Original manuals

[General Instrument AY-3-8910/8912/8913 datasheet (PDF)][datasheet]{:target="_blank"} covers the chip's pins,
registers, sound generation, and electrical characteristics.

- [General Instrument AY-3-8910 data sheet archive](https://www.bitsavers.org/components/generalInstrument/)

<span id="gui"></span>

## AY-3-8910 Audio window

The **AY-3-8910 Audio** window shows the recent output of the chip. To open it, select **AY-3-8910** in
**Emulator → Peripheral devices** and click **Show device…**.

![AY-3-8910 waveform monitor showing generated chip output]({{ site.baseurl }}/assets/zxspectrum/ay-waveform.png){: style="max-width: 720px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Waveform**. The recent mixed output of the three channels. |
| <span class="circle">2</span> | **AY output volume**. Adjust the playback volume from 0% to 100%. |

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

The [Spectrum Bus]({{ site.baseurl }}/zxspectrum/zxspectrum-bus#io-port-dispatch) combines reads when the AY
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

On the 128K models, port A of the real chip drives the RS-232 and MIDI lines. The emulator doesn't connect either
port, so the `ioPortAInput` setting decides what reads return:

| `ioPortAInput` | Read R14 | Read R15 |
|---|---|---|
| `-1` (default) | The last value written | The last value written |
| `0`–`255`, port in input mode | The `ioPortAInput` value | `0xFF` |
| `0`–`255`, port in output mode | The last value written AND `ioPortAInput` | The last value written |

R7 bit 6 sets the direction of port A and bit 7 the direction of port B. The bundled 128K and +2 use `191`
(`0xBF`). The +2A, +2B, +3, and Pentagon use `255`.

## Audio output

The chip produces 48 kHz, 16-bit stereo audio. The three channels are mixed equally. A 16-step logarithmic volume
table approximates the non-linear output of the real chip.

The chip counts CPU T-states, so pitch stays correct at any emulation speed. The tone, noise, and envelope
generators derive their rate from the CPU clock in hertz and keep their divider state between audio buffers.
Writing R13 restarts the envelope with its continue, attack, alternate, and hold behaviour.

The windowed emulator plays the audio on the host. In headless automation, set
`device:audio-ay3_8910-chip.outputFileName` with [`--set`]({{ site.baseurl }}/application/automation#override-plugin-settings)
to save raw signed 16-bit little-endian stereo PCM.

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

1. Open **ZX Spectrum 48K + AY**. Save the example as `ay-tone.asm` and open it in the editor.
2. Click **Save & Compile source file**, then **Load to memory**. The program loads at `0x8000`.
3. In **Emulator → Peripheral devices**, select **AY-3-8910** and click **Show device…**.
4. Click **Run**.

The note plays for about half a second, then stops, and the CPU halts. The bundled
[Ode to Joy example]({{ site.baseurl }}/zxspectrum/software#ayodetojoyasm) plays three voices at once.

## Configuration

The AY settings choose the port wiring. Each bundled computer already has the wiring of its model, so change it only
for a custom computer or an add-on interface.

### Configure AY ports

1. In **Emulator → Peripheral devices**, select **AY-3-8910** and click **Show settings…**. The **AY-3-8910
   Settings** dialog opens.
2. Choose a **Preset** and click **Load**, or edit the fields in **Ports**. Enter 16-bit hexadecimal values with an
   optional `0x` prefix. Separate several readback ports with commas.
3. Click **Save**, then reopen the virtual computer.

The new wiring applies when the computer opens. Press **Esc** to discard unsaved edits.

![AY-3-8910 Settings with the Sinclair preset selected]({{ site.baseurl }}/assets/zxspectrum/ay-settings.png){: style="max-width: 430px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Preset** and **Load** fill the port fields. Saved values that match a preset select it when the dialog opens. |
| <span class="circle">2</span> | **Ports** sets the **Register-select port**, **Data-write port**, **Readback ports**, and **Address mask**. |
| <span class="circle">3</span> | **Save** stores the wiring in the computer config file. |

### Presets

Each preset reproduces the port decoding of one interface:

| Preset | Register select | Data write | Readback | Mask |
|---|---|---|---|---|
| Sinclair ZX Spectrum 128K / grey +2 (default) | `0xFFFD` | `0xBFFD` | `0xFFFD` | `0xC002` |
| ZX Spectrum 48K + Didaktik Melodik | `0xFFFD` | `0xBFFD` | `0xFFFD` | `0xC002` |
| Amstrad ZX Spectrum +2A / +3 | `0xFFFD` | `0xBFFD` | `0xFFFD`, `0xBFFD` | `0xC002` |
| Timex Sinclair TS2068 | `0x00F5` | `0x00F6` | `0x00F6` | `0x00FF` |

The Sinclair and Melodik presets are identical, so the dialog shows **Sinclair** when it reopens that wiring.
Custom wiring leaves the preset blank.

<span id="configuration-file"></span>

### Computer config file settings

The bundled computers store the AY settings in their computer config files:

| Computer | AY settings |
|---|---|
| ZX Spectrum 48K + AY | `settings = {}` (Sinclair wiring) |
| Sinclair ZX Spectrum 128K, Amstrad ZX Spectrum +2 | `settings = { ioPortAInput = 191 }` |
| Amstrad ZX Spectrum +2A, +2B, +3 | `settings = { portWiring = ["0xFFFD", "0xBFFD", "0xFFFD,0xBFFD", "0xC002"], ioPortAInput = 255 }` |
| Pentagon 128K (1991) | `settings = { ioPortAInput = 255 }` |

`portWiring` holds four strings: the register-select address, the data-write address, the readback ports separated
by commas, and the mask.

| Setting | Default | Description |
| --- | --- | --- |
| `outputFileName` | — | Audio output file. Type is string. |
| `portWiring` | `["0xFFFD","0xBFFD","0xFFFD","0xC002"]` | AY port wiring: register select, data write, readback ports, and mask. Type is list. |
| `ioPortAInput` | `-1` | Byte that reads of disconnected I/O port A return, from `0` to `255`. `-1` returns the register value. |

To add the AY to a custom computer, copy its `[[DEVICE]]` entry and connection from
`config/ZxSpectrum48K.toml`. Set the connection's `to` value to the ID of your Spectrum Bus:

```toml
[[DEVICE]]
schemaPoint = "500,400"
path = "audio-ay3_8910-chip.jar"
settings = {}
name = "audio-ay3_8910-chip"
id = "060662e2-17d8-4dbc-9bde-98797ecd4e76"
type = "DEVICE"

[[connections]]
bidirectional = true
from = "060662e2-17d8-4dbc-9bde-98797ecd4e76"
to = "c16f6ea4-c26f-4dbf-972b-893c22a0d92c"
points = ["500,320", "320,320"]
```

[datasheet]: https://amigan.yatho.com/AY-3-8910.pdf
[hardware-photo]: https://commons.wikimedia.org/wiki/File:AY-3-8910.jpg
