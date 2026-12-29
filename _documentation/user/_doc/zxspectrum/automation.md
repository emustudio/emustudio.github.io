---
layout: default
title: Automation
nav_order: 2
parent: ZX Spectrum
permalink: /zxspectrum/automation
---

{% include analytics.html category="ZXSpectrum" %}

# Automation for ZX Spectrum

Automation runs a Spectrum computer from one command, with or without its windows. This page starts with a complete run. Then
it shows how to choose another model, play tapes from a script, and save the screen and sound to files. The last section
lists the settings of each plugin.

![Terminal with a run of border_stripes.asm without windows, which ends with a normal stop and creates screen.scr]({{ site.baseurl }}/assets/zxspectrum/headless-automation.png){: style="max-width: 504px; width: 100%; height: auto;" }

## Run a program from the command line

The following command compiles the example `border_stripes.asm`, runs it on **ZX Spectrum 48K + AY** without windows, and
saves the screen. Download
[border_stripes.asm]({{ site.baseurl }}/assets/zxspectrum/examples/border_stripes.asm){:download=""} to the installation
directory of emuStudio, and run the command there:

{:.code-example}
```sh
./emuStudio -cf config/ZxSpectrum48K.toml \
  -i border_stripes.asm \
  auto --no-gui --waitmax 5000 \
  --set 'device:zxspectrum-ula.screen_file="screen.scr"'
```

The command works in four steps:

1. emuStudio opens the computer from `config/ZxSpectrum48K.toml`.
2. The assembler compiles the example, and the memory loads it at `8000h`.
3. The CPU starts at `8000h`, without BASIC, so interrupts are disabled. The program draws its stripes and stops at `HALT`.
4. The ULA writes the last screen to `screen.scr` in the current directory.

The log ends with `Emulation completed`. If a program does not stop, `--waitmax` ends the run after the given number of
milliseconds.

To see the windows during the run, leave out `--no-gui`. The [application guide]({{ site.baseurl }}/application/automation) describes all
options.

## Choose the computer and ROMs {#configuration-file}

