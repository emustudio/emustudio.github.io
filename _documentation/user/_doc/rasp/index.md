---
layout: default
title: RASP
description: "Random Access Stored Program (RASP) machine emulator in emuStudio — study von Neumann architecture with this abstract computer simulator."
nav_order: 9
has_children: true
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

## How RASP works

A RASP consists of four parts: an input tape, an output tape, a shared memory, and a control unit. The following figure
shows how they connect:

![RASP machine]({{ site.baseurl }}/assets/rasp/rasp-machine.svg){: width="65%"}

- **Input tape** (read-only): Holds the input values. The reading head (R) marks the next value; each read advances
  it, and it never moves back.
- **Output tape** (write-only): Collects the results. The writing head (W) marks the next empty cell; each write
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

In short, RASP shows how a stored-program computer behaves when code and data are just numbers in one memory. The next
section maps each part of the model to an emuStudio plugin.

## RASP in emuStudio

The RASP virtual computer in emuStudio consists of the following plugins:

- `raspc-rasp`: [Compiler]({{ site.baseurl }}/rasp/raspc-rasp) of the RASP language, a simple assembly-like language
- `rasp-cpu`: [Control unit]({{ site.baseurl }}/rasp/rasp-cpu) that executes the program
- `rasp-mem`: [Shared memory]({{ site.baseurl }}/rasp/rasp-mem) for the program and registers
- `abstract-tape`: [Tape device]({{ site.baseurl }}/ram/abstract-tape) used for input and output. The computer configuration
  uses two instances of it, one for each tape.

Open the RASP virtual computer using the bundled computer config file `RandomAccessStoredProgramRASP.toml`. View the
computer schema or change the computer configuration in the
[schema editor]({{ site.baseurl }}/application/computer-schema):

![RASP computer schema]({{ site.baseurl }}/assets/rasp/rasp-schema.png?capture=2){:style="max-width:561px; width:100%"}

The compiler connects to `rasp-mem`, because it loads compiled programs directly into memory. The CPU connects to the
memory and to both tapes.

[von-neumann]: https://en.wikipedia.org/wiki/Von_Neumann_architecture
