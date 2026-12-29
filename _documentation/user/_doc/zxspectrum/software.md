---
layout: default
title: Original software
nav_order: 1
parent: ZX Spectrum
permalink: /zxspectrum/software
---

{% include analytics.html category="ZXSpectrum" %}

# Original software for ZX Spectrum

Select a category and a program to see its screenshot, the virtual computer it needs, and the steps to start it.
The sections below the recipes list a program for each model, explain tape loading, and point to more software.
These archives host most Spectrum software:

- [World of Spectrum](https://worldofspectrum.org/)
- [Spectrum Computing](https://spectrumcomputing.co.uk/)
- [Czech and Slovak Spectrum archive](https://cs.speccy.cz/archiv/)

[Find software for your Spectrum model](#software-by-model).

<div data-software-guide data-software-permalinks markdown="1">
  <div class="software-picker">
    <label for="software-category">Category</label>
    <select id="software-category">
      <option value="">Select category</option>
    </select>
    <label for="software-entry">Software</label>
    <select id="software-entry">
      <option value="">Select software</option>
    </select>
  </div>

{% for section in site.data.spectrum-software %}
{% for recipe in section.programs %}
{% include spectrum-software/recipe.html recipe=recipe category=section.category %}
{% endfor %}
{% endfor %}

<article id="run-sinclair-basic" data-category="BASIC and assembly demos" data-software="Sinclair BASIC" markdown="1">

## How to run Sinclair BASIC in Sinclair ZX Spectrum 48K Issue 3

The Spectrum's built-in BASIC runs commands as you enter them. Number a line to make it part of the current program, or enter a command by itself to see the result straight away. In the 48K editor, a single key inserts a whole keyword when the prompt expects a command. Try `BORDER` and `BEEP` to see the display change or hear the speaker.

![Sinclair BASIC printing a greeting in emuStudio]({{ site.baseurl }}/assets/zxspectrum/software/sinclair-basic.png){: width="640" loading="lazy" style="max-width: 100%; height: auto; image-rendering: pixelated;" }

The 48K Spectrum starts in BASIC from the ROM at `0x0000`. emuStudio includes the ROM, so the computer boots straight to the editor.

1. In **Open virtual computer**, select **Sinclair ZX Spectrum 48K Issue 3** and click **Open**.
1. In **Emulator → Peripheral devices**, select **ZX Spectrum ULA** and click **Show device…**. Click **Run emulation**.
1. Click the display. Press <kbd>P</kbd> for `PRINT`, <kbd>Ctrl</kbd>+<kbd>P</kbd> for a quote, type `HELLO`, then press <kbd>Ctrl</kbd>+<kbd>P</kbd> and <kbd>Enter</kbd>. The Spectrum prints `HELLO` at the top of the screen.

</article>

</div>

<script src="{{ site.baseurl }}/assets/software-picker.js" defer></script>

<details markdown="1">
<summary>Software by model</summary>

## Software by model

Each bundled virtual computer has a program you can start with. Select a title to open its recipe.

| Virtual computer | Software to try |
|---|---|
| Sinclair ZX Spectrum 16K | [Horace Goes Skiing](#run-horace-goes-skiing) |
| Sinclair ZX Spectrum 48K Issue 2 | [Twinkle Twinkle Little Star](#run-twinkle-beeper) |
| Sinclair ZX Spectrum 48K Issue 3 | [Manic Miner](#run-manic-miner) |
| Sinclair ZX Spectrum 48K NTSC | [Machine Timing Information (NTSC)](#run-minfo-ntsc) |
| Sinclair ZX Spectrum+ | [Head over Heels](#run-head-over-heels) |
| Sinclair ZX Spectrum 128K | [Acoustic Dreams](#run-acoustic-dreams) |
| Amstrad ZX Spectrum +2 | [Tetris 2](#run-tetris-2) |
| Amstrad ZX Spectrum +2A | [128 Music](#run-128-music) |
| Amstrad ZX Spectrum +2B | [Donkey Kong (tape)](#run-donkey-kong-tape) |
| Amstrad ZX Spectrum +3 | [Donkey Kong (+3 disk)](#run-donkey-kong-plus3) |
| Timex TC2048 | [Hi-Color Hero](#run-hi-color-hero) |
| Pentagon 128K (1991) | [Int Skip (TR-DOS disk)](#run-int-skip-trd) |
| Didaktik Gama ’89 | [Múr](#run-didaktik-mur) |
| ZX Spectrum 48K + AY | [Ode to Joy (AY)](#run-ay-ode-to-joy) |

</details>

<details markdown="1">
<summary>Tape loading and troubleshooting</summary>

## Loading software from tape

Every model loads tapes the same way: start the ROM's tape loader, then play the tape. These steps load a TAP or TZX
file.

1. In **Open virtual computer**, choose the matching Spectrum [model]({{ site.baseurl }}/zxspectrum/models) and click **Open**. Open **ZX Spectrum ULA** and click **Run emulation**.
1. In [Audio tape player]({{ site.baseurl }}/zxspectrum/audiotape-player), select the TAP or TZX file and click **Load**.
1. Start the loader. In 48K BASIC, press <kbd>J</kbd>, <kbd>Ctrl</kbd>+<kbd>P</kbd> twice, then <kbd>Enter</kbd> to submit `LOAD ""`. On the 128K and +2, choose **Tape Loader** from the start menu. On the +2A, +2B, and +3, choose **Loader**. On the TC2048 and Gama ’89 with OpenSE BASIC, type `load ""` letter by letter.
1. Click **Play** in **Audio tape player**.

The border shows loading stripes while the tape plays. When the tape ends, the program starts. Follow any
instructions on the screen.

## When a program does not start

Most loading problems come from a missing ROM, a stopped CPU, or the wrong model. Check these causes in order:

- **Missing ROM.** In **Emulation → Settings...**, select **ZX Spectrum bus**, check each file in **ROM pages**, and use a raw 16 KiB file for each ROM bank. See [Fix ROM errors]({{ site.baseurl }}/zxspectrum/models#fix-rom-errors).
- **Tape loading stalls.** Check that the CPU is running and that **Audio tape player** shows **Playing**. A reset ejects the tape, so load it again after a reset.
- **The program loads only in part.** A TAP file does not store the pauses between blocks, and the program can need longer ones than emuStudio adds. Try the TZX release of the same program, which stores them.
- **The game needs a different Spectrum.** Check the release for 128K, AY, or disk requirements and [choose the matching virtual computer]({{ site.baseurl }}/zxspectrum/#choose-a-virtual-computer).
- **A disk does not appear.** Use a TRD image with [Beta 128]({{ site.baseurl }}/zxspectrum/zxspectrum-beta128) on the Pentagon, or a DSK image with the [+3 disk drive]({{ site.baseurl }}/zxspectrum/zxspectrum-plus3-disk).

</details>

<details markdown="1">
<summary>Diagnostic results and source</summary>

## Z80 test suites

Select **CPU diagnostics** or **Timing and ULA diagnostics** for individual tests. Compare their screens with the recorded results in each recipe or the upstream reference.

The recorded results come from a run on 29 December 2026 in **Sinclair ZX Spectrum 48K Issue 3**, with ordinary tape playback, a 3.5 MHz Z80, and a frame of 69,888 T-states. **Machine Timing Information (NTSC)** and **Int Skip (TR-DOS disk)** ran in the computers named in their recipes. The 48K has no Kempston joystick, so tests that read its port report a different value or skip the case.

emuStudio includes the `z80test` tapes in `media/zx-spectrum/z80test/`. To rebuild them, install Make, [`Sjasm`](https://github.com/Konamiman/Sjasm/releases/tag/v0.42c), and [`mktap`](https://torinak.com/~jb/zx/mktap-16.tar.gz), then run `make` in the upstream `src` directory. The [`Makefile`](https://github.com/raxoft/z80test/blob/master/src/Makefile) lists the output tapes.

To rebuild the block flag test, run `sjasmplus z80_block_flags_test.asm` from its source directory and load the generated `z80bltst.tap`. [Upstream source and test notes](https://github.com/MrKWatkins/ZXSpectrumNextTests/tree/develop/Tests/ZX48_ZX128/Z80BlockInstructionFlags)

- [Spectrum test catalog](https://github.com/redcode/ZXSpectrum/wiki/Tests)
- [Z80 test catalog](https://github.com/redcode/Z80/wiki/Tests)

</details>

<details markdown="1">
<summary>Software archives</summary>

## Online resources

Check each archive’s release notes for the Spectrum model and media type. For cassette software in ZIP archives, extract the TAP or TZX before loading it.

- [Planet Emu Spectrum demos](https://www.planetemu.net/roms/sinclair-zx-spectrum-demos-tap)
- [Z80 Stealth development tools](http://z80stealth.emuunlim.com/download.htm)

### Czech and Slovak Spectrum software

- [Games](https://cs.speccy.cz/?scn=1), [utilities](https://cs.speccy.cz/?scn=2), [demos](https://cs.speccy.cz/?scn=3), and [electronic magazines](https://cs.speccy.cz/?scn=4)
- [Publisher collection with tapes, cassette covers, and manuals](https://www.zx-spectrum.cz/index.php?article_id=proxima.php&cat1=4&cat2=2 "Proxima Software")
- [Ultrasoft collection](https://www.zx-spectrum.cz/index.php?article_id=ultrasoft3.php&cat1=4&cat2=2)
- [English translations](https://www.zx-spectrum.cz/index.php?article_id=translation.php&cat1=4&cat2=2&lang=en)
- [Czech and Slovak Spectrum news](https://spectristi.i-logout.cz/ "Spectristi")

</details>
