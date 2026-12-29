---
layout: default
title: RASP
description: "Random Access Stored Program (RASP) machine emulator in emuStudio — study von Neumann architecture with this abstract computer simulator."
nav_order: 9
has_children: true
has_toc: false
permalink: /rasp/
---

{% include analytics.html category="RASP" %}

# Random-Access Stored Program (RASP)

Open **Random-Access Stored Program (RASP)** to study programs that share memory with their data. Step through an
example and watch the memory, the input tape, and the output tape change together.

This page first explains the RASP model and its parts. It then shows how emuStudio builds the virtual computer from plugins.

A Random-Access Stored Program machine (RASP) is an abstract computer for studying the
[von Neumann architecture][von-neumann]{:target="_blank"} without the details of real hardware. It extends the
[Random Access Machine (RAM)]({{ site.baseurl }}/ram/) with one key change: the program is stored in the same memory as
its data. Because of that, a running program can read and rewrite its own instructions.

![RASP machine]({{ site.baseurl }}/assets/rasp/rasp-machine.svg){: width="65%"}


## Supported in emuStudio

![Computer schema for Random-Access Stored Program (RASP)]({{ site.baseurl }}/assets/computer-schemas/RandomAccessStoredProgramRASP.png){: style="max-width: 672px; width: 100%; height: auto;" }

The compiler loads programs into the memory, and the CPU keeps its registers there too. The CPU also works with two
tapes, and the label of each connection gives the tape its role: `input` holds the input numbers and `output` the results.

| Item | Notes |
| --- | --- |
| [`raspc-rasp`]({{ site.baseurl }}/rasp/raspc-rasp) | Assembles programs for the abstract Random Access Stored Program (RASP) machine. Use labels and directives to place instructions and data in shared memory, or assemble from the command line to create a program image. |
| [`rasp-cpu`]({{ site.baseurl }}/rasp/rasp-cpu) | Runs programs for the abstract Random Access Stored Program (RASP) machine. It fetches instructions and data from shared memory and uses separate tapes for input and output. The status panel shows the accumulator and the next instruction. |
| [`rasp-mem`]({{ site.baseurl }}/rasp/rasp-mem) | Stores a RASP program and its data in the same memory. Use the memory window to inspect or edit the cells, or load and save a compiled program image. Changes can affect either instructions or data. |
| [`abstract-tape`]({{ site.baseurl }}/ram/abstract-tape) | Two instances provide the input tape and the output tape. Edit the numbers in the tape windows, or read them from a file. |

## How RASP works

A RASP consists of four parts: an input tape, an output tape, a shared memory, and a control unit. The
[figure at the top of this page](#random-access-stored-program-rasp) shows how they connect.

- **Input tape** (read-only): Holds the input values. The reading head marks the next value; each read advances
  it, and it never moves back.
- **Output tape** (write-only): Collects the results. The writing head marks the next empty cell; each write
  advances it, and it never moves back.
- **Memory** (read/write): Holds both the program and the registers. Each cell has a numeric _address_. An instruction
  with an operand occupies two adjacent cells, the opcode followed by the operand; `HALT` occupies one cell.
- **Control unit**: Fetches instructions from memory and executes them, reading and writing the tapes and memory.

Memory cell 0 holds register _R<sub>0</sub>_, the **accumulator**. Most instructions use it as an implicit operand or
as the destination for their result. For example, `ADD 3` adds _R<sub>3</sub>_ to the accumulator, and `JZ` jumps only
when the accumulator is zero.

Unlike RAM, RASP has no indirect addressing. A program achieves the same effect by storing a new address into the
operand cell of a later instruction.

{: .warning }
Registers and program share memory. Writing to a register whose address overlaps the program changes its instructions
or operands. By default, programs start at address 20, which leaves addresses 0–19 free for registers. See the
compiler's [ORG section]({{ site.baseurl }}/rasp/raspc-rasp#org-section) to change it.

{: .note }
emuStudio limits values to signed 32-bit integers. Check the compiler's
[numeric limits]({{ site.baseurl }}/rasp/raspc-rasp#numeric-limits) before using large values.

In short, RASP shows how a stored-program computer behaves when code and data are just numbers in one memory. The table
in [Supported in emuStudio](#supported-in-emustudio) maps each part of the model to a plugin. To try the machine, run the
[factorial example]({{ site.baseurl }}/rasp/software#run-factorial).

## Original manuals

- [Calvin Elgot and Abraham Robinson, Random-Access Stored-Program Machines (1964)](https://research.ibm.com/publications/random-access-stored-program-machines-an-approach-to-programming-languages)
- [Stephen Cook and Robert Reckhow, Time Bounded Random Access Machines (1973)](https://www.cs.toronto.edu/~sacook/homepage/rams.pdf)

[von-neumann]: https://en.wikipedia.org/wiki/Von_Neumann_architecture
