---
layout: default
title: CPU "z80-cpu"
nav_order: 6
parent: MITS Altair8800
permalink: /altair8800/z80-cpu
---

{% include analytics.html category="Altair8800" %}

# CPU Zilog Z80

The `z80-cpu` plugin emulates the Zilog Z80, an 8-bit CPU with 16-bit addresses. This page describes its status panel, the
ZEXALL and ZEXDOC tests, and the settings.

Zilog introduced the Z80 in 1976. It runs programs for the Intel 8080 and adds more registers and instructions. Altair
owners used it on a replacement CPU board. In emuStudio, it is the CPU of the
[MITS Altair8800]({{ site.baseurl }}/altair8800/) (Z80) and the [ZX Spectrum]({{ site.baseurl }}/zxspectrum/).

![Early Zilog Z80 microprocessor]({{ site.baseurl }}/assets/altair8800/zilog-z80.jpg)

[Photo by Gennadiy Shvets](https://commons.wikimedia.org/wiki/File:Zilog_Z80.jpg){:target="_blank"}, [CC BY 2.5](https://creativecommons.org/licenses/by/2.5/){:target="_blank"}.

The CPU supports:

- Documented and undocumented instructions. Each extra `DD` or `FD` prefix in a chain adds four T-states before
  the instruction executes.
- Instruction timing in T-states. The connected bus can add delays during memory and I/O accesses.
- Maskable interrupts in modes 0, 1, and 2, and non-maskable interrupts. A device can hold the active-low
  `/INT` line asserted for a specified number of T-states. After `EI`, the CPU finishes the following
  instruction before accepting a maskable interrupt.
- Disassembly, single stepping, breakpoints and shared debugger recording.
- Main and alternate register sets, flags and measured execution frequency in the CPU status panel.

The plugin selects an attached I/O device by the low eight bits of the port address (`00h`–`FFh`) and passes
it the full 16-bit address. Reading a port with no attached device returns `FFh`.

<span id="cpu-status-panel"></span>

## Status panel

The status panel is in the **Emulator** tab, to the right of the debugger. It shows values only when the CPU does not run.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 376px">
  <img src="{{ site.baseurl }}/assets/altair8800/z80-status.png" alt="Z80 status panel with the main registers, special registers, flags, interrupts, and run control">
  <span class="circle" style="left: 62.15%; top: 7.44%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 74.51%; top: 17.64%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 32.49%; top: 32.36%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 15.47%; top: 51.27%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 21.32%; top: 65.01%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 27.7%; top: 74.85%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Tabs**. Switch between the main and the alternate registers. |
| <span class="circle">2</span> | **Registers**. The 8-bit registers and their pairs in hexadecimal. |
| <span class="circle">3</span> | **Special registers**. `PC`, `SP`, `IX`, `IY`, `I`, and `R`. The fields `(SP)` and `(HL)` show the memory at the addresses in `SP` and `HL`. |
| <span class="circle">4</span> | **Flags**. Sign, zero, half carry, parity or overflow, subtract, and carry. |
| <span class="circle">5</span> | **Interrupts**. The flip-flops `IFF1` and `IFF2`, and the interrupt mode `IM`. |
| <span class="circle">6</span> | **Run control**. The state of the CPU, the frequency, and the next instruction. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), the registers are in the
**CPU** section at the right side. Move there with <kbd>Tab</kbd> and scroll with the arrow keys.

<figure class="guide-screenshot" style="--screenshot-width: 399px">
  <img src="{{ site.baseurl }}/assets/altair8800/z80-status-terminal.png" alt="CPU section of the terminal version with the main, alternate, and special registers, flags, interrupts, and state of the Z80">
  <span class="circle" style="left: 26.9%; top: 4.5%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 49.4%; top: 29%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 44.9%; top: 52.8%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 17.8%; top: 69.6%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 29.1%; top: 82.6%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 13.3%; top: 90.1%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Registers**. The 8-bit registers and their pairs in hexadecimal. |
