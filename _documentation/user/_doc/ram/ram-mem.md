---
layout: default
title: Memory "ram-mem"
nav_order: 4
parent: RAM
permalink: /ram/ram-mem
---

{% include analytics.html category="RAM" %}

# Memory "ram-mem"

RAM program memory holds instructions, and the storage tape holds data registers. Open the memory window to inspect the compiled program, its labels, and instruction addresses.

## Original manuals

- [Stephen Cook and Robert Reckhow, Time Bounded Random Access Machines (1973)](https://www.cs.toronto.edu/~sacook/homepage/rams.pdf)

## RAM program memory Window

<figure class="guide-screenshot" style="--screenshot-width: 420px">
  <img src="{{ site.baseurl }}/assets/ram/ram-memory.png" alt="RAM program memory with compiled addresses, labels, and instructions">
  <span class="circle" style="left: 10%; top: 5%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 28%; top: 19%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 70%; top: 20%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Toolbar**. Load a compiled memory image or erase the program. |
| <span class="circle">2</span> | **Address and label**. Locate an instruction in program memory. |
| <span class="circle">3</span> | **Instruction**. Read the assembled instruction. |

1. Compile your source file or choose **Load image file…** in the memory window to load a compiled program.
2. Open **Emulator → Show memory…** to inspect program addresses, labels, and decoded instructions.
3. Use **Erase memory** to clear the program. To change an instruction, edit the source and compile again.

See [Abstract tapes]({{ '/ram/abstract-tape' | relative_url }}) for the storage, input, and output tapes.

## Configuration

| Setting | Default | Description |
| --- | --- | --- |
| `imageName0` | — | Compiled RAM image to load initially. Type is string. |
