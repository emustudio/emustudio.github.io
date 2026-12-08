---
layout: default
title: IBM PC/XT (5160)
description: "Boot PC DOS on the emulated IBM PC/XT, mount floppy and fixed disk images, and use the CGA or MDA display."
nav_order: 10
has_children: true
permalink: /ibmpcxt/
---

{% include analytics.html category="IBMPCXT" %}

# IBM PC/XT (5160)

The IBM PC/XT (5160) computer emulates IBM's 1983 personal computer, so you can boot and run PC DOS. This page lists
what you need before the first boot, describes the supported hardware, and points to the guides for each task.

![PC DOS 2.00 running in the emuStudio IBM 5153 monitor]({{ site.baseurl }}/assets/ibmpcxt/pc-dos-cga.png){: style="max-width: 720px; width: 100%; height: auto;" }

The monitor recreates the IBM 5153 and uses VileR's IBM CGA font from
[The Ultimate Oldschool PC Font Pack](https://int10h.org/oldschool-pc-fonts/).

## Prepare to boot

To open the virtual computer, choose **IBM PC/XT (5160)** in the
[computer chooser]({{ site.baseurl }}/application/opening-computer).

{: .note }
> emuStudio does not ship a BIOS or DOS. Supply your own system BIOS ROM and a bootable PC DOS diskette image.
> [Get the BIOS and system diskette]({{ site.baseurl }}/ibmpcxt/software#get-the-bios-and-system-diskette)
> lists files that work.

## Supported hardware

The IBM PC/XT preset has the following hardware and configuration options.

- The preset runs the [Intel 8088]({{ site.baseurl }}/ibmpcxt/i8086-cpu) at 4.773 MHz. emuStudio also emulates the Intel 8086.
- The optional [Intel 8087 math coprocessor]({{ site.baseurl }}/ibmpcxt/i8087-coprocessor) is off by default.
  Select **Install Intel 8087** in its device settings and reopen the computer to enable it.
- The [IBM PC/XT motherboard]({{ site.baseurl }}/ibmpcxt/ibm-xt-board) loads the system BIOS ROM and provides
  640 KiB of conventional RAM, an Intel 8255 PPI, and an XT keyboard interface.
- The [CGA display]({{ site.baseurl }}/ibmpcxt/pc-video) uses an IBM 5153 color monitor by default.
  [Switch to MDA]({{ site.baseurl }}/ibmpcxt/pc-video#switch-the-adapter-to-mda) to use an IBM 5151 monochrome monitor.
- The [NEC uPD765 diskette controller]({{ site.baseurl }}/ibmpcxt/pc-floppy) supports four drives, A: through D:.
  Each drive defaults to 360 KiB and also supports 160, 180, and 320 KiB images.
- The [IBM Xebec fixed-disk adapter]({{ site.baseurl }}/ibmpcxt/pc-disk) supports two drives with 5, 10, 15, or 25 MB images.
  Each drive defaults to 10 MB. Booting from fixed disk requires the Xebec option ROM and a bootable image in Drive 0.
- The [PC speaker]({{ site.baseurl }}/ibmpcxt/pc-speaker) plays sound from DOS programs.
- The [Intel 8259A PIC]({{ site.baseurl }}/ibmpcxt/pc-pic), [Intel 8253 PIT]({{ site.baseurl }}/ibmpcxt/pc-pit),
  and [Intel 8237A DMA controller]({{ site.baseurl }}/ibmpcxt/pc-dma) handle interrupts, timing, and direct memory access.
- Two **8250 serial ports**, COM1 and COM2, each connect to a VT100 terminal by default. Both ports also support
  raw file input and output or a local `LOOPBACK` mode.
- Three **parallel printer ports** at `3BCh`, `378h`, and `278h` can capture printer output to files.

For persistent storage, [install PC DOS on a fixed disk]({{ site.baseurl }}/ibmpcxt/software#install-pc-dos-on-a-fixed-disk).

## Find the right guide

Each guide covers one part of the virtual computer:

- [Software and examples]({{ site.baseurl }}/ibmpcxt/software): boot and install PC DOS, or run the bundled assembly programs.
- [Automation]({{ site.baseurl }}/ibmpcxt/automation): run without the GUI, script keystrokes, and capture the screen.
- [Assembler "as-8086"]({{ site.baseurl }}/ibmpcxt/as-8086): write and run assembly programs or build a boot sector.
