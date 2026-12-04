---
layout: default
title: Introduction
description: "Introduction to emuStudio — a free, cross-platform toy-computer emulation platform and framework for students and retro computing enthusiasts."
nav_order: 1
has_children: false
has_toc: false
permalink: /introduction/
---

{% include analytics.html category="Introduction" %}

# Introduction

Start with [Run your first program](#run-your-first-program) to compile, run, and step through an 8080 example.

emuStudio is a toy-computer emulation platform and framework for teaching, programming, and experimentation.
It supports the full workflow: write a program, compile it, load it into an emulated computer, then run and debug it.
Its plugin API lets developers implement real or abstract computers.

Emulators such as [MAME][mame]{:target="_blank"} and [simh][simh]{:target="_blank"} preserve computing history.
emuStudio also aims to reproduce technical details and historical behavior, with a focus on programming and
experimenting with emulated devices. It provides a source editor, debugger, and virtual computer designer.

The user guide explains how to use and program each computer. The
[developer guide](/documentation/developer/) explains plugin APIs and implementation contracts.

## Run your first program

Compile an 8080 program, print **Hello world!** on the Altair terminal, and step through the first instruction to
find the message address.

Already installed emuStudio? [Start with opening the Altair](#2-open-the-altair).

### 1. Install and launch

The screenshots, control names, and debugger steps below use the development version.

1. [Build a development distribution](/download/#build-the-development-version) and unpack its archive into a folder
   you can write to.
2. Install Java 11 or later if it is missing.
3. Start emuStudio from the extracted folder. Run `./emuStudio` on Linux or `emuStudio.bat` on Windows.

When the **Open virtual computer** dialog appears, continue to the next step. If the launcher does not start, check the Java installation and
the [installation instructions](/download/#installation--run) before continuing.

### 2. Open the Altair

Select **MITS Altair8800** in the list and click **Open computer**. This configuration includes the Intel 8080
CPU, its assembler, and the ADM-3A terminal. Use the default settings.

![Computer chooser with MITS Altair8800 selected and 8080-cpu in its schema]({{ site.baseurl }}/assets/altair8800/quickstart/open-altair.png)

You should now see the **Source code editor** and **Emulator** tabs. If the Altair configuration is missing,
check that you unpacked the full distribution. See [Opening a computer]({{ site.baseurl }}/application/opening-computer).

### 3. Compile the example

1. Download [hello-world-8080.asm]({{ site.baseurl }}/assets/altair8800/hello-world-8080.asm){:download="hello-world-8080.asm"}
   and save it in a folder you can write to.
2. Choose **File → Open…** and open the downloaded file.
3. Choose **Save & Compile source file**. When the output shows **Compile was successful.**, the program is in memory
   and the CPU is at its starting address.

![hello-world-8080.asm open in the editor with Compile was successful in the output pane]({{ site.baseurl }}/assets/altair8800/quickstart/compile.png)

The program starts at address `0000` and uses the `HL` register pair to read a zero-terminated message byte by byte.
It sends each byte to output port `11h`. The default 88-SIO routes those bytes to the ADM-3A terminal, where they
form the box and greeting. When the program reaches the terminating zero, it halts.

If emuStudio asks you to stop emulation, use **Stop emulation** on the **Emulator** tab before compiling again.

### 4. Run and see the result

1. Switch to **Emulator**. In **Peripheral devices**, select **LSI ADM-3A terminal** and choose **Show device…**.
2. Move the terminal aside if it covers the toolbar, then choose **Run**.

The terminal displays **Hello world!** in a box, then the program halts.

![ADM-3A terminal displaying Hello world! in a box]({{ site.baseurl }}/assets/altair8800/quickstart/hello-world.png){:width="1024" height="836" loading="lazy" style="max-width: 100%; height: auto;"}

If the terminal stays blank, confirm that you opened **MITS Altair8800**, compiled `hello-world-8080.asm`
successfully, and clicked **Run emulation**.

### 5. Inspect one instruction

1. Return to **hello-world-8080.asm** and choose **Save & Compile source file** again.
2. Switch to **Emulator**. Find the program counter, `PC`, at `0000` in CPU status.
3. Choose **Step** once. The instruction `LXI H, message` loads the message address into `HL`. Check that `HL`
   shows `0010` and `PC` advances to `0003`. Both values are hexadecimal.

![Emulator after one step with HL at 0010 and PC at 0003 in CPU status]({{ site.baseurl }}/assets/altair8800/quickstart/single-step.png)

To print the message again, choose **CLEAR** in the terminal, then **Run** on the **Emulator** toolbar.

## Continue exploring

- [MITS Altair 8800]({{ site.baseurl }}/altair8800/) describes the virtual computer and its devices.
- [Intel 8080 CPU]({{ site.baseurl }}/altair8800/8080-cpu) describes the processor and its status window.
- [ADM-3A message boxes]({{ site.baseurl }}/altair8800/adm3a-terminal#drawing-message-boxes) shows the example's output.
- [The application guide]({{ site.baseurl }}/application/) covers the editor, debugger, and other workflows.
- [The user guide]({{ '/' | relative_url }}) lists the other virtual computers and their guides.

## References

The following lists a few references on emuStudio online.

|---
| Year | Reference
|-|-
| 2022 | [emuStudio on Reddit][reddit]{:target="_blank"}
|---
| 2022 | [Twirling bar animation][twirl]{:target="_blank"}
|---
| 2022 | [emuStudio on 8bitnews][8bitnews]{:target="_blank"}
|---
| 2022 | [emuStudio on Gametech wiki][gametechwiki]{:target="_blank"}
|===

[gametechwiki]: https://emulation.gametechwiki.com/index.php/Altair_8800
[8bitnews]: https://8bitnews.io/archive/2022-02-25/basic-in-js
[twirl]: https://www.youtube.com/watch?v=uxn-sF07_xY
[reddit]: https://www.reddit.com/r/asm/comments/t7e5ug/emustudio_8080z80_emulator_ide_and_framework/

[mame]: https://www.mamedev.org/
[simh]: https://github.com/simh/simh
[peterj]: https://github.com/vbmacher
[slavos]: https://kpi.fei.tuke.sk/sk/person/slavomir-simonak
[tuke]: https://www.tuke.sk
[tukesk]: https://goo.gl/maps/9hoGFpr5q17GxF9M6
