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

## Supported in emuStudio

### ZX Spectrum 48K + AY

![Computer schema for ZX Spectrum 48K + AY]({{ site.baseurl }}/assets/computer-schemas/ZxSpectrum48K.png)

The Spectrum bus connects the CPU to memory, the ULA, and the other devices in this preset.

| Item | Notes |
| --- | --- |
| [`as-z80`]({{ site.baseurl }}/zxspectrum48k/as-z80) | Assembles Z80 source into memory. |
| [`z80-cpu`]({{ site.baseurl }}/zxspectrum48k/z80-cpu) | Emulates the Zilog Z80, the 8-bit processor used in the ZX Spectrum and Z80-based Altair configurations. The debugger shows main and alternate registers, flags, and interrupt state. You can adjust the emulated clock speed and step through instructions. |
| [`byte-mem`]({{ site.baseurl }}/zxspectrum48k/byte-mem) | Holds the machine’s byte-addressable RAM and any configured image data. |
| [`zxspectrum-ula`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-ula) | Provides video, keyboard, and beeper I/O. |
| [`zxspectrum-bus`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-bus) | Routes memory and port requests among the Z80, RAM, ROM, ULA, and other ZX Spectrum devices. |
| [`audiotape-player`]({{ site.baseurl }}/zxspectrum48k/audiotape-player) | Plays TAP and TZX cassette images. |
| [`audio-ay3_8910-chip`]({{ site.baseurl }}/zxspectrum48k/audio-ay3_8910-chip) | Emulates the General Instrument AY-3-8910 programmable sound generator. The ZX Spectrum 48K + AY configuration uses it for three-channel sound. Guest programs control tones, noise, and envelopes through the chip's registers. |
| [`kempston-joystick`]({{ site.baseurl }}/zxspectrum48k/kempston-joystick) | Connects host keyboard and gamepad input to the ZX Spectrum Kempston joystick port. |

### Sinclair ZX Spectrum 16K

![Computer schema for Sinclair ZX Spectrum 16K]({{ site.baseurl }}/assets/computer-schemas/ZxSpectrum16K.png)

The Spectrum bus connects the CPU to memory, the ULA, and the other devices in this preset.

| Item | Notes |
| --- | --- |
| [`as-z80`]({{ site.baseurl }}/zxspectrum48k/as-z80) | Assembles Z80 source into memory. |
| [`z80-cpu`]({{ site.baseurl }}/zxspectrum48k/z80-cpu) | Emulates the Zilog Z80, the 8-bit processor used in the ZX Spectrum and Z80-based Altair configurations. The debugger shows main and alternate registers, flags, and interrupt state. You can adjust the emulated clock speed and step through instructions. |
| [`byte-mem`]({{ site.baseurl }}/zxspectrum48k/byte-mem) | Holds the machine’s byte-addressable RAM and any configured image data. |
| [`zxspectrum-ula`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-ula) | Provides video, keyboard, and beeper I/O. |
| [`zxspectrum-bus`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-bus) | Routes memory and port requests among the Z80, RAM, ROM, ULA, and other ZX Spectrum devices. |
| [`audiotape-player`]({{ site.baseurl }}/zxspectrum48k/audiotape-player) | Plays TAP and TZX cassette images. |

### Sinclair ZX Spectrum 48K Issue 2

![Computer schema for Sinclair ZX Spectrum 48K Issue 2]({{ site.baseurl }}/assets/computer-schemas/ZxSpectrum48KIssue2.png)

The Spectrum bus connects the CPU to memory, the ULA, and the other devices in this preset.

| Item | Notes |
| --- | --- |
| [`as-z80`]({{ site.baseurl }}/zxspectrum48k/as-z80) | Assembles Z80 source into memory. |
| [`z80-cpu`]({{ site.baseurl }}/zxspectrum48k/z80-cpu) | Emulates the Zilog Z80, the 8-bit processor used in the ZX Spectrum and Z80-based Altair configurations. The debugger shows main and alternate registers, flags, and interrupt state. You can adjust the emulated clock speed and step through instructions. |
| [`byte-mem`]({{ site.baseurl }}/zxspectrum48k/byte-mem) | Holds the machine’s byte-addressable RAM and any configured image data. |
| [`zxspectrum-ula`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-ula) | Provides video, keyboard, and beeper I/O. |
| [`zxspectrum-bus`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-bus) | Routes memory and port requests among the Z80, RAM, ROM, ULA, and other ZX Spectrum devices. |
| [`audiotape-player`]({{ site.baseurl }}/zxspectrum48k/audiotape-player) | Plays TAP and TZX cassette images. |

