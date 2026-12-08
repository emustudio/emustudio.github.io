---
layout: default
title: Display "ssem-display"
nav_order: 6
parent: SSEM
permalink: /ssem/ssem-display
---

{% include analytics.html category="SSEM" %}

# SSEM Display

Open the SSEM CRT display to see the virtual computer's 32 words as rows of lit and unlit bits. Use it alongside memory to connect each store word with its visible pattern.

SSEM used CRT memory (see [ssem-mem][ssem-mem]), whose patterns were visible on the phosphor screen. In emuStudio,
separate plugins provide memory and display.
 
[At this link][crt]{:target="_blank"} can be seen the original computer.

![Monitor and control panel in the Manchester Baby replica]({{ site.baseurl }}/assets/ssem/ssem.jpg)

[Photo by Ben.Green](https://commons.wikimedia.org/wiki/File:CRT_memory.jpg), released into the public domain.

## Original manuals

- [University of Manchester archive of the Baby and the original program](https://curation.cs.manchester.ac.uk/computer50/www.computer50.org/mark1/new.baby.html)
- [Computer Conservation Society SSEM notes and software archive](https://computerconservationsociety.org/software/ssem/base.htm)
- [University of Edinburgh SSEM circuit, instruction, and program notes](https://homepages.inf.ed.ac.uk/rni/hase/models/mu_baby/index.html)

<span id="open-the-display"></span>

## SSEM CRT Window

GUI window of the SSEM display in emuStudio is depicted below:

![SSEM Display GUI sample look]({{ site.baseurl }}/assets/ssem/ssem-display.png){: style="max-width: 456px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Store display**. Each row represents a store line; lit dots show set bits in the 32-bit words. |

The display shows memory contents. To edit them, use the [ssem-mem][ssem-mem] window.

## Configuration

This plugin has no plugin-specific configuration keys.

[crt]: http://www.davidsharp.com/baby/
[ssem-mem]: {{ site.baseurl }}/ssem/ssem-mem
