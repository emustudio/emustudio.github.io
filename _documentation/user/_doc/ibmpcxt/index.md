---
layout: default
title: IBM PC/XT (5160)
description: "Boot PC DOS on the emulated IBM PC/XT, mount diskette and fixed disk images, and use the CGA or MDA display."
nav_order: 10
has_children: true
has_toc: false
permalink: /ibmpcxt/
---

{% include analytics.html category="IBMPCXT" %}

# IBM PC/XT (5160)

The IBM PC/XT (5160) preset emulates IBM's 1983 personal computer: an Intel 8088 at 4.77 MHz, 640 KiB of RAM, a
color display, four diskette drives, and a 10 MB fixed disk. It boots a real PC BIOS and PC DOS from image files.
This page shows the hardware in the preset, walks through the first boot, and links to the guide for each device.

![IBM PC/XT 5160 system unit, display, and keyboard]({{ site.baseurl }}/assets/ibmpcxt/ibm-pc-xt-5160.jpg)

[Photo by phreakindee](https://commons.wikimedia.org/wiki/File:IBM_PC_XT_5160.jpg){:target="_blank"}, [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/){:target="_blank"}.

<span id="supported-hardware"></span>

## Supported in emuStudio

![Open Computer schema for IBM PC/XT (5160)]({{ site.baseurl }}/assets/computer-schemas/IBMPCXT5160.png)

The schema shows the plugins in the **IBM PC/XT (5160)** preset. The table lists what each plugin does in this
preset and the I/O ports, interrupt lines (IRQ), and DMA channels it uses. The values follow IBM's standard assignments for the 5160.

| Plugin | Role in the preset | Ports, IRQ, DMA, memory |
| --- | --- | --- |
| [`as-8086`]({{ site.baseurl }}/ibmpcxt/as-8086) | Assembles 8086/8088 programs into Intel HEX and loads them into memory. | – |
| [`8086-cpu`]({{ site.baseurl }}/ibmpcxt/8086-cpu) | Intel 8088 at 4,773 kHz. You can switch the model to 8086. | Starts at `FFFF0h` |
| [`byte-mem`]({{ site.baseurl }}/altair8800/byte-mem) | Provides the 1 MiB address space. | `00000h`–`FFFFFh` |
| [`ibm-xt-board`]({{ site.baseurl }}/ibmpcxt/ibm-xt-board) | Motherboard: 8255A, keyboard, SW1 switches, 640 KiB RAM, system BIOS ROM, NMI mask. | `60h`–`63h`, `A0h`, IRQ 1 |
| [`pc-pic`]({{ site.baseurl }}/ibmpcxt/pc-pic) | 8259A interrupt controller. Maps IRQ 0–7 to `INT 08h`–`0Fh`. | `20h`–`21h` |
| [`pc-pit`]({{ site.baseurl }}/ibmpcxt/pc-pit) | 8253 timer clocked at 1,193,250 Hz: system tick, RAM refresh, speaker tone. | `40h`–`43h`, IRQ 0 |
| [`pc-dma`]({{ site.baseurl }}/ibmpcxt/pc-dma) | 8237A DMA controller with page registers. | `00h`–`0Fh`, `81h`–`83h`, `87h` |
| [`pc-floppy`]({{ site.baseurl }}/ibmpcxt/pc-floppy) | NEC µPD765 diskette controller with drives A:–D:. | `3F0h`–`3F7h`, IRQ 6, DMA 2 |
| [`pc-disk`]({{ site.baseurl }}/ibmpcxt/pc-disk) | Xebec fixed disk adapter with two drives. | `320h`–`323h`, IRQ 5, DMA 3, ROM at `C8000h` |
| [`pc-video`]({{ site.baseurl }}/ibmpcxt/pc-video) | CGA adapter with an IBM 5153 monitor. Switchable to MDA with an IBM 5151. | CGA: `3D0h`–`3DFh`, `B8000h` |
| [`pc-speaker`]({{ site.baseurl }}/ibmpcxt/pc-speaker) | Plays the speaker signal on the host sound card. | Driven by `61h` and timer channel 2 |
| [`i8087-coprocessor`]({{ site.baseurl }}/ibmpcxt/i8087-coprocessor) | Intel 8087 floating-point unit. | NMI |
| [`pc-parallel`]({{ site.baseurl }}/ibmpcxt/pc-parallel) | Three printer ports that capture printed bytes. | `3BCh`, `378h`, `278h`, IRQ 7 |
| [`pc-serial`]({{ site.baseurl }}/ibmpcxt/pc-serial) | Two 8250 serial port chips: COM1 and COM2. | COM1 `3F8h` IRQ 4, COM2 `2F8h` IRQ 3 |
| [`vt100-terminal`]({{ site.baseurl }}/brainduck/terminal) | Two terminals, **COM1 Terminal** and **COM2 Terminal**, attached to the serial ports. | – |

{: .note }
> emuStudio does not ship a BIOS or DOS. Supply a system BIOS ROM and a bootable PC DOS diskette image.
> [Get the BIOS and system diskette]({{ site.baseurl }}/ibmpcxt/software#get-the-bios-and-system-diskette) lists
> files that work, such as GLaBIOS 0.4.2 and the PC DOS 2.00 system diskette.

## Boot PC DOS for the first time

The first boot takes three steps: point the motherboard at a BIOS ROM, insert a DOS diskette into drive A:, and run
the computer. The [PC DOS 2.00 recipe]({{ site.baseurl }}/ibmpcxt/software#boot-pc-dos-from-floppy) gives each click
in detail.

1. Choose **IBM PC/XT (5160)** in the [computer chooser]({{ site.baseurl }}/application/opening-computer).
   The main window opens on the **Emulator** tab.
1. In **Peripheral devices**, select **PC/XT Board**, choose **Show settings...**, browse to the BIOS ROM under
   **BIOS ROM**, and click **Save**. See [motherboard configuration]({{ site.baseurl }}/ibmpcxt/ibm-xt-board#configuration).
1. Select **PC Floppy**, choose **Show settings...**, select drive **A:**, browse to the DOS system diskette image,
   and click **Save**. See [the diskette guide]({{ site.baseurl }}/ibmpcxt/pc-floppy).
1. Select **PC Display** and choose **Show device...**. The CGA monitor opens.
1. Click **Run** in the execution toolbar.
   The BIOS tests the hardware and prints the POST summary shown in the next section.
1. Click the monitor to give it keyboard focus. Press **Enter** at the date prompt and again at the time prompt.
   DOS shows the `A>` prompt.
1. Type `ver` and press **Enter**. DOS answers `IBM Personal Computer DOS Version 2.00`.

<figure class="guide-screenshot" style="--screenshot-width: 680px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-dos-cga.png" alt="CGA monitor showing the PC DOS 2.00 banner, the VER command, and a DIR /W listing of 23 files with 31232 bytes free">
</figure>

After the `A>` prompt appears, the computer is ready. The screenshot shows `ver` followed by `dir /w`, which lists
the 23 files on the PC DOS 2.00 system diskette.

## Read the POST screen

The power-on self-test (POST) summary is the fastest way to check the configuration. GLaBIOS prints what it found on
the motherboard and the expansion cards before it loads DOS. The screenshot shows the default preset with a 10 MB fixed
disk image and the Xebec option ROM configured.

<figure class="guide-screenshot" style="--screenshot-width: 680px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/ibm-xt-post-cga.png" alt="GLaBIOS POST on the CGA monitor: RAM 640 KB OK, CPU 8088, LPT 03BC 0378 0278, ROM C800, FDD 4, C: 10 MB, Video CGA, FPU 8087, COM 03F8 02F8, Size 8 KB, HDD 1, CHS 305 4 17">
  <span class="circle" style="left: 32.35%; top: 29.27%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 53.46%; top: 28.76%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 57.35%; top: 33.03%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 53.46%; top: 36.59%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 29.41%; top: 39.43%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 28.46%; top: 48.48%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **RAM** `640 KB OK` and **CPU** `8088`. The memory test passed for the RAM set in the [motherboard settings]({{ site.baseurl }}/ibmpcxt/ibm-xt-board#configuration), and the [CPU]({{ site.baseurl }}/ibmpcxt/8086-cpu) runs as an 8088. |
| <span class="circle">2</span> | **Video** `CGA` and **FPU** `8087`. The BIOS reads both from the [SW1 switches]({{ site.baseurl }}/ibmpcxt/ibm-xt-board#sw1-equipment-switches). |
| <span class="circle">3</span> | **LPT** `03BC 0378 0278` and **COM** `03F8 02F8`. The BIOS found three [printer ports]({{ site.baseurl }}/ibmpcxt/pc-parallel), so LPT1 is `3BCh`, and two [serial ports]({{ site.baseurl }}/ibmpcxt/pc-serial), COM1 at `3F8h` and COM2 at `2F8h`. |
| <span class="circle">4</span> | **ROM** `C800` and **Size** `8 KB`. The Xebec [fixed disk option ROM]({{ site.baseurl }}/ibmpcxt/pc-disk#configure-the-option-rom-and-cpu-connection) is mapped at `C8000h`. Without it, the BIOS cannot use the fixed disk. |
| <span class="circle">5</span> | **FDD** `4`, **HDD** `1`, **C:** `10 MB`, and **CHS** `305 4 17`. Four diskette drives and one fixed disk with 305 cylinders, 4 heads, and 17 sectors per track. DOS 2.00 names the fixed disk **E:**, because drives A:–D: are diskette drives. |
| <span class="circle">6</span> | DOS has loaded from drive A: and asks for the date. The emulated clock starts at `1-01-1980`. |

If a line differs from what you expect, open the device guide linked in that row.

## Find the guide for your task

Each device has its own guide with screenshots of its windows. The table points to the right guide for common tasks.

| Task | Guide |
| --- | --- |
| Boot DOS, run original software, or install DOS on the fixed disk | [Original software]({{ site.baseurl }}/ibmpcxt/software) |
| Insert, swap, or write-protect a diskette image | [PC Floppy]({{ site.baseurl }}/ibmpcxt/pc-floppy) |
| Attach a fixed disk image and the Xebec option ROM | [PC Hard Disk]({{ site.baseurl }}/ibmpcxt/pc-disk) |
| Type on the on-screen keyboard, or switch to the monochrome MDA monitor | [PC Display]({{ site.baseurl }}/ibmpcxt/pc-video#switch-the-adapter-to-mda) |
| Type keystrokes from a text file, change RAM size, or choose another BIOS | [PC/XT motherboard]({{ site.baseurl }}/ibmpcxt/ibm-xt-board#send-keystrokes) |
| Write and run your own assembly program | [Assembler as-8086]({{ site.baseurl }}/ibmpcxt/as-8086#assemble-and-run-your-own-program) |
| Step through code and read CPU registers | [CPU]({{ site.baseurl }}/ibmpcxt/8086-cpu) |
| Run floating-point code on the 8087 | [Intel 8087]({{ site.baseurl }}/ibmpcxt/i8087-coprocessor) |
| Print from DOS to a file | [PC Parallel Printer]({{ site.baseurl }}/ibmpcxt/pc-parallel) |
| Use DOS from a serial terminal | [PC Serial Port]({{ site.baseurl }}/ibmpcxt/pc-serial) |
| Watch interrupts, timers, and DMA transfers | [8259A PIC]({{ site.baseurl }}/ibmpcxt/pc-pic), [8253 PIT]({{ site.baseurl }}/ibmpcxt/pc-pit), [8237A DMA]({{ site.baseurl }}/ibmpcxt/pc-dma) |
| Run the computer without a window, for tests or scripts | [Automation]({{ site.baseurl }}/ibmpcxt/automation) |

## Hardware wiring

The wiring diagram shows how the plugins share the 8088's address, data, and control buses. Each card is labeled
with its I/O ports, IRQ line, and DMA channel. Select the diagram to open it at full size.

[![IBM 5160 wiring with the 8088, 8087, motherboard chips, memory map, and expansion cards labeled with their I/O ports, IRQ lines, and DMA channels]({{ site.baseurl }}/assets/ibmpcxt/ibm-xt-board-bus.svg)]({{ site.baseurl }}/assets/ibmpcxt/ibm-xt-board-bus.svg)

The motherboard chips (8259A, 8253, 8237A, and 8255A) sit on fixed ports below `100h`. The expansion cards
(display, diskette, fixed disk, printer, and serial) use the 8-bit I/O channel at `200h`–`3FFh`. The two VT100
terminals stand in for external terminals cabled to COM1 and COM2.

## Original manuals

- [IBM 5160 Guide to Operations and Technical Reference, including adapter documentation and BIOS listings](https://www.pcjs.org/documents/manuals/ibm/#pc-xt-model-5160){:target="_blank"}
- [IBM operating system and BASIC manuals](https://www.pcjs.org/documents/manuals/ibm/){:target="_blank"}
- [Intel 8086 family manuals and data sheets](https://www.bitsavers.org/components/intel/8086/){:target="_blank"}
