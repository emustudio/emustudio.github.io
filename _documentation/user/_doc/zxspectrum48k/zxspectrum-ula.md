---
layout: default
title: Device "zxspectrum-ula"
nav_order: 9
parent: ZX Spectrum 48K
permalink: /zxspectrum48k/zxspectrum-ula
---

{% include analytics.html category="ZXSpectrum48K" %}

# ZX Spectrum ULA

Open the ULA window to view the Spectrum screen, use the keyboard, or record video. The port and screen-memory reference explains how a program controls the display, keyboard scan, and beeper.

The `zxspectrum-ula` plugin emulates the Uncommitted Logic Array (ULA) chip, which is the central mediator of the
ZX Spectrum's host-to-emulator interaction. The ULA handles:

- **Video display** — renders the 256×192 pixel bitmap with colour attributes and border
- **Keyboard** — reads the 40-key keyboard matrix
- **Audio (beeper)** — produces 1-bit audio output via the EAR and MIC lines
- **Video recording** — captures emulation to MP4 video files

All ULA functions are accessed through a single I/O port: **port `0xFE`** (254 decimal).

![Ferranti 6C001E7 ZX Spectrum ULA]({{ site.baseurl }}/assets/zxspectrum48k/ferranti-ula.jpg)

[Photo by Karlovarak](https://commons.wikimedia.org/wiki/File:ULA6C001E7_FERRANTI.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Original manuals

- [Sinclair ZX Spectrum BASIC Programming manual](https://www.worldofspectrum.net/ZXBasicManual/index.html)
- [ZX Spectrum model, bus, timing, and peripheral reference](https://sinclair.wiki.zxnet.co.uk/wiki/ZX_Spectrum)

<span id="display-window"></span>

## ZX Spectrum ULA Window

When the emulation is running, the ZX Spectrum display can be opened from the device list. It shows the 256×192 pixel
screen with border, an on-screen keyboard overlay, and a toolbar with controls.

![ZX Spectrum display with numbered toolbar controls]({{ site.baseurl }}/assets/zxspectrum48k/zxspectrum-ula.png){: style="max-width: 778px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Display**. The running Spectrum ROM writes its screen through the ULA. |
| <span class="circle">2</span> | **Keyboard opacity**. Show the slider for the on-screen keyboard overlay. |
| <span class="circle">3</span> | **Beeper volume**. Adjust the Spectrum beeper volume. |
| <span class="circle">4</span> | **Video recording**. Start recording, then stop and choose the output file. |
| <span class="circle">5</span> | **Joystick**. Switch between Kempston joystick and Spectrum keyboard input. |

### Toolbar

Use the toolbar at the bottom of the display window to adjust the keyboard overlay or volume, record video, or enable joystick input.

![ZX Spectrum toolbar with the joystick button on the right]({{ site.baseurl }}/assets/zxspectrum48k/zxspectrum-ula-toolbar.png){: style="max-width: 151px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Keyboard opacity**. Adjust the on-screen keyboard overlay. |
| <span class="circle">2</span> | **Beeper volume**. Adjust beeper volume. |
| <span class="circle">3</span> | **Video recording**. Start or stop recording. |
| <span class="circle">4</span> | **Joystick**. Enable or disable [Kempston Joystick]({{ site.baseurl }}/zxspectrum48k/kempston-joystick) input when the device is installed. |

### On-screen keyboard

The ZX Spectrum's 40-key rubber keyboard layout is rendered as an overlay on the display canvas. The keyboard can
be made visible by adjusting the keyboard opacity slider in the toolbar.

![ZX Spectrum on-screen keyboard]({{ site.baseurl }}/assets/zxspectrum48k/zxspectrum-ula-keyboard.png){: style="max-width: 778px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **On-screen keys**. Click keys to send Spectrum key presses. Adjust keyboard opacity from the display toolbar. |

The on-screen keyboard is interactive — keys can be clicked with the mouse to simulate key presses and releases.
When the keyboard overlay opacity is set to 0%, mouse interaction is disabled.

## Port `0xFE` — Write (output)

Writing to port `0xFE` controls the border colour and audio output:

```
Bit:  7   6   5   4   3   2   1   0
    +---+---+---+---+---+---+---+---+
    |   |   |   | E | M |   Border  |
    +---+---+---+---+---+---+---+---+
```

|---
| Bits | Name | Description
|-|-|-
| 0–2 | Border | Border colour (0–7, same palette as INK/PAPER)
| 3 | MIC | MIC output (directly active-low for beeper)
| 4 | EAR | EAR output (speaker/internal audio)
| 5–7 | — | Unused
|---

## Port `0xFE` — Read (input)

Reading from port `0xFE` returns the keyboard state. The high byte of the port address selects which keyboard
half-row(s) to read. A **zero** in bits 0–4 means the corresponding key is **pressed**.

|---
| Port address | Keys (bit 0 → bit 4)
|-|-
| `0xFEFE` | SHIFT, Z, X, C, V
| `0xFDFE` | A, S, D, F, G
| `0xFBFE` | Q, W, E, R, T
| `0xF7FE` | 1, 2, 3, 4, 5
| `0xEFFE` | 0, 9, 8, 7, 6
| `0xDFFE` | P, O, I, U, Y
| `0xBFFE` | ENTER, L, K, J, H
| `0x7FFE` | SPACE, SYMBOL SHIFT, M, N, B
|---

If more than one address line is made low, the result is the logical AND of all selected half-rows. Bit 6 reflects
the EAR input from the tape (active high).

### Host keyboard mapping

The host keyboard is mapped to the ZX Spectrum keyboard as follows:

- **Host SHIFT + key** → ZX Spectrum CAPS SHIFT + key
- **Host CTRL or ALT + key** → ZX Spectrum SYMBOL SHIFT + key
- **Host BACKSPACE or DELETE** → ZX Spectrum DELETE (CAPS SHIFT + 0)
- **Plain key** → ZX Spectrum key directly

## Screen memory layout

The ZX Spectrum's screen memory starts at address `0x4000` and is divided into two sections:

### Bitmap memory (`0x4000`–`0x57FF`)

The 256×192 pixel display is stored as a bitmap at addresses `0x4000` to `0x57FF` (6,144 bytes). Each byte represents
8 horizontal pixels.

The memory layout is not linear — it is interleaved in a characteristic pattern:

```
Address bits:  15  14  13  12  11  10   9   8   7   6   5   4   3   2   1   0
               0   1   0   Y7  Y6  Y2  Y1  Y0  Y5  Y4  Y3  X4  X3  X2  X1  X0
```

Where Y7–Y0 represent the pixel row (0–191) and X4–X0 represent the byte column (0–31).

The screen is divided into three "thirds" of 64 lines each. Within each third, lines are grouped by their low 3 bits
first, then by the next 3 bits. This interleaving was designed to simplify the ULA hardware.

### Attribute memory (`0x5800`–`0x5AFF`)

The colour attributes overlay the bitmap and are arranged linearly from left to right, top to bottom. Each attribute
byte controls the colour of an 8×8 pixel character cell:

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
| 6 | BRIGHT (B) | Brightness flag (makes colours brighter)
| 7 | FLASH (F) | Flash flag (swaps INK and PAPER periodically)
|---

The colour palette (indices 0–7):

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

### FLASH effect

The FLASH attribute causes the INK and PAPER colours of the affected character cell to swap every 16 frames
(approximately every 0.32 seconds). A full normal→inverted→normal cycle takes 32 frames (~0.64 seconds).

## Audio (beeper)

The ZX Spectrum produces sound using a 1-bit beeper, controlled by bits 3 and 4 of port `0xFE`. On the real hardware
(Issue 3 board), the EAR and MIC outputs share an analog node through resistors, producing four observable voltage
levels:

|---
| EAR (bit 4) | MIC (bit 3) | Voltage
|-|-|-
| 0 | 0 (high) | 0.34 V
| 0 | 1 (low)  | 0.66 V
| 1 | 0 (high) | 3.56 V
| 1 | 1 (low)  | 3.70 V
|---

The emulator models these Issue 3 voltage levels by centering them and scaling into 16-bit PCM audio. The output
is resampled to 48 kHz stereo using fixed-point time accumulation to maintain long-term timing accuracy.

When a tape is playing, the tape input signal is mixed into the beeper output at a reduced amplitude (4% of beeper peak)
to reproduce the familiar loading sounds.

### Volume control

The beeper volume can be adjusted from 0% to 100% using the volume slider in the toolbar. By default, the volume is
set to 100%.

## Video recording

The display window records video and beeper audio to an MP4 file.

1. Click **Start video recording** (red circle icon).
2. Click **Stop recording and save video** (square icon).
3. Choose the output file. Saving finishes the MP4 in the background.

Canceling the file dialog or closing the display with a recording in progress discards the capture.

Video records the native screen and border at the emulated frame rate. Window resizing and the keyboard overlay
do not affect the recording. Encoding runs while recording, so Save only finishes the MP4 and adds the audio.

## Configuration

| Setting | Default | Description |
| --- | --- | --- |
| `audioOutputFileName` | — | Beeper audio output file. Type is string. |
| `outputFileName` | — | Screen output file. Type is string. |