### Sinclair ZX Spectrum 48K Issue 3

![Computer schema for Sinclair ZX Spectrum 48K Issue 3]({{ site.baseurl }}/assets/computer-schemas/ZxSpectrum48KIssue3.png)

The Spectrum bus connects the CPU to memory, the ULA, and the other devices in this preset.

| Item | Notes |
| --- | --- |
| [`as-z80`]({{ site.baseurl }}/zxspectrum48k/as-z80) | Assembles Z80 source into memory. |
| [`z80-cpu`]({{ site.baseurl }}/zxspectrum48k/z80-cpu) | Emulates the Zilog Z80, the 8-bit processor used in the ZX Spectrum and Z80-based Altair configurations. The debugger shows main and alternate registers, flags, and interrupt state. You can adjust the emulated clock speed and step through instructions. |
| [`byte-mem`]({{ site.baseurl }}/zxspectrum48k/byte-mem) | Holds the machine’s byte-addressable RAM and any configured image data. |
| [`zxspectrum-ula`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-ula) | Provides video, keyboard, and beeper I/O. |
| [`zxspectrum-bus`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-bus) | Routes memory and port requests among the Z80, RAM, ROM, ULA, and other ZX Spectrum devices. |
| [`audiotape-player`]({{ site.baseurl }}/zxspectrum48k/audiotape-player) | Plays TAP and TZX cassette images. |

### Sinclair ZX Spectrum 48K NTSC

![Computer schema for Sinclair ZX Spectrum 48K NTSC]({{ site.baseurl }}/assets/computer-schemas/ZxSpectrum48KNTSC.png)

The Spectrum bus connects the CPU to memory, the ULA, and the other devices in this preset.

| Item | Notes |
| --- | --- |
| [`as-z80`]({{ site.baseurl }}/zxspectrum48k/as-z80) | Assembles Z80 source into memory. |
| [`z80-cpu`]({{ site.baseurl }}/zxspectrum48k/z80-cpu) | Emulates the Zilog Z80, the 8-bit processor used in the ZX Spectrum and Z80-based Altair configurations. The debugger shows main and alternate registers, flags, and interrupt state. You can adjust the emulated clock speed and step through instructions. |
| [`byte-mem`]({{ site.baseurl }}/zxspectrum48k/byte-mem) | Holds the machine’s byte-addressable RAM and any configured image data. |
| [`zxspectrum-ula`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-ula) | Provides video, keyboard, and beeper I/O. |
| [`zxspectrum-bus`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-bus) | Routes memory and port requests among the Z80, RAM, ROM, ULA, and other ZX Spectrum devices. |
| [`audiotape-player`]({{ site.baseurl }}/zxspectrum48k/audiotape-player) | Plays TAP and TZX cassette images. |

### Sinclair ZX Spectrum+

![Computer schema for Sinclair ZX Spectrum+]({{ site.baseurl }}/assets/computer-schemas/ZxSpectrumPlus.png)

The Spectrum bus connects the CPU to memory, the ULA, and the other devices in this preset.

| Item | Notes |
| --- | --- |
| [`as-z80`]({{ site.baseurl }}/zxspectrum48k/as-z80) | Assembles Z80 source into memory. |
| [`z80-cpu`]({{ site.baseurl }}/zxspectrum48k/z80-cpu) | Emulates the Zilog Z80, the 8-bit processor used in the ZX Spectrum and Z80-based Altair configurations. The debugger shows main and alternate registers, flags, and interrupt state. You can adjust the emulated clock speed and step through instructions. |
| [`byte-mem`]({{ site.baseurl }}/zxspectrum48k/byte-mem) | Holds the machine’s byte-addressable RAM and any configured image data. |
| [`zxspectrum-ula`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-ula) | Provides video, keyboard, and beeper I/O. |
| [`zxspectrum-bus`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-bus) | Routes memory and port requests among the Z80, RAM, ROM, ULA, and other ZX Spectrum devices. |
| [`audiotape-player`]({{ site.baseurl }}/zxspectrum48k/audiotape-player) | Plays TAP and TZX cassette images. |

### Sinclair ZX Spectrum 128K

![Computer schema for Sinclair ZX Spectrum 128K]({{ site.baseurl }}/assets/computer-schemas/ZxSpectrum128K.png)

The Spectrum bus connects the CPU to memory, the ULA, and the other devices in this preset.

