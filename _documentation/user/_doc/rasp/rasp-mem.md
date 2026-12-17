---
layout: default
title: Memory "rasp-mem"
nav_order: 4
parent: RASP
permalink: /rasp/rasp-mem
---

{% include analytics.html category="RASP" %}

# Memory "rasp-mem"

Inspect the shared program and data words in the RASP memory window. Load a compiled program, select a word to edit it, or clear memory before an experiment.

**Load to memory** in the source editor writes a compiled program into RASP memory. During execution, the CPU reads
instructions and operands from this memory and writes results back to it. Inputs and outputs use the separate tapes.

## Original manuals

- [Calvin Elgot and Abraham Robinson, Random-Access Stored-Program Machines (1964)](https://research.ibm.com/publications/random-access-stored-program-machines-an-approach-to-programming-languages)
- [Stephen Cook and Robert Reckhow, Time Bounded Random Access Machines (1973)](https://www.cs.toronto.edu/~sacook/homepage/rams.pdf)

<span id="edit-a-memory-word"></span>

## RASP memory Window

Open **Emulator → Show memory…**. Use **Load image file…** to load a compiled program or **Clear memory** to clear it.

<figure class="guide-screenshot" style="--screenshot-width: 300px">
  <img src="{{ site.baseurl }}/assets/rasp/rasp-memory.png" alt="RASP memory showing addresses and numeric words">
  <span class="circle" style="left: 25%; top: 5%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 25%; top: 15%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 83%; top: 15%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Toolbar**. Load an image or erase memory. |
| <span class="circle">2</span> | **Address**. Locate the word to inspect. |
| <span class="circle">3</span> | **Numeric value**. Edit the word in the selected row. |

1. Stop or pause execution, then find the address to change.
2. Double-click **Numeric Value**, enter a nonnegative integer, and press Enter. Invalid values leave the word unchanged.
3. Check the updated value before resuming.

{: .warning}
Editing an opcode changes the instruction. For example, changing `7` to `9` replaces `ADD =` with `SUB =`.
An invalid opcode can stop execution with **instruction fallout**.

## Configuration

| Setting | Default | Description |
| --- | --- | --- |
| `imageName0` | — | Compiled RASP image to load initially. Type is string. |
| `dataFileName` | — | File of initial data words. Type is string. |
| `dataAddress` | `0` | First address for initial data words. Type is integer. |
