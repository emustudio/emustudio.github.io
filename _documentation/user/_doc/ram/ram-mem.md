---
layout: default
title: Memory "ram-mem"
nav_order: 5
parent: RAM
permalink: /ram/ram-mem
---

{% include analytics.html category="RAM" %}

# Memory "ram-mem"

Open the memory window to inspect the compiled program: its instructions, addresses, and labels. You can also load a
compiled program or save the current one.

The memory holds only the program, one instruction in each of its 65,536 cells. Registers, input, and output are on
[abstract tapes]({{ site.baseurl }}/ram/abstract-tape).

## Original manuals

- [Stephen Cook and Robert Reckhow, Time Bounded Random Access Machines (1973)](https://www.cs.toronto.edu/~sacook/homepage/rams.pdf)

## RAM program memory Window

To open the window, click **Show operating memory** in the toolbar of the **Emulator** tab.

<figure class="guide-screenshot" style="--screenshot-width: 380px">
  <img src="{{ site.baseurl }}/assets/ram/ram-memory.png" alt="RAM program memory window with the toolbar, the program input 8, and the addresses, labels, and instructions of the factorial example">
  <span class="circle" style="left: 34%; top: 5.5%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 22%; top: 12%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 41%; top: 18%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 79%; top: 18%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Toolbar**. **Load image** opens a compiled program, **Dump** saves the memory to a file, and **Erase** removes the program. |
| <span class="circle">2</span> | **Input**. The `<input>` symbols of the program. **(from the tape)** means that the program has none and reads what is on the input tape. |
| <span class="circle">3</span> | **Address** and **Label**. The position of the instruction and its label in the source. |
| <span class="circle">4</span> | **Instruction**. The instruction with its operand. Jumps show the label of their target. |

The window is read-only. To change an instruction, edit the source, then
[compile and load it]({{ site.baseurl }}/application/main-window#compile-and-load-a-program) again.

### Load a compiled program

1. Click **Load image** or press <kbd>Ctrl</kbd>+<kbd>O</kbd>.
2. Choose a `.bram` file. The program replaces the previous one, and emuStudio resets the CPU.
3. Click **Run** or **Step** in the **Emulator** tab. The program starts at address 0.

The program stays in memory after a reset, so you can run it again without loading.

### Save the program

1. Click **Dump** or press <kbd>Ctrl</kbd>+<kbd>S</kbd>.
2. Choose the format by the file extension: `.bram` creates an image that you can load later, and `.txt` creates a
   readable listing.

## Configuration

This plugin has no plugin-specific configuration keys.
