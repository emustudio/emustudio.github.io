---
layout: default
title: Memory "rasp-mem"
nav_order: 4
parent: RASP
permalink: /rasp/rasp-mem
---

{% include analytics.html category="RASP" %}

# Memory "rasp-mem"

Open the memory window to inspect a RASP program together with its registers, and to change both. You can also load a
compiled program or save the current one.

The memory has 65,536 cells, each with a signed 32-bit number. The program and the registers share it: register
_R<sub>i</sub>_ is the cell at address _i_. Input and output are on [abstract tapes]({{ site.baseurl }}/ram/abstract-tape).

## Original manuals

- [Calvin Elgot and Abraham Robinson, Random-Access Stored-Program Machines (1964)](https://research.ibm.com/publications/random-access-stored-program-machines-an-approach-to-programming-languages)
- [Stephen Cook and Robert Reckhow, Time Bounded Random Access Machines (1973)](https://www.cs.toronto.edu/~sacook/homepage/rams.pdf)

## RASP memory Window

To open the window, click **Show operating memory** in the toolbar of the **Emulator** tab. The following image shows the
factorial example before it runs. Addresses 0–4 are free for registers and the program starts at address 5.

<figure class="guide-screenshot" style="--screenshot-width: 440px">
  <img src="{{ site.baseurl }}/assets/rasp/rasp-memory.png?capture=2" alt="RASP memory window with the toolbar, the program input, and the addresses, labels, values, and instructions of the factorial example">
  <span class="circle" style="left: 29%; top: 4.8%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 39%; top: 10.4%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 35%; top: 15.7%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 50%; top: 15.7%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 89%; top: 15.7%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Toolbar**. **Load image** opens a compiled program, **Dump** saves the memory to a file, and **Erase** sets all cells to 0 and removes the labels. |
| <span class="circle">2</span> | **Input**. The `<input>` values of the program. **(from the tape)** means that the program has none and reads what is on the input tape. |
| <span class="circle">3</span> | **Address** and **Label**. The position of the cell and its label in the source. |
| <span class="circle">4</span> | **Value**. The number in the cell: a register, an operation code, or an operand. You can edit it. |
| <span class="circle">5</span> | **Instruction**. The instruction that starts in the cell. Its operand is in the next cell. Jumps show the address of their target. |

The table ends at the last used cell.

<span id="edit-a-memory-word"></span>

### Edit a memory cell

1. Click **Pause** in the **Emulator** tab if the program is running.
2. Double-click the cell in the **Value** column, or select it and press <kbd>Enter</kbd>.
3. Type a number and press <kbd>Enter</kbd>. You can use a minus sign and the same
   [number formats]({{ site.baseurl }}/rasp/raspc-rasp#numeric-limits) as in the source. If the text is not a valid
   number, a message appears and the cell keeps its value.
4. Check the **Instruction** column. If you changed the program, it shows the new instruction.

The following image shows the operation code at address 27 before the change is confirmed. The number `7` means `ADD =`
and `9` means `SUB =`, so the instruction `add =1` becomes `sub =1`.

![Editing the value at address 27, with 9 typed in the cell of the instruction add =1]({{ site.baseurl }}/assets/rasp/rasp-memory-edit.png?capture=2){: style="max-width: 440px; width: 100%; height: auto;" }

{: .warning}
An invalid operation code stops the program with **instruction fallout**. A reset does not restore the original value.
Load the program again to get it back.

### Load a compiled program

1. Click **Load image** or press <kbd>Ctrl</kbd>+<kbd>O</kbd>.
2. Choose a `.brasp` file. The program replaces the previous content, and emuStudio resets the CPU.
3. Click **Run** or **Step** in the **Emulator** tab. The program starts at its first instruction.

The memory keeps its content after a reset, so you can run the program again without loading. The registers also keep
their values, and so does any instruction that the program changed.

### Save the memory

1. Click **Dump** or press <kbd>Ctrl</kbd>+<kbd>S</kbd>.
2. Choose the format by the file extension: `.brasp` creates an image that you can load later, and `.txt` creates a
   readable listing.

## Configuration

This plugin has no plugin-specific configuration keys.
