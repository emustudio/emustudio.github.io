---
layout: default
title: 'Altair front panel'
nav_order: 19
parent: MITS Altair8800
permalink: /altair8800/altair8800-frontpanel
---

# Device Altair front panel

Use the Altair front panel to enter bytes, inspect memory, and control the Intel 8080 using the switches and lamps of the original computer. The Intel 8080 Altair preset includes the panel.

![MITS Altair 8800 front panel]({{ site.baseurl }}/assets/altair8800/frontpanel-hardware.jpg)

[Photo by Cromemco](https://commons.wikimedia.org/wiki/File:MITS_Altair_8800_Front_Panel.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

- Set the address and data switches, examine memory, and deposit a byte.
- Run, stop, or single-step the CPU and watch the address, data, and status lamps.
- The upper eight address switches act as sense switches. Guest software can read them through port `FFh`.

## Original manuals

- [MITS Altair 8800 Operator’s Manual](https://vtda.org/docs/computing/MITS/MITS_Altari8800OperatorsManual_1975.pdf)
- [Altair 8800 theory of operation and schematics](https://archive.retro.co.za/mirrors/ccc/www.classiccmp.org/dunfield/altair/altair6.htm)

## Altair front panel Window

Open **Altair Panel** from the peripheral device list.

<figure class="guide-screenshot" style="--screenshot-width: 850px">
  <img src="{{ site.baseurl }}/assets/altair8800/frontpanel-window.png" alt="Altair front panel with bus lamps, switches, and controls">
  <span class="circle" style="left: 91%; top: 16%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 90%; top: 43%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 45%; top: 65%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 39%; top: 78%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 73%; top: 78%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Data lamps**. Read the byte currently shown on the data bus. |
| <span class="circle">2</span> | **Address lamps**. Read the current address. |
| <span class="circle">3</span> | **Switches**. Set an address. The low eight switches also enter a data byte. |
| <span class="circle">4</span> | **Execution controls**. Stop, run, or single-step the CPU. |
| <span class="circle">5</span> | **Memory controls**. Examine an address or deposit a byte. Use the paired Next control to advance to the following address. |

## Configuration

Connect the front panel to the Intel 8080 and leave I/O port `FFh` free for the sense switches. This plugin has no plugin-specific configuration keys.
