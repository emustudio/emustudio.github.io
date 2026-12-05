---
layout: default
title: Memory "byte-mem"
nav_order: 5
parent: BrainDuck
permalink: /brainduck/byte-mem
---

{% include analytics.html category="BrainDuck" %}

# Memory `byte-mem`

BrainDuck stores the compiled program and the brainfuck tape in one `byte-mem` memory of 65,536 bytes. This page
explains how the two regions are laid out and where to find the memory controls.

## Find the program and the tape

The compiled program and the tape share one address space, so you can inspect both in the same memory window:

1. **Program.** The program starts at address `0` and ends with a halt byte (`0`).
2. **Tape.** On reset, the CPU sets the data pointer `P` to the address right after that halt byte.
3. **Free cells.** Every cell from `P` to the end of memory is tape space, initially zero.

After you reset the virtual computer, open the memory window and go to the address shown as **P** in the
[CPU panel]({{ site.baseurl }}/brainduck/cpu). That cell is the first tape cell.

{: .warning}
The tape is not protected from the program. Moving the data pointer below its start address (`<`) lets the program
overwrite its own instructions.

## Use the memory window

The memory window lets you inspect and edit cells, load and save memory images, and search for text or bytes.
BrainDuck uses the same `byte-mem` plugin as other virtual computers; see the
[full byte-mem guide]({{ site.baseurl }}/altair8800/byte-mem) for every control and configuration key, including memory
size, startup images, ROM ranges, and banks.

{: .note}
BrainDuck programs normally use a single writable bank. Leave ROM ranges and banks unset unless you need them.
