---
layout: default
title: CPU "z80-cpu"
nav_order: 6
parent: MITS Altair8800
permalink: /altair8800/z80-cpu
---

{% include analytics.html category="Altair8800" %}

# CPU Zilog Z80

The `z80-cpu` plugin emulates an 8-bit Zilog Z80 with a 16-bit address space (64 KiB).

![Early Zilog Z80 microprocessor]({{ site.baseurl }}/assets/altair8800/zilog-z80.jpg)

[Photo by Gennadiy Shvets](https://commons.wikimedia.org/wiki/File:Zilog_Z80.jpg), [CC BY 2.5](https://creativecommons.org/licenses/by/2.5/).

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

{: .note }
> This CPU plugin is shared across multiple virtual computers, for example in 
> [MITS Altair8800]({{ site.baseurl }}/altair8800/) and
> [ZX Spectrum 48K]({{ site.baseurl }}/zxspectrum48k/).

<span id="cpu-status-panel"></span>

## Status panel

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

## Testing the CPU

Use the ZEXALL and ZEXDOC executables below on the Altair. For Spectrum tape tests, see
[Z80 test suites]({{ site.baseurl }}/zxspectrum48k/software#z80-test-suites) in the ZX Spectrum 48K guide.

### ZEXALL tests

[ZEXALL and ZEXDOC][zexall]{:target="_blank"} are CP/M instruction exercisers. The repository supplies ready-to-run
`zexall.com` and `zexdoc.com` binaries. ZEXDOC checks documented flags; ZEXALL also checks undocumented flags.

#### Under CP/M

1. Boot an Altair **Z80** computer using the [CP/M 2.2 setup]({{ site.baseurl }}/altair8800/software#cpm-22).
2. Copy `zexdoc.com` and `zexall.com` to a writable CP/M disk using
   [Moving host files into CP/M]({{ site.baseurl }}/altair8800/88-dcdd#example-files-readingwriting).
3. At the CP/M prompt, select that drive and run `ZEXDOC` or `ZEXALL`.
4. Read the results in the terminal. These exhaustive tests can take a long time.

#### Standalone Altair with serial console

Use `as-z80`, `z80-cpu`, 64 KiB of writable memory and `88-sio` connected to a terminal.
The SIO data port must include `11h`. This launcher provides only the CP/M output calls needed by the exercisers.

1. Stop emulation and compile the following support code in the source editor:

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

2. In the memory window, load `zexdoc.com` as a raw binary at `0100h`. Keep the support code at `0000h`–`0046h`.
3. Set the program address to **`0040h`**, open the terminal and run emulation.
4. Repeat with `zexall.com` for undocumented-flag checks.

The standalone launcher writes directly to Altair port `11h`. Use the CP/M route for a complete operating-system
environment.

<span id="configuration-file"></span>

## Configuration

Set `[CPU.settings]` in the computer configuration.

| Setting | Default | Description |
| --- | --- | --- |
| `frequency_khz` | `4000` | CPU frequency (kHz). Type is integer. |

[zexall]: https://github.com/agn453/ZEXALL
