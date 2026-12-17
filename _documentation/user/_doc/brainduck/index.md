---
layout: default
title: BrainDuck
description: "BrainDuck (Brainfuck) emulator in emuStudio — a Turing-complete abstract computer with minimalistic 8-instruction programming language."
nav_order: 7
has_children: true
has_toc: false
permalink: /brainduck/
---

{% include analytics.html category="BrainDuck" %}

# BrainDuck

Open **BrainDuck** to run brainfuck programs. The virtual computer combines a compiler, a byte-addressed tape and a VT100 terminal. Start with the bundled greeting, then step through its eight instruction types.

BrainDuck is an abstract computer for running [brainfuck][brainfuck]{:target="_blank"} programs in emuStudio.
[Urban Müller][miller]{:target="_blank"} designed brainfuck around eight instructions and a data pointer. BrainDuck
compiles those instructions into machine code and adds `;` as an explicit halt instruction.

BrainDuck architecture is just a name for virtual computer in emuStudio, and consists of these plugins:

- `brainc-brainduck`: Compiler for the eight brainfuck instructions and `;` (halt)
- `brainduck-cpu`: Brainfuck emulator acting like CPU with two registers
- `byte-mem`: Virtual operating memory which holds both compiled brainfuck program and data
- `vt100-terminal`: Virtual terminal for displaying the output and requesting for input.

BrainDuck is implemented as a [von Neumann][vonneumann]{:target="_blank"} computer: program and data share the same memory.

As implementing a brainfuck interpreter, one must deal with several [portability issues][portability]{:target="_blank"},
which include:

- Memory cell size (`byte`)
- Memory size (number of memory cells) (by default 65536 when using `byte-mem`)
- End-of-line code (0x0A is simulating both CRLF, 0x0D is just CR)
- End-of-file behavior (no EOF byte is appended in headless mode; input waits after the file's queued bytes are exhausted)

![BrainDuck running in emuStudio]({{ site.baseurl }}/assets/brainduck/vt100-terminal.png)

## Supported in emuStudio

![Computer schema for BrainDuck]({{ site.baseurl }}/assets/computer-schemas/BrainDuck.png)

The compiler and CPU share byte memory. The terminal supplies input and displays program output.

| Item | Notes |
| --- | --- |
| [`brainc-brainduck`]({{ site.baseurl }}/brainduck/compiler) | Translates brainfuck source into instructions for the BrainDuck CPU. Provides syntax highlighting in the source editor and can produce a binary from the command line. |
| [`brainduck-cpu`]({{ site.baseurl }}/brainduck/cpu) | Executes BrainDuck instructions compiled from brainfuck source. The CPU moves a data pointer across byte memory and uses the connected terminal for input and output. The status panel shows the instruction pointer, data pointer, and active cell. |
| [`byte-mem`]({{ site.baseurl }}/brainduck/byte-mem) | Holds the machine’s byte-addressable RAM and any configured image data. |
| [`vt100-terminal`]({{ site.baseurl }}/brainduck/terminal) | Emulates a DEC VT100 text terminal with ANSI cursor and screen controls. Use it to type into guest programs and view their output. The terminal also supports file-based input and output. |

## Original manuals

- [Urban Müller’s original brainfuck distribution and examples](https://aminet.net/package/dev/lang/brainfuck-2)
- [DEC VT100 user and technical documentation](https://vt100.net/)

[brainfuck]: http://en.wikipedia.org/wiki/Brainfuck
[miller]: http://esolangs.org/wiki/Urban_M%C3%BCller
[vonneumann]: http://en.wikipedia.org/wiki/Von_Neumann_architecture
[portability]: http://en.wikipedia.org/wiki/Brainfuck#Portability_issues
