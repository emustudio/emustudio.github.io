---
layout: default
title: Device "zxspectrum-bus"
nav_order: 6
parent: ZX Spectrum
permalink: /zxspectrum/zxspectrum-bus
---

{% include analytics.html category="ZXSpectrum" %}

# ZX Spectrum bus

The ZX Spectrum bus (`zxspectrum-bus`) connects the Z80 CPU, the operating memory, and the other devices. One setting,
`model`, turns it into any of the 14 bundled Spectrum models. This page describes the timing, the waiting of the CPU, the
ports, and the settings. The bus provides:

- **ROM and RAM paging**. Up to four 16 KiB ROM pages and eight 16 KiB RAM banks, with the paging of the 128K, Amstrad,
  Timex, Pentagon, and Didaktik models.
- **Timing of the model**. The length of the frame, the line, and the interrupt.
- **Memory and I/O contention**. The CPU waits while the ULA reads the screen memory.
- **Floating bus and snow**. Side effects of the original ULA, on the models which have them.
- **I/O ports**. Several devices can share a port, and each of them gets the whole 16-bit address.
- **Built-in joystick ports**. The joysticks of the Timex, Pentagon, and Didaktik.

The bus does not emulate the printer, RS-232, and MIDI ports of the 128K models. It has no window.

![Original ZX Spectrum printed circuit board]({{ site.baseurl }}/assets/zxspectrum/spectrum-motherboard.jpg)

