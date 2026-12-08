---
layout: default
title: Automation
nav_order: 2
parent: Space Invaders
permalink: /spaceinvaders/automation
---

{% include analytics.html category="SpaceInvaders" %}

# Automation for Space Invaders

[Configure the ROM images]({{ site.baseurl }}/spaceinvaders/software#configure-the-roms) in byte memory before running
Space Invaders in [headless mode]({{ site.baseurl }}/application/automation). Set
`device:spaceinvaders-display.inputFileName` to read held cabinet controls from a file. Set `screenOutputFileName`
on the same device to save the final screen as PNG or `audioOutputFileName` to capture PCM audio from user-supplied WAV
samples. See [device files]({{ site.baseurl }}/application/automation#device-output) for settings and formats.

![Headless emuStudio run for Space Invaders]({{ site.baseurl }}/assets/spaceinvaders/headless-automation.png)

## Capture a framebuffer test

Save this assembly as `beam-test.asm`:

```asm
org 2000h
  mvi a, 0ffh
  sta 2400h
  hlt
```

Run the test from the emuStudio installation directory and capture the final frame:

```sh
./emuStudio -cf config/SpaceInvaders.toml -i beam-test.asm auto --no-gui \
  --waitmax 5000 --set 'device:spaceinvaders-display.screenOutputFileName="frame.png"'
```

Open `frame.png` to see the lit pixels. The small test program runs without game ROMs.

## Headless settings by plugin

Use the keys in the corresponding compiler, CPU, memory, or device settings table. To override a value for one run, use [per-run settings]({{ site.baseurl }}/application/automation#override-plugin-settings). When the same device occurs more than once, use its zero-based position in the device list.

### `as-8080`

There are no plugin-specific configuration keys for headless operation.

### `8080-cpu`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `frequency_khz` | `2000` | CPU frequency (kHz). Type is integer. |

### `byte-mem`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `banksCount` | `1` | Number of banks. Type is integer. |
| `commonBoundary` | `0` | Common memory boundary. Type is integer. |
| `imageAddress0` | — | Image address 0. Type is integer. |
| `imageAddress1` | — | Image address 1. Type is integer. |
| `imageAddress2` | — | Image address 2. Type is integer. |
| `imageAddress3` | — | Image address 3. Type is integer. |
| `imageBank0` | `0` | Image bank 0. Type is integer. |
| `imageBank1` | `0` | Image bank 1. Type is integer. |
| `imageBank2` | `0` | Image bank 2. Type is integer. |
| `imageBank3` | `0` | Image bank 3. Type is integer. |
| `imageName0` | — | Image file 0. Type is string. |
| `imageName1` | — | Image file 1. Type is string. |
| `imageName2` | — | Image file 2. Type is string. |
| `imageName3` | — | Image file 3. Type is string. |
| `memorySize` | `65536` | Memory size (bytes). Type is integer. |
| `ROMfrom0` | — | ROM start address 0. Type is integer. |
| `ROMfrom1` | — | ROM start address 1. Type is integer. |
| `ROMfrom2` | — | ROM start address 2. Type is integer. |
| `ROMfrom3` | — | ROM start address 3. Type is integer. |
| `ROMto0` | — | ROM end address 0. Type is integer. |
| `ROMto1` | — | ROM end address 1. Type is integer. |
| `ROMto2` | — | ROM end address 2. Type is integer. |
| `ROMto3` | — | ROM end address 3. Type is integer. |
| `size` | `"64K"` | Memory size. Type is string. |

### `spaceinvaders-display`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `audioOutputFileName` | — | Audio output file. Type is string. |
| `colorOverlay` | `true` | Color overlay. Type is boolean. |
| `inputFileName` | — | Cabinet controls input file. Type is string. |
| `scale` | `2` | Display scale. Type is integer. |
| `screenOutputFileName` | — | Screen output file. Type is string. |
| `soundEnabled` | — | Enable sound. Type is boolean. |
| `soundSamplesDirectory` | `"media/space-invaders/sounds"` | Sound samples directory. Type is string. |
