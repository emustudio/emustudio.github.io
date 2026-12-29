---
layout: default
title: Memory "ssem-mem"
nav_order: 5
parent: SSEM
permalink: /ssem/ssem-mem
---

{% include analytics.html category="SSEM" %}

# Memory "ssem-mem"

Use the SSEM memory window to inspect and edit the 32-word Williams–Kilburn store, or to load and save its image. Each
word appears as a bit pattern, a number, and text. This page first explains how the store holds a word, and then how to
use the window.

SSEM (1948), a von-Neumann computer, from United Kingdom, used the world's first **random-access** memory called Williams 
or [Williams-Kilburn][tube]{:target="_blank"} tube. It was bit-controlled memory, i.e. the smallest unit was a bit.

The Williams-Kilburn tube stores bits as electrical charge patterns on a cathode-ray tube's surface. A pickup plate
reads the charge, and periodic refresh restores it. This is volatile storage: it requires power and refresh to retain
data. The emulated memory needs no refresh, and it keeps its contents when you reset the CPU.

[EDSAC][edsac]{:target="_blank"} (1949) used sequential memory. Its design drew on von Neumann's
[*First Draft of a Report on the EDVAC*][edvac]{:target="_blank"}.

SSEM memory has 32 words, called store lines. Each line has 32 bits, or 4 bytes, although the word "byte" was
[formed later][byte]{:target="_blank"}. A line holds one instruction or one data word.

The store shows the least significant bit on the **left**. For example, today we write the number `3` in binary as `011`,
but the SSEM store shows it as `110`.

An instruction uses the following fields within a memory word:

| Bits | 0–4 | 5–12 | 13–15 | 16–31 |
|:-----|:----|:-----|:------|:------|
| Use | Line (`LLLLL`) | Unused | Opcode (`III`) | Unused |

Bits `LLLLL` hold the store line that the instruction works with. Bits `III` hold the
[opcode]({{ site.baseurl }}/ssem/ssem-cpu#instruction-encoding). The CPU ignores the other bits, so programs often keep data or pictures
in them.

## Original manuals

- [University of Manchester archive of the Baby and the original program](https://curation.cs.manchester.ac.uk/computer50/www.computer50.org/mark1/new.baby.html)
- [Computer Conservation Society SSEM notes and software archive](https://computerconservationsociety.org/software/ssem/base.htm)
- [University of Edinburgh SSEM circuit, instruction, and program notes](https://homepages.inf.ed.ac.uk/rni/hase/models/mu_baby/index.html)

<span id="load-and-edit-store-words"></span>

## SSEM memory Window

Click **Show operating memory** in the toolbar of the **Emulator** tab. The following image shows the bundled
`addition.ssem` before it stores the result in line 31:

![SSEM memory window with the addition program in lines 1 to 6 and the numbers 5 and 3 in lines 29 and 30]({{ site.baseurl }}/assets/ssem/ssem-memory.png){: style="max-width: 944px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Toolbar**. From left to right: **Load image**, **Dump**, and **Erase**. |
| <span class="circle">2</span> | **Bit columns**. A dot marks a set bit. The columns `L` hold the store line of an instruction, and the columns `I` hold its opcode. |
| <span class="circle">3</span> | **Hex, Dec, and Char**. The same word as a hexadecimal number, a signed decimal number, and four characters. |

### Edit a store line

Pause the emulation first, so that the program does not overwrite your change. Then edit single bits or the whole word:

1. Find the line to change. Use the arrow keys to move between cells.
2. To invert a bit, double-click it or press <kbd>Enter</kbd>.
3. To replace the whole word, double-click its **Hex**, **Dec**, or **Char** cell, type the new value, and press
   <kbd>Enter</kbd>. The other columns update to show the same word.

**Hex** and **Dec** accept the same input: a decimal number, such as `32` or `-8`, or a hexadecimal number with the prefix
`0x`, such as `0x20`. **Char** accepts up to four characters.

### Load, save, or erase the store

The toolbar works with the whole store:

- **Load image** (<kbd>Ctrl</kbd>+<kbd>O</kbd>) opens a `.bssem` file from the
  [assembler]({{ site.baseurl }}/ssem/as-ssem#command-line) or from **Dump**. It replaces the store and resets the CPU to the start of
  the program.
- **Dump** (<kbd>Ctrl</kbd>+<kbd>S</kbd>) saves the store. Choose `.bssem` to load it again later, or `.txt` to read it as
  text with four hexadecimal bytes for each line.
- **Erase** sets all bits to 0.

## Configuration

This plugin has no plugin-specific configuration keys.

[tube]: https://en.wikipedia.org/wiki/Manchester_Small-Scale_Experimental_Machine#Williams-Kilburn_tube
[edsac]: https://en.wikipedia.org/wiki/EDSAC
[byte]: https://en.wikipedia.org/wiki/Byte#Etymology_and_history
[edvac]: https://en.wikipedia.org/wiki/First_Draft_of_a_Report_on_the_EDVAC
