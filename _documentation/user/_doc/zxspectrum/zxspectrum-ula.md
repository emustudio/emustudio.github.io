---
layout: default
title: Device "zxspectrum-ula"
nav_order: 7
parent: ZX Spectrum
permalink: /zxspectrum/zxspectrum-ula
---

{% include analytics.html category="ZXSpectrum" %}

# Spectrum ULA

The Spectrum ULA (`zxspectrum-ula`) is the display, keyboard, and sound of every bundled Spectrum. The original
Uncommitted Logic Array chip generated the TV picture, scanned the keyboard, and drove the speaker through one I/O
port. This page first shows how to use the display window, then documents the ports and screen memory that programs
use. The plugin provides:

- **Display.** The 256×192 bitmap with colour attributes, border, and FLASH, plus the Timex TC2048 hi-colour and
  512-pixel modes.
- **Keyboard.** The 40-key matrix, typed on the host keyboard or clicked on an on-screen overlay.
- **Beeper.** EAR and MIC output with the voltage levels and EAR feedback of each board issue.
- **Built-in joysticks.** Arrow keys and Space as joystick input on models with joystick hardware.
- **Video recording.** MP4 capture of the screen, border, and beeper.

![Ferranti 6C001E7 ZX Spectrum ULA]({{ site.baseurl }}/assets/zxspectrum/ferranti-ula.jpg)

