---
layout: default
title: 'PC Serial Port'
nav_order: 21
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/pc-serial
---

# Device PC Serial Port

The PC serial port provides IBM PC/XT software with an emulated 8250 UART. The bundled preset connects COM1 and COM2 to separate VT100 terminals.

![8250 UART soldered to a serial interface card]({{ site.baseurl }}/assets/ibmpcxt/8250-uart.jpg)

[Photo by wdwd](https://commons.wikimedia.org/wiki/File:UART_8250_Microchip.jpg), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/).

- **Terminal** exchanges bytes with the connected VT100.
- **Files** supplies raw input from a file and can save the raw output to another file.
- **Loopback** returns transmitted bytes to the receiving side for a UART test.

## Original manuals

- [IBM Personal Computer XT Technical Reference, including adapter diagrams and software listings](https://www.pcjs.org/documents/manuals/ibm/#pc-xt-model-5160)
- [DEC VT100 user and technical documentation](https://vt100.net/)

## Configuration

Open **Show settings…** for the selected serial port. For terminal mode, use the connected VT100 window to interact with the guest program.

<figure class="guide-screenshot" style="--screenshot-width: 575px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-serial-settings.png" alt="Serial port settings for COM1 with terminal, file, and loopback options">
  <span class="circle" style="left: 13%; top: 18%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 89%; top: 34%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 89%; top: 46%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 89%; top: 65%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 88%; top: 88%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Enabled**. Turn this UART on or off. |
| <span class="circle">2</span> | **Serial port**. Choose COM1 or COM2. |
| <span class="circle">3</span> | **Connection**. Select Terminal, Files, or Loopback. |
| <span class="circle">4</span> | **Raw input and output files**. Set the byte streams for Files mode. |
| <span class="circle">5</span> | **Save**. Save the settings and reopen the computer. |

| Setting | Default | Description |
| --- | --- | --- |
| `enabled` | `true` | Enable the UART. |
| `port` | `"COM1"` | Select `"COM1"` or `"COM2"`. |
| `mode` | `"TERMINAL"` | Select `"TERMINAL"`, `"FILES"`, or `"LOOPBACK"`. |
| `inputFileName` | Empty | Optional raw input file used in Files mode. |
| `outputFileName` | Empty | Optional raw output file used in Files mode. |
