---
layout: default
title: MITS Altair8800
description: "MITS Altair 8800 emulator in emuStudio — emulate an early personal computer with Intel 8080 and Zilog Z80 CPUs, 88-DCDD floppy, ADM-3A and VT100 terminals."
nav_order: 3
has_children: true
has_toc: false
permalink: /altair8800/
---

{% include analytics.html category="Altair8800" %}

# MITS Altair8800

Choose **MITS Altair8800** for the Intel 8080 or **MITS Altair8800 (Z80)** for the Zilog Z80. Both use a serial terminal and disk devices. Start with a short assembly program, then configure the hardware needed by the original software you want to run.

The MITS Altair 8800 was introduced in 1975 with an Intel 8080 CPU, 256 bytes of memory, and no display or keyboard.
Designed by Ed Roberts, it helped make the personal computer accessible to enthusiasts. As Wikipedia states:

> The Altair is widely recognized as the spark that ignited the microcomputer revolution.
>> Wikipedia, Altair 8800

![MITS Altair8800 with LSI ADM-3A terminal and floppy drive]({{ site.baseurl }}/assets/altair8800/altair8800.png)

The Altair became one of the early commercially successful personal computers. MITS sold the machines by mail,
directly from the factory. Enthusiasts developed hardware and software for a computer they could own and use at home,
rather than sharing a mainframe through batch jobs.

In 1975, Paul Allen and Bill Gates wrote Altair BASIC, a version of the BASIC programming language for the machine.
That work led to the founding of Microsoft.

Basic configuration of MITS Altair 8800 was:

|---
| Item | Notes
|-|-
|Processor | Intel 8080 or 8080a
|Speed | 2 MHz
|RAM | from 256 bytes to 64 kB
|ROM | optional; usually EPROM Intel 1702 with 256 bytes (They were used for various bootloaders)
|Storage | optional; paper tapes, cassette tapes or 5.25" or 8" floppy disks (MITS 88-DCDD)
|Extensions | at first 16 slots, later 18 slots
|Bus | famous [S-100][s100]{:target="_blank"}
|Video | none
|I/O | optional; parallel or serial board (MITS 88-SIO)
|Original software| [Altair DOS][ados]{:target="_blank"}, [CP/M][cpm]{:target="_blank"}, [Altair BASIC][basic]{:target="_blank"}
|---

## Supported in emuStudio

### MITS Altair8800

![Computer schema for MITS Altair8800]({{ site.baseurl }}/assets/computer-schemas/MITSAltair8800.png)

The schema shows the compiler, processor, memory, and devices connected in the bundled preset.

| Item | Notes |
| --- | --- |
| [`as-8080`]({{ site.baseurl }}/altair8800/as-8080) | Assembles Intel 8080 source into memory. |
| [`8080-cpu`]({{ site.baseurl }}/altair8800/8080-cpu) | Emulates the Intel 8080, the 8-bit processor used in the Altair 8800. It executes 8080 instructions, handles interrupts and port I/O, and lets you inspect registers and flags, step through code, or adjust the clock speed. |
| [`byte-mem`]({{ site.baseurl }}/altair8800/byte-mem) | Holds the machine’s byte-addressable RAM and any configured image data. |
| [`88-dcdd`]({{ site.baseurl }}/altair8800/88-dcdd) | Emulates the MITS 88-DCDD floppy controller for the Altair 8800. Mount floppy images to boot systems such as Altair DOS or CP/M. The drive window lets you select a drive and inspect its state. |
| [`88-sio`]({{ site.baseurl }}/altair8800/88-sio) | Emulates the MITS 88-SIO serial board between the Altair CPU and a serial terminal. Configure CPU port aliases, character conversions, and interrupt settings to match the guest software. |
| [`adm3a-terminal`]({{ site.baseurl }}/altair8800/adm3a-terminal) | Connects an emulated ADM-3A terminal to the serial interface. |
| [`88-pio`]({{ site.baseurl }}/altair8800/88-pio) | Emulates the MITS 88-PIO parallel latches or the Motorola 6820-based 88-4PIO interface. Attach a parallel peripheral and use the device window to view registers and test handshakes. |
| [`88-ptr-ptp`]({{ site.baseurl }}/altair8800/88-ptr-ptp) | Emulates the Altair paper tape reader and punch. The configurable CPU ports default to 12h and 13h for SIMH compatibility. The reader feeds bytes from a host file to an Altair program. The punch saves bytes written by the program to a host file. |
| [`88-hdsk`]({{ site.baseurl }}/altair8800/88-hdsk) | Provides the configured hard-disk interface. |
| [`altair8800-frontpanel`]({{ site.baseurl }}/altair8800/altair8800-frontpanel) | Enter programs with the address and data switches, control the CPU, and watch the bus lamps. |

