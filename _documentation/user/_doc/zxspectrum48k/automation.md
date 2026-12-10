---
layout: default
title: Automation
nav_order: 2
parent: ZX Spectrum 48K
permalink: /zxspectrum48k/automation
---

{% include analytics.html category="ZXSpectrum48K" %}

# Automation for ZX Spectrum

Run the ZX Spectrum with device windows for an interactive session or use headless automation for a configured tape or assembly program. Provide the ROM and any tape images before starting.

Interactive automation can show the ZX Spectrum display and tape player windows. During regular emulation, start
configured tape events from the tape player's **Events** tab.

With `--no-gui`, set `device:zxspectrum-ula.outputFileName` to save a `.scr` screen. Set
`device:zxspectrum-ula.audioOutputFileName` or `device:audio-ay3_8910-chip.outputFileName` to capture
beeper or AY PCM, respectively. Headless audio capture works without host audio playback.

![Headless emuStudio run for ZX Spectrum]({{ site.baseurl }}/assets/zxspectrum48k/headless-automation.png)

## Computer config file {#configuration-file}

The examples use the **ZX Spectrum 48K + AY** virtual computer in `config/ZxSpectrum48K.toml`. To run
another bundled model, provide its ROMs and select its TOML file. [Models and ROM setup]({{ site.baseurl }}/zxspectrum48k/models)

### ROM settings

Set `rom0FileName` in the `zxspectrum-bus` device settings to a raw 16 KiB ROM file. The default `48.rom`
resolves from the directory where you start emuStudio. You can also override the path for a single run.

{:.code-example}
```sh
--set 'device:zxspectrum-bus.rom0FileName="/path/to/48.rom"'
```

The virtual computer uses the clock speed of the selected model. The PAL 48K examples run at 3.5 MHz.

## Tape automation

Set `device:audiotape-player.inputFileName` with [`--set`]({{ site.baseurl }}/application/automation#override-plugin-settings)
to play one TAP or TZX file at startup. Use `automationEvents` for a sequence. Set only one of these options per run.

The [Audio Tape Player]({{ site.baseurl }}/zxspectrum48k/audiotape-player) loads and plays tapes using configured
events. The `auto` command starts the sequence in both windowed and headless runs. During regular emulation,
choose **Play** in the tape player's **Events** tab to start the sequence.

### Configuring tape automation events

Automation events are stored in the `audiotape-player` plugin settings under the `automationEvents` key. Each event
is serialized as `TYPE:parameter`:

|---
| Event | Serialized format | Description
|-|-|-
| Load tape | `LOAD_TAPE:/path/to/file.tap` | Load a tape file into the deck
| Play tape | `PLAY:` | Start playback and wait until the tape finishes
| Stop tape | `STOP:` | Stop the currently playing tape
| Reset tape | `RESET:` | Stop and unload the current tape
| Unload tape | `UNLOAD:` | Stop playback and unload the tape
| Delay | `DELAY:5` | Wait for the specified number of seconds
|---

### Example tape automation configuration

To configure tape automation events in the computer config file, add the `automationEvents` array to the
`audiotape-player` settings:

{:.code-example}
```toml
# Add to the existing audiotape-player [DEVICE.settings] table.
automationEvents = [
    "LOAD_TAPE:/path/to/game.tap",
    "DELAY:3",
    "PLAY:"
]
```

The `PLAY` event waits until tape playback finishes before the
next event runs. The CPU must be running for tape pulses to advance; loading a tape does not type `LOAD ""` into BASIC.

## Example

The following command runs the ZX Spectrum 48K emulator in interactive automation mode with a beeper example:

    ./emuStudio automation -cf config/ZxSpectrum48K.toml --input-file examples/zx-spectrum/twinkle_beeper.asm --program-location 32768

- emuStudio opens the ZX Spectrum 48K + AY virtual computer from the computer config file `config/ZxSpectrum48K.toml`
- The assembler loads the beeper example at address 32768.
- Automation starts execution there and opens the device windows.

For a bounded non-interactive run:

    ./emuStudio automation -cf config/ZxSpectrum48K.toml --input-file examples/zx-spectrum/twinkle_beeper.asm --program-location 32768 --no-gui --waitmax 5000

The deadline bounds execution if the program keeps running. With interrupts disabled, the example’s `HALT` stops
the CPU; with interrupts enabled, interrupts can resume its loop.

## Headless settings by plugin

Use the keys in the corresponding compiler, CPU, memory, or device settings table. To override a value for one run, use [per-run settings]({{ site.baseurl }}/application/automation#override-plugin-settings). When the same device occurs more than once, use its zero-based position in the device list.

### `as-z80`

There are no plugin-specific configuration keys for headless operation.

### `z80-cpu`

The **ZX Spectrum 48K + AY** preset sets `frequency_khz` to `3500`. The other bundled Spectrum presets use
[their model’s clock]({{ site.baseurl }}/zxspectrum48k/z80-cpu#clock-and-bus-timing) when they open.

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

### `audio-ay3_8910-chip`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `outputFileName` | — | Audio output file. Type is string. |
| `portWiring` | `["0xFFFD","0xBFFD","0xFFFD","0xC002"]` | AY port wiring. Type is list. |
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
