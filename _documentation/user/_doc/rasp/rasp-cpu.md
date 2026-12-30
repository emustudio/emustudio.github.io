---
layout: default
title: CPU "rasp-cpu"
nav_order: 3
parent: RASP
permalink: /rasp/rasp-cpu
---

{% include analytics.html category="RASP" %}

# CPU "rasp-cpu"

Run a RASP program and follow the accumulator and the next instruction in the CPU status panel. To see the other
registers and the program itself, open the [memory window]({{ site.baseurl }}/rasp/rasp-mem). To see the input and the
results, open the [tape windows]({{ site.baseurl }}/ram/abstract-tape).

![RASP CPU and memory layout]({{ site.baseurl }}/assets/rasp/rasp-machine.svg)

The `rasp-cpu` plugin executes RASP instructions. Although RASP is an abstract machine, emuStudio uses the same CPU plugin
interface as it does for physical processors.

- Fetches instructions and operands from the same memory that holds the registers.
- Executes arithmetic, direct register access, and conditional jumps.
- Reads sequential input and writes results to separate tapes. The tapes accept only numbers.

## Connect the memory and the tapes

The CPU needs one `rasp-mem` and two different instances of `abstract-tape`. The ID of the connection gives each tape
its role:

| Connection ID | Tape title | Role | At CPU reset |
| --- | --- | --- | --- |
| `input` | **Input tape** | Supplies numbers to `READ`. | Moved to the first number. The `<input>` values of the program, if any, replace its content. |
| `output` | **Output tape** | Collects numbers from `WRITE`. | Cleared |

The bundled RASP computer has these connections. If you build your own computer, set the ID at the CPU end of each
[connection in the schema]({{ site.baseurl }}/application/computer-schema#connect-plugins). The order of the devices does
not matter.

The registers are in memory, so a reset does not clear them. It only moves the CPU back to the start of the program.

## Status panel

The status panel is on the right side of the **Emulator** tab. The following image shows the
[factorial example]({{ site.baseurl }}/rasp/software#run-factorial), paused before the instruction at address 15.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 376px">
  <img src="{{ site.baseurl }}/assets/rasp/rasp-cpu-status.png" alt="RASP CPU status panel with R0 equal to 5, IP equal to 15, the breakpoint state, and the next instruction jgtz ok">
  <span class="circle" style="left: 16.53%; top: 17.08%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 56.69%; top: 17.08%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 26.64%; top: 32.08%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 41.53%; top: 69.5%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 30.89%; top: 87.75%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **R0**. The accumulator, which is the value at address 0. |
| <span class="circle">2</span> | **IP**. The instruction pointer: the memory address of the next instruction. |
| <span class="circle">3</span> | **Input / output**. The next number on the input tape, and the last one on the output tape. |
| <span class="circle">4</span> | **Run state**. **breakpoint** means that the CPU is paused and you can step or run. **stopped** means that the program ended; reset the CPU to run it again. |
| <span class="circle">5</span> | **Next**. The instruction at the address in **IP**. **unknown** means that the cell does not contain a valid operation code. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), the same values are in the
**CPU** section at the right side of the window.

<figure class="guide-screenshot" style="--screenshot-width: 399px">
  <img src="{{ site.baseurl }}/assets/rasp/rasp-cpu-status-terminal.png" alt="CPU section of the terminal version with R0 equal to 5, IP equal to 15, the breakpoint state, and the next instruction jgtz ok">
  <span class="circle" style="left: 45.5%; top: 27.1%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 48.9%; top: 35%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 33.6%; top: 57.9%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 65.8%; top: 73.8%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 59%; top: 85.6%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **R0**. The accumulator, which is the value at address 0. |
| <span class="circle">2</span> | **IP**. The instruction pointer: the memory address of the next instruction. |
| <span class="circle">3</span> | **Next input** and **Last output**. The symbol that the next `READ` takes, and the symbol that the last `WRITE` printed. |
| <span class="circle">4</span> | **State**. **breakpoint** means that the CPU is paused and you can step or run. **stopped** means that the program ended. |
| <span class="circle">5</span> | **Next**. The instruction at the address in **IP**. |

</div>
</div>

If the program ends with an error, the run state gives the reason. For example, **stopped (instruction fallout)** means
that the CPU found an invalid operation code or divided by zero.

### Watch other registers

The panel shows only the accumulator. Choose one of two ways to see the other registers:

- **Memory window**. Click **Show operating memory** in the toolbar to see all registers. Register _R<sub>i</sub>_ is at
  address _i_.
- **Watches**. Type an expression in **Watches** to follow one value. `acc` is the accumulator and `mem(2)` is
  _R<sub>2</sub>_. The values are hexadecimal; use `sdec(mem(2))` for a signed decimal number.

## Configuration

This plugin has no plugin-specific configuration keys.
