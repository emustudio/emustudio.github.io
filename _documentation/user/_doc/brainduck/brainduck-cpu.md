---
layout: default
title: CPU "brainduck-cpu"
nav_order: 4
parent: BrainDuck
permalink: /brainduck/cpu
---

{% include analytics.html category="BrainDuck" %}

# CPU "brainduck-cpu"

Use the CPU status panel to follow BrainDuck's instruction pointer, data pointer, and active cell. Step through a short program to see how each instruction changes the tape.

![BRAINDUCK CPU and memory layout]({{ site.baseurl }}/assets/computer-schemas/BrainDuck.png)

The program which is going to be executed is read from the operating memory, so the CPU must be connected with
memory (`byte-mem`) to work properly.

Connect one I/O device, normally `vt100-terminal`, to run programs that read input or write output.

The CPU status panel appears on the **Emulator** tab in the main window.

- Executes the eight brainfuck commands with wrapping byte arithmetic.
- Reads and writes bytes through the attached terminal.
- Supports breakpoints and jumping to a specific address. Jumping into the middle of a program can leave its data pointer and loop state inconsistent.

## Status panel

In the following image, you can see the status panel of `brainduck-cpu`.

![BrainDuck CPU status panel]({{ site.baseurl }}/assets/brainduck/status-panel.png?capture=2){: style="max-width: 520px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **IP**. Inspect the next program instruction address. |
| <span class="circle">2</span> | **P**. Inspect the data pointer. |
| <span class="circle">3</span> | **Pointee**. Inspect the byte at the data pointer. |
| <span class="circle">4</span> | **Runtime status**. Inspect measured execution time and the current loop nesting level. |
| <span class="circle">5</span> | **Memory preview**. Inspect nearby data cells. |

It is split into three parts. Within the 'Internal status' part, there is shown content of registers `IP` and `P`.
Register `IP` does not have a counterpart in brainfuck. IP stands for "instruction pointer". The content is pointing at
the next instruction being executed. Register `P` is commonly known from brainfuck. It is a pointer to data.

There is the measured execution time, which is reset when the user starts the program and stopped when either the
program stops or the user stops it.

Loop level shows the depth level of brainfuck loop the program is in. For example, if instruction pointer points into
the middle of the program `[[-]]`, to the `-` instruction, the loop level is 2.

## Running brainfuck programs

**Save & Compile source file** resets the CPU automatically after compilation. If you load a compiled memory image
directly or invoke a compiler outside this workflow, reset the CPU before running it. Otherwise, register `P` can
still point into the new program, and data writes can overwrite its instructions.

Reset scans from the program's start address for the first memory cell containing `0`, then places `P` immediately
after it. In BrainDuck machine code, `0` is the halt instruction that terminates a compiled program.

## Configuration

This plugin has no plugin-specific configuration keys.
