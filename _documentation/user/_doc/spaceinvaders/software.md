---
layout: default
title: Original software
nav_order: 1
parent: Space Invaders
permalink: /spaceinvaders/software
---

{% include analytics.html category="SpaceInvaders" %}

# Original software for Space Invaders

Load the four original ROM images to play the arcade game, or run a small assembly example that uses the same display and
controls without any ROM. The following links describe the original hardware and the ROM files:

- [Midway cabinet and board documentation](https://www.arcade-museum.com/manuals-videogames/S/Space-Invaders-Upright--Midway.pdf)
- [MAME’s Space Invaders ROM names and checksums](https://github.com/mamedev/mame/blob/master/src/mame/midw8080/mw8080bw.cpp)

<div data-software-guide markdown="1">
  <div class="software-picker">
    <label for="software-category">Category</label>
    <select id="software-category">
      <option value="">Select category</option>
    </select>
    <label for="software-entry">Software</label>
    <select id="software-entry">
      <option value="">Select software</option>
    </select>
  </div>

<article id="run-arcade" data-category="Games" data-software="Space Invaders" markdown="1">

## How to run Space Invaders in Space Invaders

The original arcade shooter uses four Intel 8080 program ROMs.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 468px">
  <img src="{{ site.baseurl }}/assets/spaceinvaders/spaceinvaders-screen.png" alt="Space Invaders in emuStudio with a game in progress">
</figure>

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **Space Invaders
display** in **Plugin windows** and press <kbd>Enter</kbd>. <kbd>F12</kbd> returns to the main screen. The picture is
drawn with characters. A larger terminal shows more detail. Press <kbd>C</kbd> to insert a coin and <kbd>1</kbd> to
start.

<figure class="guide-screenshot" style="--screenshot-width: 1128px">
  <img src="{{ site.baseurl }}/assets/spaceinvaders/spaceinvaders-screen-terminal.png" alt="Space Invaders in the terminal version with a game in progress, drawn with characters">
</figure>

</div>
</div>

emuStudio loads each 2 KiB ROM to the address it has on the arcade board. The display supplies the interrupts and the
controls.

1. Copy your legally obtained `invaders.h`, `invaders.g`, `invaders.f`, and `invaders.e` to `media/space-invaders/` in
   the emuStudio installation.
1. Close the virtual computer. In `config/SpaceInvaders.toml`, remove the leading `#` from the `images` and
   `image_addresses` lines.
1. Open **Space Invaders** from the computer chooser and switch to the **Emulator** tab.
1. Select **Space Invaders display** in **Peripheral devices** and click **Show device...**.
1. Click **Run emulation**. The title screen appears.
1. Click the game window and press <kbd>C</kbd> to insert a coin. **CREDIT** changes to `01`.
1. Press <kbd>1</kbd> to start. Move with the arrow keys and fire with <kbd>Space</kbd>.

</article>

</div>

<script src="{{ site.baseurl }}/assets/software-picker.js" defer></script>

<details markdown="1">
<summary>Detailed setup, more programs, and troubleshooting</summary>

The following sections give the details behind the short recipe: the ROM setup, the sounds, and the game itself. Then come
solutions to common problems and an example program.

## Configure the ROMs

emuStudio does not distribute the copyrighted arcade ROMs. Supply legally obtained copies of the four binary images:

| ROM file | Load address | Size |
|:---------|:-------------|:-----|
| `invaders.h` | `0000h` | 2048 bytes |
| `invaders.g` | `0800h` | 2048 bytes |
| `invaders.f` | `1000h` | 2048 bytes |
| `invaders.e` | `1800h` | 2048 bytes |

1. Copy the four files to `media/space-invaders/` in the emuStudio installation.
2. Close the virtual computer, then open `config/SpaceInvaders.toml` in a text editor.
3. In `[MEMORY.settings]`, remove the leading `#` from the two lines with the ROMs:

   ```toml
   images = ["space-invaders/invaders.h", "space-invaders/invaders.g", "space-invaders/invaders.f", "space-invaders/invaders.e"]
   image_addresses = [0, 0x800, 0x1000, 0x1800]
   ```

4. Save the file and open the computer. The memory window shows the ROM content from address `0000h`.

Both lists use the same order, so the first address belongs to the first file. Relative paths start in `media/`. To keep
the ROMs elsewhere, use absolute paths. On Windows, write them in single quotes, such as `'C:\roms\invaders.h'`.

Keep `rom_starts` and `rom_ends` as they are. They protect the ROM from writes by the program.

{: .note}
You can also enter the files and addresses in **Emulation → Settings...** on the page **Byte memory**. Close and open the
computer to load them.

## Add the sounds

The game runs without sounds. To hear them, supply your own samples:

1. Create the directory `media/space-invaders/sounds/` and copy the files `0.wav` to `9.wav` to it. The
   [sound table]({{ site.baseurl }}/spaceinvaders/spaceinvaders-display#sound-output) lists the effect in each file.
2. Close and open the computer. The effects play during a game.
3. Choose the loudness in **Volume** in the game window. It starts at 25 %.

## Play the game

1. Start emuStudio and choose **Space Invaders** in the
   [computer chooser]({{ site.baseurl }}/application/opening-computer), or run
   `./emuStudio -cf config/SpaceInvaders.toml` from the installation directory.
2. On the **Emulator** tab, select **Space Invaders display** in **Peripheral devices** and click **Show device...**.
   The [game window]({{ site.baseurl }}/spaceinvaders/spaceinvaders-display#open-and-use-the-device) opens.
3. Click **Run emulation** in the
   [execution toolbar]({{ site.baseurl }}/application/main-window#use-the-execution-toolbar). The title screen appears.
   The ROMs are already in memory, so you do not compile anything.
4. Click the game window, then press <kbd>C</kbd> to insert a coin.
5. Press <kbd>1</kbd> for one player. For two players, insert two coins and press <kbd>2</kbd>. Players take turns and
   share the same keys.
6. Move with the arrow keys and fire with <kbd>Space</kbd>.

To pause the game, click **Pause emulation** in the main window. **Run emulation** continues it, and **Reset emulation**
followed by **Run emulation** starts from the title screen.

## Troubleshooting

| Symptom | What to check |
|:--------|:--------------|
| Space Invaders is missing from the chooser | Check that the installation includes `config/SpaceInvaders.toml` and the display plugin. |
| The computer does not open and the message says `Cannot load image` | Check the path in the message. A relative path starts in `media/`. |
| The screen stays black | Click **Run emulation**. If it does not help, check that both ROM lines are active, and that the files have the sizes and order listed above. |
| ROMs worked in an older emuStudio, but not now | Use the [new names of the settings]({{ site.baseurl }}/spaceinvaders/spaceinvaders-display#update-an-older-configuration). |
| Keys do nothing | Click the game window, check that the emulation is running, and insert a coin before you start. |
| There is no sound | Check **Volume** and the names of the [sound files](#add-the-sounds). Clear **Audio file** in the settings, because it replaces the playback. |
| The game is too fast or too slow | Set the [CPU frequency]({{ site.baseurl }}/application/main-window#change-the-cpu-frequency) to `1996.8 kHz`. |
| Changed settings have no effect | Close and open the computer. |
| A program does not load, and the message says `The program would overwrite ROM` | Start your program in the RAM, for example at `2000h`, or [clear the ROM ranges]({{ site.baseurl }}/spaceinvaders/spaceinvaders-display#raster-interrupts). |
| The display fails to initialize | Keep the connections of the bundled computer to both CPU and memory. In a custom computer, CPU ports `1`–`5` must be free. |

## Example: draw and read Fire

This program clears the framebuffer, draws a vertical line at column 112, and lights the upper-left pixel while
<kbd>Space</kbd> is held. It starts at `2000h`, in the RAM, and leaves interrupts disabled. It does not need the arcade
ROMs.

1. Create a new file in the **Source code editor**, paste the program below, and click **Save & Compile source file**.
   The compiler output reports `Program starts at 0x2000`.
2. Click **Load to memory**, switch to **Emulator**, and click **Reset emulation**. The debugger shows `di` at `2000`.
3. Open the display and click **Run emulation**. A vertical line appears in the middle of the screen.
4. Click the display and hold <kbd>Space</kbd>. The upper-left pixel turns red until you release the key.

```asm
org 2000h

di
lxi sp,2400h        ; stack grows down into RAM below the framebuffer
lxi h,2400h
lxi b,1C00h        ; clear all 7168 framebuffer bytes
clear_screen:
mvi m,0
inx h
dcx b
mov a,b
ora c
jnz clear_screen

lxi h,3200h        ; start of column 112: 2400h + 112 * 32
mvi b,32
draw_column:
mvi m,0FFh
inx h
dcr b
jnz draw_column

poll_fire:
in 1
ani 10h
jz fire_released
mvi a,80h          ; bit 7 at 241Fh is the upper-left pixel
jmp write_pixel
fire_released:
xra a
write_pixel:
sta 241Fh
jmp poll_fire
```

To run the example without windows, see [Hold a control]({{ site.baseurl }}/spaceinvaders/automation#hold-a-control).

The example writes the whole byte at `241Fh`, clearing the other seven pixels in that byte. In a program that shares
that byte with other graphics, use the [read–modify–write operations]({{ site.baseurl }}/spaceinvaders/spaceinvaders-display#screen-memory-layout) instead.

</details>
