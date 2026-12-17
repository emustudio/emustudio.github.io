---
layout: default
title: SSEM
description: "SSEM Manchester Baby emulator in emuStudio — emulate the world's first stored-program computer with CRT display and 7-instruction set."
nav_order: 6
has_children: true
has_toc: false
permalink: /ssem/
---

{% include analytics.html category="SSEM" %}

# Small Scale Experimental Machine (SSEM)

Open **SSEM (Baby)** to explore the Manchester Baby's stored-program design. Compile a bundled example, then inspect the 32-word store and open the CRT to watch its bit patterns.

Small Scale Experimental Machine, also known as [SSEM][ssem]{:target="_blank"}, was the world's very first
stored-program computer, nicknamed "Baby". It was a predecessor of [Manchester Mark 1][mark1]{:target="_blank"} which
led to [Ferranti Mark 1][fmark1]{:target="_blank"}, the world's first commercially available general-purpose computer.

The following image shows the [SSEM CRT display][wikis]{:target="_blank"}:

![SSEM CRT]({{ site.baseurl }}/assets/ssem/ssem.jpg)

The computer has seven instructions.

## Supported in emuStudio

![Computer schema for SSEM (Baby)]({{ site.baseurl }}/assets/computer-schemas/SSEMBaby.png)

The schema shows the compiler, processor, memory, and devices connected in the bundled preset.

| Item | Notes |
| --- | --- |
| [`as-ssem`]({{ site.baseurl }}/ssem/as-ssem) | Assembles programs for the Manchester Small-Scale Experimental Machine (SSEM). Use labels and directives to place instructions and data in the store, or run the standalone assembler to produce a binary image. |
| [`ssem-cpu`]({{ site.baseurl }}/ssem/ssem-cpu) | Emulates the CPU of the Manchester Small-Scale Experimental Machine, also called the Manchester Baby. Step through instructions and inspect the accumulator, control instruction register, and store in the CPU status panel. |
| [`ssem-mem`]({{ site.baseurl }}/ssem/ssem-mem) | Emulates the Manchester Baby's 32-word Williams–Kilburn store. The CPU uses this store for both instructions and data. Use the memory window to inspect and edit words. |
| [`ssem-display`]({{ site.baseurl }}/ssem/ssem-display) | Displays the Manchester Baby's store as rows of lit and unlit bits on a simulated CRT. Use it alongside the memory window to see how each of the 32 store words is represented and how those patterns change as the CPU runs. |

## Original manuals

- [University of Manchester archive of the Baby and the original program](https://curation.cs.manchester.ac.uk/computer50/www.computer50.org/mark1/new.baby.html)
- [Computer Conservation Society SSEM notes and software archive](https://computerconservationsociety.org/software/ssem/base.htm)
- [University of Edinburgh SSEM circuit, instruction, and program notes](https://homepages.inf.ed.ac.uk/rni/hase/models/mu_baby/index.html)

[ssem]: https://en.wikipedia.org/wiki/Manchester_Small-Scale_Experimental_Machine
[mark1]: https://en.wikipedia.org/wiki/Manchester_Mark_1
[fmark1]: https://en.wikipedia.org/wiki/Ferranti_Mark_1
[wikis]: https://commons.wikimedia.org/wiki/File:CRT_memory.jpg
