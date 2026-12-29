---
layout: default
title: CPU "ram-cpu"
nav_order: 4
parent: RAM
permalink: /ram/ram-cpu
---

{% include analytics.html category="RAM" %}

# CPU "ram-cpu"

Run a RAM program and follow the accumulator and the next instruction in the CPU status panel. To see the other registers
and the input and output symbols, open the [tape windows]({{ site.baseurl }}/ram/abstract-tape).

![RAM CPU and memory layout]({{ site.baseurl }}/assets/ram/ram-machine.svg)

The `ram-cpu` plugin executes RAM instructions. Although RAM is an abstract machine, emuStudio uses the same CPU plugin
interface as it does for physical processors.

- Executes arithmetic, direct and indirect register access, and conditional jumps.
- Reads sequential input and writes results to separate tapes.
- Keeps registers on a tape, so a register can hold a number or a text.

## Connect the memory and the tapes

The CPU needs one `ram-mem` and three different instances of `abstract-tape`. The ID of the connection gives each tape
its role:

| Connection ID | Tape title | Role | At CPU reset |
| --- | --- | --- | --- |
| `storage` | **Registers** | Holds the registers. Cell 0 is the accumulator _R<sub>0</sub>_. | Cleared |
| `input` | **Input tape** | Supplies symbols to `READ`. | Moved to the first symbol. The `<input>` values of the program, if any, replace its symbols. |
| `output` | **Output tape** | Collects symbols from `WRITE`. | Cleared |

The bundled RAM computer has these connections. If you build your own computer, set the ID at the CPU end of each
[connection in the schema]({{ site.baseurl }}/application/computer-schema#connect-plugins). The order of the devices does
not matter.

## Status panel

The status panel is on the right side of the **Emulator** tab. The following image shows the factorial example, paused
before the instruction at address 8.

<figure class="guide-screenshot" style="--screenshot-width: 370px">
  <img src="{{ site.baseurl }}/assets/ram/ram-cpu-status.png" alt="RAM CPU status panel with R0 equal to 7, IP equal to 8, the breakpoint state, and the next instruction sub =1">
  <span class="circle" style="left: 40%; top: 23%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 89%; top: 23%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 46%; top: 57%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 40%; top: 81%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **R0**. The accumulator. The field is empty until the program stores a value there. |
| <span class="circle">2</span> | **IP**. The instruction pointer: the address of the next instruction in program memory. |
| <span class="circle">3</span> | **Run state**. **breakpoint** means that the CPU is paused and you can step or run. **stopped** means that the program ended; reset the CPU to run it again. |
| <span class="circle">4</span> | **Next**. The instruction at the address in **IP**. |

### Watch other registers

The panel shows only the accumulator. Choose one of two ways to see the other registers:

- **Registers tape**. Select **Abstract tape (Registers)** in **Peripheral devices** and click **Show device...** to see
  all registers.
- **Watches**. Type an expression in **Watches** to follow one value. `acc` is the accumulator and `r(2)` is
  _R<sub>2</sub>_.

## Configuration

This plugin has no plugin-specific configuration keys.
