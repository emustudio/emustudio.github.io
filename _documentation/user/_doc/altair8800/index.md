---
layout: default
title: MITS Altair8800
description: "MITS Altair 8800 emulator in emuStudio — emulate an early personal computer with Intel 8080 and Zilog Z80 CPUs, 88-DCDD and 88-MDS floppy disks, ADM-3A and VT100 terminals."
nav_order: 3
has_children: true
has_toc: false
permalink: /altair8800/
---

{% include analytics.html category="Altair8800" %}

# MITS Altair8800

emuStudio emulates the MITS Altair 8800, one of the first personal computers, with an Intel 8080 or a Zilog Z80
processor. This page introduces the original machine, then the two computers bundled with emuStudio and their devices.

The MITS Altair 8800 was introduced in 1975 with an Intel 8080 CPU, 256 bytes of memory, and no display or keyboard.
Designed by Ed Roberts, it helped make the personal computer accessible to enthusiasts. As Wikipedia states:

> The Altair is widely recognized as the spark that ignited the microcomputer revolution.
>> Wikipedia, Altair 8800

![MITS Altair8800 with LSI ADM-3A terminal and floppy drive]({{ site.baseurl }}/assets/altair8800/altair8800.png)

## The original machine

MITS sold the Altair by mail, directly from the factory, as a kit or assembled. Enthusiasts developed hardware and
software for a computer they could own and use at home, instead of sharing a mainframe.

In 1975, Paul Allen and Bill Gates wrote Altair BASIC, a version of the BASIC programming language for the machine.
That work led to the founding of Microsoft.

The original Altair 8800 had these parts:

|---
| Item | Notes
|-|-
|Processor | Intel 8080 or 8080a
|Speed | 2 MHz
|RAM | from 256 bytes to 64 kB
|ROM | optional; usually EPROM Intel 1702 with 256 bytes that holds a boot loader
|Storage | optional; paper tapes, cassette tapes or 5.25" or 8" floppy disks (MITS 88-MDS and 88-DCDD)
|Extensions | at first 16 slots, later 18 slots
|Bus | famous [S-100][s100]{:target="_blank"}
|Video | none
|I/O | optional; parallel or serial board (MITS 88-SIO)
|Original software| [Altair DOS][ados]{:target="_blank"}, [CP/M][cpm]{:target="_blank"}, [Altair BASIC][basic]{:target="_blank"}
|---

## Supported in emuStudio

emuStudio has two Altair computers. They differ in the processor, the memory, and one device each. The tables in this
section list the differences, and [Plugins in both computers](#plugins-in-both-computers) lists the rest.

### MITS Altair8800

![Computer schema for MITS Altair8800]({{ site.baseurl }}/assets/computer-schemas/MITSAltair8800.png){: style="max-width: 552px; width: 100%; height: auto;" }

This computer has the Intel 8080 at 2 MHz, 64 kB of memory, and the front panel. Choose it for original MITS software and
for programs that you enter with the switches.

|---
| Plugin | What it does
|-|-
| [`as-8080`]({{ site.baseurl }}/altair8800/as-8080) | Compiles Intel 8080 assembly source files.
| [`8080-cpu`]({{ site.baseurl }}/altair8800/8080-cpu) | Emulates the Intel 8080. Shows registers and flags, and sets the CPU frequency.
| [`altair8800-frontpanel`]({{ site.baseurl }}/altair8800/altair8800-frontpanel) | Front panel with switches and bus lamps.
|---

### MITS Altair8800 (Z80)

![Computer schema for MITS Altair8800 (Z80)]({{ site.baseurl }}/assets/computer-schemas/MITSAltair8800Z80.png){: style="max-width: 734px; width: 100%; height: auto;" }

This computer has the Zilog Z80 at 4 MHz, memory with 8 banks, and the SIMH pseudo device. Choose it for software made for
the SIMH emulator, such as CP/M 3.

|---
| Plugin | What it does
|-|-
| [`as-z80`]({{ site.baseurl }}/altair8800/as-z80) | Compiles Zilog Z80 assembly source files.
| [`z80-cpu`]({{ site.baseurl }}/altair8800/z80-cpu) | Emulates the Zilog Z80. Shows main and alternate registers, flags, and the interrupt state.
| [`simh-pseudo`]({{ site.baseurl }}/altair8800/simh-pseudo) | SIMH services for programs: memory banks, clock, timers, and access to files.
|---

## Plugins in both computers

Both computers have the same memory plugin and the same disk, serial, parallel, and tape devices:

|---
| Plugin | What it does
|-|-
| [`byte-mem`]({{ site.baseurl }}/altair8800/byte-mem) | Memory with RAM, ROM areas, and banks. Loads images at start.
| [`88-floppy`]({{ site.baseurl }}/altair8800/88-floppy) | 8-inch and 5.25-inch floppy disks. Copies files between CP/M disks and your computer.
| [`88-hdsk`]({{ site.baseurl }}/altair8800/88-hdsk) | Hard disks of the MITS 88-HDSK or of SIMH.
| [`88-sio`]({{ site.baseurl }}/altair8800/88-sio) | Serial board that connects the CPU with a terminal.
| [`adm3a-terminal`]({{ site.baseurl }}/altair8800/adm3a-terminal) | LSI ADM-3A terminal with a screen and a keyboard.
| [`88-pio`]({{ site.baseurl }}/altair8800/88-pio) | Parallel boards 88-PIO and 88-4PIO.
| [`88-ptr-ptp`]({{ site.baseurl }}/altair8800/88-ptr-ptp) | Paper tape reader and punch that use files as tapes.
|---

The [VT100 terminal]({{ site.baseurl }}/altair8800/vt100-terminal) is not in the bundled computers. You can
[connect it]({{ site.baseurl }}/altair8800/vt100-terminal#connect-to-an-altair8800) in the computer editor.

## Start using the computer

Both computers have a CP/M 2.2 disk in drive A and a boot ROM. Continue according to what you want to do:

- To start CP/M, follow [How to run CP/M 2.2]({{ site.baseurl }}/altair8800/software#cpm-22).
- To run other original software, open the [software guide]({{ site.baseurl }}/altair8800/software).
- To write a program, see the assembler for the [Intel 8080]({{ site.baseurl }}/altair8800/as-8080) or the
  [Zilog Z80]({{ site.baseurl }}/altair8800/as-z80).
- To run programs without a window, see [Automation]({{ site.baseurl }}/altair8800/automation).

## Original manuals

- [MITS Altair 8800 Operator’s Manual](https://vtda.org/docs/computing/MITS/MITS_Altari8800OperatorsManual_1975.pdf){:target="_blank"}
- [Altair 8800 assembly, theory of operation, and schematics](https://archive.retro.co.za/mirrors/ccc/www.classiccmp.org/dunfield/altair/altair6.htm){:target="_blank"}
- [MITS hardware, disk, BASIC, DOS, and CP/M manuals](https://altairclone.com/altair_manuals.htm){:target="_blank"}
- [SIMH simulator source and hardware references](https://github.com/simh/simh){:target="_blank"}

[s100]: https://en.wikipedia.org/wiki/S-100_bus
[ados]: http://altairclone.com/downloads/manuals/Altair%20DOS%20User's%20Manual.pdf
[cpm]: http://www.classiccmp.org/dunfield/r/cpm22.pdf
[basic]: https://en.wikipedia.org/wiki/Altair_BASIC
