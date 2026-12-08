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

![IBM 5151, 5153, and 5154 monitors]({{ site.baseurl }}/assets/ibmpcxt/ibm-monitors.jpg)

[Photo by phreakindee](https://commons.wikimedia.org/wiki/File:IBM_5151,_5153,_5154_monitors.jpg), [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).

## Original manuals

- [IBM 5160 Guide to Operations and Technical Reference, including adapter documentation and BIOS listings](https://www.pcjs.org/documents/manuals/ibm/#pc-xt-model-5160)
- [IBM operating system and BASIC manuals](https://www.pcjs.org/documents/manuals/ibm/)
- [Intel 8086 family manuals and data sheets](https://www.bitsavers.org/components/intel/8086/)

<span id="open-the-monitor-and-use-the-keyboard"></span>

## PC Display Window

On the **Emulator** tab, double-click **PC Display**. Click inside the monitor to send keystrokes
to the XT keyboard. If you switch to the debugger or another window, click the monitor again before typing.

<figure class="guide-screenshot" style="--screenshot-width: 590px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-dos-cga.png" alt="PC DOS running on the emulated IBM 5153 color monitor">
  <span class="circle" style="left: 25%; top: 19%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 85%; top: 79%;" aria-hidden="true">2</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Display**. Click inside the image to give the emulated keyboard focus. |
| <span class="circle">2</span> | **Monitor bezel**. The CGA window reproduces the appearance of an IBM 5153 monitor. |

## Configuration

<span id="switch-the-adapter-to-mda"></span>

Select **PC Display** in the device list. Click **Show settings...**, set **Display adapter**
to **MDA**, and click **Save**. Reopen the virtual computer to apply the change. Use CGA for software that needs graphics.
MDA displays 80-column text.

<figure class="guide-screenshot" style="--screenshot-width: 590px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-video-settings.png" alt="PC Display settings with MDA selected and a Browse button beside the Output file field">
  <span class="circle" style="left: 32%; top: 18%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 19%; top: 59%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 90%; top: 81%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Display adapter**. Select CGA or MDA. |
| <span class="circle">2</span> | **Output file**. Save the final text screen during automation. |
| <span class="circle">3</span> | **Save**. Save changes. Reopen the computer after changing the adapter. |

| Setting | Default | Description |
| --- | --- | --- |
| `display` | `"CGA"` | Display adapter. Values are `"CGA"`, `"MDA"`. |
| `outputFileName` | `""` | Screen text output file. Type is string. |
