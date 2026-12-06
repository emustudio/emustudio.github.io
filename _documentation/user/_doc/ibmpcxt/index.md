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
what you need before the first boot, describes the preset hardware, and points to the guides for each task.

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

## Review the preset hardware

The emuStudio preset models an IBM PC/XT (5160) equipped with a CGA color display.

- **CPU:** [Intel 8088]({{ site.baseurl }}/ibmpcxt/i8086-cpu) at 4.773 MHz
- **Coprocessor:** [Intel 8087]({{ site.baseurl }}/ibmpcxt/i8087-coprocessor), always enabled
- **Memory:** 640 KiB of conventional RAM
- **Motherboard:** [System BIOS and XT keyboard]({{ site.baseurl }}/ibmpcxt/ibm-xt-board)
- **Display:** [CGA adapter]({{ site.baseurl }}/ibmpcxt/pc-video) with an IBM 5153 color monitor
- **Floppy drives:** [Four drives, A: to D:]({{ site.baseurl }}/ibmpcxt/pc-floppy), each set to 360 KiB by default
- **Fixed disk:** [IBM Xebec adapter]({{ site.baseurl }}/ibmpcxt/pc-disk), enabled by its option ROM. Booting also requires a bootable disk image.
- **Sound:** [PC Speaker]({{ site.baseurl }}/ibmpcxt/pc-speaker)
- **Controllers:** [Intel 8259A PIC]({{ site.baseurl }}/ibmpcxt/pc-pic), [Intel 8253 PIT]({{ site.baseurl }}/ibmpcxt/pc-pit),
  and [Intel 8237A DMA]({{ site.baseurl }}/ibmpcxt/pc-dma)

You can adjust this setup in two ways. For a monochrome display,
[switch the adapter to MDA]({{ site.baseurl }}/ibmpcxt/pc-video#switch-the-adapter-to-mda), which uses an
IBM 5151 monitor. For persistent storage,
[install PC DOS on a fixed disk]({{ site.baseurl }}/ibmpcxt/software#install-pc-dos-on-a-fixed-disk).

## Find the right guide

Each guide covers one part of the virtual computer:

- [Software and examples]({{ site.baseurl }}/ibmpcxt/software): boot and install PC DOS, or run the bundled assembly programs.
- [Automation]({{ site.baseurl }}/ibmpcxt/automation): run without the GUI, script keystrokes, and capture the screen.
- [Assembler "as-8086"]({{ site.baseurl }}/ibmpcxt/as-8086): write and run assembly programs or build a boot sector.
