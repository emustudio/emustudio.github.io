---
layout: default
title: ZX Spectrum 48K
description: "Set up Sinclair, Amstrad, Timex, Pentagon, and Didaktik ZX Spectrum virtual computers in emuStudio."
nav_order: 5
has_children: true
permalink: /zxspectrum48k/
---

{% include analytics.html category="ZXSpectrum48K" %}

# ZX Spectrum

Choose a bundled virtual computer for your Spectrum software. See the [model and ROM setup guide]({{ site.baseurl }}/zxspectrum48k/models) for the full list and setup steps. The [software guide]({{ site.baseurl }}/zxspectrum48k/software) covers 48K tape loading and the bundled examples.

Use the [ZX Spectrum +3 Disk guide]({{ site.baseurl }}/zxspectrum48k/zxspectrum-plus3-disk) for DSK images or the [Beta 128 Disk guide]({{ site.baseurl }}/zxspectrum48k/zxspectrum-beta128) for Pentagon TRD images and the host file tool.

The [ZX Spectrum][zxspectrum]{:target="_blank"} is an 8-bit home computer developed by [Sinclair Research][sinclair]{:target="_blank"}
and released in the United Kingdom in 1982. Designed by Rick Dickinson with electronics by Richard Altwasser and
software by Steve Vickers, the Spectrum was one of the most popular home computers in the UK and many other countries
during the 1980s. As Wikipedia states:

> The Spectrum was among the first mainstream-audience home computers in the UK, similar in significance to the Commodore 64 in the USA.
>> Wikipedia, ZX Spectrum

![ZX Spectrum 48K]({{ site.baseurl }}/assets/zxspectrum48k/zxspectrum48k.png)

The machine featured the Zilog Z80A CPU running at 3.5 MHz, which was backward compatible with the Intel 8080 instruction
set. The heart of the system was a custom chip called the ULA (Uncommitted Logic Array), which handled video display,
keyboard scanning, audio output (a simple beeper), and cassette tape I/O - all in a single chip, keeping the cost
remarkably low.

The ZX Spectrum became famous for its enormous software library, especially games, and sparked a generation of bedroom
programmers who learned to code on the machine.

Basic configuration of ZX Spectrum 48K:

|---
| Item | Notes
|-|-
|Processor | Zilog Z80A
|Speed | 3.5 MHz
|RAM | 48 KB (addresses `0x4000` - `0xFFFF`)
|ROM | 16 KB (addresses `0x0000` - `0x3FFF`), containing Sinclair BASIC interpreter
|Video | 256×192 pixels with 32×24 colour attributes and a surrounding border
|Sound | 1-bit beeper via ULA port `0xFE`
|Storage | Cassette tape (via EAR/MIC sockets)
|Keyboard | 40-key rubber keyboard (8 half-rows × 5 keys)
|---

## ZX Spectrum 48K + AY

The bundled **ZX Spectrum 48K + AY** virtual computer adds AY sound and a Kempston interface to the 48K Spectrum.

- [Spectrum display]({{ site.baseurl }}/zxspectrum48k/zxspectrum-ula) for video, keyboard, and beeper controls
- [Audio Tape Player]({{ site.baseurl }}/zxspectrum48k/audiotape-player) for TAP and TZX cassette images
- [AY-3-8910]({{ site.baseurl }}/zxspectrum48k/audio-ay3_8910-chip) for three-channel music and sound effects
- [Kempston Joystick]({{ site.baseurl }}/zxspectrum48k/kempston-joystick) for keyboard or Linux gamepad controls

The schema shows how the devices connect to the Spectrum bus.

![Computer schema of ZX Spectrum 48K]({{ site.baseurl }}/assets/zxspectrum48k/zxspectrum48k-schema.png){:style="max-width:626px; width:100%"}

### Getting started

1. Use `config/ZxSpectrum48K.toml` from the [emuStudio distribution](/download/).
2. Supply your own 16 KiB `48.rom` in the working directory. To use a different path, open **Edit computer**,
   choose **ZX Spectrum Bus**, select the **ROM 0 (16 KiB)** row, and click **Browse…**. In TOML, set
   `rom0FileName` in the device named `zxspectrum-bus`.
3. Open **ZX Spectrum 48K + AY** in the startup dialog or run `./emuStudio -cf config/ZxSpectrum48K.toml`
   from the installation directory.
4. Open **ZX Spectrum ULA** through **Emulator → Peripheral devices → Show device…** and click **Run** to boot BASIC.
   To load a cassette, open **Audio Tape Player** and select a TAP or TZX file.

The bundled computer configuration uses Sinclair 128K-style AY wiring. Use
[AY settings]({{ site.baseurl }}/zxspectrum48k/audio-ay3_8910-chip#configure-ay-ports) to choose another preset or
enter custom ports. If the host audio output is unavailable, the virtual computer runs with silent AY playback.
If the ROM does not load, check that `rom0FileName` names your own readable 16 KiB file. Relative image paths are resolved
from the working directory; start emuStudio from the installation directory when using the default `48.rom` path.

The assembler used for the ZX Spectrum is [`as-z80`]({{ site.baseurl }}/zxspectrum48k/as-z80), which is the same
assembler plugin used for the Altair8800 with Zilog Z80 CPU. The CPU plugin is documented under
[`z80-cpu`]({{ site.baseurl }}/zxspectrum48k/z80-cpu), and the memory under
[`byte-mem`]({{ site.baseurl }}/zxspectrum48k/byte-mem).

[zxspectrum]: https://en.wikipedia.org/wiki/ZX_Spectrum
[sinclair]: https://en.wikipedia.org/wiki/Sinclair_Research
