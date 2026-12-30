---
layout: default
title: Display "ssem-display"
nav_order: 6
parent: SSEM
permalink: /ssem/ssem-display
---

{% include analytics.html category="SSEM" %}

# SSEM Display

Open the SSEM CRT display to see the virtual computer's 32 words as rows of lit and unlit bits. The display works in two
ways:

- **With windows**, it shows the store and updates it while the program runs.
- **Without windows**, it prints the store to the console when the program stops.

SSEM used CRT memory (see [ssem-mem][ssem-mem]), whose patterns were visible on the phosphor screen. In emuStudio,
separate plugins provide memory and display. The following photo shows the display in the replica of the computer. For
more about the original, see [David Sharp's Manchester Baby page][crt]{:target="_blank"}.

![Monitor and control panel in the Manchester Baby replica]({{ site.baseurl }}/assets/ssem/ssem.jpg)

[Photo by Ben.Green](https://commons.wikimedia.org/wiki/File:CRT_memory.jpg), released into the public domain.

## Original manuals

- [University of Manchester archive of the Baby and the original program](https://curation.cs.manchester.ac.uk/computer50/www.computer50.org/mark1/new.baby.html)
- [Computer Conservation Society SSEM notes and software archive](https://computerconservationsociety.org/software/ssem/base.htm)
- [University of Edinburgh SSEM circuit, instruction, and program notes](https://homepages.inf.ed.ac.uk/rni/hase/models/mu_baby/index.html)

<span id="open-the-display"></span>

## SSEM CRT Window

Select **SSEM CRT display** in **Peripheral devices** on the **Emulator** tab and click **Show device...**. The following
image shows the bundled [`ssem.ssem` animation]({{ site.baseurl }}/ssem/software#store-display-example):

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 444px">
  <img src="{{ site.baseurl }}/assets/ssem/ssem-display.png" alt="SSEM CRT display with the program in the upper rows and the letters SSEM in the lower rows">
  <span class="circle" style="left: 90%; top: 30%;" aria-hidden="true">1</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Store display**. Each row is a store line, from line 0 at the top to line 31 at the bottom. A lit dot is a set bit. The least significant bit is on the left. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **SSEM CRT display** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window.

<figure class="guide-screenshot" style="--screenshot-width: 327px">
  <img src="{{ site.baseurl }}/assets/ssem/ssem-display-terminal.png" alt="SSEM CRT display in the terminal version with the program in the upper rows and the letters SSEM in the lower rows">
  <span class="circle" style="left: 69.3%; top: 36.6%;" aria-hidden="true">1</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Store display**. Each row is a store line, from line 0 at the top to line 31 at the bottom. A lit dot is a set bit. The least significant bit is on the left. |

</div>
</div>

The display only shows the store. To edit it, use the [memory window][ssem-mem].

## Read the store in the console

In [non-interactive automation]({{ site.baseurl }}/ssem/automation), the display prints all 32 store lines when the CPU stops. A `#` is a
set bit and a `.` is a clear bit. For example, line 29 with the number 5 appears as follows:

```
29 #.#.............................
```

## Configuration

This plugin has no plugin-specific configuration keys.

[crt]: https://www.davidsharp.com/baby/
[ssem-mem]: {{ site.baseurl }}/ssem/ssem-mem
