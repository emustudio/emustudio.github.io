---
layout: default
title: CPU "z80-cpu"
nav_order: 4
parent: ZX Spectrum
permalink: /zxspectrum/z80-cpu
---

{% include analytics.html category="ZXSpectrum" %}

# CPU Zilog Z80

The `z80-cpu` plugin emulates the Zilog Z80, the CPU of every Spectrum model. The computer sets its clock, and the
[ZX Spectrum bus]({{ site.baseurl }}/zxspectrum/zxspectrum-bus) adds the interrupts and the delays of the model. This page describes the status
panel, the clock of each model, and the settings.

![Early Zilog Z80 microprocessor]({{ site.baseurl }}/assets/altair8800/zilog-z80.jpg)

[Photo by Gennadiy Shvets](https://commons.wikimedia.org/wiki/File:Zilog_Z80.jpg), [CC BY 2.5](https://creativecommons.org/licenses/by/2.5/).

The CPU:

- Executes documented and undocumented Z80 instructions with T-state timing.
- Accepts the frame interrupt of the Spectrum in interrupt modes 0, 1, and 2.
- Waits for the delays that the bus adds to memory and I/O accesses.
- Supports single stepping, breakpoints, and debugger recording.

The [Altair Z80 CPU page]({{ site.baseurl }}/altair8800/z80-cpu) describes instructions, interrupts, and the ZEXALL
tests in more detail.

## Status panel

The status panel shows the registers and sets the CPU frequency. It is in the **Emulator** tab, to the right of the
[debugger]({{ site.baseurl }}/application/main-window#run-and-inspect-the-computer). The registers have values only when
the CPU does not run.

![CPU status panel of the Z80 paused in the Spectrum ROM, with the registers, flags, interrupts, and run control]({{ site.baseurl }}/assets/zxspectrum/z80-status.png){: style="max-width: 370px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Tabs**. Switch between the main and the alternate registers. |
| <span class="circle">2</span> | **Registers**. The 8-bit registers and their pairs in hexadecimal. |
| <span class="circle">3</span> | **Special registers**. `PC`, `SP`, `IX`, `IY`, `I`, and `R`. The fields `(SP)` and `(HL)` show the memory at the addresses in `SP` and `HL`. |
| <span class="circle">4</span> | **Flags**. Sign, zero, half carry, parity or overflow, subtract, and carry. |
| <span class="circle">5</span> | **Interrupts**. The flip-flops `IFF1` and `IFF2`, and the interrupt mode `IM`. |
| <span class="circle">6</span> | **Run control**. The state of the CPU, the frequency, and the next instruction. |

### Speed up the computer

A higher frequency shortens the loading of tapes and long tests. You can change it at any time, also when the CPU runs:

1. In **CPU frequency**, type `unlimited` and press <kbd>Enter</kbd>. The computer runs as fast as your machine allows,
   and **Runtime frequency** shows the speed.
2. When the tape stops, type the frequency of the model, for example `3.5 MHz`, and press <kbd>Enter</kbd>. Games and
   music run at the right speed again.

{: .warning }
emuStudio saves the frequency to the computer configuration file. If you do not set it back, the computer starts at the
changed speed next time.

## Clock and bus timing

Each bundled computer sets the CPU clock of its model. At the start of each frame, the ULA requests an interrupt
through the [ZX Spectrum bus]({{ site.baseurl }}/zxspectrum/zxspectrum-bus#interrupts) and holds it for a fixed number
of T-states:

| Virtual computer | CPU clock (kHz) | Interrupt pulse (T-states) |
| --- | ---: | ---: |
| Sinclair 16K, 48K Issue 2 and 3, ZX Spectrum+, ZX Spectrum 48K + AY, Didaktik Gama ’89 | 3500 | 32 |
| Timex TC2048 | 3500 | 32 |
| Sinclair ZX Spectrum 48K NTSC | 3528 | 32 |
| Sinclair ZX Spectrum 128K, Amstrad ZX Spectrum +2 | 3546.9 | 36 |
| Amstrad ZX Spectrum +2A, +2B, +3 | 3546.9 | 32 |
| Pentagon 128K (1991) | 3584 | 36 |

The bus also delays the CPU during [memory contention]({{ site.baseurl }}/zxspectrum/zxspectrum-bus#memory-contention)
and [I/O contention]({{ site.baseurl }}/zxspectrum/zxspectrum-bus#io-port-contention), and it
[routes each port access]({{ site.baseurl }}/zxspectrum/zxspectrum-bus#io-port-dispatch) to the Spectrum devices.
[Frame timing]({{ site.baseurl }}/zxspectrum/zxspectrum-bus#frame-timing) lists the frame length of each model.

{: .warning }
Spectrum software counts T-states, not seconds. A different clock changes the frame rate and the speed of games and
music.

{: .note }
`HALT` waits for the next interrupt. If interrupts are disabled, no interrupt can end it, so the CPU stops with the state
**stopped**.

## Test the CPU

The tape-based [Z80 test suites]({{ site.baseurl }}/zxspectrum/software#z80-test-suites) check instruction results,
flags, and timing on the virtual Spectrum. Run them after you change the CPU clock or the model.

## Configuration

To change the frequency, choose **Emulation → Settings...** and select **Zilog Z80 CPU**. The change takes effect when you
open the computer next time.

![Settings of the Zilog Z80 CPU with the CPU frequency]({{ site.baseurl }}/assets/zxspectrum/z80-settings.png){: style="max-width: 764px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **Zilog Z80 CPU** under **CPU**. |
| <span class="circle">2</span> | **CPU frequency (kHz)**. Keep the value of the model from [Clock and bus timing](#clock-and-bus-timing). |
| <span class="circle">3</span> | **Save**. Save the settings to the computer configuration file. |

### Configuration file

The same setting is in the `settings` table of the CPU in the computer configuration file:

|---
|Name | Default value | Valid values | Description
|-|-|-|-
|`frequency_khz` | `4000` | > 0 | CPU frequency in kHz
|---

For example, the bundled 48K computers have these settings:

```toml
[CPU.settings]
frequency_khz = 3500
```
