---
layout: default
title: Automation
nav_order: 2
parent: ZX Spectrum
permalink: /zxspectrum/automation
---

{% include analytics.html category="ZXSpectrum" %}

# Automation for ZX Spectrum

Automation runs a Spectrum virtual computer from one command, with or without its windows. This page starts with
a complete run, then shows how to choose another model, play tapes from a script, and capture the screen and audio.
The last section lists the settings each plugin reads in automation.

![Headless emuStudio run for ZX Spectrum]({{ site.baseurl }}/assets/zxspectrum/headless-automation.png)

## Run a program from the command line

These commands assemble the beeper example from `examples/zx-spectrum/` and run it on **ZX Spectrum 48K + AY**.
Put `48.rom` in the directory where you start emuStudio first. Run this command for an interactive session:

    ./emuStudio automation -cf config/ZxSpectrum48K.toml --input-file examples/zx-spectrum/twinkle_beeper.asm --program-location 32768

The command works in three steps:

1. emuStudio opens the virtual computer from `config/ZxSpectrum48K.toml`.
2. The assembler compiles the example and loads it at address 32768 (`0x8000`).
3. Automation opens the device windows and starts the CPU at that address.

The tune plays through the beeper. For a bounded run without windows, add `--no-gui` and a time limit:

    ./emuStudio automation -cf config/ZxSpectrum48K.toml --input-file examples/zx-spectrum/twinkle_beeper.asm --program-location 32768 --no-gui --waitmax 5000

The run ends when the program stops or after 5 seconds. With interrupts disabled, the example's `HALT` stops the
CPU. With interrupts enabled, the frame interrupt resumes its loop, so `--waitmax` ends the run.

## Choose the computer and ROMs {#configuration-file}