Each model has its own computer configuration file. Pass it with `-cf`;
[Bundled virtual computers]({{ site.baseurl }}/zxspectrum/models#bundled-virtual-computers) lists the files and their ROMs. All of them except the
Pentagon run without other files.

To use other ROMs for one run, override the setting of the bus with `--set`. This command starts a 128K with ROMs from
your directory and loads a tape:

{:.code-example}
```sh
./emuStudio -cf config/ZxSpectrum128K.toml auto \
  --set 'device:zxspectrum-bus.roms=["/path/to/128-0.rom", "/path/to/128-1.rom"]' \
  --set 'device:audiotape-player.input_file="/path/to/game.tap"'
```

{: .warning }
Do not change the setting `model` of the bus to get another computer. The CPU clock, the memory banks, and the devices
belong to the model too. Choose the configuration file of the model you want.

{: .note }
In automation, a missing or wrong ROM, tape, or disk image ends the run with an error. Without automation, the computer
opens and shows the error.

## Play tapes from a script

The tape player can load and play tapes by itself. Choose one of two settings; they cannot be combined:

- `input_file` loads one TAP or TZX file and plays it from the start of the run.
- `automation_events` is a list of steps, for example a delay before the tape or more tapes in one run.

{: .note }
The tape player only plays the tape. The program in the Spectrum must read it: enter `LOAD ""` in 48K BASIC, or choose the
tape loader in the menu of a 128K model.

Each item of `automation_events` is one step:

| Step | Format | Effect |
| --- | --- | --- |
| Load tape | `LOAD_TAPE:/path/to/file.tap` | Load a tape. |
| Play tape | `PLAY` | Play the tape and wait until it ends. |
| Stop tape | `STOP` | Stop the tape. |
| Reset player | `RESET` | Stop the tape and eject it. |
| Unload tape | `UNLOAD` | Stop the tape and eject it. |
| Delay | `DELAY:5` | Wait for the number of seconds of the emulated time. |

Put the list into the settings of the device `audiotape-player` in the computer configuration file:

{:.code-example}
```toml
settings = { automation_events = ["LOAD_TAPE:/path/to/game.tap", "DELAY:5", "PLAY"] }
```

The steps start when the computer resets at the beginning of the run. Without automation, edit and start them in the
**Automation** tab of the [tape player]({{ site.baseurl }}/zxspectrum/audiotape-player#play-tapes-automatically).

## Save the screen and sound

The devices of the Spectrum can write their output to files. Set the names with `--set` or in the computer configuration
file:

| Output | Setting | Format |
| --- | --- | --- |
| Last screen | `device:zxspectrum-ula.screen_file` | `.scr` file of 6,912 bytes with the bitmap and attributes |
| Speaker | `device:zxspectrum-ula.audio_file` | WAV, 48 kHz, 16-bit, stereo |
| AY chip | `device:audio-ay3_8910-chip.audio_file` | WAV, 48 kHz, 16-bit, stereo |

The ULA writes the screen when emuStudio exits. On the 128K models, it is the screen on display at that moment, normal or
shadow. The sound goes to the file instead of the loudspeaker, so it works on machines without audio.

## Headless settings by plugin

Use these keys in the plugin's settings table in the computer config file. To override a value for one run, use
[per-run settings]({{ site.baseurl }}/application/automation#override-plugin-settings). When the same device occurs
more than once, use its zero-based position in the device list.

### `as-z80`

These settings are for TAP and TZX output. They do not change a program loaded to memory.

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `tape_name` | `""` | Name of the program on the tape. If empty, the name of the output file. Type is string. |
| `tzx_pause_ms` | `1000` | Pause after a TZX block in milliseconds. Type is integer. |
| `tzx_turbo` | `false` | Use custom pulses. The [assembler page]({{ site.baseurl }}/zxspectrum/as-z80#configuration) lists their settings. Type is boolean. |

### `z80-cpu`

Each bundled computer sets the [clock of its model]({{ site.baseurl }}/zxspectrum/z80-cpu#clock-and-bus-timing).

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `frequency_khz` | `4000` | CPU frequency in kHz, for example `3546.9`. Type is number. |

### `byte-mem`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `size` | `"64K"` | Size of the memory. Type is string. |
| `banks` | `1` | Number of banks, 1–256. Type is integer. |
| `common_boundary` | `0` | First address shared by all banks. Type is integer. |
| `images` | `[]` | Images loaded at start. Type is list of strings. |
| `image_addresses` | `[]` | Addresses of binary images. Type is list of integers. |
| `image_banks` | `[]` | Banks of images. Type is list of integers. |
| `rom_starts`, `rom_ends` | `[]` | First and last addresses of ROM. Leave empty on the Spectrum. Type is list of integers. |

### `zxspectrum-ula`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `screen_file` | — | File for the last screen. Type is string. |
| `audio_file` | — | WAV file for the sound of the speaker. Type is string. |
| `border_size` | `32` | Border in pixels: `0`, `16`, `32`, or `48`. Type is integer. |
| `keyboard_transparency` | `100` | Transparency of the keyboard picture, 0–100. Only with windows. Type is integer. |

### `zxspectrum-bus`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `model` | `"ZX_SPECTRUM_48K"` | Model of the Spectrum. The [bus page]({{ site.baseurl }}/zxspectrum/zxspectrum-bus#configuration) lists the values. Type is string. |
| `roms` | `[]` | ROM files of 16 KiB in the order of pages. Type is list of strings. |
| `timing` | `"model"` | Timing of the ULA: `"model"`, `"early"`, or `"late"`. Type is string. |

### `audiotape-player`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `input_file` | — | Tape loaded and played at the start of the run. Type is string. |
| `automation_events` | `[]` | Steps with tapes. Type is list of strings. |

### `audio-ay3_8910-chip`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `audio_file` | — | WAV file for the sound. Type is string. |
| `port_wiring` | `"automatic"` | Ports of the chip: `"automatic"`, `"spectrum"`, `"amstrad"`, `"timex"`, or `"custom"`. Type is string. |
| `select_port` | `0xFFFD` | With `"custom"`, port which selects a register. Type is integer. |
| `data_port` | `0xBFFD` | With `"custom"`, port which writes the register. Type is integer. |
| `read_ports` | `[0xFFFD]` | With `"custom"`, ports which read the register. Type is list of integers. |
| `port_mask` | `0xC002` | With `"custom"`, address bits which the chip decodes. Type is integer. |
| `io_port_a_input` | — | Value on the input of port A, 0–255. Type is integer. |

### `kempston-joystick`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `up_key`, `down_key`, `left_key`, `right_key` | `"Up"`, `"Down"`, `"Left"`, `"Right"` | Keys for the directions. Type is string. |
| `fire_key` | `"Space"` | Key for fire. Type is string. |

### `zxspectrum-plus3-disk`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `image` | — | DSK image mounted at start. Type is string. |

### `zxspectrum-beta128`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `rom_file` | `"zx-spectrum/trdos.rom"` | TR-DOS ROM of 16 KiB. The Pentagon uses `"pentagon-128k/trdos.rom"`. Type is string. |
| `image` | — | TRD image mounted at start. Type is string. |
