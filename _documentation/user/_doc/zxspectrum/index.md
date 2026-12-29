---
layout: default
title: ZX Spectrum
description: "Set up Sinclair, Amstrad, Timex, Pentagon, and Didaktik ZX Spectrum virtual computers in emuStudio."
nav_order: 5
has_children: true
has_toc: false
permalink: /zxspectrum/
---

{% include analytics.html category="ZXSpectrum" %}

# ZX Spectrum

emuStudio includes 14 ZX Spectrum virtual computers, from the 16K original to the Amstrad +3, the Timex TC2048,
the Pentagon 128K, and the Didaktik Gama ’89. This page introduces the Spectrum family, helps you choose a virtual
computer, and walks you through your first program. The rest of the guide covers software, automation, and each plugin.

![Sinclair ZX Spectrum 48K]({{ site.baseurl }}/assets/zxspectrum/zxspectrum-48k.jpg)

The [ZX Spectrum][zxspectrum]{:target="_blank"} is an 8-bit home computer from [Sinclair Research][sinclair]{:target="_blank"},
released in the United Kingdom in 1982. Rick Dickinson designed the case, Richard Altwasser the electronics, and
Steve Vickers wrote most of the ROM. A Zilog Z80A runs at 3.5 MHz. A single custom chip, the ULA (Uncommitted Logic
Array), generates the display, scans the keyboard, drives the beeper, and reads and writes cassette signals. That
design kept the price low and made the Spectrum one of the best-selling computers of the 1980s, with a large games
library and a generation of programmers who learned on it.

All Spectrum models share this hardware core:

| Item | Notes |
| --- | --- |
| Processor | Zilog Z80A at about 3.5 MHz |
| ROM | 16 KiB at `0x0000`–`0x3FFF` with Sinclair BASIC; 128K models switch between two or four ROMs |
| RAM | 16 KiB or 48 KiB on the originals, 128 KiB on the 128K models, mapped from `0x4000` |
| Video | 256×192 pixels, 32×24 colour attributes, and a coloured border |
| Sound | 1-bit beeper on port `0xFE`; 128K models add an AY-3-8910 sound chip |
| Storage | Cassette tape through the EAR and MIC sockets; the +3 and Pentagon add disk drives |
| Keyboard | 40 keys in 8 half-rows of 5 keys |

Later machines built on that core in different ways:

| Machine | Maker | What changed |
| --- | --- | --- |
| ZX Spectrum 16K and 48K | Sinclair Research | The original design. Board issues 2 and 3 differ in their EAR and MIC levels. |
| ZX Spectrum+ | Sinclair Research | New case with a hard keyboard and a reset button. The electronics match the 48K. |
| ZX Spectrum 128K | Sinclair Research | 128 KiB of paged RAM, the AY-3-8910 sound chip, and a 128K menu and editor. |
| ZX Spectrum +2 | Amstrad | The 128K in a new case with a built-in cassette deck and two joystick ports. |
| ZX Spectrum +2A, +2B, +3 | Amstrad | A redesigned board with four ROMs and all-RAM modes. The +3 adds a 3-inch disk drive. |
| Timex TC2048 | Timex of Portugal | Extra hi-colour and 512×192 screen modes and a built-in Kempston joystick port. |
| Pentagon 128K | Clone makers in the former Soviet Union | No memory contention, a longer frame, and a Beta 128 disk interface with TR-DOS. |
| Didaktik Gama ’89 | Didaktik Skalica | 80 KiB of RAM with a switchable upper bank and a parallel interface for joysticks. |

## Choose a virtual computer

Pick the virtual computer that matches the software you want to run. Most tape software expects a 48K or a 128K
machine, so start with one of those two unless the release says otherwise.

