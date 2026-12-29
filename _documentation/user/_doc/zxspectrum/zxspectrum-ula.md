---
layout: default
title: Device "zxspectrum-ula"
nav_order: 7
parent: ZX Spectrum
permalink: /zxspectrum/zxspectrum-ula
---

{% include analytics.html category="ZXSpectrum" %}

# ZX Spectrum ULA

The ZX Spectrum ULA (`zxspectrum-ula`) is the display, keyboard, and sound of every bundled Spectrum. The original
Uncommitted Logic Array chip generated the TV picture, scanned the keyboard, and drove the speaker through one I/O
port. This page first shows how to use the window, then describes the ports and the screen memory for programmers, and
ends with the settings. The plugin provides:

- **Display**. The 256×192 picture with color attributes, border, and FLASH, and the extra screen modes of the Timex TC2048.
- **Keyboard**. The 40 keys, typed on the keyboard of the host or clicked by the mouse.
- **Beeper**. The speaker with the voltage levels of each board issue.
- **Built-in joysticks**. Arrow keys and Space as a joystick, on models with joystick ports.
- **Video recording**. An MP4 file with the screen, border, and sound.

![Ferranti 6C001E7 ZX Spectrum ULA]({{ site.baseurl }}/assets/zxspectrum/ferranti-ula.jpg)

