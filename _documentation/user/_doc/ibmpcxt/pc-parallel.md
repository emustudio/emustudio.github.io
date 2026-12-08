---
layout: default
title: 'PC Parallel Printer'
nav_order: 20
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/pc-parallel
---

# Device PC Parallel Printer

Capture bytes sent to an IBM PC parallel printer port. The PC/XT preset offers three I/O addresses for software that writes to a printer.

![IBM monochrome display and parallel printer adapter]({{ site.baseurl }}/assets/ibmpcxt/ibm-printer-adapter.jpg)

[Photo by German](https://commons.wikimedia.org/wiki/File:IBM_PC_Original_Monochrome_Display_and_Parallel_Printer_Adapter.jpg), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/).

- Capture software output on ports `3BCh`, `378h`, and `278h`.
- Save the captured bytes or submit them to a host print queue.
- Use DOS text printing for text output or send raw bytes for printer-specific data.

## Original manuals

- [IBM Personal Computer XT Technical Reference, including adapter diagrams and software listings](https://www.pcjs.org/documents/manuals/ibm/#pc-xt-model-5160)

## PC Parallel Printer Window

Open **PC Parallel Printer** from the peripheral device list. Send output to a printer port before saving or printing its capture.

<figure class="guide-screenshot" style="--screenshot-width: 540px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-parallel-window.png" alt="PC Parallel Printer capture window">
  <span class="circle" style="left: 23%; top: 36%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 23%; top: 56%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 88%; top: 82%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **I/O port**. Choose the port whose output you want to inspect. |
| <span class="circle">2</span> | **Captured bytes**. Read the size of the selected port’s capture. |
| <span class="circle">3</span> | **Capture actions**. Save, print as DOS text, send raw bytes, or clear the selected capture. |

## Configuration

<figure class="guide-screenshot" style="--screenshot-width: 575px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-parallel-settings.png" alt="Parallel printer port and capture file settings">
  <span class="circle" style="left: 12%; top: 38%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 81%; top: 49%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 89%; top: 89%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Enabled ports**. Select the addresses the adapter should occupy. |
| <span class="circle">2</span> | **Capture file**. Choose a file to append the port’s output to. |
| <span class="circle">3</span> | **Save**. Save the settings and reopen the computer. |

| Setting | Default | Description |
| --- | --- | --- |
| `enabled3bc`, `enabled378`, `enabled278` | `true` | Enable the corresponding port. |
| `captureFile3bc`, `captureFile378`, `captureFile278` | Empty | Append raw bytes from the corresponding port to this file. |
