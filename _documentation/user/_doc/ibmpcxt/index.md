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
color display, and four diskette drives. You can add a fixed disk and the Intel 8087 coprocessor in the settings. The
computer boots a real PC BIOS and PC DOS from image files.
This page shows the hardware in the preset, walks through the first boot, and links to the guide for each device.

![IBM PC/XT 5160 system unit, display, and keyboard]({{ site.baseurl }}/assets/ibmpcxt/ibm-pc-xt-5160.jpg)

[Photo by phreakindee](https://commons.wikimedia.org/wiki/File:IBM_PC_XT_5160.jpg){:target="_blank"}, [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/){:target="_blank"}.

<span id="supported-hardware"></span>

## Supported in emuStudio

[![Schema of the IBM PC/XT (5160): the CPU, assembler, memory, and motherboard with the interrupt, timer, and DMA controllers, the display, speaker, disks, diskette drives, and printer, and two serial ports, each with its own VT100 terminal]({{ site.baseurl }}/assets/computer-schemas/IBMPCXT5160.png){: .wide-schema style="--schema-width: 1022px;" }]({{ site.baseurl }}/assets/computer-schemas/IBMPCXT5160.png)

The schema shows the plugins in the **IBM PC/XT (5160)** preset under the titles that emuStudio uses for them. Two
plugins appear twice: the upper **PC serial port** and **VT100 terminal** boxes are COM1 with its terminal, and the lower
pair is COM2.

The table lists what each plugin does in this preset and the I/O ports, interrupt lines (IRQ), and DMA channels it
uses. The values follow IBM's standard assignments for the 5160.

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
| [`pc-disk`]({{ site.baseurl }}/ibmpcxt/pc-disk) | Xebec fixed disk adapter with two drives. Installed only after you set its option ROM. | `320h`–`323h`, IRQ 5, DMA 3, ROM at `C8000h` |
| [`pc-video`]({{ site.baseurl }}/ibmpcxt/pc-video) | CGA display with an on-screen keyboard. Switchable to the monochrome MDA. | CGA: `3D0h`–`3DFh`, `B8000h` |
| [`pc-speaker`]({{ site.baseurl }}/ibmpcxt/pc-speaker) | Plays the speaker signal on the host sound card. | Driven by `61h` and timer channel 2 |
| [`i8087-coprocessor`]({{ site.baseurl }}/ibmpcxt/i8087-coprocessor) | Intel 8087 floating-point unit. To get a PC/XT without it, remove the plugin. | NMI |
| [`pc-parallel`]({{ site.baseurl }}/ibmpcxt/pc-parallel) | Three printer ports that keep the printed bytes. | `3BCh`, `378h`, `278h`, IRQ 7 |
| [`pc-serial`]({{ site.baseurl }}/ibmpcxt/pc-serial) | Two 8250 serial port chips: COM1 and COM2. | COM1 `3F8h` IRQ 4, COM2 `2F8h` IRQ 3 |
| [`vt100-terminal`]({{ site.baseurl }}/brainduck/terminal) | Two terminals attached to the serial ports: **VT100 terminal #1** to COM1 and **VT100 terminal #2** to COM2. | – |

{: .note }
> emuStudio includes GLaBIOS 0.4.2, a free system BIOS, but not DOS. Supply a bootable PC DOS diskette image.
> [Get the BIOS and system diskette]({{ site.baseurl }}/ibmpcxt/software#get-the-bios-and-system-diskette) tells where
> to find it, and how to use another BIOS.

## Boot PC DOS for the first time

The first boot takes two steps: mount a DOS diskette in drive A:, and run the computer. The [PC DOS 2.00 recipe]({{ site.baseurl }}/ibmpcxt/software#boot-pc-dos-from-floppy) gives each click
in detail.

1. Choose **IBM PC/XT (5160)** in the [computer chooser]({{ site.baseurl }}/application/opening-computer) and select the
   **Emulator** tab.
1. In **Peripheral devices**, double-click **PC floppy drives**. Select drive **A:**, click **Mount...**, and
   choose the DOS system diskette image. **Size** shows `180 KiB`. See [the diskette guide]({{ site.baseurl }}/ibmpcxt/pc-floppy).
1. Double-click **PC display**. The **PC display - CGA** window opens.
1. Click **Reset emulation**, then **Run emulation**. The BIOS tests the hardware and prints the POST summary shown in
   the next section.
1. Click the picture in the **PC display** window, so that it receives your keys. Press **Enter** at the date prompt and
   again at the time prompt. DOS shows the `A>` prompt.
1. Type `ver` and press **Enter**. DOS answers `IBM Personal Computer DOS Version  2.00`.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 1051px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-dos-cga.png" alt="PC display after the commands ver and dir a:*.com /w: PC DOS reports version 2.00 and lists 20 files with 31232 bytes free">
</figure>

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **PC display** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>F12</kbd> returns to the main screen. The picture is made of
characters. All keys except <kbd>F11</kbd> and <kbd>F12</kbd> go to the computer. <kbd>F11</kbd> shows only the
picture.

<figure class="guide-screenshot" style="--screenshot-width: 759px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-dos-cga-terminal.png" alt="PC display in the terminal version after the commands ver and dir a:*.com /w">
</figure>

</div>
</div>

After the `A>` prompt appears, the computer is ready. The screenshot shows `ver` followed by `dir a:*.com /w`, which
lists the 20 `.COM` files on the PC DOS 2.00 system diskette.

{: .tip }
> emuStudio saves the mounted diskette in the computer configuration, so the next boot needs only **PC display** and
> **Run emulation**.

## Read the POST screen

The power-on self-test (POST) summary is the fastest way to check the configuration. GLaBIOS prints what it found on
the motherboard and the expansion cards before it loads DOS. The screenshot shows the preset, which has no fixed disk.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 1051px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/ibm-xt-post-cga.png" alt="GLaBIOS start-up screen: RAM 640 KB OK, CPU 8088, LPT 03BC 0378 0278, FDD 4, Video CGA, FPU 8087, and COM 03F8 02F8. Below, PC DOS asks for a new date">
  <span class="circle" style="left: 30.51%; top: 28.48%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 50.87%; top: 28.22%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 54.86%; top: 33.49%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 24.42%; top: 36.48%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 28.55%; top: 43.95%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **RAM** `640 KB OK` and, below it, **CPU** `8088`. The memory test passed for the RAM set in the [motherboard settings]({{ site.baseurl }}/ibmpcxt/ibm-xt-board#configuration), and the [CPU]({{ site.baseurl }}/ibmpcxt/8086-cpu) runs as an 8088. |
| <span class="circle">2</span> | **Video** `CGA` and, below it, **FPU** `8087`. The BIOS reads both from the [SW1 switches]({{ site.baseurl }}/ibmpcxt/ibm-xt-board#sw1-equipment-switches). Without the [8087]({{ site.baseurl }}/ibmpcxt/i8087-coprocessor#add-or-remove-the-8087), **FPU** shows `None`. |
| <span class="circle">3</span> | **LPT** `03BC 0378 0278` and **COM** `03F8 02F8`. The BIOS found three [printer ports]({{ site.baseurl }}/ibmpcxt/pc-parallel), so LPT1 is `3BCh`, and two [serial ports]({{ site.baseurl }}/ibmpcxt/pc-serial), COM1 at `3F8h` and COM2 at `2F8h`. |
| <span class="circle">4</span> | **FDD** `4`. The motherboard reports four [diskette drives]({{ site.baseurl }}/ibmpcxt/pc-floppy), A: through D:. |
| <span class="circle">5</span> | DOS has loaded from drive A: and asks for the date. The emulated clock starts at `1-01-1980`. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **PC display** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>F12</kbd> returns to the main screen. The picture is made of
characters. All keys except <kbd>F11</kbd> and <kbd>F12</kbd> go to the computer. <kbd>F11</kbd> shows only the
picture.

<figure class="guide-screenshot" style="--screenshot-width: 759px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/ibm-xt-post-cga-terminal.png" alt="GLaBIOS start-up screen: RAM 640 KB OK, CPU 8088, LPT 03BC 0378 0278, FDD 4, Video CGA, FPU 8087, and COM 03F8 02F8. Below, PC DOS asks for a new date">
  <span class="circle" style="left: 27.19%; top: 22.06%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 58.3%; top: 22.06%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 65.42%; top: 29.04%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 17.7%; top: 34.28%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 21.26%; top: 44.76%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **RAM** `640 KB OK` and, below it, **CPU** `8088`. The memory test passed for the RAM set in the [motherboard settings]({{ site.baseurl }}/ibmpcxt/ibm-xt-board#configuration), and the [CPU]({{ site.baseurl }}/ibmpcxt/8086-cpu) runs as an 8088. |
| <span class="circle">2</span> | **Video** `CGA` and, below it, **FPU** `8087`. The BIOS reads both from the [SW1 switches]({{ site.baseurl }}/ibmpcxt/ibm-xt-board#sw1-equipment-switches). Without the [8087]({{ site.baseurl }}/ibmpcxt/i8087-coprocessor#add-or-remove-the-8087), **FPU** shows `None`. |
| <span class="circle">3</span> | **LPT** `03BC 0378 0278` and **COM** `03F8 02F8`. The BIOS found three [printer ports]({{ site.baseurl }}/ibmpcxt/pc-parallel), so LPT1 is `3BCh`, and two [serial ports]({{ site.baseurl }}/ibmpcxt/pc-serial), COM1 at `3F8h` and COM2 at `2F8h`. |
| <span class="circle">4</span> | **FDD** `4`. The motherboard reports four [diskette drives]({{ site.baseurl }}/ibmpcxt/pc-floppy), A: through D:. |
| <span class="circle">5</span> | DOS has loaded from drive A: and asks for the date. The emulated clock starts at `1-01-1980`. |

</div>
</div>

With a [fixed disk]({{ site.baseurl }}/ibmpcxt/pc-disk#attach-a-fixed-disk-image) and its option ROM, GLaBIOS prints more
lines:

- **ROM** `C800` and **Size** `8 KB`: the Xebec option ROM is mapped at `C8000h`. Without it, the BIOS can't use the
  fixed disk.
- **HDD** `1`, **C:** `10 MB`, and **CHS** `305 4 17`: one fixed disk with 305 cylinders, 4 heads, and 17 sectors per
  track. DOS 2.00 names it **E:**, because drives A:–D: are diskette drives.

If a line differs from what you expect, open the device guide linked in that row.

## Find the guide for your task

Each device has its own guide with screenshots of its windows. The table points to the right guide for common tasks.

| Task | Guide |
| --- | --- |
| Boot DOS, run original software, or install DOS on the fixed disk | [Original software]({{ site.baseurl }}/ibmpcxt/software) |
| Insert, swap, or write-protect a diskette image | [PC floppy drives]({{ site.baseurl }}/ibmpcxt/pc-floppy) |
| Attach a fixed disk image and the Xebec option ROM | [PC fixed disks]({{ site.baseurl }}/ibmpcxt/pc-disk) |
| Type on the on-screen keyboard, or switch to the monochrome MDA | [PC display]({{ site.baseurl }}/ibmpcxt/pc-video) |
| Type keystrokes from a text file, change the RAM size, or choose another BIOS | [IBM PC/XT motherboard]({{ site.baseurl }}/ibmpcxt/ibm-xt-board#send-keystrokes) |
| Write and run your own assembly program | [Assembler as-8086]({{ site.baseurl }}/ibmpcxt/as-8086#assemble-and-run-your-own-program) |
| Step through code and read CPU registers | [CPU]({{ site.baseurl }}/ibmpcxt/8086-cpu) |
| Run floating-point code on the 8087 | [Intel 8087]({{ site.baseurl }}/ibmpcxt/i8087-coprocessor) |
| Print from DOS to a file | [PC parallel printer]({{ site.baseurl }}/ibmpcxt/pc-parallel) |
| Use DOS from a serial terminal | [PC serial port]({{ site.baseurl }}/ibmpcxt/pc-serial) |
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