[Photo by Karlovarak](https://commons.wikimedia.org/wiki/File:ULA6C001E7_FERRANTI.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Original manuals

- [Sinclair ZX Spectrum BASIC Programming manual](https://www.worldofspectrum.net/ZXBasicManual/index.html)
- [ZX Spectrum model, bus, timing, and peripheral reference](https://sinclair.wiki.zxnet.co.uk/wiki/ZX_Spectrum)

<span id="display-window"></span>

## Spectrum ULA window

The window shows the Spectrum screen with its border. To open it, select **Spectrum ULA** in
**Emulator → Peripheral devices** and click **Show device…**. The title is **ZX Spectrum** for the 48K + AY computer
and the model name for the others.

![ZX Spectrum display with numbered toolbar controls]({{ site.baseurl }}/assets/zxspectrum/zxspectrum-ula.png){: style="max-width: 778px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Display**. The screen and border. Click it to send host key presses to the Spectrum. |
| <span class="circle">2</span> | **Keyboard opacity**. Show the slider for the on-screen keyboard overlay. |
| <span class="circle">3</span> | **Beeper volume**. Adjust the beeper volume. |
| <span class="circle">4</span> | **Video recording**. Start recording, then stop and choose the output file. |
| <span class="circle">5</span> | **Joystick**. Switch the arrow keys and Space between keyboard and joystick input. |

### Toolbar

The toolbar at the bottom of the window adjusts the overlay and volume, records video, and selects joystick input.

![ZX Spectrum toolbar with the joystick button on the right]({{ site.baseurl }}/assets/zxspectrum/zxspectrum-ula-toolbar.png){: style="max-width: 151px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Keyboard opacity**. Adjust the on-screen keyboard overlay. |
| <span class="circle">2</span> | **Beeper volume**. Adjust the beeper volume from 0% to 100%. The default is 100%. |
| <span class="circle">3</span> | **Video recording**. Start or stop recording. |
| <span class="circle">4</span> | **Joystick**. Select joystick input. The control depends on the computer, as the next table shows. |

The joystick control matches the joystick hardware of the computer:

| Computer | Control | Choices |
|---|---|---|
| 48K + AY with [Kempston]({{ site.baseurl }}/zxspectrum/kempston-joystick) connected | Toggle button | **Enable joystick** or **Disable joystick** |
| Timex TC2048, Pentagon 128K | List | **Keyboard**, **Kempston** |
| +2, +2A, +2B, +3, Didaktik Gama ’89 | List | **Keyboard**, **Joystick 1**, **Joystick 2** |
| Other models | None | — |

[Use the built-in joysticks]({{ site.baseurl }}/zxspectrum/models#use-the-built-in-joysticks) shows which port each
choice drives.

### On-screen keyboard

The overlay draws the 40-key Spectrum keyboard over the display. Raise the **Keyboard opacity** slider to show it.

![ZX Spectrum on-screen keyboard]({{ site.baseurl }}/assets/zxspectrum/zxspectrum-ula-keyboard.png){: style="max-width: 778px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **On-screen keys**. Click a key to press it. At 0% opacity, the overlay ignores the mouse. |

### Type Spectrum keys on a PC keyboard

The display sends host key presses to the Spectrum keyboard matrix while it has focus. Letters, digits, Space, and
Enter map to the same Spectrum keys. The modifier keys map as follows:

| Host key | Spectrum key |
|---|---|
| <kbd>Shift</kbd> | CAPS SHIFT |
| <kbd>Ctrl</kbd> or <kbd>Alt</kbd> | SYMBOL SHIFT |
| <kbd>Backspace</kbd> or <kbd>Delete</kbd> | DELETE (CAPS SHIFT + 0) |

{: .tip }
In 48K BASIC, one key enters a whole keyword. For example, <kbd>J</kbd> types `LOAD` and <kbd>Ctrl</kbd>+<kbd>P</kbd>
types a quote mark.

## Port `0xFE`

Programs control the border, the beeper, and the keyboard through one port, usually addressed as `0xFE`. This
section lists how each model decodes the port, then describes the write and read bits.

| Models | Port decoding |
|---|---|
| Sinclair, Amstrad, and Didaktik models | Any even port |
| Timex TC2048, Pentagon 128K | Low byte `0xFE` |
| 48K + AY | Any even port for writes. Keyboard reads need a low byte of `0xFE` or `0xFF`. |

### Write: border, MIC, and EAR

```
Bit:  7   6   5   4   3   2   1   0
    +---+---+---+---+---+---+---+---+
    |   |   |   | E | M |   Border  |
    +---+---+---+---+---+---+---+---+
```

|---
| Bits | Name | Description
|-|-|-
| 0–2 | Border | Border colour (0–7, same palette as INK and PAPER)
| 3 | MIC | MIC output, used to save tapes and mixed into the beeper
| 4 | EAR | EAR output, the beeper
| 5–7 | — | Unused
|---

### Read: keyboard and EAR input

A read returns the keyboard state. Each zero bit in the high byte of the port address selects one half-row of five
keys. In bits 0–4, a **0** means the key is **pressed**.

|---
| Port address | Keys (bit 0 → bit 4)
|-|-
| `0xFEFE` | CAPS SHIFT, Z, X, C, V
| `0xFDFE` | A, S, D, F, G
| `0xFBFE` | Q, W, E, R, T
| `0xF7FE` | 1, 2, 3, 4, 5
| `0xEFFE` | 0, 9, 8, 7, 6
| `0xDFFE` | P, O, I, U, Y
| `0xBFFE` | ENTER, L, K, J, H
| `0x7FFE` | SPACE, SYMBOL SHIFT, M, N, B
|---

When several high-byte bits are 0, the result is the AND of the selected half-rows. Bits 5 and 7 read as 1. Bit 6 is
the EAR input: the [tape signal]({{ site.baseurl }}/zxspectrum/audiotape-player) or the
[EAR feedback](#ear-feedback) of the model.

## Screen memory

The ULA reads the screen from RAM once per frame. The screen has two parts, a bitmap and colour attributes, at
`0x4000`–`0x5AFF` in the standard layout. The 128K models and the Timex TC2048 add a second screen.

### Bitmap (`0x4000`–`0x57FF`)

The 256×192 bitmap takes 6,144 bytes. Each byte holds 8 horizontal pixels. The rows are interleaved:

```
Address bits:  15  14  13  12  11  10   9   8   7   6   5   4   3   2   1   0
               0   1   0   Y7  Y6  Y2  Y1  Y0  Y5  Y4  Y3  X4  X3  X2  X1  X0
```

Y7–Y0 is the pixel row (0–191) and X4–X0 is the byte column (0–31). The screen splits into three thirds of 64 rows.
Within each third, consecutive addresses step through the pixel rows of a character row first, then the character
rows.

### Attributes (`0x5800`–`0x5AFF`)

The 768 attribute bytes run left to right and top to bottom. Each byte colours one 8×8 character cell:

```
Bit:  7   6   5   4   3   2   1   0
    +---+---+---+---+---+---+---+---+
    | F | B | P2| P1| P0| I2| I1| I0|
    +---+---+---+---+---+---+---+---+
```

|---
| Bits | Name | Description
|-|-|-
| 0–2 | INK (I0–I2) | Foreground colour (0–7)
| 3–5 | PAPER (P0–P2) | Background colour (0–7)
| 6 | BRIGHT (B) | Brighter INK and PAPER
| 7 | FLASH (F) | INK and PAPER swap every 16 frames
|---

|---
| Index | Normal | Bright
|-|-|-
| 0 | Black | Black
| 1 | Blue | Bright Blue
| 2 | Red | Bright Red
| 3 | Magenta | Bright Magenta
| 4 | Green | Bright Green
| 5 | Cyan | Bright Cyan
| 6 | Yellow | Bright Yellow
| 7 | White | Bright White
|---

FLASH swaps INK and PAPER every 16 frames, about every 0.32 seconds. A full cycle takes 32 frames.

### 128K shadow screen

The 128K, +2, +2A, +2B, +3, and Pentagon keep the screen in RAM bank 5. Setting bit 3 of port `0x7FFD` switches the
display to bank 7. The ULA reads the selected bank whatever is paged in at `0xC000`. See
[Map memory on each model]({{ site.baseurl }}/zxspectrum/models#map-memory-on-each-model).

### Timex screen modes

The Timex TC2048 adds screen modes, selected by bits 0–2 of port `0xFF`. The window is twice as wide on this model so
the 512-pixel mode fits.

| Value | Mode | Memory |
|---|---|---|
| 0 | Standard screen | Bitmap and attributes at `0x4000` |
| 1 | Second screen | Bitmap and attributes at `0x6000` |
| 2 | Hi-colour | Bitmap at `0x4000`, one attribute byte per 8×1 pixels at `0x6000` |
| 6 | Hi-res, 512×192 | Byte columns alternate between `0x4000` and `0x6000` |

In hi-res mode, bits 3–5 of port `0xFF` set the paper colour, the ink is its complement, and both are bright. The
border shows the paper colour. Bit 6 disables the frame interrupt. A read from port `0xFF` returns the last value
written.

## Beeper

The beeper has two outputs: EAR (bit 4 of port `0xFE`) and MIC (bit 3). On the original boards they share one analog
node, so their four combinations give four voltages. The emulator centres these levels and plays them as 48 kHz,
16-bit stereo audio.

| EAR | MIC | Issue 2 boards (16K, 48K Issue 2) | All other models |
|---|---|---|---|
| 0 | Off | 0.39 V | 0.34 V |
| 0 | On | 0.73 V | 0.66 V |
| 1 | Off | 3.66 V | 3.56 V |
| 1 | On | 3.79 V | 3.70 V |

MIC is on when bit 3 is 1. On the 48K + AY computer, MIC is on when bit 3 is 0.

While a tape plays, the tape signal is mixed into the beeper at about 4% of the beeper's peak level, so you hear the
loading sounds.

### EAR feedback

On the Sinclair boards, the EAR output leaks back into the EAR input. Some programs depend on this effect, so the
emulator reproduces it per model. The feedback sets bit 6 of a port `0xFE` read:

| Models | Bit 6 is 1 when |
|---|---|
| 16K, 48K Issue 2 | The last write set EAR or MIC on |
| 48K Issue 3, NTSC, Spectrum+, 128K, +2, Pentagon, Didaktik | The last write set EAR |
| +2A, +2B, +3, Timex TC2048, 48K + AY | Never (no feedback) |

While the tape drives the EAR input, bit 6 follows the tape signal only.

## Record video

The window records the screen and beeper audio to an MP4 file.

1. Click **Start video recording** (red circle).
2. Click **Stop recording and save video** (square).
3. Choose the output file.

emuStudio finishes the MP4 in the background. Cancelling the file dialog, or closing the window while recording,
discards the capture.

The video has the native screen and border at the emulated frame rate. Window size and the keyboard overlay don't
affect it.

## Configuration

The ULA reads two optional output files, used in [automation]({{ site.baseurl }}/zxspectrum/automation#capture-the-screen-and-audio).

| Setting | Default | Description |
| --- | --- | --- |
| `audioOutputFileName` | — | Beeper audio output file: raw 48 kHz, 16-bit, stereo PCM. Type is string. |
| `outputFileName` | — | Screen output file: the 6,912-byte `.scr` image of the displayed screen. Type is string. |
