---
layout: default
title: CPU "z80-cpu"
nav_order: 4
parent: ZX Spectrum 48K
permalink: /zxspectrum48k/z80-cpu
---

{% include analytics.html category="ZXSpectrum48K" %}

# Zilog Z80 CPU emulator

Follow [Z80 test suites]({{ site.baseurl }}/zxspectrum48k/software#z80-test-suites) in **Software and examples**
to run CPU tests on the ZX Spectrum 48K. See the [Z80 CPU]({{ site.baseurl }}/altair8800/z80-cpu) documentation in "Altair 8800" computer for CPU behavior, debugger controls, and settings.

## Clock and bus timing

The bundled Spectrum configuration sets `frequency_khz` to `3500` (3.5 MHz). At each frame boundary the ULA
requests an interrupt through the [Spectrum bus]({{ site.baseurl }}/zxspectrum48k/zxspectrum-bus), which holds
`/INT` low for 32 T-states.

The bus adds delays for [memory contention]({{ site.baseurl }}/zxspectrum48k/zxspectrum-bus#memory-contention)
and [I/O contention]({{ site.baseurl }}/zxspectrum48k/zxspectrum-bus#io-port-contention). It uses the full
16-bit I/O address to [route accesses to Spectrum devices]({{ site.baseurl }}/zxspectrum48k/zxspectrum-bus#io-port-dispatch).
