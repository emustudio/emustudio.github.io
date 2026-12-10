---
layout: default
title: Original software
nav_order: 1
parent: MITS Altair8800
permalink: /altair8800/software
---

{% include analytics.html category="Altair8800" %}

# Original software for MITS Altair8800

The Altair software library ranges from tiny ROM monitors to banked disk operating systems and games played on the front-panel lamps. Choose a category and a program to see how it works, what hardware it uses, and how to start it in emuStudio.

- [Altair and CP/M software archive from Peter Schorn](https://schorn.ch/altair_3.php)
- [Altair Clone downloads](https://altairclone.com/downloads/)
- [DeRamp’s Altair software collection](https://deramp.com/downloads/altair/software/)

<div data-software-guide data-software-permalinks markdown="1">
  <div class="software-picker">
    <label for="software-category">Select category</label>
    <select id="software-category">
      <option value="">Select category</option>
    </select>
    <label for="software-entry">Select software</label>
    <select id="software-entry">
      <option value="">Select software</option>
    </select>
  </div>

<article id="run-cpm22" data-category="Operating systems" data-software="CP/M 2.2" markdown="1">

## How to run CP/M 2.2 in MITS Altair8800<span id="cpm-22"></span>

Digital Research’s CP/M 2.2 gave 8-bit computers a common set of disk commands and a home for applications such as WordStar and Ladder. A drive letter selects the disk, and numbered user areas divide the files on that disk into groups. At `A>`, enter `DIR` to list files or type a program name to start it.

![CP/M 2.2 listing files in emuStudio]({{ site.baseurl }}/assets/altair8800/software-cpm22.png){: width="512" loading="lazy"}

The Altair bootstrap reads the system disk through the 88-DCDD controller. This CP/M distribution uses the SIMH pseudo device for host services.

1. Download [CP/M 2.2](https://schorn.ch/cpm/zip/cpm2.zip) and extract `cpm2.dsk`.
1. Open **MITS Altair8800 (Z80)**. In [Memory settings]({{ site.baseurl }}/altair8800/byte-mem#memory-settings), set **Banks count** to **1** and **Common boundary** to `0x0000`. Keep SIMH pseudo connected to the CPU, memory, and PTR/PTP.
1. In [88-SIO settings]({{ site.baseurl }}/altair8800/88-sio#configuration), pair status ports `0x10`, `0x14`, `0x16`, and `0x18` with data ports `0x11`, `0x15`, `0x17`, and `0x19`, respectively. Open the **ADM-3A** terminal with half-duplex disabled.
1. In [88-DCDD settings]({{ site.baseurl }}/altair8800/88-dcdd#configuration), set drive A: to **32 sectors per track** and **137 bytes per sector**. Mount `cpm2.dsk` there.
1. Click **Reset**. In the memory window, choose **Load image file...** and load `media/altair8800/boot/mdbl.bin` at `0xFF00` in bank 0.
1. Choose **Jump to address**, enter `0xFF00`, and click **Run**.
1. At `A>`, enter `DIR`. Use `DIR B:` to list a disk without changing drives. Use `USER 1` for user area 1 and `USER 0` to return.

### Troubleshooting {#troubleshooting-cpm22}

- **No `A>` prompt.** Check that `cpm2.dsk` is mounted in drive A: with 32 sectors per track and 137 bytes per sector. After a reset, reload `mdbl.bin` in bank 0 and run from `0xFF00`.
- **CP/M replies with the program name followed by `?`.** Run `DIR` on the drive that holds the program. If you switched user areas, enter `USER 0` and check for the executable again.

[CP/M 2.2 manual](https://deramp.com/downloads/altair/software/manuals/CPM%202.2%20Manual.pdf)

</article>

{% for section in site.data.altair-software %}
{% for recipe in section.programs %}
{% include altair-software/recipe.html recipe=recipe category=section.category %}
{% endfor %}
{% endfor %}

</div>

<script src="{{ site.baseurl }}/assets/software-picker.js" defer></script>
