---
layout: default
title: Device "zxspectrum-bus"
nav_order: 6
parent: ZX Spectrum
permalink: /zxspectrum/zxspectrum-bus
---

{% include analytics.html category="ZXSpectrum" %}

# Spectrum Bus

The Spectrum Bus (`zxspectrum-bus`) sits between the Z80 CPU, the operating memory, and the other devices. It turns
one plugin into any of the 14 bundled Spectrum models: the `model` setting selects the memory map, the timing, and
the ports the bus decodes. The bus provides:

- **ROM and RAM banking.** Up to four 16 KiB ROMs and eight 16 KiB RAM banks, with the 128K, Amstrad, Timex, and
  Didaktik paging schemes.
- **Model timing.** Frame length, interrupt length, and the first contended T-state for PAL, NTSC, 128K, Amstrad,
  Timex, and Pentagon machines.
- **Memory and I/O contention.** The CPU waits while the ULA reads screen memory, as on the original hardware.
- **Floating bus.** Reads from unused ports return the byte the ULA is fetching, on the models that have this effect.
- **I/O dispatch.** Every device sees the full 16-bit port address. Reads from overlapping devices combine with a
  bitwise AND.
- **Built-in joystick ports.** The Timex, Pentagon, and Didaktik joystick interfaces.

The bus doesn't emulate the printer, RS-232, or MIDI ports of the 128K models.

![Original ZX Spectrum printed circuit board]({{ site.baseurl }}/assets/zxspectrum/spectrum-motherboard.jpg)

[Photo by Bill Bertram](https://commons.wikimedia.org/wiki/File:PCB_Spectrum.jpg), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/).

## Original manuals

- [Sinclair ZX Spectrum BASIC Programming manual](https://www.worldofspectrum.net/ZXBasicManual/index.html)
- [Sinclair and Amstrad user guides and service manuals](https://worldofspectrum.org/faq/resources/documents.htm)
- [ZX Spectrum model, bus, timing, and peripheral reference](https://sinclair.wiki.zxnet.co.uk/wiki/ZX_Spectrum)

## Frame timing

Each model belongs to one of six timing profiles. A profile fixes the number of raster lines around the
192-line display, the length of each line, and the length of the frame interrupt:

| Timing | Models | Lines before / after display | T-states per line | Frame (lines / T-states) | Frames per second |
|---|---|---|---|---|---|
| PAL | 16K, 48K Issue 2 and 3, Spectrum+, 48K + AY, Didaktik Gama ’89 | 64 / 56 | 224 | 312 / 69,888 | 50.08 |
| NTSC | 48K NTSC | 40 / 32 | 224 | 264 / 59,136 | 59.66 |
| 128K | 128K, +2 | 63 / 56 | 228 | 311 / 70,908 | 50.02 |
| Amstrad | +2A, +2B, +3 | 63 / 56 | 228 | 311 / 70,908 | 50.02 |
| Timex | TC2048 | 64 / 56 | 224 | 312 / 69,888 | 50.08 |
| Pentagon | Pentagon 128K | 80 / 48 | 224 | 320 / 71,680 | 50.00 |

The frame rate assumes the CPU clock that each bundled computer config file sets. See
[Clock and bus timing]({{ site.baseurl }}/zxspectrum/z80-cpu#clock-and-bus-timing).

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

Contention applies only during the 192 display lines. In each line, the first 128 T-states repeat an 8-T-state delay
pattern 16 times. The remaining T-states cover the border and retrace and have no contention. The Sinclair and
Timex profiles use the pattern **6, 5, 4, 3, 2, 1, 0, 0**. The Amstrad profile uses **7, 6, 5, 4, 3, 2, 1, 0**.

On the PAL 48K, the pattern starts at T-state 14335 after the frame interrupt:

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

The other profiles start contention at these T-states: NTSC 8959, 128K 14361, Amstrad 14364, and Timex 14320.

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
answers its [configured ports]({{ site.baseurl }}/zxspectrum/audio-ay3_8910-chip#configure-ay-ports). The
[Kempston joystick]({{ site.baseurl }}/zxspectrum/kempston-joystick) answers reads of every port whose low byte is
`0x1F`.

When several devices answer, writes reach all of them and reads combine with bitwise AND. For example, `0xC000`
matches the ULA and the default AY register-select port. If they return `0xBF` and `0xE5`, the CPU reads `0xA5`.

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

## Floating bus

A port that no device answers returns the byte on the data bus at that moment. On the Sinclair 48K and 128K models,
the ULA drives the bus while it fetches screen bytes, so the read returns a bitmap or attribute byte. Outside the
fetch window, the bus is undriven and returns `0xFF`. The Amstrad, Timex, and Pentagon profiles always return `0xFF`.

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

## Configuration

<span id="set-rom-paths"></span>

The bus reads the model and the ROM files from the computer config file. To change the ROM files, open
**Edit computer**, select **Spectrum Bus**, and choose a file for each **ROM** row.
[Choose ROM files in the computer editor]({{ site.baseurl }}/zxspectrum/models#choose-rom-files-in-the-computer-editor)
walks through the steps.

| Setting | Default | Description |
| --- | --- | --- |
| `model` | `"ZX_SPECTRUM_48K"` | Spectrum model. Values are `"ZX_SPECTRUM_48K"`, `"ZX_SPECTRUM_16K"`, `"ZX_SPECTRUM_48K_ISSUE_2"`, `"ZX_SPECTRUM_48K_ISSUE_3"`, `"ZX_SPECTRUM_48K_NTSC"`, `"ZX_SPECTRUM_PLUS"`, `"ZX_SPECTRUM_128K"`, `"ZX_SPECTRUM_PLUS_2"`, `"ZX_SPECTRUM_PLUS_2A"`, `"ZX_SPECTRUM_PLUS_2B"`, `"ZX_SPECTRUM_PLUS_3"`, `"TIMEX_TC2048"`, `"PENTAGON_128K"`, `"DIDAKTIK_GAMA_89"`. |
| `rom0FileName` | `""` | ROM 0 (16 KiB). Type is string. |
| `rom1FileName` | `""` | ROM 1 (16 KiB). Type is string. |
| `rom2FileName` | `""` | ROM 2 (16 KiB). Type is string. |
| `rom3FileName` | `""` | ROM 3 (16 KiB). Type is string. |

Relative ROM paths resolve from the directory where you start emuStudio. Each ROM file must contain exactly 16,384
bytes.

{: .warning }
Keep the `model` value of the bundled computer config file. The CPU clock and the RAM size come from other plugins'
settings, so changing `model` alone produces a mismatched computer.

{: .note }
When `model` is `"ZX_SPECTRUM_48K"` and `rom0FileName` is empty, the bus maps the operating memory directly as the
whole 64 KiB address space. Older computer config files that load the ROM as a memory image keep working this way.
