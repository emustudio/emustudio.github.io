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

![IBM PC/XT 5160 system unit, display, and keyboard]({{ site.baseurl }}/assets/ibmpcxt/ibm-pc-xt-5160.jpg)

[Photo by phreakindee](https://commons.wikimedia.org/wiki/File:IBM_PC_XT_5160.jpg), [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).

The monitor recreates the IBM 5153 and uses VileR's IBM CGA font from
[The Ultimate Oldschool PC Font Pack](https://int10h.org/oldschool-pc-fonts/).


<span id="supported-hardware"></span>

## Supported in emuStudio

![Open Computer schema for IBM PC/XT (5160)]({{ site.baseurl }}/assets/computer-schemas/IBMPCXT5160.png)

The [emuStudio preset diagram]({{ site.baseurl }}/assets/computer-schemas/IBMPCXT5160.png) shows how the bundled plugins connect.

| Item | Notes |
| --- | --- |
| [`as-8086`]({{ site.baseurl }}/ibmpcxt/as-8086) | Assembles 8086-family programs and boot sectors. |
| [`i8086-cpu`]({{ site.baseurl }}/ibmpcxt/i8086-cpu) | Runs as an Intel 8088 at 4.773 MHz. |
| [`byte-mem`]({{ site.baseurl }}/altair8800/byte-mem) | Holds the machine’s byte-addressable RAM and any configured image data. |
| [`pc-pic`]({{ site.baseurl }}/ibmpcxt/pc-pic) | Programmable interrupt controller for 808x and ISA computers. |
| [`pc-pit`]({{ site.baseurl }}/ibmpcxt/pc-pit) | Three-channel programmable interval timer. |
| [`pc-dma`]({{ site.baseurl }}/ibmpcxt/pc-dma) | Four-channel 8-bit DMA controller with external page registers. |
| [`pc-floppy`]({{ site.baseurl }}/ibmpcxt/pc-floppy) | Provides the NEC µPD765 diskette controller and up to four drives. |
| [`pc-disk`]({{ site.baseurl }}/ibmpcxt/pc-disk) | Provides the Xebec fixed-disk adapter and up to two drives. |
| [`pc-video`]({{ site.baseurl }}/ibmpcxt/pc-video) | Emulates CGA or MDA. The preset uses CGA. |
| [`pc-speaker`]({{ site.baseurl }}/ibmpcxt/pc-speaker) | Renders the PC speaker input as PCM audio. |
| [`ibm-xt-board`]({{ site.baseurl }}/ibmpcxt/ibm-xt-board) | Provides the XT motherboard, system BIOS mapping, keyboard interface, and 640 KiB of conventional RAM. |
| [`i8087-coprocessor`]({{ site.baseurl }}/ibmpcxt/i8087-coprocessor) | The optional Intel 8087 is disabled in this preset. |
| [`pc-parallel`]({{ site.baseurl }}/ibmpcxt/pc-parallel) | Provides printer ports at 3BCh, 378h, and 278h. |
| [`pc-serial`]({{ site.baseurl }}/ibmpcxt/pc-serial) | Two instances provide COM1 and COM2. Each supports terminal, raw files, and loopback modes. |
| [`vt100-terminal`]({{ site.baseurl }}/brainduck/terminal) | Two terminals connect to COM1 and COM2. |

See the [software guide]({{ site.baseurl }}/ibmpcxt/software) for DOS, the [automation guide]({{ site.baseurl }}/ibmpcxt/automation) for headless runs, and the [video guide]({{ site.baseurl }}/ibmpcxt/pc-video#switch-the-adapter-to-mda) for switching to MDA.

## Prepare to boot

To open the virtual computer, choose **IBM PC/XT (5160)** in the
[computer chooser]({{ site.baseurl }}/application/opening-computer).

{: .note }
> emuStudio does not ship a BIOS or DOS. Supply your own system BIOS ROM and a bootable PC DOS diskette image.
> [Get the BIOS and system diskette]({{ site.baseurl }}/ibmpcxt/software#get-the-bios-and-system-diskette)
> lists files that work.

## Hardware wiring

[![IBM 5160 wiring showing the shared system buses, 8255A, keyboard, speaker, expansion cards, and external devices]({{ site.baseurl }}/assets/ibmpcxt/ibm-xt-board-bus.svg)]({{ site.baseurl }}/assets/ibmpcxt/ibm-xt-board-bus.svg)

The expansion cards share the 8-bit I/O channel. The VT100s show how external terminals can connect to COM1 and COM2.

## Original manuals

- [IBM 5160 Guide to Operations and Technical Reference, including adapter documentation and BIOS listings](https://www.pcjs.org/documents/manuals/ibm/#pc-xt-model-5160)
- [IBM operating system and BASIC manuals](https://www.pcjs.org/documents/manuals/ibm/)
- [Intel 8086 family manuals and data sheets](https://www.bitsavers.org/components/intel/8086/)
