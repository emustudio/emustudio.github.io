---
layout: default
title: Memory "byte-mem"
nav_order: 5
parent: ZX Spectrum 48K
permalink: /zxspectrum48k/byte-mem
---

{% include analytics.html category="ZXSpectrum48K" %}

# Operating memory "byte-mem"

The bundled Spectrum virtual computers use byte memory for screen and program RAM. Check the memory map before
setting an assembly origin or loading a program image.

The ZX Spectrum 48K uses the same operating memory plugin as the [MITS Altair8800]({{ site.baseurl }}/altair8800/byte-mem).
Please refer to the [byte-mem documentation]({{ site.baseurl }}/altair8800/byte-mem) for the complete memory reference,
including Open and use the device, memory settings, ROM areas, bank switching, and the computer config file format.

## ZX Spectrum memory map

The ZX Spectrum 48K has a 64 KiB address space with the following layout.

|---
| Address range | Size | Description
|-|-|-
| `0x0000` – `0x3FFF` | 16 KB | ROM (Sinclair BASIC interpreter), supplied in the ZX Spectrum Bus settings.
| `0x4000` – `0x57FF` | 6 KB | Screen bitmap memory (256×192 pixels)
| `0x5800` – `0x5AFF` | 768 bytes | Screen attribute memory (32×24 colour cells)
| `0x5B00` – `0xFFFF` | ~41 KB | Free RAM (used by BASIC, user programs, stack, etc.)
|---

### Choose the ROM

Select **ZX Spectrum Bus** in the computer editor and choose the 48K ROM in **ROM 0 (16 KiB)**. The selected ROM
appears at `0x0000`–`0x3FFF` when the computer starts. Other Spectrum models have their own ROM requirements.
[Models and ROM setup]({{ site.baseurl }}/zxspectrum48k/models)

### Contended memory

Memory addresses `0x4000` – `0x7FFF` are subject to contention by the ULA. This is handled automatically by the
[zxspectrum-bus]({{ site.baseurl }}/zxspectrum48k/zxspectrum-bus) plugin and is transparent to the user.


