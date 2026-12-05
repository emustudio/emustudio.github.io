---
layout: default
title: SSEM
description: "SSEM Manchester Baby emulator in emuStudio — emulate the world's first stored-program computer with CRT display and 7-instruction set."
nav_order: 6
has_children: true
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

## SSEM for emuStudio

The SSEM virtual computer uses a compiler, memory, CRT display and CPU, as shown in the computer schema below.

![Computer schema of SSEM]({{ site.baseurl }}/assets/ssem/ssem-schema.png){:style="max-width:379px; width:100%"}


[ssem]: https://en.wikipedia.org/wiki/Manchester_Small-Scale_Experimental_Machine
[mark1]: https://en.wikipedia.org/wiki/Manchester_Mark_1
[fmark1]: https://en.wikipedia.org/wiki/Ferranti_Mark_1
[wikis]: https://commons.wikimedia.org/wiki/File:CRT_memory.jpg