[Photo by Bill Bertram](https://commons.wikimedia.org/wiki/File:PCB_Spectrum.jpg), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/).

## Original manuals

- [Sinclair ZX Spectrum BASIC Programming manual](https://www.worldofspectrum.net/ZXBasicManual/index.html)
- [Sinclair and Amstrad user guides and service manuals](https://worldofspectrum.org/faq/resources/documents.htm)
- [ZX Spectrum model, bus, timing, and peripheral reference](https://sinclair.wiki.zxnet.co.uk/wiki/ZX_Spectrum)

## Frame timing

Programs with border effects and music depend on exact timing. Each model has one of six timings, which set the number of
lines around the 192 lines of the picture, the length of a line, and the length of the frame:

| Timing | Models | Lines before / after display | T-states per line | Frame (lines / T-states) | Frames per second |
|---|---|---|---|---|---|
| PAL | 16K, 48K Issue 2 and 3, Spectrum+, 48K + AY, Didaktik Gama ’89 | 64 / 56 | 224 | 312 / 69,888 | 50.08 |
| NTSC | 48K NTSC | 40 / 32 | 224 | 264 / 59,136 | 59.66 |
| 128K | 128K, +2 | 63 / 56 | 228 | 311 / 70,908 | 50.02 |
| Amstrad | +2A, +2B, +3 | 63 / 56 | 228 | 311 / 70,908 | 50.02 |
| Timex | TC2048 | 64 / 56 | 224 | 312 / 69,888 | 50.08 |
| Pentagon | Pentagon 128K | 80 / 48 | 224 | 320 / 71,680 | 50.00 |

The frame rate assumes the CPU clock from the bundled configuration files. See
[Clock and bus timing]({{ site.baseurl }}/zxspectrum/z80-cpu#clock-and-bus-timing).

### Early and late timing

Two machines of the same model can differ by one T-state: the "late" ULA reads the screen one T-state later after the
interrupt than the "early" one. The 128K and +2 use the late timing and the other models the early one. To emulate the other
variant, change the setting [Timing of the ULA](#configuration).

## Interrupts

The frame interrupt drives keyboard scanning and most game loops. At the start of each frame, the ULA asserts the
maskable interrupt (INT) for a fixed number of T-states. The Z80 accepts it only while interrupts are enabled (`EI`).

| Timing | INT length (T-states) |
|---|---|
| PAL, NTSC, Amstrad, Timex | 32 |
| 128K, Pentagon | 36 |

No device places a vector on the bus during the interrupt acknowledge cycle, so the CPU reads `0xFF`. In IM 2, the
handler address comes from the vector table entry at `I × 256 + 0xFF`. On the Timex TC2048, bit 6 of port `0xFF`
disables the frame interrupt.

## Memory contention

The ULA and the CPU share the RAM that holds the screen. While the ULA fetches display bytes, a CPU access to that
RAM waits. This wait is called *contention*. The contended RAM depends on the model:

| Models | Contended addresses |
|---|---|
| 16K, 48K, Spectrum+, 48K + AY, Didaktik Gama ’89 | `0x4000`–`0x7FFF` |
| 128K, +2 | `0x4000`–`0x7FFF`, and `0xC000`–`0xFFFF` while bank 1, 3, 5, or 7 is paged in |
| +2A, +2B, +3 | Any 16 KiB slot that holds bank 4, 5, 6, or 7, including all-RAM modes |
| Timex TC2048 | `0x4000`–`0x7FFF`, except 8 KiB chunks mapped to EXROM or DOCK |
| Pentagon 128K | None |

Contention applies only during the 192 display lines. In each line, a pattern of 8 delays repeats 16 times. The rest of the
line is the border and the retrace, without contention. The pattern depends on the ULA:

- The Sinclair and Timex models use **6, 5, 4, 3, 2, 1, 0, 0**. The CPU also waits in cycles that only hold a contended
  address on the address bus.
- The Amstrad models use **1, 0, 7, 6, 5, 4, 3, 2**. Only real reads and writes of the memory wait.

On the PAL 48K with the early timing, the pattern starts at T-state 14335 after the frame interrupt:

{:.code-example}
```
T-state    Delay
-------    -----
14335       6
14336       5
14337       4
14338       3
14339       2
14340       1
14341       0 (no delay)
14342       0 (no delay)
14343       6 (pattern repeats)
...
```

The other timings start the contention at these T-states: NTSC 8959, 128K 14361, Amstrad 14361, and Timex 14320. The late
timing adds one T-state, also on the 128K and +2, where it is the default.

## I/O port contention

I/O accesses can also wait for the ULA. The +2A, +2B, +3, and Pentagon have no I/O contention. On the other models,
the delay depends on two conditions:

1. Whether the **high byte** of the port address selects contended memory (see the table above).
2. Whether the port belongs to the **ULA**. On the Timex TC2048, ports `0xF4` and `0xFF` count as ULA ports.

|---
| High byte contended? | ULA port? | Contention pattern
|-|-|-
| No  | Yes | N:1, C:3
| No  | No  | N:4
| Yes | Yes | C:1, C:3
| Yes | No  | C:1, C:1, C:1, C:1
|---

`N` means no contention and `C` means the memory contention delay for the current T-state. The digit is the number
of T-states.

## I/O port dispatch

The bus passes each port access to every connected device, with the full 16-bit address. Each device decides which
addresses it answers. The ULA answers the even ports, or only low byte `0xFE` on the Timex and Pentagon. The AY chip
answers [ports set by the model]({{ site.baseurl }}/zxspectrum/audio-ay3_8910-chip#configure-ay-ports). The
[Kempston joystick]({{ site.baseurl }}/zxspectrum/kempston-joystick) answers reads of every port whose low byte is
`0x1F`.

When several devices answer, writes reach all of them and reads combine with bitwise AND. For example, `0xC000`
matches the ULA and the AY port that selects a register. If they return `0xBF` and `0xE5`, the CPU reads `0xA5`.

The bus itself decodes the paging and built-in joystick ports:

| Port | Address decoding | Models | Purpose |
|---|---|---|---|
| `0x7FFD` | A15 = 0, A1 = 0 | 128K, +2, Pentagon | Memory paging |
| `0x7FFD` | A15 = 0, A14 = 1, A1 = 0 | +2A, +2B, +3 | Memory paging |
| `0x1FFD` | A15–A12 = `0001`, A1 = 0 | +2A, +2B, +3 | Extra paging and disk motor |
| `0xF4` | Low byte `0xF4` | Timex TC2048 | EXROM and DOCK mapping (read and write) |
| `0x1F` | Any port with A5 = 0 | Timex TC2048 | Kempston joystick (read) |
| `0x1F` | Low byte `0x1F`, while TR-DOS is not active | Pentagon 128K | Kempston joystick (read) |
| `0x1F`, `0x3F`, `0x5F`, `0x7F` | `port & 0x9F` = `0x1F` | Didaktik Gama ’89 | 8255 ports A, B, C, and control |

[Map memory on each model]({{ site.baseurl }}/zxspectrum/models#map-memory-on-each-model) explains the bits of each
paging port.

{: .note }
On the 128K and +2, a *read* of port `0x7FFD` also pages the memory, with the byte that is on the bus at that moment. The
real machines do the same.

## Floating bus

A port that no device answers returns the byte on the data bus at that moment. On the Sinclair 48K and 128K models, the
+2, and the Didaktik Gama ’89, the ULA drives the bus while it fetches screen bytes, so the read returns a bitmap or
attribute byte. At other times the read returns `0xFF`. The Amstrad, Timex, and Pentagon models always return `0xFF`.

During each display line, the ULA fetches in groups of 8 T-states. The first group starts 3 T-states after the
line's first contended T-state:

|---
| T-state in the group | Value returned
|-|-
| 0 | Bitmap byte (column N)
| 1 | Attribute byte (column N)
| 2 | Bitmap byte (column N+1)
| 3 | Attribute byte (column N+1)
| 4–7 | `0xFF` (no fetch)
|---

## Snow effect

The Z80 puts register `I` on the address bus when it refreshes the memory. If `I` points to the contended memory, the ULA
reads some bytes of the screen from a wrong address, and the picture shows random dots, called *snow*. The bus emulates
this effect on the Sinclair models and the +2. The Amstrad, Timex, Pentagon, and Didaktik models do not have it.

A program avoids snow when it keeps `I` out of `0x40`–`0x7F`. On the 128K and +2, it must also avoid `0xC0`–`0xFF` while an
odd RAM bank is paged in.

## Configuration

<span id="set-rom-paths"></span>

The settings choose the model, its ROM files, and the timing of the ULA. The bundled computers have the right model, so
usually you set only the ROM files. To change the settings, choose **Emulation → Settings...** and select **ZX Spectrum
bus**. The changes take effect when you open the computer next time.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 676px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/spectrum-model-rom-settings.png" alt="Settings of the ZX Spectrum bus of the Spectrum 128K, with the model, two ROM pages, and the timing of the ULA">
  <span class="circle" style="left: 23.92%; top: 39.96%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 37.6%; top: 26.92%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 42.63%; top: 33.44%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 47.29%; top: 77.85%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 88.71%; top: 95.65%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **ZX Spectrum bus** under **Devices**. |
| <span class="circle">2</span> | **Model**. Keep the model of the bundled computer. |
| <span class="circle">3</span> | **ROM pages**. ROM files in the order of pages. The buttons add, edit, remove, and move a file. |
| <span class="circle">4</span> | **Timing of the ULA**. `model` is the usual timing of the model. `early` and `late` choose the [variant](#early-and-late-timing). |
| <span class="circle">5</span> | **Save**. Save the settings to the computer configuration file. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#change-settings-in-a-terminal), choose
**Settings** on the main screen and select **ZX Spectrum bus** in the list.

<figure class="guide-screenshot" style="--screenshot-width: 894px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/spectrum-model-rom-settings-terminal.png" alt="Settings dialog in the terminal version with ZX Spectrum bus selected and its settings on the right side">
  <span class="circle" style="left: 18.22%; top: 37.97%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 25.34%; top: 40.98%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 25.34%; top: 50%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 25.34%; top: 71.04%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 81.71%; top: 86.08%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **ZX Spectrum bus** under **Devices**. |
| <span class="circle">2</span> | **Model**. Keep the model of the bundled computer. |
| <span class="circle">3</span> | **ROM pages**. ROM files in the order of pages. The buttons add, edit, remove, and move a file. |
| <span class="circle">4</span> | **Timing of the ULA**. `model` is the usual timing of the model. `early` and `late` choose the [variant](#early-and-late-timing). |
| <span class="circle">5</span> | **Save**. Save the settings to the computer configuration file. |

</div>
</div>

[Choose ROM files]({{ site.baseurl }}/zxspectrum/models#choose-rom-files-in-the-computer-editor) lists the files that each
model needs.

{: .warning }
Do not change **Model** to get another computer. The CPU clock, the memory banks, and the devices belong to the model too.
Open the configuration of the other model instead.

### Configuration file

The same settings are in the `settings` of the device `zxspectrum-bus` in the computer configuration file:

|---
|Name | Type | Default value | Valid values | Description
|-|:-----|-|-|-
|`model` | `string` | `"ZX_SPECTRUM_48K"` | A model from the list below | Model of the Spectrum
|`roms` | list of `string` | `[]` | List of file paths | ROM files of 16,384 bytes in the order of pages. Relative paths start in `media/`.
|`timing` | `string` | `"model"` | `"model"`, `"early"`, `"late"` | Timing of the ULA
|---

The values of `model` are `ZX_SPECTRUM_48K`, `ZX_SPECTRUM_16K`, `ZX_SPECTRUM_48K_ISSUE_2`, `ZX_SPECTRUM_48K_ISSUE_3`,
`ZX_SPECTRUM_48K_NTSC`, `ZX_SPECTRUM_PLUS`, `ZX_SPECTRUM_128K`, `ZX_SPECTRUM_PLUS_2`, `ZX_SPECTRUM_PLUS_2A`,
`ZX_SPECTRUM_PLUS_2B`, `ZX_SPECTRUM_PLUS_3`, `TIMEX_TC2048`, `PENTAGON_128K`, and `DIDAKTIK_GAMA_89`.

For example, these are the settings of the Spectrum 128K with the late timing:

```toml
settings = { model = "ZX_SPECTRUM_128K", roms = ["zx-spectrum/128-0.rom", "zx-spectrum/128-1.rom"], timing = "late" }
```

{: .note }
On the models with one ROM page, `roms` can be empty. The CPU then sees the operating memory at `0x0000`–`0x3FFF`, so you can
load the ROM there as a [memory image]({{ site.baseurl }}/zxspectrum/byte-mem#load-a-memory-image).
