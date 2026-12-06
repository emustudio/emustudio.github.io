---
layout: default
title: ZX Spectrum 48K
description: "ZX Spectrum 48K emulator in emuStudio — emulate the classic Sinclair home computer with Zilog Z80 CPU, ULA chip, and audio tape support."
nav_order: 5
has_children: true
permalink: /zxspectrum48k/
---

{% include analytics.html category="ZXSpectrum48K" %}

# ZX Spectrum 48K

Open **ZX Spectrum 48K + AY** to run Sinclair BASIC, load cassette programs, or test Z80 code. Supply a compatible 16 KiB ROM. Use the tape, display, audio, and joystick guides for the corresponding peripherals.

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

## ZX Spectrum 48K for emuStudio

In emuStudio, ZX Spectrum 48K is emulated using the Zilog Z80 CPU, byte-based operating memory, and five specialized
device plugins:

- [`zxspectrum-bus`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-bus) — a proxy between CPU, memory, and devices
  implementing memory/I/O contention and floating bus behavior
- [`zxspectrum-ula`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-ula) — the ULA chip emulation providing video display,
  keyboard input, and beeper audio
- [`audiotape-player`]({{ site.baseurl }}/zxspectrum48k/audiotape-player) — a cassette tape deck emulation supporting
  TAP and TZX tape image files
- [`audio-ay3_8910-chip`]({{ site.baseurl }}/zxspectrum48k/audio-ay3_8910-chip) — the AY-3-8910 programmable sound
  generator providing 3-channel music and sound effects
- [Kempston Joystick]({{ site.baseurl }}/zxspectrum48k/kempston-joystick) — joystick controls for compatible games
  using the host keyboard or a Linux gamepad

The schema shows how the devices connect to the Spectrum bus.

![Computer schema of ZX Spectrum 48K]({{ site.baseurl }}/assets/zxspectrum48k/zxspectrum48k-schema.png){:style="max-width:626px; width:100%"}

### Getting started

1. Use `config/ZxSpectrum48K.toml` from the [emuStudio distribution](/download/).
   The virtual computer is named **ZX Spectrum 48K + AY** in the computer selector.
2. Place a legal 16 KB ZX Spectrum ROM image named `48.rom` in the installation directory, or set `imageName0`
   in `[MEMORY.settings]` to its path. The virtual computer loads the image at address `0x0000`,
   and protects `0x0000`–`0x3FFF` as ROM.
3. Start the configured computer from the installation directory with
   `./emuStudio -cf config/ZxSpectrum48K.toml`.
4. In **Emulator → Peripheral devices**, select `zxspectrum-ula` and click **Show device** to open its display and
   keyboard. Click **Run** to boot BASIC. To load cassette software, open `audiotape-player` and select a TAP or TZX file.

The bundled computer configuration uses Sinclair 128K-style AY wiring. Use
[AY settings]({{ site.baseurl }}/zxspectrum48k/audio-ay3_8910-chip#configure-ay-ports) to choose another preset or
enter custom ports. If the host audio output is unavailable, the virtual computer runs with silent AY playback.
If the ROM does not load, check that `imageName0` names your own readable 16 KB file. Relative image paths are resolved
from the working directory; start emuStudio from the installation directory when using the default `48.rom` path.

The assembler used for the ZX Spectrum is [`as-z80`]({{ site.baseurl }}/zxspectrum48k/as-z80), which is the same
assembler plugin used for the Altair8800 with Zilog Z80 CPU. The CPU plugin is documented under
[`z80-cpu`]({{ site.baseurl }}/zxspectrum48k/z80-cpu), and the memory under
[`byte-mem`]({{ site.baseurl }}/zxspectrum48k/byte-mem).

### Requirements

The ZX Spectrum 48K emulation requires a 16 KB ROM image. Obtain a copy you are permitted to use; the archive's
[Amstrad permission correspondence][permission]{:target="_blank"} describes redistribution for emulation.
Configure the image in `byte-mem` to load at address `0x0000` at startup.

Each plugin is described in further sections.


[zxspectrum]: https://en.wikipedia.org/wiki/ZX_Spectrum
[sinclair]: https://en.wikipedia.org/wiki/Sinclair_Research
[permission]: https://groups.google.com/g/comp.sys.amstrad.8bit/c/HtpBU2Bzv_U/m/HhNDSU3MksAJ
