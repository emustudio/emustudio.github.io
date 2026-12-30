---
layout: default
title: 'Device: "spaceinvaders-display"'
nav_order: 3
parent: Space Invaders
permalink: /spaceinvaders/spaceinvaders-display
---

{% include analytics.html category="SpaceInvaders" %}

# Space Invaders display

The `spaceinvaders-display` plugin emulates the cabinet around the arcade board. It provides these parts:

- the upright monitor with 224 × 256 pixels and the colored strips of the cabinet
- the coin switch, start buttons, movement, fire, and tilt
- the hardware shift register, which helps the CPU to move pictures by single pixels
- the two interrupts in each frame
- the sounds, played from WAV files that you supply

It does not emulate the DIP switches of the board. The first part of this page explains how to use the window, the second
part how to program the device, and the last part how to configure it.

![Midway Space Invaders arcade cabinet]({{ site.baseurl }}/assets/spaceinvaders/space-invaders-arcade-cabinet.jpg)

[Photo by Jordiferrer](https://commons.wikimedia.org/wiki/File:Space_Invaders_-_Midway%27s.JPG), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/).

## Original manuals

- [Midway Space Invaders upright parts catalog, including board and cabinet diagrams](https://www.arcade-museum.com/manuals-videogames/S/Space-Invaders-Upright--Midway.pdf)
- [Intel 8080 programming and hardware manuals](https://www.bitsavers.org/components/intel/8080/)

<span id="open-and-use-the-device"></span>

## Space Invaders display Window

On the **Emulator** tab, select **Space Invaders display** in **Peripheral devices** and click **Show device...**, or
double-click it. The following image shows a one-player game:

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 468px">
  <img src="{{ site.baseurl }}/assets/spaceinvaders/spaceinvaders-screen.png" alt="Space Invaders game window with numbered recording button, volume, score, invaders, player area, and lives and credits">
  <span class="circle" style="left: 9.43%; top: 95.42%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 37.54%; top: 95.51%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 35%; top: 12%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 90%; top: 27%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 90%; top: 67%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 40%; top: 91.5%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Record**. Start or stop [recording a video](#record-a-video). |
| <span class="circle">2</span> | **Volume**. Choose the loudness from 0 % to 100 %. It starts at 25 %. |
| <span class="circle">3</span> | **Score**. Read the scores of both players and the high score. |
| <span class="circle">4</span> | **Invaders**. Track the advancing formation. |
| <span class="circle">5</span> | **Player area**. Move the cannon and fire from behind the shields. |
| <span class="circle">6</span> | **Lives and credits**. Check the remaining lives and inserted coins. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **Space Invaders
display** in **Plugin windows** and press <kbd>Enter</kbd>. <kbd>F12</kbd> returns to the main screen. The picture is
drawn with characters. A larger terminal shows more detail. Press <kbd>C</kbd> to insert a coin and <kbd>1</kbd> to
start. Video recording is only in the graphical version.

<figure class="guide-screenshot" style="--screenshot-width: 1128px">
  <img src="{{ site.baseurl }}/assets/spaceinvaders/spaceinvaders-display-terminal.png" alt="Space Invaders in the terminal version with a game in progress, drawn with characters">
  <span class="circle" style="left: 2.7%; top: 91.64%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 11.87%; top: 91.64%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 85.9%; top: 3.97%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 84.31%; top: 36.81%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 32.45%; top: 76.39%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 32.45%; top: 89.17%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Sound**. Turn the sound on or off. |
| <span class="circle">2</span> | **Volume**. Choose the loudness from 0 % to 100 %. It starts at 25 %. |
| <span class="circle">3</span> | **Score**. Read the scores of both players and the high score. |
| <span class="circle">4</span> | **Invaders**. Track the advancing formation. |
| <span class="circle">5</span> | **Player area**. Move the cannon and fire from behind the shields. |
| <span class="circle">6</span> | **Lives and credits**. Check the remaining lives and inserted coins. |

</div>
</div>

Resize the window to enlarge the picture. It grows in whole steps, so all pixels keep the same size.

To pause, resume, or reset the game, use the
[execution toolbar]({{ site.baseurl }}/application/main-window#use-the-execution-toolbar) in the main window.

### Controls

Click the game window before you use the keys. A control is active while you hold its key. When the window loses focus, it
releases all controls. Point the mouse at the picture to see this list.

| Key | Action |
|:----|:-------|
| <kbd>C</kbd> | Insert coin |
| <kbd>1</kbd> | Start one-player game |
| <kbd>2</kbd> | Start two-player game |
| <kbd>Space</kbd> | Fire |
| <kbd>←</kbd> / <kbd>→</kbd> | Move |
| <kbd>T</kbd> | Tilt |

Both players use the same keys, as they take turns in a two-player game.

### Record a video

1. Click **Record**. The button stays pressed and the recording starts.
2. Click **Record** again to stop. The **Record video** dialog opens.
3. Choose an `.mp4` file and confirm. emuStudio saves the video in the background. If you cancel, the recording is
   discarded.

Closing the window also stops the recording and opens the dialog.

The video has 224 × 256 pixels at any window size and about 59.5 frames per second. It includes the sound at the chosen
**Volume**.

## Programming the display

Programs draw by writing directly to byte memory and access the device's input, shift-register, and sound functions
with the 8080 `IN` and `OUT` instructions. The device reserves CPU ports `1` through `5`; a port's read and write
functions can differ. The following sections describe the memory layout, the ports, and the interrupts.

### Screen memory layout

The framebuffer occupies `2400h` through `3FFFh`: 7168 bytes for 224 by 256 pixels, with one bit per pixel.
A set bit lights a pixel; a clear bit leaves it black. Each column occupies 32 consecutive bytes, starting at its
bottom edge. Bit 0 is the lowest pixel in a byte and bit 7 is the highest.

For screen coordinates `x = 0..223` and `y = 0..255`, with `(0, 0)` at the upper-left corner:

```text
hardwareY = 255 - y
address   = 2400h + x * 32 + (hardwareY / 8)   ; integer division
mask      = 1 << (hardwareY & 7)
```

To light one pixel without changing its neighbors, `OR` the byte with `mask`. To erase it, `AND` the byte with the
8-bit complement of `mask`.

| Pixel | Address | Mask |
|:------|:--------|:-----|
| Upper-left `(0, 0)` | `241Fh` | `80h` |
| Lower-left `(0, 255)` | `2400h` | `01h` |
| Upper-right `(223, 0)` | `3FFFh` | `80h` |
| Lower-right `(223, 255)` | `3FE0h` | `01h` |

There is no color attribute memory. With the default `color_overlay = true`, lit pixels are red in rows `0`–`63`, white in
rows `64`–`183`, and green in rows `184`–`255`. With `color_overlay = false`, all lit pixels are white.

### I/O ports

| Port | Read | Write |
|:-----|:-----|:------|
| `1` | Coin, start buttons, and controls of player 1 | Ignored |
| `2` | Tilt and controls of player 2 | Shift amount (low three bits) |
| `3` | Shift-register result | Sound control 1 |
| `4` | Returns zero | Shift data |
| `5` | Returns zero | Sound control 2 |

#### Controls input

`IN 1` and `IN 2` return the state of the controls. A held control sets its bit and a released control clears it. Reading a
port does not change the state.

| Bit | Mask | `IN 1` | `IN 2` |
|:----|:-----|:-------|:-------|
| `0` | `01h` | Coin (<kbd>C</kbd>) | Always clear |
| `1` | `02h` | Start two-player game (<kbd>2</kbd>) | Always clear |
| `2` | `04h` | Start one-player game (<kbd>1</kbd>) | Tilt (<kbd>T</kbd>) |
| `3` | `08h` | Always set | Always clear |
| `4` | `10h` | Fire (<kbd>Space</kbd>) | Fire (<kbd>Space</kbd>) |
| `5` | `20h` | Move left (<kbd>←</kbd>) | Move left (<kbd>←</kbd>) |
| `6` | `40h` | Move right (<kbd>→</kbd>) | Move right (<kbd>→</kbd>) |
| `7` | `80h` | Always clear | Always clear |

The arcade game reads port 1 for player 1 and port 2 for player 2. The same keys drive both. Bits 0, 1, 3, and 7 of port 2
belong to the DIP switches on the original board, which the device does not emulate.

For example, `IN 1` followed by `ANI 10h` tests whether Fire is held.

#### Hardware shift register

The 16-bit shift register helps programs align sprite data. `OUT 4` loads a new byte into the high half and moves the
previous high byte into the low half. `OUT 2` selects a shift amount from `0` to `7`; other bits are ignored.
`IN 3` returns the shifted eight-bit result:

```text
OUT 4: register = (newByte << 8) | (oldRegister >> 8)
OUT 2: amount   = value & 7
IN 3:  result   = (register >> (8 - amount)) & FFh
```

Writing `AAh`, then `55h`, to port `4` leaves `55AAh` in the register. Selecting shift amount `2` makes `IN 3` return `56h`.
Reading the result does not change the register. **Reset emulation** clears both the register and the shift amount.

#### Sound output

`OUT 3` and `OUT 5` latch sound-control bits. Set bit 5 of port `3` first, because it enables the amplifier. The table
lists the effect of each bit and its file in the [directory with sound samples](#configuration):

| Bit | `OUT 3` | `OUT 5` |
|:----|:--------|:--------|
| `0` | UFO loop (`0.wav`) | Fleet step 1 (`4.wav`) |
| `1` | Shot (`1.wav`) | Fleet step 2 (`5.wav`) |
| `2` | Player hit (`2.wav`) | Fleet step 3 (`6.wav`) |
| `3` | Invader hit (`3.wav`) | Fleet step 4 (`7.wav`) |
| `4` | Bonus (`9.wav`) | UFO hit (`8.wav`) |
| `5` | Amplifier enable | Ignored |
| `6`–`7` | Ignored | Ignored |

One-shot effects trigger when their bit changes from 0 to 1 while the amplifier is enabled. Clear the bit before
setting it again to replay an effect; repeatedly writing the same value does not restart it. Keep the other
control bits when changing an effect. The UFO sample loops while port `3` bits 0 and 5 are both set.
Clearing bit 0 stops the UFO loop; clearing bit 5 stops all sounds. **Reset emulation** clears both sound latches and stops
playback.

For example, writing `20h`, then `22h`, then `20h` to port `3` enables sound, triggers a shot, and clears its trigger
bit ready for another shot.

### Raster interrupts

The device interrupts the CPU twice in each frame. Programs use the two interrupts to redraw the half of the screen that
the beam is not drawing.

| Interrupt | Handler | Beam position | CPU cycles from the frame start |
|:----------|:--------|:--------------|:--------------------------------|
| `RST 1` | `0008h` | Line 96, near the middle of the screen | 12,288 |
| `RST 2` | `0010h` | Line 224, the end of the visible picture | 28,672 |

A frame has 262 lines of 128 CPU cycles, or 33,536 cycles. The window shows a new picture with every `RST 2`. At
1996.8 kHz, this gives about 59.5 frames per second. The timing follows the CPU cycles, so a faster CPU also makes the game
faster.

Before you enable interrupts with `EI`, initialize a stack in RAM and install both handlers. A handler must preserve the
registers it changes. Use `EI` before `RET` to allow the next interrupt.

The arcade ROMs already contain these handlers. The bundled computer protects their addresses, so emuStudio refuses to load
your own handlers there. To use them, copy `SpaceInvaders.toml` to a new file in `config/`, change its `name`, and in
`[MEMORY.settings]` omit the ROM images and clear the protected ranges:

```toml
rom_starts = []
rom_ends = []
```

A program that does not use interrupts can keep them disabled with `DI`; the picture is still updated.

## Configuration

<span id="display-settings"></span>

To change the settings, choose **Emulation → Settings...** and select **Space Invaders display**. The changes take effect
when you open the computer next time.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 694px">
  <img src="{{ site.baseurl }}/assets/spaceinvaders/spaceinvaders-settings.png" alt="Settings dialog with Space Invaders display selected, showing the colors, sound samples, and files for automation">
  <span class="circle" style="left: 27.98%; top: 31.59%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 56.36%; top: 23.38%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 41.67%; top: 29.15%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 57.52%; top: 38.63%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 56.29%; top: 47.65%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 41.6%; top: 57.04%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 42.46%; top: 66.43%;" aria-hidden="true">7</span>
  <span class="circle" style="left: 89%; top: 96.21%;" aria-hidden="true">8</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **Space Invaders display** under **Devices**. |
| <span class="circle">2</span> | **Colors as on the cabinet**. Show the red and green strips of the cabinet. Clear it for white pixels only. |
| <span class="circle">3</span> | **Sound**. Clear it to turn off the sound, also in the audio file and in videos. The **Sound** button in the window changes the same setting. |
| <span class="circle">4</span> | **Directory with sound samples**. Choose the directory with your files `0.wav`–`9.wav`. |
| <span class="circle">5</span> | **Controls held in automation**. Choose a file with controls for [automation]({{ site.baseurl }}/spaceinvaders/automation#hold-a-control). |
| <span class="circle">6</span> | **Audio file**. Write the sound to a file instead of playing it. |
| <span class="circle">7</span> | **Screen file**. Write the last picture to a file when emuStudio exits. |
| <span class="circle">8</span> | **Save**. Store the settings of all plugins. **Cancel** discards the changes. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#change-settings-in-a-terminal), choose
**Settings** on the main screen and select **Space Invaders display** in the list.

<figure class="guide-screenshot" style="--screenshot-width: 894px">
  <img src="{{ site.baseurl }}/assets/spaceinvaders/spaceinvaders-settings-terminal.png" alt="Settings dialog in the terminal version with Space Invaders display selected and its settings on the right side">
  <span class="circle" style="left: 25.26%; top: 28.19%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 56.54%; top: 30.61%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 37.42%; top: 37.88%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 25.34%; top: 47.58%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 25.34%; top: 57.27%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 25.34%; top: 66.96%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 25.34%; top: 76.66%;" aria-hidden="true">7</span>
  <span class="circle" style="left: 81.71%; top: 88.78%;" aria-hidden="true">8</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **Space Invaders display** under **Devices**. |
| <span class="circle">2</span> | **Colors as on the cabinet**. Show the red and green strips of the cabinet. Clear it for white pixels only. |
| <span class="circle">3</span> | **Sound**. Clear it to turn off the sound, also in the audio file and in videos. The **Sound** button in the window changes the same setting. |
| <span class="circle">4</span> | **Directory with sound samples**. Choose the directory with your files `0.wav`–`9.wav`. |
| <span class="circle">5</span> | **Controls held in automation**. Choose a file with controls for [automation]({{ site.baseurl }}/spaceinvaders/automation#hold-a-control). |
| <span class="circle">6</span> | **Audio file**. Write the sound to a file instead of playing it. |
| <span class="circle">7</span> | **Screen file**. Write the last picture to a file when emuStudio exits. |
| <span class="circle">8</span> | **Save**. Store the settings of all plugins. **Cancel** discards the changes. |

</div>
</div>

<span id="configuration-file"></span>

### Edit the configuration file

The same settings are in the `settings` table of the device in `config/SpaceInvaders.toml`. Close the computer before you
edit the file.

```toml
[DEVICE.settings]
color_overlay = true
sound_enabled = true
sound_samples_directory = "space-invaders/sounds"
```

| Setting | Type | Default | Description |
|:--------|:-----|:--------|:------------|
| `color_overlay` | `boolean` | `true` | Red pixels at the top, white in the middle, and green at the bottom. With `false`, all pixels are white. |
| `sound_enabled` | `boolean` | `true` | Sound of the game. With `false`, the audio file and recorded videos are silent too. |
| `sound_samples_directory` | `string` | `"space-invaders/sounds"` | Directory with the files `0.wav`–`9.wav`. A relative path starts in `media/`. |
| `input_file` | `string` | None | File with controls held during automation, one name per line. Normal use ignores it. |
| `audio_file` | `string` | None | `.wav` file which receives the sound. The sound is not played. |
| `screen_file` | `string` | None | `.png` file which receives the last picture. |

Relative paths in the last three settings start in the directory where you run emuStudio.

Missing samples or a missing audio device do not stop the emulation. emuStudio logs a warning and the affected sounds stay
silent.

### Update an older configuration

emuStudio 0.52 renamed the settings of the display and the memory. Old names in the configuration file have no effect,
and `--set` rejects them. If you keep your own copy of `SpaceInvaders.toml`, replace them:

| Plugin | Old name | New name |
|:-------|:---------|:---------|
| Display | `colorOverlay` | `color_overlay` |
| Display | `soundSamplesDirectory` | `sound_samples_directory`. Relative paths now start in `media/`. |
| Display | `scale` | None. Resize the window. |
| Display | `soundEnabled` | `sound_enabled` |
| Display | `controlsFileName` | `input_file` |
| Display | `audioFileName` | `audio_file` |
| Display | `screenFileName` | `screen_file` |
| Memory | `imageName0`, `imageName1`, … | `images`, one list. Relative paths now start in `media/`. |
| Memory | `imageAddress0`, `imageAddress1`, … | `image_addresses`, one list |
| Memory | `imageBank0`, `imageBank1`, … | `image_banks`, one list |
| Memory | `ROMfrom0`, `ROMto0`, … | `rom_starts` and `rom_ends`, two lists |
| Memory | `memorySize`, `banksCount`, `commonBoundary` | `size`, `banks`, `common_boundary`. The defaults suit this computer. |
