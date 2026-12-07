---
layout: default
title: Models and ROM setup
nav_order: 0
parent: ZX Spectrum 48K
permalink: /zxspectrum48k/models
---

{% include analytics.html category="ZXSpectrum48K" %}

# Models and ROM setup

Select the Spectrum model your software expects. Each virtual computer in the table has its own file in `config/`.
Supply one raw 16 KiB ROM file for each ROM field shown for the model. Use ROM files you have permission to use.

## Bundled virtual computers

| Virtual computer | TOML file | Default ROM filenames in bank order | Peripherals and model features |
|---|---|---|---|
| Sinclair ZX Spectrum 16K | `ZxSpectrum16K.toml` | `48.rom` | 16 KiB RAM, beeper, cassette |
| Sinclair ZX Spectrum 48K Issue 2 | `ZxSpectrum48KIssue2.toml` | `48.rom` | 48 KiB RAM, Issue 2 beeper and EAR/MIC levels, cassette |
| Sinclair ZX Spectrum 48K Issue 3 | `ZxSpectrum48KIssue3.toml` | `48.rom` | 48 KiB RAM, Issue 3 beeper and EAR/MIC levels, cassette |
| Sinclair ZX Spectrum 48K NTSC | `ZxSpectrum48KNTSC.toml` | `48.rom` | 48 KiB RAM, US NTSC timing, beeper, cassette |
| Sinclair ZX Spectrum+ | `ZxSpectrumPlus.toml` | `48.rom` | 48 KiB RAM, beeper, cassette |
| Sinclair ZX Spectrum 128K | `ZxSpectrum128K.toml` | `128-0.rom`, `128-1.rom` | 128 KiB RAM, AY sound, beeper, cassette |
| Amstrad ZX Spectrum +2 | `ZxSpectrumPlus2.toml` | `plus2-0.rom`, `plus2-1.rom` | 128 KiB RAM, AY sound, beeper, cassette, two joystick ports |
| Amstrad ZX Spectrum +2A | `ZxSpectrumPlus2A.toml` | `plus2a-0.rom`, `plus2a-1.rom`, `plus2a-2.rom`, `plus2a-3.rom` | 128 KiB RAM, AY sound, beeper, cassette, two joystick ports |
| Amstrad ZX Spectrum +2B | `ZxSpectrumPlus2B.toml` | `plus2a-0.rom`, `plus2a-1.rom`, `plus2a-2.rom`, `plus2a-3.rom` | 128 KiB RAM, AY sound, beeper, cassette, two joystick ports |
| Amstrad ZX Spectrum +3 | `ZxSpectrumPlus3.toml` | `plus3-0.rom`, `plus3-1.rom`, `plus3-2.rom`, `plus3-3.rom` | 128 KiB RAM, AY sound, beeper, cassette, two joystick ports, +3 disk drive |
| Timex TC2048 | `TimexTC2048.toml` | `tc2048.rom` | 48 KiB RAM, beeper, cassette, Kempston input, Timex display modes |
| Pentagon 128K (1991) | `Pentagon128K.toml` | `pentagon-0.rom`, `pentagon-1.rom`, plus `trdos.rom` for Beta 128 | 128 KiB RAM, AY sound, beeper, cassette, Kempston input, Beta 128 disk drive |
| Didaktik Gama ’89 | `DidaktikGama89.toml` | `dgama89.rom` | 80 KiB RAM with an extra switchable bank, beeper, cassette, two joystick inputs through the parallel interface |
| ZX Spectrum 48K + AY | `ZxSpectrum48K.toml` | `48.rom` | 48 KiB RAM, AY sound, beeper, cassette, Kempston Joystick device |

Use the two banks from the same ROM set on the Sinclair 128K. To run the Spanish ROM set, choose its editor bank for
**ROM 0** and its BASIC bank for **ROM 1**. On the +2A, +2B, and +3, use the four banks in the order shown. Keep
the Pentagon's TR-DOS ROM in the **Beta 128 Disk** settings.

## Choose ROM files in the computer editor

