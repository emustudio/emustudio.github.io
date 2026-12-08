---
layout: default
title: CPU "ssem-cpu"
nav_order: 4
parent: SSEM
permalink: /ssem/ssem-cpu
---

{% include analytics.html category="SSEM" %}

# CPU Manchester Baby (SSEM)

Use the CPU status panel to read the accumulator, control instruction register, and store words while stepping through an SSEM program.

![SSEM CPU and memory layout]({{ site.baseurl }}/assets/computer-schemas/SSEMBaby.png)

SSEM is one of the first implementations of the von-Neumann design of a computer. It contained a control unit,
arithmetic-logic unit (ALU), and memory (which actually is a CRT display too).

The emulator targets about 700 instructions per second (1.44 ms per instruction). Actual speed depends on the host.

The `ssem-cpu` plugin implements the control unit (instruction decoding and executing) and ALU.


- Executes the seven Manchester Baby instruction forms.
- Shows the accumulator, control instruction address, and decoded operand in the status panel.
- Can export the final store and accumulator from a headless run.

## Status panel

Status panel is shown below:

![SSEM CPU Status panel GUI]({{ site.baseurl }}/assets/ssem/ssem-status-panel.png){: style="max-width: 596px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **A**. Read the accumulator in hexadecimal, decimal, and binary. |
| <span class="circle">2</span> | **CI**. Read the control-instruction byte address. |
| <span class="circle">3</span> | **M[CI]**. Read the instruction word at the control-instruction address. |
| <span class="circle">4</span> | **line**. Read the decoded and reversed instruction-line field. |
| <span class="circle">5</span> | **M[line]**. Read the memory word selected by that line field. |

The registers section shows hexadecimal, decimal, and binary representations of:

- accumulator (`A`)
- "control-instruction" (`CI`), the byte address of the current control line. The CPU increments it by four before
  fetching the next instruction; line `n` has byte address `4 * n`.

The memory snippet shows the current cell values in hexadecimal, decimal, and binary:

- `M[CI]`: memory cell value at `CI` (the current row with the instruction)
- line part (correctly reversed) of the current instruction row
- `M[line]`: memory cell value at `line` address

## Instruction encoding

The CPU decodes a three-bit opcode and a five-bit store line from each instruction word. The store represents bits in reverse order.

| Opcode | Mnemonic | Operation |
| --- | --- | --- |
| `000` | `JMP S` | Set the control instruction to the low five bits of store line `S`. |
| `100` | `JRP S` | Add the signed value in store line `S` to the control instruction. |
| `010` | `LDN S` | Load the negative of store line `S` into the accumulator. |
| `110` | `STO S` | Write the accumulator to store line `S`. |
| `001` | `SUB S` | Subtract store line `S` from the accumulator. |
| `011` | `CMP` | Skip the next instruction if the accumulator is negative. |
| `111` | `STP` | Stop execution. |

The CPU increments the control instruction before each fetch. To jump to line 10 with `JMP`, place `NUM 9` on the operand line. The [original machine](https://curation.cs.manchester.ac.uk/computer50/www.computer50.org/mark1/prog98/ssemref.html) also used opcode `101` for subtraction. emuStudio implements `001` for subtraction.

## Configuration

| Setting | Default | Description |
| --- | --- | --- |
| `outputFileName` | `"ssem.out"` | Snapshot output file. Type is string. |
