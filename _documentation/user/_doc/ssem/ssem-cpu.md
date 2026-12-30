---
layout: default
title: CPU "ssem-cpu"
nav_order: 4
parent: SSEM
permalink: /ssem/ssem-cpu
---

{% include analytics.html category="SSEM" %}

# CPU Manchester Baby (SSEM)

Step through an SSEM program and follow the accumulator, the current line, and the current instruction in the CPU status
panel. This page describes the panel, the instruction encoding, the debugger symbols, and the CPU frequency setting.

![The SSEM CPU connects to the memory and to the CRT display. The assembler connects to the memory]({{ site.baseurl }}/assets/computer-schemas/SSEMBaby.png){: style="max-width: 600px; width: 100%; height: auto;" }

SSEM is one of the first implementations of the von Neumann computer design. It contained a control unit, an
arithmetic-logic unit (ALU), and a memory with a CRT that showed its contents. The `ssem-cpu` plugin implements the
control unit and the ALU:

- Executes the seven Manchester Baby instructions.
- Runs at 2.8 kHz by default. Each instruction takes four cycles, which gives about 700 instructions per second.
- Shows the accumulator, the control instruction, and the present instruction in the status panel.

## Status panel

The status panel is on the right side of the **Emulator** tab. The following image shows the bundled `addition.ssem`
after two steps:

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 376px">
  <img src="{{ site.baseurl }}/assets/ssem/ssem-status-panel.png" alt="SSEM CPU status panel with A equal to -8, CI equal to 2, PI equal to 0000801E, and the next instruction STO 31">
  <span class="circle" style="left: 9.08%; top: 14.11%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 57.89%; top: 20.72%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 63.74%; top: 24.03%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 57.49%; top: 33.26%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 41.53%; top: 55.37%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **A**. The accumulator as a signed decimal number. |
| <span class="circle">2</span> | **A (hex)** and **A (bin)**. The same accumulator in hexadecimal and in binary. |
| <span class="circle">3</span> | **CI**. The control instruction: the store line of the last executed instruction, in decimal and in binary. |
| <span class="circle">4</span> | **PI**. The present instruction: the word that the CPU fetched from line **CI**, in hexadecimal. |
| <span class="circle">5</span> | **Run control**. Read the run state, set the CPU frequency, and compare it with the measured runtime frequency. **Next** shows the instruction that the next step executes. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), the same values are in the
**CPU** section at the right side of the window.

<figure class="guide-screenshot" style="--screenshot-width: 399px">
  <img src="{{ site.baseurl }}/assets/ssem/ssem-status-panel-terminal.png" alt="CPU section of the terminal version with A equal to -8, CI equal to 2, PI equal to 0x0000801E, and the next instruction STO 31">
  <span class="circle" style="left: 38.1%; top: 23.4%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 56.2%; top: 30.3%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 44.9%; top: 50%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 56.2%; top: 56.8%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 56.2%; top: 70.5%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **A**. The accumulator as a signed decimal number. |
| <span class="circle">2</span> | **A (hex)** and **A (bin)**. The same accumulator in hexadecimal and in binary. |
| <span class="circle">3</span> | **CI**. The control instruction: the store line of the last executed instruction, in decimal and in binary. |
| <span class="circle">4</span> | **PI**. The present instruction: the word that the CPU fetched from line **CI**, in hexadecimal. |
| <span class="circle">5</span> | **CPU**. Read the run state and the measured frequency. **Next** shows the instruction that the next step executes. |

</div>
</div>

The CPU increments **CI** before it fetches an instruction, so the next instruction is on line **CI** + 1. After line 31,
the CPU continues at line 0. In the image, **CI** is 2 and **Next** shows the instruction on line 3.

The run state tells you how to continue:

- **breakpoint** means that the CPU is paused. You can step or run.
- **stopped** means that the program ended. Reset the CPU to run it again.

## Instruction encoding

The CPU reads a five-bit store line `S` from bits 0–4 and a three-bit opcode from bits 13–15 of each word. It ignores the
other bits. The table shows the opcodes in store order, with the least significant bit on the left.

| Opcode | Mnemonic | Operation |
| --- | --- | --- |
| `000` | `JMP S` | Set `CI` to the low five bits of store line `S`. |
| `100` | `JRP S` | Add the signed value in store line `S` to `CI`. |
| `010` | `LDN S` | Load the negative of store line `S` into the accumulator. |
| `110` | `STO S` | Write the accumulator to store line `S`. |
| `001` | `SUB S` | Subtract store line `S` from the accumulator. |
| `011` | `CMP` | Skip the next instruction if the accumulator is negative. |
| `111` | `STP` | Stop execution. |
| `101` | — | Not implemented. The CPU stops with a bad instruction. |

The CPU increments `CI` after a jump, too. To jump to line 10 with `JMP`, place `NUM 9` on the operand line. To jump back to
the line before the jump with `JRP`, use the offset `-2`.

A jump to itself would never end, so the CPU pauses at it as at a breakpoint.

The [original machine](https://curation.cs.manchester.ac.uk/computer50/www.computer50.org/mark1/prog98/ssemref.html) also used
opcode `101` for subtraction. In emuStudio, use `001`.

## Debugger symbols

Use these symbols in [watches and breakpoint conditions]({{ site.baseurl }}/application/debugger-analysis#watch-registers-and-memory):

| Symbol | Value |
| --- | --- |
| `acc` | Accumulator |
| `ci` | Store line of the last executed instruction |
| `pi` | Last executed instruction word |
| `line(n)` | Number in store line `n`. For example, `sdec(line(31), 32)` shows line 31 as a signed decimal. |

## Configuration

The CPU has two settings in the `[CPU.settings]` table of the computer configuration file. You can also change the
frequency in **CPU frequency** in the status panel, where you can enter `unlimited`.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `frequency_khz` | `float` | `2.8` | CPU frequency in kHz. Use a positive number, or `inf` for an unlimited frequency. |
| `output_file` | `string` | `"ssem.out"` | Path to a text file with the accumulator, `CI`, and the store after the program ends. Used only in [automation]({{ site.baseurl }}/ssem/automation#read-the-result). An existing file is overwritten, and `""` means no file. |

{: .tip}
Increase the frequency to finish long calculations sooner. Animations and timers, such as `noodle-timer.ssem`, depend on
the default frequency.
