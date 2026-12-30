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

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 660px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/zxspectrum-ula.png" alt="Window of the ZX Spectrum ULA, which loads Manic Miner from the tape, with the toolbar below the picture">
  <span class="circle" style="left: 50%; top: 18%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 22.07%; top: 95.69%;" aria-hidden="true">2</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Display**. The picture with the border. Click it to type on the Spectrum. The picture grows with the window. |
| <span class="circle">2</span> | **Toolbar**. Keyboard, sound, video, and joystick. The next section describes each control. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **ZX Spectrum ULA**
in **Plugin windows** and press <kbd>Enter</kbd>. <kbd>F12</kbd> returns to the main screen.

<figure class="guide-screenshot" style="--screenshot-width: 1083px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/zxspectrum-ula-terminal.png" alt="ZX Spectrum ULA in the terminal version with the title of Manic Miner drawn with characters">
  <span class="circle" style="left: 71.19%; top: 31.49%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 24.65%; top: 89.58%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 49.58%; top: 95.24%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Display**. The picture with the border, drawn with characters. Type here on the Spectrum. A terminal with more columns and rows shows more detail. |
| <span class="circle">2</span> | **Controls**. Volume and joystick. The next section describes them. |
| <span class="circle">3</span> | **Hint**. <kbd>Shift</kbd>+<kbd>Tab</kbd> moves to the controls and <kbd>F11</kbd> shows only the picture. |

</div>
</div>

The CPU must run, otherwise the picture does not change. Click **Run emulation** in the **Emulator** tab to start it.

### Toolbar

The toolbar has the keyboard on the left side, then the sound and the video. The joystick is present only on
some models.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 660px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/zxspectrum-ula-toolbar.png" alt="Toolbar of the ULA window with the keyboard, volume, record, joystick, and pin buttons">
  <span class="circle" style="left: 3.8%; top: 82%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 8.3%; top: 82%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 12.9%; top: 82%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 19.1%; top: 82%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 96.5%; top: 82%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Keyboard**. Show or hide the [keyboard](#use-the-on-screen-keyboard) below the toolbar. |
| <span class="circle">2</span> | **Volume**. Set the volume of the speaker. |
| <span class="circle">3</span> | **Record**. Record a [video](#record-video). Click it again to stop and save the file. |
| <span class="circle">4</span> | **Joystick**. Switch the arrow keys and <kbd>Space</kbd> between the keyboard and a joystick. |
| <span class="circle">5</span> | **Always on top**. Keep the window above the other windows. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

The controls are below the picture. Press <kbd>Shift</kbd>+<kbd>Tab</kbd> to reach them. The on-screen keyboard and
video recording are only in the graphical version.

<figure class="guide-screenshot" style="--screenshot-width: 1083px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/zxspectrum-ula-toolbar-terminal.png" alt="Controls of the ULA window in the terminal version">
  <span class="circle" style="left: 24.65%; top: 11.17%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 37.95%; top: 42.24%;" aria-hidden="true">2</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Volume**. Set the volume of the speaker with the arrow keys. |
| <span class="circle">2</span> | **Joystick**. Switch the arrow keys and <kbd>Space</kbd> between the keyboard and a joystick. |

</div>
</div>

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

The Spectrum keyboard has several symbols and commands on each key. The on-screen keyboard shows them all.

<span id="show-labels-of-the-keys"></span>
<span id="press-keys-by-the-mouse"></span>

### Use the on-screen keyboard

The window can show the keyboard of the Spectrum 48K with all its labels. You can read the labels and press the keys with the
mouse:

1. Click **Keyboard** in the toolbar. The keyboard appears below the toolbar.
2. Click a key. The program gets it, and the display keeps the focus, so you can also continue on the host keyboard.
3. Click **Keyboard** again to hide the keyboard.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 918px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/zxspectrum-ula-keyboard.png" alt="Window of the ULA with the picture of the Spectrum keyboard below the toolbar. SYMBOL SHIFT is pressed">
</figure>

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

The [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal) does not have the on-screen keyboard.
Type on the host keyboard, as in the [table above](#type-on-the-spectrum).

</div>
</div>

- A key stays pressed while you hold the mouse button.
- A shift stays pressed until the next key. For example, click **SYMBOL SHIFT** and then **P** to get a quote. To release the
  shift without a key, click it again.
- Both shifts, one after another, switch to the extended mode.
- Keys that you hold on the host keyboard look pressed, too. In the picture above, it is **SYMBOL SHIFT**.

{: .note }
The CPU must run, otherwise the program does not notice the key.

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

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 676px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/ula-settings.png" alt="Settings of the ZX Spectrum ULA with the border width, audio file, and screen file">
  <span class="circle" style="left: 24.51%; top: 36.34%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 54.46%; top: 27.33%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 40.48%; top: 33.95%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 41.37%; top: 44.72%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 48.69%; top: 59.83%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 88.71%; top: 95.65%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **ZX Spectrum ULA** under **Devices**. |
| <span class="circle">2</span> | **Border width (pixels)**. The part of the border around the picture that the window shows. |
| <span class="circle">3</span> | **Audio file**. A WAV file for the sound. The speaker is then silent. |
| <span class="circle">4</span> | **Screen file**. An SCR file with the last screen, written when emuStudio exits. |
| <span class="circle">5</span> | **Window**. Keep the window above others, and open it with the computer. |
| <span class="circle">6</span> | **Save**. Save the settings to the computer configuration file. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#change-settings-in-a-terminal), choose
**Settings** on the main screen and select **ZX Spectrum ULA** in the list.

<figure class="guide-screenshot" style="--screenshot-width: 894px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/ula-settings-terminal.png" alt="Settings dialog in the terminal version with ZX Spectrum ULA selected and its settings on the right side">
  <span class="circle" style="left: 18.22%; top: 36.33%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 25.34%; top: 46.58%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 25.34%; top: 56.83%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 25.34%; top: 67.09%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 81.71%; top: 84.17%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **ZX Spectrum ULA** under **Devices**. |
| <span class="circle">2</span> | **Border width (pixels)**. The part of the border around the picture that the window shows. |
| <span class="circle">3</span> | **Audio file**. A WAV file for the sound. The speaker is then silent. |
| <span class="circle">4</span> | **Screen file**. An SCR file with the last screen, written when emuStudio exits. |
| <span class="circle">5</span> | **Save**. Save the settings to the computer configuration file. |

</div>
</div>

The two files are useful in [automation]({{ site.baseurl }}/zxspectrum/automation#save-the-screen-and-sound).

### Configuration file

The same settings are in the `settings` of the device `zxspectrum-ula` in the computer configuration file:

|---
|Name | Type | Default value | Valid values | Description
|-|:-----|-|-|-
|`border_size` | `integer` | `32` | `0`, `16`, `32`, `48` | Width of the border in pixels
|`audio_file` | `string` | — | File path (`.wav`) | WAV file (48 kHz, 16-bit, stereo) written instead of playing the sound
|`screen_file` | `string` | — | File path (`.scr`) | Last screen, 6,912 bytes, written when emuStudio exits
|---

For example, these settings show the widest border and save the sound:

```toml
settings = { border_size = 48, audio_file = "beeper.wav" }
```
