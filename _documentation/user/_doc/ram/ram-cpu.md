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

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 376px">
  <img src="{{ site.baseurl }}/assets/ram/ram-cpu-status.png" alt="RAM CPU status panel with R0 equal to 7, IP equal to 8, the breakpoint state, and the next instruction sub =1">
  <span class="circle" style="left: 16.53%; top: 17.08%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 56.69%; top: 17.08%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 26.64%; top: 32.08%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 41.53%; top: 69.5%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 30.89%; top: 87.75%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **R0**. The accumulator. The field is empty until the program stores a value there. |
| <span class="circle">2</span> | **IP**. The instruction pointer: the address of the next instruction in program memory. |
| <span class="circle">3</span> | **Input / output**. The next symbol on the input tape, and the last one on the output tape. |
| <span class="circle">4</span> | **Run state**. **breakpoint** means that the CPU is paused and you can step or run. **stopped** means that the program ended; reset the CPU to run it again. |
| <span class="circle">5</span> | **Next**. The instruction at the address in **IP**. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), the same values are in the
**CPU** section at the right side of the window.

<figure class="guide-screenshot" style="--screenshot-width: 399px">
  <img src="{{ site.baseurl }}/assets/ram/ram-cpu-status-terminal.png" alt="CPU section of the terminal version with R0 equal to 7, IP equal to 8, the breakpoint state, and the next instruction sub =1">
  <span class="circle" style="left: 45.5%; top: 27.1%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 48.9%; top: 35%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 33.6%; top: 57.9%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 65.8%; top: 73.8%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 56.8%; top: 85.6%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **R0**. The accumulator. |
| <span class="circle">2</span> | **IP**. The instruction pointer: the address of the next instruction in program memory. |
| <span class="circle">3</span> | **Next input** and **Last output**. The symbol that the next `READ` takes, and the symbol that the last `WRITE` printed. |
| <span class="circle">4</span> | **State**. **breakpoint** means that the CPU is paused and you can step or run. **stopped** means that the program ended. |
| <span class="circle">5</span> | **Next**. The instruction at the address in **IP**. |

</div>
</div>

### Watch other registers

The panel shows only the accumulator. Choose one of two ways to see the other registers:

- **Registers tape**. Select **Abstract tape (Registers)** in **Peripheral devices** and click **Show device...** to see
  all registers.
- **Watches**. Type an expression in **Watches** to follow one value. `acc` is the accumulator and `r(2)` is
  _R<sub>2</sub>_.

## Configuration

This plugin has no plugin-specific configuration keys.