1. In **Open virtual computer**, select the named model and click **Edit computer**.
2. Select **ZX Spectrum Bus**. Under **Settings**, select the **ROM 0 (16 KiB)** row, click **Browse…**, and
   choose the first ROM file. Repeat for the other ROM rows for that model.
3. For the Pentagon, select **Beta 128 Disk** and choose its **TR-DOS ROM**.
4. Click **Save & Close**, then **Open computer**. If a ROM is missing, unreadable, or the wrong size, emuStudio
   reports the problem before you can run the virtual computer. Reopen **Edit computer** to correct its path.

![The Spectrum 128K computer editor with ROM fields under ZX Spectrum Bus]({{ site.baseurl }}/assets/zxspectrum48k/spectrum-model-rom-settings.png){: style="max-width: 100%; height: auto;" }

## Set ROM paths in TOML

You can keep the default names and place the ROMs in the directory where you start emuStudio. To use other paths,
open the model's TOML file and find the device named `zxspectrum-bus`. Change the values of its existing
`rom0FileName` through `rom3FileName` entries as applicable. Preserve the `model` value for the virtual computer
you chose. Here is the settings line for a Sinclair 128K with ROMs in a subdirectory.

{:.code-example}
```toml
settings = { model = "ZX_SPECTRUM_128K", rom0FileName = "roms/128-0.rom", rom1FileName = "roms/128-1.rom" }
```

In the Pentagon file, also set `romFileName` in the device named `zxspectrum-beta128`. Relative paths are resolved
from the directory where you start emuStudio. Absolute paths also work.

**Save & Close** writes settings from the computer editor into the model's TOML. After editing TOML directly,
reopen the model in the computer editor to see the saved values. Open the computer from the startup dialog or run
`./emuStudio -cf config/ZxSpectrum128K.toml` from the installation directory, substituting your model's filename.

## Run tape and disk software

Open **ZX Spectrum ULA** from **Emulator → Peripheral devices → Show device…** and click **Run**. For a TAP or TZX
file, open **Audio Tape Player** and choose the tape. Start the tape after choosing the ROM menu's tape loader
or entering `LOAD ""` from 48K BASIC. Choose software that fits the model's RAM and timing. A 16K program must fit
in 16 KiB, and 48K NTSC has different frame timing from the UK 48K models. The [tape loading walkthrough]({{ site.baseurl }}/zxspectrum48k/software#loading-software-from-tape) shows the keyboard sequence for 48K BASIC.

Try [Kontrabant]({{ site.baseurl }}/zxspectrum48k/software#kontrabant) for a complete tape-loading example on **Sinclair ZX Spectrum 48K Issue 3**.

For a +3 disk, [mount a DSK image]({{ site.baseurl }}/zxspectrum48k/zxspectrum-plus3-disk) and choose **Loader**.
On the Pentagon, [mount a TRD image]({{ site.baseurl }}/zxspectrum48k/zxspectrum-beta128) and choose **TR-DOS**.

## Use the built-in joystick interfaces

In the Spectrum display toolbar, select **Kempston** on the Timex or Pentagon. Select **Joystick 1** or
**Joystick 2** on the Amstrad or Didaktik. Match the input selected inside the game. With the display focused,
use the arrow keys to move and <kbd>Space</kbd> to fire. Select **Keyboard** to return those keys to normal
Spectrum keyboard input. The [Kempston Joystick guide]({{ site.baseurl }}/zxspectrum48k/kempston-joystick)
covers the separate joystick device in **ZX Spectrum 48K + AY**.

![The Amstrad ZX Spectrum +2A display toolbar with Joystick 1 selected]({{ site.baseurl }}/assets/zxspectrum48k/spectrum-sinclair-joystick.png){: style="max-width: 100%; height: auto;" }

## Use the Timex display modes

TC2048 software can select either standard 256×192 screen, a 256×192 high-colour screen with colours assigned
per eight-pixel group on each scan line, or a 512×192 two-colour high-resolution screen. The display follows the
mode selected by the program.

The bundled profiles treat their applicable printer, serial, and MIDI ports as disconnected.