### MITS Altair8800 (Z80)

![Computer schema for MITS Altair8800 (Z80)]({{ site.baseurl }}/assets/computer-schemas/MITSAltair8800Z80.png)

The schema shows the compiler, processor, memory, and devices connected in the bundled preset.

| Item | Notes |
| --- | --- |
| [`as-z80`]({{ site.baseurl }}/altair8800/as-z80) | Assembles Z80 source into memory. |
| [`z80-cpu`]({{ site.baseurl }}/altair8800/z80-cpu) | Emulates the Zilog Z80, the 8-bit processor used in the ZX Spectrum and Z80-based Altair configurations. The debugger shows main and alternate registers, flags, and interrupt state. You can adjust the emulated clock speed and step through instructions. |
| [`byte-mem`]({{ site.baseurl }}/altair8800/byte-mem) | Holds the machine’s byte-addressable RAM and any configured image data. |
| [`88-dcdd`]({{ site.baseurl }}/altair8800/88-dcdd) | Emulates the MITS 88-DCDD floppy controller for the Altair 8800. Mount floppy images to boot systems such as Altair DOS or CP/M. The drive window lets you select a drive and inspect its state. |
| [`88-sio`]({{ site.baseurl }}/altair8800/88-sio) | Emulates the MITS 88-SIO serial board between the Altair CPU and a serial terminal. Configure CPU port aliases, character conversions, and interrupt settings to match the guest software. |
| [`adm3a-terminal`]({{ site.baseurl }}/altair8800/adm3a-terminal) | Connects an emulated ADM-3A terminal to the serial interface. |
| [`88-pio`]({{ site.baseurl }}/altair8800/88-pio) | Emulates the MITS 88-PIO parallel latches or the Motorola 6820-based 88-4PIO interface. Attach a parallel peripheral and use the device window to view registers and test handshakes. |
| [`88-ptr-ptp`]({{ site.baseurl }}/altair8800/88-ptr-ptp) | Emulates the Altair paper tape reader and punch. The configurable CPU ports default to 12h and 13h for SIMH compatibility. The reader feeds bytes from a host file to an Altair program. The punch saves bytes written by the program to a host file. |
| [`simh-pseudo`]({{ site.baseurl }}/altair8800/simh-pseudo) | Provides the SIMH host services used by compatible guest software. |
| [`88-hdsk`]({{ site.baseurl }}/altair8800/88-hdsk) | Provides the configured hard-disk interface. |

The [88-MDS minidisk controller]({{ site.baseurl }}/altair8800/88-mds) and [VT100 terminal]({{ site.baseurl }}/altair8800/vt100-terminal) can be added to a custom setup. See [the software guide]({{ site.baseurl }}/altair8800/software) for configurations that need them.

## Original manuals

- [MITS Altair 8800 Operator’s Manual](https://vtda.org/docs/computing/MITS/MITS_Altari8800OperatorsManual_1975.pdf)
- [Altair 8800 assembly, theory of operation, and schematics](https://archive.retro.co.za/mirrors/ccc/www.classiccmp.org/dunfield/altair/altair6.htm)
- [MITS hardware, disk, BASIC, DOS, and CP/M manuals](https://altairclone.com/altair_manuals.htm)
- [SIMH simulator source and hardware references](https://github.com/simh/simh)

[simh]: http://simh.trailing-edge.com/
[s100]: https://en.wikipedia.org/wiki/S-100_bus
[ados]: http://altairclone.com/downloads/manuals/Altair%20DOS%20User's%20Manual.pdf
[cpm]: http://www.classiccmp.org/dunfield/r/cpm22.pdf
[basic]: https://en.wikipedia.org/wiki/Altair_BASIC
