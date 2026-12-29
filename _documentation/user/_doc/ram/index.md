---
layout: default
title: RAM
description: "Random Access Machine (RAM) emulator in emuStudio — study algorithmic complexity with this Harvard architecture abstract machine simulator."
nav_order: 8
has_children: true
has_toc: false
permalink: /ram/
---

{% include analytics.html category="RAM" %}

# Random Access Machine (RAM)

Open **Random Access Machine (RAM)** to study algorithms on an abstract register machine. The program lives in its own
memory, apart from the data, so you can watch registers and tapes change while the program stays fixed.

This page first explains the RAM model and its parts. It then shows how emuStudio builds the virtual computer from plugins.

A Random Access Machine (RAM) is an abstract machine for studying the time and space complexity of algorithms on
register-based computers. It has the same computational power as a Turing machine, but its directly addressable
registers make programs resemble assembly code. Like the [Harvard architecture][harvard]{:target="_blank"}, RAM stores
the program separately from data, so a program cannot modify its own instructions. Compare it with
[RASP]({{ site.baseurl }}/rasp/), which keeps program and data in the same memory.

![RAM machine]({{ site.baseurl }}/assets/ram/ram-machine.svg){: width="85%"}


## Supported in emuStudio

![Computer schema for Random Access Machine (RAM)]({{ site.baseurl }}/assets/computer-schemas/RandomAccessMachineRAM.png){: style="max-width: 668px; width: 100%; height: auto;" }

The compiler loads programs into the program memory. The CPU works with three tapes, and the label of each connection
gives the tape its role: `storage` holds the registers, `input` the input symbols, and `output` the results.

| Item | Notes |
| --- | --- |
| [`ramc-ram`]({{ site.baseurl }}/ram/ramc-ram) | Assembles programs for the abstract Random Access Machine (RAM). Programs can read and write tapes, address registers directly or indirectly, and jump conditionally. The assembler can save a compiled program image. |
| [`ram-cpu`]({{ site.baseurl }}/ram/ram-cpu) | Runs programs for the abstract Random Access Machine (RAM). It reads instructions from the program memory and uses separate input, output, and register tapes. The status panel shows the accumulator and the next instruction. |
| [`ram-mem`]({{ site.baseurl }}/ram/ram-mem) | Stores the compiled program, one instruction in each cell. Inspect instruction addresses and labels in the memory window, or load and save a compiled program image. The registers are on a separate tape. |
| [`abstract-tape`]({{ site.baseurl }}/ram/abstract-tape) | Three instances provide the registers, the input tape, and the output tape. Edit the symbols in the tape windows, or read them from a file. |

## How RAM works

A RAM consists of five parts: an input tape, an output tape, registers, program memory, and a control unit. The
[figure at the top of this page](#random-access-machine-ram) shows how they connect.

- **Input tape** (read-only): Holds the input symbols. Each read advances the head to the next symbol; the head never
  moves back.
- **Output tape** (write-only): Collects the results. Each write advances the head to the next empty cell; the head
  never moves back.
- **Registers** (read/write): Form the data memory. Registers are numbered from _R<sub>0</sub>_ upward, and this number
  is the register's _address_. The head can jump to any register. The tape starts at _R<sub>0</sub>_ and is unbounded
  above.
- **Program memory** (read-only): Holds a finite, numbered sequence of instructions. The number is the instruction's
  address.
- **Control unit**: Fetches instructions from program memory and executes them, reading and writing the tapes and
  registers.

Register _R<sub>0</sub>_ is the **accumulator**. Most instructions use it as an implicit operand or as the destination
for their result. For example, `ADD 3` adds _R<sub>3</sub>_ to the accumulator, and `JZ` jumps only when the
accumulator is zero.

Because RAM is abstract, it ignores the limits of real hardware. The model assumes that:

- every problem fits in memory, and
- every value fits in a single register, regardless of its size.

{: .note }
emuStudio limits register values to signed 32-bit integers. Check the compiler's
[numeric limits]({{ site.baseurl }}/ram/ramc-ram#numeric-limits) before using large values.

In short, RAM lets you count the steps of an algorithm without modelling hardware details. The table in
[Supported in emuStudio](#supported-in-emustudio) maps each part of the model to a plugin. To try the machine, run the
[factorial example]({{ site.baseurl }}/ram/software).

## Original manuals

- [Stephen Cook and Robert Reckhow, Time Bounded Random Access Machines (1973)](https://www.cs.toronto.edu/~sacook/homepage/rams.pdf)

[harvard]: https://en.wikipedia.org/wiki/Harvard_architecture