| Item | Notes |
| --- | --- |
| [`as-z80`]({{ site.baseurl }}/zxspectrum48k/as-z80) | Assembles Z80 source into memory. |
| [`z80-cpu`]({{ site.baseurl }}/zxspectrum48k/z80-cpu) | Emulates the Zilog Z80, the 8-bit processor used in the ZX Spectrum and Z80-based Altair configurations. The debugger shows main and alternate registers, flags, and interrupt state. You can adjust the emulated clock speed and step through instructions. |
| [`byte-mem`]({{ site.baseurl }}/zxspectrum48k/byte-mem) | Holds the machine’s byte-addressable RAM and any configured image data. |
| [`zxspectrum-ula`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-ula) | Provides video, keyboard, and beeper I/O. |
| [`zxspectrum-bus`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-bus) | Routes memory and port requests among the Z80, RAM, ROM, ULA, and other ZX Spectrum devices. |
| [`audiotape-player`]({{ site.baseurl }}/zxspectrum48k/audiotape-player) | Plays TAP and TZX cassette images. |
| [`audio-ay3_8910-chip`]({{ site.baseurl }}/zxspectrum48k/audio-ay3_8910-chip) | Emulates the General Instrument AY-3-8910 programmable sound generator. The ZX Spectrum 48K + AY configuration uses it for three-channel sound. Guest programs control tones, noise, and envelopes through the chip's registers. |

### Amstrad ZX Spectrum +2

![Computer schema for Amstrad ZX Spectrum +2]({{ site.baseurl }}/assets/computer-schemas/ZxSpectrumPlus2.png)

The Spectrum bus connects the CPU to memory, the ULA, and the other devices in this preset.

| Item | Notes |
| --- | --- |
| [`as-z80`]({{ site.baseurl }}/zxspectrum48k/as-z80) | Assembles Z80 source into memory. |
| [`z80-cpu`]({{ site.baseurl }}/zxspectrum48k/z80-cpu) | Emulates the Zilog Z80, the 8-bit processor used in the ZX Spectrum and Z80-based Altair configurations. The debugger shows main and alternate registers, flags, and interrupt state. You can adjust the emulated clock speed and step through instructions. |
| [`byte-mem`]({{ site.baseurl }}/zxspectrum48k/byte-mem) | Holds the machine’s byte-addressable RAM and any configured image data. |
| [`zxspectrum-ula`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-ula) | Provides video, keyboard, and beeper I/O. |
| [`zxspectrum-bus`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-bus) | Routes memory and port requests among the Z80, RAM, ROM, ULA, and other ZX Spectrum devices. |
| [`audiotape-player`]({{ site.baseurl }}/zxspectrum48k/audiotape-player) | Plays TAP and TZX cassette images. |
| [`audio-ay3_8910-chip`]({{ site.baseurl }}/zxspectrum48k/audio-ay3_8910-chip) | Emulates the General Instrument AY-3-8910 programmable sound generator. The ZX Spectrum 48K + AY configuration uses it for three-channel sound. Guest programs control tones, noise, and envelopes through the chip's registers. |

### Amstrad ZX Spectrum +2A

![Computer schema for Amstrad ZX Spectrum +2A]({{ site.baseurl }}/assets/computer-schemas/ZxSpectrumPlus2A.png)

The Spectrum bus connects the CPU to memory, the ULA, and the other devices in this preset.

| Item | Notes |
| --- | --- |
| [`as-z80`]({{ site.baseurl }}/zxspectrum48k/as-z80) | Assembles Z80 source into memory. |
| [`z80-cpu`]({{ site.baseurl }}/zxspectrum48k/z80-cpu) | Emulates the Zilog Z80, the 8-bit processor used in the ZX Spectrum and Z80-based Altair configurations. The debugger shows main and alternate registers, flags, and interrupt state. You can adjust the emulated clock speed and step through instructions. |
| [`byte-mem`]({{ site.baseurl }}/zxspectrum48k/byte-mem) | Holds the machine’s byte-addressable RAM and any configured image data. |
| [`zxspectrum-ula`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-ula) | Provides video, keyboard, and beeper I/O. |
| [`zxspectrum-bus`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-bus) | Routes memory and port requests among the Z80, RAM, ROM, ULA, and other ZX Spectrum devices. |
| [`audiotape-player`]({{ site.baseurl }}/zxspectrum48k/audiotape-player) | Plays TAP and TZX cassette images. |
| [`audio-ay3_8910-chip`]({{ site.baseurl }}/zxspectrum48k/audio-ay3_8910-chip) | Emulates the General Instrument AY-3-8910 programmable sound generator. The ZX Spectrum 48K + AY configuration uses it for three-channel sound. Guest programs control tones, noise, and envelopes through the chip's registers. |

