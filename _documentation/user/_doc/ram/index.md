---
layout: default
title: RAM
description: "Random Access Machine (RAM) emulator in emuStudio — study algorithmic complexity with this Harvard architecture abstract machine simulator."
nav_order: 8
has_children: true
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

## How RAM works

A RAM consists of five parts: an input tape, an output tape, registers, program memory, and a control unit. The
following figure shows how they connect:

![RAM machine]({{ site.baseurl }}/assets/ram/ram-machine.svg){: width="85%"}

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

In short, RAM lets you count the steps of an algorithm without modelling hardware details. The next section maps each
part of the model to an emuStudio plugin.

## RAM in emuStudio

The RAM virtual computer in emuStudio consists of the following plugins:

- `ramc-ram`: [Compiler]({{ site.baseurl }}/ram/ramc-ram) of the RAM language, a simple assembly-like language
- `ram-cpu`: [Control unit]({{ site.baseurl }}/ram/ram-cpu) that executes the program
- `ram-mem`: [Program memory]({{ site.baseurl }}/ram/ram-mem)
- `abstract-tape`: [Tape device]({{ site.baseurl }}/ram/abstract-tape) used for the registers, input, and output.
  The computer configuration uses three instances of it, one for each tape.

Open the RAM virtual computer using the bundled computer config file `RandomAccessMachineRAM.toml`. View the
computer schema or change the computer configuration in the [schema editor]({{ site.baseurl }}/application/computer-schema):

![RAM computer schema]({{ site.baseurl }}/assets/ram/ram-schema.png){:style="max-width:561px; width:100%"}

The "->" arrows are in direction of dependency. So for example `ramc-ram` depends on `ram-mem`, because compiled
programs are directly loaded into memory.

The RAM CPU assigns each tape its role at startup.


[harvard]: https://en.wikipedia.org/wiki/Harvard_architecture