[Photo by Karlovarak](https://commons.wikimedia.org/wiki/File:ULA6C001E7_FERRANTI.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Original manuals

- [Sinclair ZX Spectrum BASIC Programming manual](https://www.worldofspectrum.net/ZXBasicManual/index.html)
- [ZX Spectrum model, bus, timing, and peripheral reference](https://sinclair.wiki.zxnet.co.uk/wiki/ZX_Spectrum)

<span id="display-window"></span>

## ZX Spectrum ULA Window

The window is the TV and the keyboard of the Spectrum. To open it:

1. Select the **Emulator** tab.
2. In **Peripheral devices**, select **ZX Spectrum ULA**.
3. Click **Show device...**. The window opens with the name of the model in its title.

![Window of the ZX Spectrum ULA with the start-up screen of the Spectrum 48K and the toolbar below it]({{ site.baseurl }}/assets/zxspectrum/zxspectrum-ula.png){: style="max-width: 660px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Display**. The picture with the border. Click it to type on the Spectrum. The picture grows with the window. |
| <span class="circle">2</span> | **Toolbar**. Keyboard, sound, video, and joystick. The next section describes each control. |

The CPU must run, otherwise the picture does not change. Click **Run emulation** in the **Emulator** tab to start it.

### Toolbar

The toolbar has helpers for the keyboard on the left side, then the sound and the video. The joystick is present only on
some models.

![Toolbar of the ULA window with the keyboard, clickable keys, volume, record, joystick, and pin buttons]({{ site.baseurl }}/assets/zxspectrum/zxspectrum-ula-toolbar.png){: style="max-width: 660px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Keyboard**. Set the opacity of the [keyboard picture](#show-labels-of-the-keys). Zero hides it. |
| <span class="circle">2</span> | **Clickable keys**. Show [keys for the mouse](#press-keys-by-the-mouse) below the toolbar. |
| <span class="circle">3</span> | **Volume**. Set the volume of the speaker. |
| <span class="circle">4</span> | **Record**. Record a [video](#record-video). Click it again to stop and save the file. |
| <span class="circle">5</span> | **Joystick**. Switch the arrow keys and <kbd>Space</kbd> between the keyboard and a joystick. |
| <span class="circle">6</span> | **Always on top**. Keep the window above the other windows. |

The joystick control depends on the joystick ports of the computer:

| Computer | Control | Choices |
|---|---|---|
| 48K + AY with [Kempston]({{ site.baseurl }}/zxspectrum/kempston-joystick) | Button | On or off |
| Timex TC2048, Pentagon 128K | List | **Keyboard**, **Kempston** |
| +2, +2A, +2B, +3, Didaktik Gama ’89 | List | **Keyboard**, **Joystick 1**, **Joystick 2** |
| Other models | None | — |

[Use the built-in joysticks]({{ site.baseurl }}/zxspectrum/models#use-the-built-in-joysticks) shows which port each
choice controls.

### Type on the Spectrum

Click the display first, because the Spectrum gets keys only when the window has the focus. Letters, digits,
<kbd>Space</kbd>, and <kbd>Enter</kbd> are the same as on the Spectrum. The other keys are:

| Host key | Spectrum key |
|---|---|
| <kbd>Shift</kbd> | CAPS SHIFT |
| <kbd>Ctrl</kbd> or <kbd>Alt</kbd> | SYMBOL SHIFT |
| <kbd>Shift</kbd>+<kbd>Ctrl</kbd> | Both shifts: the extended mode (cursor **E**) |
| <kbd>Backspace</kbd> or <kbd>Delete</kbd> | DELETE (CAPS SHIFT + 0) |
| Arrow keys | Cursor keys (CAPS SHIFT + 5, 6, 7, 8) |
| Symbols, for example <kbd>"</kbd>, <kbd>+</kbd>, <kbd>:</kbd> | SYMBOL SHIFT with the key that has the symbol |

{: .tip }
In 48K BASIC, one key enters a whole command. For example, `LOAD ""` is <kbd>J</kbd> and two times <kbd>"</kbd>. If your
keyboard layout does not have the symbol, press <kbd>Ctrl</kbd>+<kbd>P</kbd> for the quote.

The Spectrum keyboard has several symbols and commands on each key. The window helps in two ways: a picture shows the labels,
and clickable keys work without the host keyboard.

### Show labels of the keys

The picture shows the host keyboard with labels of the Spectrum over the display. It only shows; you cannot click it. When
you hold a shift, the labels change to the commands and symbols which the keys give with it.

1. Click **Keyboard** in the toolbar. A slider opens.
2. Move the slider up. The picture appears over the lower part of the display.
3. Hold <kbd>Shift</kbd> or <kbd>Ctrl</kbd> to see the other labels.

![Picture of the keyboard with Spectrum labels over the display]({{ site.baseurl }}/assets/zxspectrum/zxspectrum-ula-keyboard-picture.png){: style="max-width: 660px; width: 100%; height: auto;" }

The window remembers the opacity when you close it. To hide the picture, move the slider to zero.

### Press keys by the mouse

Click **Clickable keys** in the toolbar. The 40 keys of the Spectrum appear below it. Pressed keys are highlighted, including
the ones you press on the host keyboard.

![Clickable keys of the ZX Spectrum below the toolbar]({{ site.baseurl }}/assets/zxspectrum/zxspectrum-ula-keyboard.png){: style="max-width: 660px; width: 100%; height: auto;" }

- A click presses a key for a moment.
- A shift stays pressed until the next key. For example, click **SYMBOL SHIFT** and then **P** to get a quote. To release the
  shift without a key, click it again.
- Both shifts, one after another, switch to the extended mode.

{: .note }
The CPU must run. A clicked key is released after 4 frames of the picture.

## Port `0xFE`

Programs control the border, the beeper, and the keyboard through one port, usually addressed as `0xFE`. This
section lists how each model decodes the port, then describes the write and read bits.

| Models | Port decoding |
|---|---|
| Sinclair, Amstrad, and Didaktik models | Any even port |
| Timex TC2048, Pentagon 128K | Low byte `0xFE` |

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
| 0–2 | Border | Border color (0–7, same palette as INK and PAPER)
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

The ULA reads the screen from RAM once per frame. The screen has two parts, a bitmap and color attributes, at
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

The 768 attribute bytes run left to right and top to bottom. Each byte colors one 8×8 character cell:

```
Bit:  7   6   5   4   3   2   1   0
    +---+---+---+---+---+---+---+---+
    | F | B | P2| P1| P0| I2| I1| I0|
    +---+---+---+---+---+---+---+---+
```

|---
| Bits | Name | Description
|-|-|-
| 0–2 | INK (I0–I2) | Foreground color (0–7)
| 3–5 | PAPER (P0–P2) | Background color (0–7)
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
| 2 | Hi-color | Bitmap at `0x4000`, one attribute byte per 8×1 pixels at `0x6000` |
| 6 | Hi-res, 512×192 | Byte columns alternate between `0x4000` and `0x6000` |

In hi-res mode, bits 3–5 of port `0xFF` set the paper color, the ink is its complement, and both are bright. The
border shows the paper color. Bit 6 disables the frame interrupt. A read from port `0xFF` returns the last value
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

MIC is on when bit 3 is 1.

While a tape plays, the tape signal is mixed into the beeper at about 4% of the beeper's peak level, so you hear the
loading sounds.

### EAR feedback

On the Sinclair boards, the EAR output leaks back into the EAR input. Some programs depend on this effect, so the
emulator reproduces it per model. The feedback sets bit 6 of a port `0xFE` read:

| Models | Bit 6 is 1 when |
|---|---|
| 16K, 48K Issue 2 | The last write set EAR or MIC on |
| 48K Issue 3, NTSC, Spectrum+, 48K + AY, 128K, +2, Pentagon, Didaktik | The last write set EAR |
| +2A, +2B, +3, Timex TC2048 | Never (no feedback) |

While the tape drives the EAR input, bit 6 follows the tape signal only.

## Record video

The window records the picture and the sound of the speaker to an MP4 file. To record a video:

1. Click **Record** in the toolbar. The recording starts.
2. Click **Record** again to stop. A file dialog opens.
3. Choose the file. emuStudio saves the video in the background.

If you cancel the dialog or close the window, the recording is lost.

Each frame of the Spectrum is one frame of the video, with the border. The size of the window and the keyboard picture do not
change it.

## Configuration

The settings change the border and the keyboard picture, and send the sound and the last screen to files. To change them,
choose **Emulation → Settings...** and select **ZX Spectrum ULA**. The changes take effect when you open the computer next
time.

![Settings of the ZX Spectrum ULA with the border width, transparency of the keyboard picture, audio file, and screen file]({{ site.baseurl }}/assets/zxspectrum/ula-settings.png){: style="max-width: 764px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **ZX Spectrum ULA** under **Devices**. |
| <span class="circle">2</span> | **Border width (pixels)**. The part of the border around the picture that the window shows. |
| <span class="circle">3</span> | **Transparency of the keyboard picture (%)**. The value 100 hides the picture. The slider in the window changes it too. |
| <span class="circle">4</span> | **Audio file**. A WAV file for the sound. The speaker is then silent. |
| <span class="circle">5</span> | **Screen file**. An SCR file with the last screen, written when emuStudio exits. |
| <span class="circle">6</span> | **Window**. Keep the window above others, and open it with the computer. |
| <span class="circle">7</span> | **Save**. Save the settings to the computer configuration file. |

The two files are useful in [automation]({{ site.baseurl }}/zxspectrum/automation#save-the-screen-and-sound).

### Configuration file

The same settings are in the `settings` of the device `zxspectrum-ula` in the computer configuration file:

|---
|Name | Default value | Valid values | Description
|-|-|-|-
|`border_size` | `32` | `0`, `16`, `32`, `48` | Width of the border in pixels
|`keyboard_transparency` | `100` | 0–100 | Transparency of the keyboard picture; 100 hides it
|`audio_file` | — | File path (`.wav`) | WAV file (48 kHz, 16-bit, stereo) written instead of playing the sound
|`screen_file` | — | File path (`.scr`) | Last screen, 6,912 bytes, written when emuStudio exits
|---

For example, these settings show the widest border and save the sound:

```toml
settings = { border_size = 48, audio_file = "beeper.wav" }
```
