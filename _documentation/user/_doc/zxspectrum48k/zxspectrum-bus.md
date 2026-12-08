---
layout: default
title: Device "zxspectrum-bus"
nav_order: 8
parent: ZX Spectrum 48K
permalink: /zxspectrum48k/zxspectrum-bus
---

{% include analytics.html category="ZXSpectrum48K" %}

# ZX Spectrum Bus

The Spectrum bus applies the virtual computer's memory layout and timing. The examples on this page show the
PAL 48K models. Choose a bundled virtual computer to use the timing and peripherals of another model.
[Models and ROM setup]({{ site.baseurl }}/zxspectrum48k/models)

![Original ZX Spectrum printed circuit board]({{ site.baseurl }}/assets/zxspectrum48k/spectrum-motherboard.jpg)

[Photo by Bill Bertram](https://commons.wikimedia.org/wiki/File:PCB_Spectrum.jpg), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/).

## Original manuals

- [Sinclair ZX Spectrum BASIC Programming manual](https://www.worldofspectrum.net/ZXBasicManual/index.html)
- [Sinclair and Amstrad user guides and service manuals](https://worldofspectrum.org/faq/resources/documents.htm)
- [ZX Spectrum model, bus, timing, and peripheral reference](https://sinclair.wiki.zxnet.co.uk/wiki/ZX_Spectrum)

## Memory contention

On the 48K ZX Spectrum, memory addresses `0x4000`–`0x7FFF` are shared between the CPU and the ULA. The ULA periodically
reads from this region to refresh the display, and during those reads the CPU must wait. This wait is called
*contention*.

Contention follows the pattern **6, 5, 4, 3, 2, 1, 0, 0** repeating across each screen line. The pattern starts at
T-state 14335 after the frame interrupt. Each screen line takes 224 T-states, of which 128 are contended (16 repetitions
of the 8-cycle pattern) and 96 are non-contended (border/retrace).

The contention window covers all 192 visible screen lines. Outside this window (top border, bottom border, and vertical
retrace) there is no contention.

{:.code-example}
```
Cycle #    Delay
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

## I/O port dispatch

The bus passes the full 16-bit I/O address to its devices. The ULA handles even addresses. The AY responds
according to its [configured port addresses and mask]({{ site.baseurl }}/zxspectrum48k/audio-ay3_8910-chip#configure-ay-ports).

When both devices respond, the bus delivers writes to both and combines reads with bitwise AND. For example,
`0xC000` matches both the ULA and the default Sinclair AY register-select/read port. If both respond with
`0xBF` and `0xE5` respectively, the CPU reads `0xA5`.

## I/O port contention

I/O accesses are also subject to contention. The contention pattern depends on two factors:

1. Whether the **high byte** of the port address falls in the contended range (`0x40`–`0x7F`)
2. Whether **bit 0** of the port address is set or reset

|---
| High byte in `0x40`–`0x7F`? | Low bit | Contention pattern
|-|-|-
| No  | Reset (ULA port) | N:1, C:3
| No  | Set              | N:4
| Yes | Reset            | C:1, C:3
| Yes | Set              | C:1, C:1, C:1, C:1
|---

Where `N` means no contention applied, and `C` means the standard memory contention delay is applied at the current
T-state.

## Floating bus

When the CPU reads from an I/O address that no device claims, the ZX Spectrum returns whatever value the ULA
happens to be driving on the data bus at that moment. During active ULA screen fetches, this is either a screen byte
or an attribute byte. Outside the fetch window, the bus is undriven and returns `0xFF`.

The floating bus follows the ULA's fetch pattern within each 8 T-state group:

|---
| Phase (within 8-cycle group) | Value returned
|-|-
| 0 | Screen byte (column N)
| 1 | Attribute byte (column N)
| 2 | Screen byte (column N+1)
| 3 | Attribute byte (column N+1)
| 4–7 | `0xFF` (no ULA fetch)
|---

## Frame timing

The ZX Spectrum 48K produces exactly 312 lines per frame, each taking 224 T-states:

|---
| Section | Lines | T-states
|-|-|-
| Upper border + vertical retrace | 64 | 14,336
| Visible display | 192 | 43,008
| Lower border + vertical retrace | 56 | 12,544
| **Total frame** | **312** | **69,888**
|---

The PAL 48K models run the Z80 at 3.5 MHz for approximately **50.08 frames per second**.

## Interrupts

At the start of each frame (every 69,888 T-states), the ULA generates a maskable interrupt (INT). The interrupt signal
is held low for **32 T-states**, which is a level-triggered interrupt. The Z80 CPU will respond to the interrupt as
long as interrupts are enabled (`EI`).

On a 48K Spectrum, the ULA does not place an IM 2 vector on the bus during the interrupt acknowledge cycle. The
floating bus value at frame boundary is `0xFF`, so IM 2 handlers typically see vector `0xFF`.

## Configuration

<span id="set-rom-paths"></span>

In **Edit computer**, select **ZX Spectrum Bus**, then choose the file for each **ROM** row. The computer's TOML
file stores the paths as `rom0FileName` through `rom3FileName` in the `zxspectrum-bus` device settings. Keep the
bundled `model` value for the virtual computer you selected.

| Setting | Default | Description |
| --- | --- | --- |
| `model` | `"ZX_SPECTRUM_48K"` | Spectrum model. Values are `"ZX_SPECTRUM_48K"`, `"ZX_SPECTRUM_16K"`, `"ZX_SPECTRUM_48K_ISSUE_2"`, `"ZX_SPECTRUM_48K_ISSUE_3"`, `"ZX_SPECTRUM_48K_NTSC"`, `"ZX_SPECTRUM_PLUS"`, `"ZX_SPECTRUM_128K"`, `"ZX_SPECTRUM_PLUS_2"`, `"ZX_SPECTRUM_PLUS_2A"`, `"ZX_SPECTRUM_PLUS_2B"`, `"ZX_SPECTRUM_PLUS_3"`, `"TIMEX_TC2048"`, `"PENTAGON_128K"`, `"DIDAKTIK_GAMA_89"`. |
| `rom0FileName` | `""` | ROM 0 (16 KiB). Type is string. |
| `rom1FileName` | `""` | ROM 1 (16 KiB). Type is string. |
| `rom2FileName` | `""` | ROM 2 (16 KiB). Type is string. |
| `rom3FileName` | `""` | ROM 3 (16 KiB). Type is string. |
