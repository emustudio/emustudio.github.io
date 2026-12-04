---
layout: default
title: CPU "z80-cpu"
nav_order: 6
parent: MITS Altair8800
permalink: /altair8800/z80-cpu
---

{% include analytics.html category="Altair8800" %}

# Zilog Z80 CPU emulator

Use the Z80 status panel to inspect main and alternate registers, flags, interrupts, and execution state. Set the clock in the computer configuration and read the recording for earlier instructions.

The `z80-cpu` plugin emulates an 8-bit Zilog Z80 with a 16-bit address space (64 KiB). Its features include:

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

NOTE: This CPU plugin is shared across multiple virtual computers, for example in 
[MITS Altair8800]({{ site.baseurl }}/altair8800/) and
[ZX Spectrum 48K]({{ site.baseurl }}/zxspectrum48k/).
{: .info}

## CPU status panel

The **Set 1** and **Set 2** tabs show the main and alternate registers and flags. The panel also displays
`PC`, `SP`, `IX`, `IY`, `I`, `R` and the current run state.

- **CPU Frequency** sets the target clock in kHz. Pause or stop emulation before changing it.
  The change lasts for the current session; edit `frequency_khz` to make it persistent.
- **Runtime frequency** shows the measured execution rate.

## Configuration file

These settings belong in the CPU's `[CPU.settings]` section of the computer TOML file. If its `[CPU]` section
contains `settings = { }`, remove that inline table before adding `[CPU.settings]`.

|---
| Name | Default value | Valid values | Description
|-|-|-|-
| `frequency_khz` | `4000` | Positive integer | Target CPU clock in kHz.
|---

## Recording executed instructions

Open **Emulator → Recording** to capture recent instructions or prepare a recording that writes to a file.
Recorded instructions include their sequence, opcode bytes and disassembly captured before execution, before/after
register values, raw flags, memory accesses and completion status. Z80 register snapshots include
alternate registers. See [Instruction recording]({{ site.baseurl }}/application/debugger-analysis#record-executed-instructions).

## Testing the CPU

Use the ZEXALL and ZEXDOC executables below on the Altair. For Spectrum tape tests, see
[Z80 test suites]({{ site.baseurl }}/zxspectrum48k/software#z80-test-suites) in the ZX Spectrum 48K guide.

### ZEXALL tests

[ZEXALL and ZEXDOC][zexall]{:target="_blank"} are CP/M instruction exercisers. The repository supplies ready-to-run
`zexall.com` and `zexdoc.com` binaries. ZEXDOC checks documented flags; ZEXALL also checks undocumented flags.

#### Under CP/M

1. Boot an Altair **Z80** computer using the [CP/M 2.2 setup]({{ site.baseurl }}/altair8800/software#cpm-22).
2. Copy `zexdoc.com` and `zexall.com` to a writable CP/M disk using
   [Moving host files into CP/M]({{ site.baseurl }}/altair8800/software#moving-host-files-into-cpm).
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

[zexall]: https://github.com/agn453/ZEXALL
