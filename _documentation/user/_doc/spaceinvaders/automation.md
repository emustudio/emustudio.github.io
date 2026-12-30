---
layout: default
title: Automation
nav_order: 2
parent: Space Invaders
permalink: /spaceinvaders/automation
---

{% include analytics.html category="SpaceInvaders" %}

# Automation for Space Invaders

Run a program with one command and save its picture and sound to files. This page starts with a complete run. Then it
explains how to hold a control, record the sound, and run the arcade ROMs. The last section lists the settings.

![Headless run of the beam test, which compiles the program, runs it, and stops normally]({{ site.baseurl }}/assets/spaceinvaders/headless-automation.png){: style="max-width: 900px; width: 100%; height: auto;" }

## Capture the screen

1. Save this program as `beam-test.asm` in the emuStudio installation directory. It lights eight pixels and does not need
   the ROMs.

   ```asm
   org 2000h
     mvi a, 0ffh
     sta 2400h
     hlt
   ```

2. Run it from the same directory. This command works without a display.

   ```sh
   ./emuStudio -cf config/SpaceInvaders.toml -i beam-test.asm auto --no-gui --waitmax 5000 \
     --set 'device:spaceinvaders-display.screen_file="frame.png"'
   ```

3. Open `frame.png`. The 224 × 256 picture is black, with a short green line in the lower-left corner.

The options have the following meaning:

- `-cf` selects the computer configuration file.
- `-i` selects the source file. emuStudio compiles it, loads it to memory, and resets the computer.
- `auto --no-gui` runs the program without windows.
- `--waitmax` stops a program that is still running after the given number of milliseconds.
- `--set` changes a setting for this run only. The quotes inside the value are part of it.

emuStudio writes the picture when it exits. The command returns `0` both after `hlt` and after the time limit, when it
also logs `Emulation did not finish in 5000 ms`. See
[exit status and log]({{ site.baseurl }}/application/automation#exit-status-and-log).

## Hold a control

The `input_file` setting names a file with the controls that the device holds down during the whole run. Write one name
per line:

| Name | Control |
| --- | --- |
| `COIN` | Coin switch |
| `START_1`, `START_2` | Start buttons for one and two players |
| `FIRE` | Fire button |
| `LEFT`, `RIGHT` | Movement |
| `TILT` | Tilt switch |

To test the Fire button with the
[example program]({{ site.baseurl }}/spaceinvaders/software#example-draw-and-read-fire):

1. Save the example as `fire.asm`.
2. Create `controls.txt` with a single line, `FIRE`.
3. Run the program for two seconds:

   ```sh
   ./emuStudio -cf config/SpaceInvaders.toml -i fire.asm auto --no-gui --waitmax 2000 \
     --set 'device:spaceinvaders-display.input_file="controls.txt"' \
     --set 'device:spaceinvaders-display.screen_file="fire.png"'
   ```

4. Open `fire.png`. The upper-left pixel is red, because the program sees the held button.

An unknown name or a missing file ends the run with exit status `1`. The message lists the valid names.

{: .note}
The device cannot press and release a control during a run, so `input_file` cannot play the arcade game.

## Record the sound

Set `audio_file` to a `.wav` file. The device then writes the sound there instead of playing it, as 48 kHz stereo with
16-bit samples. The effects come from [your sound samples]({{ site.baseurl }}/spaceinvaders/software#add-the-sounds).
Without them, the file is silent.

## Run the arcade ROMs

After you [configure the ROMs]({{ site.baseurl }}/spaceinvaders/software#configure-the-roms), the computer needs no source
file. This command runs the title screen for ten seconds and saves the last picture and the sound:

```sh
./emuStudio -cf config/SpaceInvaders.toml auto --no-gui --waitmax 10000 \
  --set 'device:spaceinvaders-display.screen_file="title.png"' \
  --set 'device:spaceinvaders-display.audio_file="title.wav"'
```

## Headless settings by plugin

Set the following keys in the `settings` table of each plugin in `config/SpaceInvaders.toml`, or for a single run with
[`--set`]({{ site.baseurl }}/application/automation#override-plugin-settings).

### `as-8080`

The compiler settings affect only TAP and TZX output, which this computer does not use. See the
[settings of `as-8080`]({{ site.baseurl }}/altair8800/as-8080#configuration).

### `8080-cpu`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `frequency_khz` | `2000` | CPU frequency in kHz. Use a positive number. This computer sets `1996.8`. |

### `byte-mem`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `size` | `"64K"` | Memory size in bytes: a number from 1 to 16M with an optional suffix `K` or `M`, for example `"48K"`, `"1M"`, or `"0x4000"`. Keep `"64K"`. |
| `banks` | `1` | Number of banks, 1–256. Keep `1`. |
| `common_boundary` | `0` | First address shared by all banks. |
| `images` | None | List of files loaded at start. Relative paths start in `media/`. |
| `image_addresses` | None | List of load addresses, in the order of `images`. |
| `image_banks` | None | List of banks, in the order of `images`. |
| `rom_starts` | None | List of the first addresses of ROM ranges. This computer sets `[0, 0x4000, 0x8000, 0xC000]`. |
| `rom_ends` | None | List of the last addresses of ROM ranges, in the order of `rom_starts`. This computer sets `[0x1FFF, 0x5FFF, 0x9FFF, 0xDFFF]`. |

### `spaceinvaders-display`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `color_overlay` | `true` | Color the picture as on the cabinet, or use `false` for white pixels only. |
| `sound_enabled` | `true` | Sound of the game. With `false`, the [audio file](#record-the-sound) is silent too. |
| `sound_samples_directory` | `"space-invaders/sounds"` | Directory with `0.wav`–`9.wav`. A relative path starts in `media/`. |
| `input_file` | None | File with the [held controls](#hold-a-control). |
| `audio_file` | None | `.wav` file for the [sound](#record-the-sound). |
| `screen_file` | None | `.png` file for the [last picture](#capture-the-screen). |

Relative paths in the last three settings start in the directory where you run emuStudio. Existing output files are
overwritten.
