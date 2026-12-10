---
layout: default
title: CPU "z80-cpu"
nav_order: 4
parent: ZX Spectrum 48K
permalink: /zxspectrum48k/z80-cpu
---

{% include analytics.html category="ZXSpectrum48K" %}

# CPU Zilog Z80

The Spectrum uses the shared [Z80 CPU]({{ site.baseurl }}/altair8800/z80-cpu). The selected Spectrum model supplies the clock speed and bus timing.

![Early Zilog Z80 microprocessor]({{ site.baseurl }}/assets/altair8800/zilog-z80.jpg)

[Photo by Gennadiy Shvets](https://commons.wikimedia.org/wiki/File:Zilog_Z80.jpg), [CC BY 2.5](https://creativecommons.org/licenses/by/2.5/).

- Executes documented and undocumented Z80 instructions.
- Supports the Spectrum’s maskable interrupts and applies contention delays supplied by the bus.
- Supports instruction stepping, breakpoints, and recording.

## Status panel

The shared Z80 panel uses the same controls on the Spectrum. The target clock depends on the selected model.

<figure class="guide-screenshot" style="--screenshot-width: 380px">
  <img src="{{ site.baseurl }}/assets/altair8800/z80-status.png" alt="Z80 status panel showing the main register set">
  <span class="circle" style="left: 29%; top: 6%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 91%; top: 22%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 91%; top: 43%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 91%; top: 63%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 91%; top: 86%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Set 1 and Set 2**. Switch between the main and alternate registers. |
| <span class="circle">2</span> | **Registers**. Read the 8-bit registers and register pairs in hexadecimal. |
| <span class="circle">3</span> | **Flags**. Inspect the individual bits in the selected flags register. |
| <span class="circle">4</span> | **Special registers**. Read `PC`, `SP`, `IX`, `IY`, `I`, and `R`. |
| <span class="circle">5</span> | **Run control**. Pause before changing the target CPU frequency in kHz. Read the measured rate below it. |

## Clock and bus timing

At each frame boundary, the ULA requests an interrupt through the
[Spectrum bus]({{ site.baseurl }}/zxspectrum48k/zxspectrum-bus). The CPU clock and the time that `/INT` stays low
depend on the selected virtual computer.

| Virtual computer | CPU clock (kHz) | Interrupt pulse (T-states) |
| --- | ---: | ---: |
| Sinclair PAL 16K and 48K models, ZX Spectrum+, Timex TC2048, Didaktik Gama ’89 | 3500 | 32 |
| Sinclair ZX Spectrum 48K NTSC | 3528 | 32 |
| Sinclair ZX Spectrum 128K, Amstrad ZX Spectrum +2 | 3547 | 36 |
| Amstrad ZX Spectrum +2A, +2B, +3 | 3547 | 32 |
| Pentagon 128K (1991) | 3584 | 36 |

The bus adds delays for [memory contention]({{ site.baseurl }}/zxspectrum48k/zxspectrum-bus#memory-contention)
and [I/O contention]({{ site.baseurl }}/zxspectrum48k/zxspectrum-bus#io-port-contention). It uses the full
16-bit I/O address to [route accesses to Spectrum devices]({{ site.baseurl }}/zxspectrum48k/zxspectrum-bus#io-port-dispatch).

See [Z80 test suites]({{ site.baseurl }}/zxspectrum48k/software#z80-test-suites) for tape-based CPU tests.

## Configuration

Set `[CPU.settings]` in the computer config file. The **ZX Spectrum 48K + AY** preset uses the configured CPU clock
and ships with `frequency_khz = 3500`. The other bundled Spectrum presets set their model’s clock when they open.

| Setting | Default | Description |
| --- | --- | --- |
| `frequency_khz` | `4000` | CPU frequency (kHz). Type is integer. |
