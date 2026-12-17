---
layout: default
title: CPU "z80-cpu"
nav_order: 4
parent: ZX Spectrum
permalink: /zxspectrum/z80-cpu
---

{% include analytics.html category="ZXSpectrum" %}

# CPU Zilog Z80

Every Spectrum model runs on the shared Zilog Z80 CPU (`z80-cpu`). The CPU executes the program, the selected model
sets its clock, and the [Spectrum Bus]({{ site.baseurl }}/zxspectrum/zxspectrum-bus) adds the model's interrupt and
contention timing.

![Early Zilog Z80 microprocessor]({{ site.baseurl }}/assets/altair8800/zilog-z80.jpg)

[Photo by Gennadiy Shvets](https://commons.wikimedia.org/wiki/File:Zilog_Z80.jpg), [CC BY 2.5](https://creativecommons.org/licenses/by/2.5/).

- Executes documented and undocumented Z80 instructions with T-state timing.
- Accepts the Spectrum frame interrupt in interrupt modes 0, 1, and 2.
- Waits for the contention delays that the bus adds to memory and I/O accesses.
- Supports single stepping, breakpoints, and debugger recording.

The [Altair Z80 CPU page]({{ site.baseurl }}/altair8800/z80-cpu) describes the instruction set, interrupt handling,
and the ZEXALL tests in more detail.

## Status panel

The status panel shows the registers and controls the clock. It sits in the
[CPU status area]({{ site.baseurl }}/application/main-window#run-and-inspect-the-computer) of the **Emulator** tab, to the right of the debugger.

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

Each bundled computer sets the CPU clock of its model. At the start of each frame, the ULA asserts the interrupt
through the [Spectrum Bus]({{ site.baseurl }}/zxspectrum/zxspectrum-bus#interrupts) and holds it for a fixed number
of T-states:

| Virtual computer | CPU clock (kHz) | Interrupt pulse (T-states) |
| --- | ---: | ---: |
| Sinclair 16K, 48K Issue 2 and 3, ZX Spectrum+, ZX Spectrum 48K + AY, Didaktik Gama ’89 | 3500 | 32 |
| Timex TC2048 | 3500 | 32 |
| Sinclair ZX Spectrum 48K NTSC | 3528 | 32 |
| Sinclair ZX Spectrum 128K, Amstrad ZX Spectrum +2 | 3547 | 36 |
| Amstrad ZX Spectrum +2A, +2B, +3 | 3547 | 32 |
| Pentagon 128K (1991) | 3584 | 36 |

The bus also delays the CPU during [memory contention]({{ site.baseurl }}/zxspectrum/zxspectrum-bus#memory-contention)
and [I/O contention]({{ site.baseurl }}/zxspectrum/zxspectrum-bus#io-port-contention), and it
[routes each port access]({{ site.baseurl }}/zxspectrum/zxspectrum-bus#io-port-dispatch) to the Spectrum devices.
[Frame timing]({{ site.baseurl }}/zxspectrum/zxspectrum-bus#frame-timing) lists the frame length of each model.

{: .warning }
Spectrum software counts T-states, not seconds. A different clock changes the frame rate and the speed of games and
music.

## Test the CPU

The tape-based [Z80 test suites]({{ site.baseurl }}/zxspectrum/software#z80-test-suites) check instruction results,
flags, and timing on the virtual Spectrum. Run them after you change the CPU clock or the model.

## Configuration

Set the clock in the `[CPU.settings]` table of the computer config file. Every bundled Spectrum computer sets
`frequency_khz` to the value in [Clock and bus timing](#clock-and-bus-timing). Without the setting, the CPU runs at
4000 kHz.

| Setting | Default | Description |
| --- | --- | --- |
| `frequency_khz` | `4000` | CPU frequency (kHz). Type is integer. |

```toml
[CPU]
name = "z80-cpu"
type = "CPU"
settings = { frequency_khz = 3500 }
```
