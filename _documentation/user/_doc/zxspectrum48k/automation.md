---
layout: default
title: Automation
nav_order: 2
parent: ZX Spectrum 48K
permalink: /zxspectrum48k/automation
---

{% include analytics.html category="ZXSpectrum48K" %}

# Automation

Run the ZX Spectrum with device windows for an interactive session or use headless automation for a configured tape or assembly program. Provide the ROM and any tape images before starting.

Interactive automation can show the ZX Spectrum display and tape player windows. During regular emulation, start
configured tape events from the tape player's **Events** tab.

With `--no-gui`, set `device:zxspectrum-ula.outputFileName` to save a `.scr` screen. Set
`device:zxspectrum-ula.audioOutputFileName` or `device:audio-ay3_8910-chip.outputFileName` to capture
beeper or AY PCM, respectively. Headless audio capture works without host audio playback.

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
to play one TAP or TZX file at startup. Use `automationEvents` for a sequence.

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