| To run | Choose |
| --- | --- |
| Most 48K games and utilities on tape | Sinclair ZX Spectrum 48K Issue 3 |
| The assembly examples in this guide, or 48K programs that use AY sound or a Kempston joystick | ZX Spectrum 48K + AY |
| Software written for early 48K boards that fails on Issue 3 | Sinclair ZX Spectrum 48K Issue 2 |
| Programs that must fit in 16 KiB | Sinclair ZX Spectrum 16K |
| Software for the 60 Hz US market | Sinclair ZX Spectrum 48K NTSC |
| 128K games and music | Sinclair ZX Spectrum 128K or Amstrad ZX Spectrum +2 |
| Software that uses the +2A and +3 all-RAM modes | Amstrad ZX Spectrum +2A or +2B |
| DSK disk images | Amstrad ZX Spectrum +3 |
| TRD disk images and Pentagon demos | Pentagon 128K (1991) |
| Hi-colour and 512×192 software | Timex TC2048 |
| Czech and Slovak software that uses the Didaktik joysticks | Didaktik Gama ’89 |

{: .note }
emuStudio includes ROMs for every virtual computer except the Pentagon 128K, which needs
[your own ROM files]({{ site.baseurl }}/zxspectrum/models#install-the-pentagon-roms). The Timex TC2048 and the Didaktik
Gama ’89 start with the free OpenSE BASIC instead of their original ROMs.

## Supported in emuStudio

The 14 virtual computers fall into five groups by their optional devices. Every group uses the same six core
plugins. The bus plugin applies the selected model's ROMs, memory paging, timing, and port decoding.

| Core plugin | What it does |
| --- | --- |
| [`as-z80`]({{ site.baseurl }}/zxspectrum/as-z80) | Assembles Z80 source into a memory image or a tape file. |
| [`z80-cpu`]({{ site.baseurl }}/zxspectrum/z80-cpu) | Runs the Zilog Z80 at the clock of the model. |
| [`byte-mem`]({{ site.baseurl }}/zxspectrum/byte-mem) | Holds the RAM banks. |
| [`zxspectrum-bus`]({{ site.baseurl }}/zxspectrum/zxspectrum-bus) | Selects the model and connects the CPU to ROM, RAM, and the devices. |
| [`zxspectrum-ula`]({{ site.baseurl }}/zxspectrum/zxspectrum-ula) | Shows the display and handles the keyboard, beeper, and built-in joysticks. |
| [`audiotape-player`]({{ site.baseurl }}/zxspectrum/audiotape-player) | Plays TAP and TZX tapes into the EAR input. |

The optional devices add sound, a joystick, or a disk drive:

| Optional plugin | What it adds | Included in |
| --- | --- | --- |
| [`audio-ay3_8910-chip`]({{ site.baseurl }}/zxspectrum/audio-ay3_8910-chip) | Three-channel AY-3-8910 sound | 48K + AY, 128K, +2, +2A, +2B, +3, Pentagon |
| [`kempston-joystick`]({{ site.baseurl }}/zxspectrum/kempston-joystick) | Kempston joystick from host keys or a gamepad | 48K + AY |
| [`zxspectrum-plus3-disk`]({{ site.baseurl }}/zxspectrum/zxspectrum-plus3-disk) | +3 floppy drive for DSK images | +3 |
| [`zxspectrum-beta128`]({{ site.baseurl }}/zxspectrum/zxspectrum-beta128) | Beta 128 disk interface for TRD images | Pentagon |

### Beeper-only computers

![Computer schema for Sinclair ZX Spectrum 48K Issue 3]({{ site.baseurl }}/assets/computer-schemas/ZxSpectrum48KIssue3.png){: style="max-width: 577px; width: 100%; height: auto;" }

These seven computers use only the core plugins. The schema shows the 48K Issue 3, and the others share its wiring.
They differ in the model selected in the bus, which sets RAM size, frame timing, beeper levels, and extra hardware.

| Virtual computer | Config file | RAM | What sets it apart |
| --- | --- | --- | --- |
| Sinclair ZX Spectrum 16K | `ZxSpectrum16K.toml` | 16 KiB | Addresses above `0x7FFF` read `0xFF`. Issue 2 EAR and MIC levels. |
| Sinclair ZX Spectrum 48K Issue 2 | `ZxSpectrum48KIssue2.toml` | 48 KiB | Issue 2 EAR and MIC levels and EAR feedback. |
| Sinclair ZX Spectrum 48K Issue 3 | `ZxSpectrum48KIssue3.toml` | 48 KiB | The reference 48K for most software. |
| Sinclair ZX Spectrum 48K NTSC | `ZxSpectrum48KNTSC.toml` | 48 KiB | 60 Hz frame of 264 lines and a 3.528 MHz clock. |
| Sinclair ZX Spectrum+ | `ZxSpectrumPlus.toml` | 48 KiB | Same behavior as the 48K Issue 3. |
| Timex TC2048 | `TimexTC2048.toml` | 48 KiB | Timex screen modes and a built-in Kempston port. |
| Didaktik Gama ’89 | `DidaktikGama89.toml` | 80 KiB | Two switchable 32 KiB upper banks and two built-in joystick inputs. |

### ZX Spectrum 48K + AY

![Computer schema for ZX Spectrum 48K + AY]({{ site.baseurl }}/assets/computer-schemas/ZxSpectrum48K.png){: style="max-width: 804px; width: 100%; height: auto;" }

This is the default virtual computer and the one the assembly examples use. It adds the AY sound chip with
128K port wiring and a separate Kempston joystick device to a 48K.

| Virtual computer | Config file | RAM | What sets it apart |
| --- | --- | --- | --- |
| ZX Spectrum 48K + AY | `ZxSpectrum48K.toml` | 48 KiB | AY sound and the `kempston-joystick` device. |

### 128K computers

![Computer schema for Sinclair ZX Spectrum 128K]({{ site.baseurl }}/assets/computer-schemas/ZxSpectrum128K.png){: style="max-width: 589px; width: 100%; height: auto;" }

These four computers add the AY sound chip to the core plugins. The schema shows the 128K, and the others share its
wiring. The 128K and +2 page memory through port `0x7FFD`. The +2A and +2B also use port `0x1FFD` for all-RAM modes.

| Virtual computer | Config file | RAM | What sets it apart |
| --- | --- | --- | --- |
| Sinclair ZX Spectrum 128K | `ZxSpectrum128K.toml` | 128 KiB | Two ROMs: the 128K editor and 48K BASIC. |
| Amstrad ZX Spectrum +2 | `ZxSpectrumPlus2.toml` | 128 KiB | 128K behavior with two built-in Sinclair joystick ports. |
| Amstrad ZX Spectrum +2A | `ZxSpectrumPlus2A.toml` | 128 KiB | Four ROMs, +3 timing, and all-RAM modes. |
| Amstrad ZX Spectrum +2B | `ZxSpectrumPlus2B.toml` | 128 KiB | Same behavior as the +2A. |

### Amstrad ZX Spectrum +3

![Computer schema for Amstrad ZX Spectrum +3]({{ site.baseurl }}/assets/computer-schemas/ZxSpectrumPlus3.png){: style="max-width: 597px; width: 100%; height: auto;" }

The +3 adds the built-in floppy drive to the devices of the 128K group. Mount a DSK image and choose **Loader** from
the start menu to boot it.

| Virtual computer | Config file | RAM | What sets it apart |
| --- | --- | --- | --- |
| Amstrad ZX Spectrum +3 | `ZxSpectrumPlus3.toml` | 128 KiB | +2A behavior plus the `zxspectrum-plus3-disk` drive. |

### Pentagon 128K (1991)

![Computer schema for Pentagon 128K (1991)]({{ site.baseurl }}/assets/computer-schemas/Pentagon128K.png){: style="max-width: 597px; width: 100%; height: auto;" }

The Pentagon adds the AY sound chip and the Beta 128 disk interface. TR-DOS starts from the ROM of the interface. You
need your own copies of all three ROM files.

| Virtual computer | Config file | RAM | What sets it apart |
| --- | --- | --- | --- |
| Pentagon 128K (1991) | `Pentagon128K.toml` | 128 KiB | No memory contention, a 320-line frame, a built-in Kempston port, and TRD disks. |

## Run your first program

This walkthrough starts the 48K Issue 3 and prints a greeting from BASIC. It takes about a minute.

1. Start emuStudio. In **Virtual computers**, select **Sinclair ZX Spectrum 48K Issue 3** and click **Open**. The main
   window opens.
2. Select the **Emulator** tab. Under **Peripheral devices**, select **ZX Spectrum ULA** and click **Show device...**. The
   window with the display opens.
3. Click **Run emulation** in the **Emulator** toolbar. After about two seconds, the display shows
   `© 1982 Sinclair Research Ltd`.
4. Click the display. Press <kbd>P</kbd> to enter `PRINT`, then <kbd>Ctrl</kbd>+<kbd>P</kbd> for a quote mark.
   Type `HELLO`, press <kbd>Ctrl</kbd>+<kbd>P</kbd> again, and press <kbd>Enter</kbd>.

The display shows `HELLO` and the report `0 OK, 0:1`. The computer works, and you can load tapes next.

{: .tip }
If you do not know where a symbol or a BASIC command is, click **Clickable keys** in the toolbar of the display. It
shows the Spectrum keyboard, and you can press its keys with the mouse.

## Find your way around this guide

The pages in this guide fall into two parts. The first three pages explain tasks, and the rest describe the plugins.

| Page | Read it to |
| --- | --- |
| [Models and ROM setup]({{ site.baseurl }}/zxspectrum/models) | Choose ROMs and learn how each model pages memory, uses joysticks, and loads disks. |
| [Original software]({{ site.baseurl }}/zxspectrum/software) | Load games, demos, and test suites with step-by-step recipes. |
| [Automation]({{ site.baseurl }}/zxspectrum/automation) | Run programs from the command line, play tapes from a script, and capture the screen or audio. |
| [`as-z80`]({{ site.baseurl }}/zxspectrum/as-z80) and [`z80-cpu`]({{ site.baseurl }}/zxspectrum/z80-cpu) | Write Z80 programs and debug them. |
| [`byte-mem`]({{ site.baseurl }}/zxspectrum/byte-mem) and [`zxspectrum-bus`]({{ site.baseurl }}/zxspectrum/zxspectrum-bus) | Inspect RAM and look up timing, contention, and port decoding. |
| [`zxspectrum-ula`]({{ site.baseurl }}/zxspectrum/zxspectrum-ula) | Use the display, keyboard, and joysticks, and record video. |
| [`audiotape-player`]({{ site.baseurl }}/zxspectrum/audiotape-player) | Load TAP and TZX tapes and prepare automatic steps. |
| [`audio-ay3_8910-chip`]({{ site.baseurl }}/zxspectrum/audio-ay3_8910-chip) and [`kempston-joystick`]({{ site.baseurl }}/zxspectrum/kempston-joystick) | Program AY music and map a Kempston joystick. |
| [`zxspectrum-plus3-disk`]({{ site.baseurl }}/zxspectrum/zxspectrum-plus3-disk) and [`zxspectrum-beta128`]({{ site.baseurl }}/zxspectrum/zxspectrum-beta128) | Mount DSK and TRD disk images. |

## Original manuals

- [Sinclair ZX Spectrum BASIC Programming manual](https://www.worldofspectrum.net/ZXBasicManual/index.html)
- [Sinclair and Amstrad user guides and service manuals](https://worldofspectrum.org/faq/resources/documents.htm)
- [ZX Spectrum model, bus, timing, and peripheral reference](https://sinclair.wiki.zxnet.co.uk/wiki/ZX_Spectrum)

[zxspectrum]: https://en.wikipedia.org/wiki/ZX_Spectrum
[sinclair]: https://en.wikipedia.org/wiki/Sinclair_Research