### Amstrad ZX Spectrum +2B

![Computer schema for Amstrad ZX Spectrum +2B]({{ site.baseurl }}/assets/computer-schemas/ZxSpectrumPlus2B.png)

The Spectrum bus connects the CPU to memory, the ULA, and the other devices in this preset.

| Item | Notes |
| --- | --- |
| [`as-z80`]({{ site.baseurl }}/zxspectrum48k/as-z80) | Assembles Z80 source into memory. |
| [`z80-cpu`]({{ site.baseurl }}/zxspectrum48k/z80-cpu) | Emulates the Zilog Z80, the 8-bit processor used in the ZX Spectrum and Z80-based Altair configurations. The debugger shows main and alternate registers, flags, and interrupt state. You can adjust the emulated clock speed and step through instructions. |
| [`byte-mem`]({{ site.baseurl }}/zxspectrum48k/byte-mem) | Holds the machine’s byte-addressable RAM and any configured image data. |
| [`zxspectrum-ula`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-ula) | Provides video, keyboard, and beeper I/O. |
| [`zxspectrum-bus`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-bus) | Routes memory and port requests among the Z80, RAM, ROM, ULA, and other ZX Spectrum devices. |
| [`audiotape-player`]({{ site.baseurl }}/zxspectrum48k/audiotape-player) | Plays TAP and TZX cassette images. |
| [`audio-ay3_8910-chip`]({{ site.baseurl }}/zxspectrum48k/audio-ay3_8910-chip) | Emulates the General Instrument AY-3-8910 programmable sound generator. The ZX Spectrum 48K + AY configuration uses it for three-channel sound. Guest programs control tones, noise, and envelopes through the chip's registers. |

### Amstrad ZX Spectrum +3

![Computer schema for Amstrad ZX Spectrum +3]({{ site.baseurl }}/assets/computer-schemas/ZxSpectrumPlus3.png)

The Spectrum bus connects the CPU to memory, the ULA, and the other devices in this preset.

| Item | Notes |
| --- | --- |
| [`as-z80`]({{ site.baseurl }}/zxspectrum48k/as-z80) | Assembles Z80 source into memory. |
| [`z80-cpu`]({{ site.baseurl }}/zxspectrum48k/z80-cpu) | Emulates the Zilog Z80, the 8-bit processor used in the ZX Spectrum and Z80-based Altair configurations. The debugger shows main and alternate registers, flags, and interrupt state. You can adjust the emulated clock speed and step through instructions. |
| [`byte-mem`]({{ site.baseurl }}/zxspectrum48k/byte-mem) | Holds the machine’s byte-addressable RAM and any configured image data. |
| [`zxspectrum-ula`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-ula) | Provides video, keyboard, and beeper I/O. |
| [`zxspectrum-bus`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-bus) | Routes memory and port requests among the Z80, RAM, ROM, ULA, and other ZX Spectrum devices. |
| [`audiotape-player`]({{ site.baseurl }}/zxspectrum48k/audiotape-player) | Plays TAP and TZX cassette images. |
| [`audio-ay3_8910-chip`]({{ site.baseurl }}/zxspectrum48k/audio-ay3_8910-chip) | Emulates the General Instrument AY-3-8910 programmable sound generator. The ZX Spectrum 48K + AY configuration uses it for three-channel sound. Guest programs control tones, noise, and envelopes through the chip's registers. |
| [`zxspectrum-plus3-disk`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-plus3-disk) | Internal ZX Spectrum +3 floppy drive. Mounts standard and extended DSK images with write protection. |

### Timex TC2048

![Computer schema for Timex TC2048]({{ site.baseurl }}/assets/computer-schemas/TimexTC2048.png)

The Spectrum bus connects the CPU to memory, the ULA, and the other devices in this preset.