| <span class="circle">2</span> | **Alternate registers**. They follow the main registers, so there are no tabs. |
| <span class="circle">3</span> | **Special registers**. `PC`, `SP`, `IX`, `IY`, `I`, and `R`. The rows `(SP)` and `(HL)` show the memory at the addresses in `SP` and `HL`. |
| <span class="circle">4</span> | **Flags**. Sign, zero, half carry, parity or overflow, subtract, and carry. |
| <span class="circle">5</span> | **Interrupts**. The flip-flops `IFF1` and `IFF2`, and the interrupt mode `IM`. |
| <span class="circle">6</span> | **CPU**. The state of the CPU, the measured frequency, and the next instruction. |

</div>
</div>

### Change the CPU frequency {#change-the-frequency}

You can change the frequency at any time, also when the CPU runs:

1. In **CPU frequency**, type a number with a unit, such as `4 MHz` or `500 kHz`, or type `unlimited`.
2. Press <kbd>Enter</kbd>.

**Runtime frequency** shows the speed that the CPU really has. To keep the frequency for the next time, change it in the
[settings](#configuration).

## Test the CPU {#testing-the-cpu}

ZEXALL and ZEXDOC test the CPU on the Altair. For Spectrum tape tests, see
[Z80 test suites]({{ site.baseurl }}/zxspectrum/software#z80-test-suites) in the ZX Spectrum guide.

### ZEXALL tests

[ZEXALL and ZEXDOC][zexall]{:target="_blank"} run millions of instructions and compare the results with a real Z80. They
differ in the flags that they check:

- **ZEXDOC** checks only the documented flags.
- **ZEXALL** checks all flags, also the undocumented ones.

You can run them under CP/M, which is easier, or without an operating system.

#### Run the tests under CP/M {#under-cpm}

The CP/M disk of the bundled computer contains both tests:

1. Open **MITS Altair8800 (Z80)** and [boot CP/M]({{ site.baseurl }}/altair8800/software#cpm-22).
2. In **CPU frequency**, type `unlimited` and press <kbd>Enter</kbd>. At 4 MHz, a test takes hours.
3. In the terminal, type `ZEXDOC` or `ZEXALL` and press <kbd>Enter</kbd>.

Each line of the output is a group of instructions. It ends with `OK`, or with `ERROR` and two checksums. The last line is
`Tests complete`.

#### Run the tests without CP/M {#standalone-altair-with-serial-console}

The tests need only two functions of CP/M. Both print to the terminal. The following program replaces them. It needs a
terminal connected to `88-sio` with the data port `11h`, as in the bundled computer.

1. Compile this program in the source code editor and click **Load to memory**:

{:.code-example}
```asm
org 0000h
di
halt                    ; stop when the exerciser returns to address 0

org 0005h               ; minimal BDOS entry point
push af
push de
ld a, 2
cp c
jp nz, print_string
ld a, e                 ; BDOS 2: print character in E
out (11h), a
jp bdos_return

print_string:
ld a, 9
cp c
jp nz, bdos_return
next_char:              ; BDOS 9: print '$'-terminated string at DE
ld a, (de)
inc de
cp '$'
jp z, bdos_return
out (11h), a
jp next_char

bdos_return:
pop de
pop af
ret

org 0040h               ; launcher entry point
di
ld sp, 0FF00h           ; stack in writable RAM
jp 0100h
```

2. Download `zexdoc.com` or `zexall.com` from the [ZEXALL repository][zexall]{:target="_blank"}.
3. In the [memory window]({{ site.baseurl }}/altair8800/byte-mem#byte-memory-window), click **Load image**, choose the file,
   and enter the address `0x100`.
4. Click **Jump to address** in the **Emulator** toolbar and enter `0x40`.
5. Open the terminal window and click **Run emulation**.

The terminal shows the same output as under CP/M. After the last test, the CPU halts.

<span id="configuration-file"></span>

## Configuration

To change the frequency permanently, choose **Emulation → Settings...** and select **Zilog Z80 CPU**. The change takes effect when
you open the computer next time.

The CPU has one setting. It is in the `settings` table of the CPU in the computer configuration file:

|---
|Name | Type | Default value | Valid values | Description
|-|:-----|-|-|-
|`frequency_khz` | `float` | `4000` | > 0 | CPU frequency in kHz
|---

For example, the following settings run the CPU at 2.5 MHz:

```toml
[CPU.settings]
frequency_khz = 2500
```

[zexall]: https://github.com/agn453/ZEXALL
