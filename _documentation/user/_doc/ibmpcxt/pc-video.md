---
layout: default
title: PC Display
nav_order: 7
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/pc-video
---

{% include analytics.html category="IBMPCXT" %}

# PC Display

The preset pairs CGA with an IBM 5153 color monitor. Switch to MDA to use the IBM 5151 monochrome monitor.

## Open the monitor and use the keyboard

On the **Emulator** tab, double-click **PC Display**. Click inside the monitor to send keystrokes
to the XT keyboard. If you switch to the debugger or another window, click the monitor again before typing.

![PC DOS running on the emulated IBM 5153 color monitor]({{ site.baseurl }}/assets/ibmpcxt/pc-dos-cga.png){: style="max-width: 720px; width: 100%; height: auto;" }

## Switch the adapter to MDA

Select **PC Display** in the device list. Click **Show settings...**, set **Display adapter**
to **MDA**, and click **Save**. Reopen the virtual computer to apply the change. Use CGA for software that needs graphics.
MDA displays 80-column text.

![PC Display settings with MDA selected and a Browse button beside the Output file field]({{ site.baseurl }}/assets/ibmpcxt/pc-video-settings.png){: style="max-width: 559px; width: 100%; height: auto;" }