| Item | Notes |
| --- | --- |
| [`as-z80`]({{ site.baseurl }}/zxspectrum48k/as-z80) | Assembles Z80 source into memory. |
| [`z80-cpu`]({{ site.baseurl }}/zxspectrum48k/z80-cpu) | Emulates the Zilog Z80, the 8-bit processor used in the ZX Spectrum and Z80-based Altair configurations. The debugger shows main and alternate registers, flags, and interrupt state. You can adjust the emulated clock speed and step through instructions. |
| [`byte-mem`]({{ site.baseurl }}/zxspectrum48k/byte-mem) | Holds the machine’s byte-addressable RAM and any configured image data. |
| [`zxspectrum-ula`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-ula) | Provides video, keyboard, and beeper I/O. |
| [`zxspectrum-bus`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-bus) | Routes memory and port requests among the Z80, RAM, ROM, ULA, and other ZX Spectrum devices. |
| [`audiotape-player`]({{ site.baseurl }}/zxspectrum48k/audiotape-player) | Plays TAP and TZX cassette images. |

### Pentagon 128K (1991)

![Computer schema for Pentagon 128K (1991)]({{ site.baseurl }}/assets/computer-schemas/Pentagon128K.png)

The Spectrum bus connects the CPU to memory, the ULA, and the other devices in this preset.

| Item | Notes |
| --- | --- |
| [`as-z80`]({{ site.baseurl }}/zxspectrum48k/as-z80) | Assembles Z80 source into memory. |
| [`z80-cpu`]({{ site.baseurl }}/zxspectrum48k/z80-cpu) | Emulates the Zilog Z80, the 8-bit processor used in the ZX Spectrum and Z80-based Altair configurations. The debugger shows main and alternate registers, flags, and interrupt state. You can adjust the emulated clock speed and step through instructions. |
| [`byte-mem`]({{ site.baseurl }}/zxspectrum48k/byte-mem) | Holds the machine’s byte-addressable RAM and any configured image data. |
| [`zxspectrum-ula`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-ula) | Provides video, keyboard, and beeper I/O. |
| [`zxspectrum-bus`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-bus) | Routes memory and port requests among the Z80, RAM, ROM, ULA, and other ZX Spectrum devices. |
| [`audiotape-player`]({{ site.baseurl }}/zxspectrum48k/audiotape-player) | Plays TAP and TZX cassette images. |
| [`audio-ay3_8910-chip`]({{ site.baseurl }}/zxspectrum48k/audio-ay3_8910-chip) | Emulates the General Instrument AY-3-8910 programmable sound generator. The ZX Spectrum 48K + AY configuration uses it for three-channel sound. Guest programs control tones, noise, and envelopes through the chip's registers. |
| [`zxspectrum-beta128`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-beta128) | Pentagon Beta 128 disk controller. Mounts writable TRD images for use with TR-DOS. |

### Didaktik Gama ’89

![Computer schema for Didaktik Gama ’89]({{ site.baseurl }}/assets/computer-schemas/DidaktikGama89.png)

The Spectrum bus connects the CPU to memory, the ULA, and the other devices in this preset.

| Item | Notes |
| --- | --- |
| [`as-z80`]({{ site.baseurl }}/zxspectrum48k/as-z80) | Assembles Z80 source into memory. |
| [`z80-cpu`]({{ site.baseurl }}/zxspectrum48k/z80-cpu) | Emulates the Zilog Z80, the 8-bit processor used in the ZX Spectrum and Z80-based Altair configurations. The debugger shows main and alternate registers, flags, and interrupt state. You can adjust the emulated clock speed and step through instructions. |
| [`byte-mem`]({{ site.baseurl }}/zxspectrum48k/byte-mem) | Holds the machine’s byte-addressable RAM and any configured image data. |
| [`zxspectrum-ula`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-ula) | Provides video, keyboard, and beeper I/O. |
| [`zxspectrum-bus`]({{ site.baseurl }}/zxspectrum48k/zxspectrum-bus) | Routes memory and port requests among the Z80, RAM, ROM, ULA, and other ZX Spectrum devices. |
| [`audiotape-player`]({{ site.baseurl }}/zxspectrum48k/audiotape-player) | Plays TAP and TZX cassette images. |

The [model and ROM setup guide]({{ site.baseurl }}/zxspectrum48k/models) lists the ROM files each preset needs.

## Original manuals

- [Sinclair ZX Spectrum BASIC Programming manual](https://www.worldofspectrum.net/ZXBasicManual/index.html)
- [Sinclair and Amstrad user guides and service manuals](https://worldofspectrum.org/faq/resources/documents.htm)
- [ZX Spectrum model, bus, timing, and peripheral reference](https://sinclair.wiki.zxnet.co.uk/wiki/ZX_Spectrum)

[zxspectrum]: https://en.wikipedia.org/wiki/ZX_Spectrum
[sinclair]: https://en.wikipedia.org/wiki/Sinclair_Research
