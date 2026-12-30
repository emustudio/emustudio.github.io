---
layout: default
title: CPU "brainduck-cpu"
nav_order: 4
parent: BrainDuck
permalink: /brainduck/cpu
---

{% include analytics.html category="BrainDuck" %}

# CPU "brainduck-cpu"

Run a brainfuck program and follow the instruction pointer, the data pointer, and the current cell in the CPU status panel.
Step through a short program to see how each instruction changes the tape.

![BrainDuck computer schema with the CPU connected to byte memory and the VT100 terminal]({{ site.baseurl }}/assets/computer-schemas/BrainDuck.png){: style="max-width: 389px; width: 100%; height: auto;" }

The CPU reads both the program and the data from `byte-mem`. It exchanges bytes with one device, normally
`vt100-terminal`. Without a device, `,` stores 0 and `.` has no effect.

- Executes the eight brainfuck instructions and the halt instruction.
- Supports breakpoints, stepping, and a jump to an address.
- Runs repeated instructions and simple loops at once, so long programs finish sooner. Stepping still executes one
  instruction at a time.

## Run a program

After you [compile the source]({{ site.baseurl }}/brainduck/compiler), load it and reset the CPU:

1. Click **Load to memory** below the source. emuStudio copies the program into memory.
2. Switch to **Emulator** and click **Reset**. The CPU finds the end of the program, sets `P` to the next cell, and clears
   the rest of memory.
3. Click **Run**. After the program ends, the run state changes to **stopped**.

{: .warning}
Do not skip the reset. Without it, `P` can point into the new program, and the program overwrites its own instructions.

To run the program again, start with **Reset**; you do not need to load it. Load it again only if it changed its own
instructions.

## Status panel

The status panel is on the right side of the **Emulator** tab. The following image shows a
[program that prints one letter]({{ site.baseurl }}/brainduck/examples#print-one-letter), paused inside its loop.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 376px">
  <img src="{{ site.baseurl }}/assets/brainduck/status-panel.png" alt="BrainDuck CPU status panel with IP equal to 000D, P equal to 001A, the current cell 0B, loop level 1, the breakpoint state, and the next instruction +">
  <span class="circle" style="left: 9.61%; top: 17.79%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 49.78%; top: 17.79%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 19.19%; top: 30.29%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 25.04%; top: 27.16%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 41.53%; top: 57.81%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 17.59%; top: 87.24%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **IP**. The instruction pointer: the address of the next instruction. |
| <span class="circle">2</span> | **P**. The data pointer: the address of the current cell. |
| <span class="circle">3</span> | **(P)**. The byte in the current cell. |
| <span class="circle">4</span> | **Loop level**. The number of loops around the next instruction. For example, it is 2 at `-` in `[[-]]`. |
| <span class="circle">5</span> | **Run state**. **breakpoint** means that the CPU is paused and you can step or run. **stopped** means that the program ended; reset the CPU to run it again. |
| <span class="circle">6</span> | **Next**. The instruction at the address in **IP**, with its meaning in C. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), the same values are in the
**CPU** section at the right side of the window.

<figure class="guide-screenshot" style="--screenshot-width: 399px">
  <img src="{{ site.baseurl }}/assets/brainduck/status-panel-terminal.png" alt="CPU section of the terminal version with IP equal to 0x000D, P equal to 0x001A, the current cell 0x0B, loop level 1, the breakpoint state, and the next instruction +">
  <span class="circle" style="left: 49.4%; top: 27.1%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 49.4%; top: 37%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 44.9%; top: 46%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 38.1%; top: 54%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 58.4%; top: 65.8%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 53.9%; top: 81.7%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **IP**. The instruction pointer: the address of the next instruction. |
| <span class="circle">2</span> | **P**. The data pointer: the address of the current cell. |
| <span class="circle">3</span> | **(P)**. The byte in the current cell. |
| <span class="circle">4</span> | **Loop level**. The number of loops around the next instruction. |
| <span class="circle">5</span> | **State**. **breakpoint** means that the CPU is paused and you can step or run. **stopped** means that the program ended. |
| <span class="circle">6</span> | **Next**. The instruction at the address in **IP**, with its meaning in C. |

</div>
</div>

**IP**, **P**, and **(P)** are hexadecimal; the loop level is decimal. The fields are empty while the program runs; click
**Pause** to see them.

### Watch other cells

The panel shows only the current cell. Choose one of two ways to see the others:

- **Memory window**. [Open byte memory]({{ site.baseurl }}/brainduck/byte-mem#byte-memory-window) to see the whole tape.
- **Watches**. Type an expression in **Watches** to follow one value. `mem(p)` is the current cell and `mem(p + 1)` is the
  next one.

## Fix a program that stops with an error

Two errors can stop a brainfuck program. Pause or step near the address in **IP** to find the cause:

- **Unknown instruction**. A bracket has no matching partner, or the program changed its own instructions.
- **Address fallout**. The program moved `P` below address 0 or beyond the end of memory. A missing `<` or `>` in a loop is
  a common cause.

## Configuration

This plugin has no plugin-specific configuration keys.