The examples use `config/ZxSpectrum48K.toml`. To run another model, pass its computer config file with `-cf`; the
[Models and ROM setup]({{ site.baseurl }}/zxspectrum/models#bundled-virtual-computers) page lists the files and
their ROMs. Each run reads ROM paths from the file, so set them once in the computer editor. To use other ROM
files for one run, override the bus settings with `--set`. This command boots a 128K and plays a tape:

{:.code-example}
```sh
./emuStudio automation -cf config/ZxSpectrum128K.toml \
  --set 'device:zxspectrum-bus.rom0FileName="/path/to/128-0.rom"' \
  --set 'device:zxspectrum-bus.rom1FileName="/path/to/128-1.rom"' \
  --set 'device:audiotape-player.inputFileName="/path/to/game.tap"'
```

{: .warning }
Each computer config file sets its own CPU clock with `frequency_khz`. Overriding `model` doesn't change the clock or
the RAM size, so pick the bundled file for the model you want instead.

## Play tapes from a script

The tape player can load and play tapes on its own during automation. Choose one of two settings for each run:

- `inputFileName` loads one TAP or TZX file and plays it.
- `automationEvents` runs a sequence of tape events, such as loading several tapes with pauses between them.

{: .note }
Tape automation only plays the tape. Start the ROM's loader yourself: type `LOAD ""` in 48K BASIC or choose the
tape loader from a 128K menu. The CPU must be running for the tape to advance.

Each event in `automationEvents` has the form `TYPE:parameter`:

| Event | Format | Effect |
| --- | --- | --- |
| Load tape | `LOAD_TAPE:/path/to/file.tap` | Loads a tape into the player. |
| Play tape | `PLAY:` | Starts playback and waits until the tape ends. |
| Stop tape | `STOP:` | Stops playback. |
| Reset tape | `RESET:` | Stops playback and unloads the tape. |
| Unload tape | `UNLOAD:` | Stops playback and unloads the tape. |
| Delay | `DELAY:5` | Waits for the given number of seconds. |

To add a sequence, put the array in the `audiotape-player` settings of the computer config file:

{:.code-example}
```toml
# Add to the existing audiotape-player [DEVICE.settings] table.
automationEvents = [
    "LOAD_TAPE:/path/to/game.tap",
    "DELAY:3",
    "PLAY:"
]
```

The sequence starts with the run in both modes. During ordinary emulation, start it from the **Events** tab of the
[Tape Player]({{ site.baseurl }}/zxspectrum/audiotape-player) window.

## Capture the screen and audio

Without windows, the Spectrum devices write their output to files. Set these keys with `--set` or in the computer
config file:

| Output | Setting | Format |
| --- | --- | --- |
| Final screen | `device:zxspectrum-ula.outputFileName` | 6,912-byte `.scr` file with the bitmap and attributes |
| Beeper audio | `device:zxspectrum-ula.audioOutputFileName` | Raw 48 kHz, 16-bit, stereo PCM |
| AY audio | `device:audio-ay3_8910-chip.outputFileName` | Raw 48 kHz, 16-bit, stereo PCM |

Audio capture works without host audio playback. On the 128K models, the screen file contains the screen that is
on display at the end of the run, normal or shadow.

## Headless settings by plugin

Use these keys in the plugin's settings table in the computer config file. To override a value for one run, use
[per-run settings]({{ site.baseurl }}/application/automation#override-plugin-settings). When the same device occurs
more than once, use its zero-based position in the device list.

### `as-z80`

There are no plugin-specific configuration keys for headless operation.

### `z80-cpu`

The bundled Spectrum computers set `frequency_khz` to their model's clock: 3500 for the PAL 48K models, 3528 for
NTSC, 3547 for the 128K models, and 3584 for the Pentagon.

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `frequency_khz` | `4000` | CPU frequency (kHz). Type is integer. |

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

### `zxspectrum-ula`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `audioOutputFileName` | — | Beeper audio output file. Type is string. |
| `outputFileName` | — | Screen output file. Type is string. |

### `zxspectrum-bus`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `model` | `"ZX_SPECTRUM_48K"` | Spectrum model. Values are `"ZX_SPECTRUM_48K"`, `"ZX_SPECTRUM_16K"`, `"ZX_SPECTRUM_48K_ISSUE_2"`, `"ZX_SPECTRUM_48K_ISSUE_3"`, `"ZX_SPECTRUM_48K_NTSC"`, `"ZX_SPECTRUM_PLUS"`, `"ZX_SPECTRUM_128K"`, `"ZX_SPECTRUM_PLUS_2"`, `"ZX_SPECTRUM_PLUS_2A"`, `"ZX_SPECTRUM_PLUS_2B"`, `"ZX_SPECTRUM_PLUS_3"`, `"TIMEX_TC2048"`, `"PENTAGON_128K"`, `"DIDAKTIK_GAMA_89"`. |
| `rom0FileName` | `""` | ROM 0 (16 KiB). Type is string. |
| `rom1FileName` | `""` | ROM 1 (16 KiB). Type is string. |
| `rom2FileName` | `""` | ROM 2 (16 KiB). Type is string. |
| `rom3FileName` | `""` | ROM 3 (16 KiB). Type is string. |

### `audiotape-player`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `automationEvents` | `[]` | Automation events. Type is list. |
| `inputFileName` | — | Tape input file. Type is string. |
| `showGuiAtStartup` | `false` | Open the tape player window when the computer opens. Type is boolean. |

### `audio-ay3_8910-chip`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `outputFileName` | — | Audio output file. Type is string. |
| `portWiring` | `["0xFFFD","0xBFFD","0xFFFD","0xC002"]` | AY port wiring: register-select port, data-write port, readback ports, and address mask. Type is list. |
| `ioPortAInput` | `-1` | Byte returned by disconnected AY port A in input mode, from `0` to `255`. Use `-1` for normal register readback. |

### `kempston-joystick`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `downKey` | `40` | Down key (Java key code). Type is integer. |
| `fireKey` | `32` | Fire key (Java key code). Type is integer. |
| `leftKey` | `37` | Left key (Java key code). Type is integer. |
| `rightKey` | `39` | Right key (Java key code). Type is integer. |
| `upKey` | `38` | Up key (Java key code). Type is integer. |

### `zxspectrum-plus3-disk`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `imageFileName` | `""` | Startup disk image. Type is string. |

### `zxspectrum-beta128`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `romFileName` | `"trdos.rom"` | TR-DOS ROM. Type is string. |
| `imageFileName` | `""` | Startup disk image. Type is string. |
