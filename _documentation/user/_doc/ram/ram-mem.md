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

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 349px">
  <img src="{{ site.baseurl }}/assets/ram/ram-memory.png" alt="RAM program memory window with the toolbar, the program input 8, and the addresses, labels, and instructions of the factorial example">
  <span class="circle" style="left: 33.14%; top: 7%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 24%; top: 14%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 34.15%; top: 23.19%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 71.4%; top: 23.19%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Toolbar**. **Load image** opens a compiled program, **Dump** saves the memory to a file, and **Erase** removes the program. |
| <span class="circle">2</span> | **Input**. The `<input>` symbols of the program. **(from the tape)** means that the program has none and reads what is on the input tape. |
| <span class="circle">3</span> | **Address** and **Label**. The position of the instruction and its label in the source. |
| <span class="circle">4</span> | **Instruction**. The instruction with its operand. Jumps show the label of their target. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **RAM program memory**
in **Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window.

<figure class="guide-screenshot" style="--screenshot-width: 462px">
  <img src="{{ site.baseurl }}/assets/ram/ram-memory-terminal.png" alt="RAM program memory window in the terminal version with the buttons, the program input 8, and the addresses, labels, and instructions of the factorial example">
  <span class="circle" style="left: 97.7%; top: 9%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 21.2%; top: 14.4%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 29%; top: 66.1%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 60.7%; top: 33.9%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Buttons**. **Load image** opens a compiled program, **Dump** saves the memory to a file, and **Erase** removes the program. |
| <span class="circle">2</span> | **Input**. The `<input>` symbols of the program. **(from the tape)** means that the program has none and reads what is on the input tape. |
| <span class="circle">3</span> | **Address** and **Label**. The position of the instruction and its label in the source. |
| <span class="circle">4</span> | **Instruction**. The instruction with its operand. Jumps show the label of their target. |

</div>
</div>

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

Set this key in the `[MEMORY.settings]` table of the computer configuration file:

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `image` | `string` | — | Path to a compiled `.bram` program, loaded when the computer opens, so it runs without its source. A relative path starts in `media/`. |

If the file is missing or wrong, an error appears and the memory works without it. Automation stops with the error instead.
