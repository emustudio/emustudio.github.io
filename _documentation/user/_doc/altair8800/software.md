---
layout: default
title: Original software
nav_order: 1
parent: MITS Altair8800
permalink: /altair8800/software
---

{% include analytics.html category="Altair8800" %}

# Original software for MITS Altair8800

The Altair software library ranges from tiny ROM monitors to disk operating systems with memory banks, and to games played on
the front-panel lamps. This page explains which computer to choose and gives steps for each program.

The disk and tape images come from these archives:

- [Altair and CP/M software archive from Peter Schorn](https://schorn.ch/altair_3.php){:target="_blank"}
- [Altair Clone downloads](https://altairclone.com/downloads/){:target="_blank"}
- [DeRamp’s Altair software collection](https://deramp.com/downloads/altair/software/){:target="_blank"}

## Choose a computer

The software was written for two kinds of machines, and emuStudio has a computer for each of them:

- **MITS Altair8800 (Z80)** runs the disks from Peter Schorn's archive. They were made for the SIMH AltairZ80 emulator and
  need its [pseudo device]({{ site.baseurl }}/altair8800/simh-pseudo). Most CP/M programs on this page use it.
- **MITS Altair8800** with the Intel 8080 runs the original MITS software: BASIC, Altair DOS, and the ROM monitors. It has
  the [front panel]({{ site.baseurl }}/altair8800/altair8800-frontpanel), whose sense switches tell this software which
  terminal to use.

Both computers have a boot ROM at `FF00h` and a CP/M 2.2 disk in drive A, so you can [start CP/M](#cpm-22) without a
download.

{: .warning}
Programs write to the mounted disks. Work on copies of the downloaded images.

## Choose a program

Select a category and a program to see what it is and how to start it.

<div data-software-guide data-software-permalinks markdown="1">
  <div class="software-picker">
    <label for="software-category">Category</label>
    <select id="software-category">
      <option value="">Select category</option>
    </select>
    <label for="software-entry">Software</label>
    <select id="software-entry">
      <option value="">Select software</option>
    </select>
  </div>

<article id="run-cpm22" data-category="Operating systems" data-software="CP/M 2.2" markdown="1">

## How to run CP/M 2.2 in MITS Altair8800<span id="cpm-22"></span>

Digital Research’s CP/M 2.2 gave 8-bit computers a common set of disk commands and a home for applications such as WordStar and Ladder. A drive letter selects the disk, and numbered user areas divide the files on that disk into groups. At `A>`, enter `DIR` to list files or type a program name to start it.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 1044px">
  <img src="{{ site.baseurl }}/assets/altair8800/software-cpm22.png" alt="CP/M 2.2 listing files in emuStudio">
  <span class="circle" style="left: 41%; top: 28.5%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 41%; top: 41%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 13.06%; top: 97.25%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Command**. `DIR` lists the files of the disk in drive A. |
| <span class="circle">2</span> | **Prompt**. CP/M waits for the next command. |
| <span class="circle">3</span> | **Waiting for input**. The lamp is lit when the program waits for a key. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **LSI ADM-3A terminal**
in **Plugin windows** and press <kbd>Enter</kbd>. <kbd>F12</kbd> returns to the main screen.

<figure class="guide-screenshot" style="--screenshot-width: 759px">
  <img src="{{ site.baseurl }}/assets/altair8800/adm3a-terminal.png" alt="CP/M 2.2 listing files in the ADM-3A window of the terminal version">
  <span class="circle" style="left: 9.4%; top: 15%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 5.8%; top: 29.8%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 26%; top: 85.4%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Command**. `DIR` lists the files of the disk in drive A. |
| <span class="circle">2</span> | **Prompt**. CP/M waits for the next command. |
| <span class="circle">3</span> | **Waiting for input**. The lamp `●` is lit when the program waits for a key. |

</div>
</div>

emuStudio includes this system. The disk is already mounted in both Altair computers, and the boot ROM is in the memory.

1. [Open the computer]({{ site.baseurl }}/application/opening-computer) **MITS Altair8800** or **MITS Altair8800 (Z80)**.
1. Click **Reset emulation**, then **Jump to address**. Enter `0xFF00`, the address of the boot ROM, and click **Run**. The terminal shows `64K CP/M 2.2 for emuStudio` and the prompt `A>`.
1. At `A>`, enter `DIR`. Use `DIR B:` to list another mounted disk without changing drives. Use `USER 1` for user area 1 and `USER 0` to return.

Schorn's [CP/M 2.2](https://schorn.ch/cpm/zip/cpm2.zip){:target="_blank"} has more programs, for example the M80 assembler and Ladder. The recipes on this page use its `cpm2.dsk` as the boot disk. Mount it in drive A: in the [88-floppy window]({{ site.baseurl }}/altair8800/88-floppy#mount-a-disk-image) of **MITS Altair8800 (Z80)** and start it the same way.

### Troubleshooting {#troubleshooting-cpm22}

- **No `A>` prompt.** Check that drive A: holds the system disk with 32 sectors per track and 137 bytes per sector.
- **CP/M replies with the program name followed by `?`.** Run `DIR` on the drive that holds the program. If you switched user areas, enter `USER 0` and check for the file again.

[CP/M 2.2 manual](https://deramp.com/downloads/altair/software/manuals/CPM%202.2%20Manual.pdf){:target="_blank"}

</article>

{% for section in site.data.altair-software %}
{% for recipe in section.programs %}
{% include altair-software/recipe.html recipe=recipe category=section.category %}
{% endfor %}
{% endfor %}

</div>

<script src="{{ site.baseurl }}/assets/software-picker.js" defer></script>
