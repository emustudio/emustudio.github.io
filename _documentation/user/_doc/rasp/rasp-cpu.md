---
layout: default
title: CPU "rasp-cpu"
nav_order: 3
parent: RASP
permalink: /rasp/rasp-cpu
---

{% include analytics.html category="RASP" %}

# CPU "rasp-cpu"

Use the CPU status panel to follow the next instruction while you step through a RASP program. Inspect the memory window for the numeric words that hold both code and data.

![RASP CPU and memory layout]({{ site.baseurl }}/assets/rasp/rasp-machine.svg)

The `rasp-cpu` plugin executes RASP instructions. Although RASP is an abstract machine, emuStudio uses the same CPU plugin
interface as it does for physical processors.

The plugin requires `rasp-mem` and two instances of `abstract-tape`. At startup, the CPU assigns them to input and output,
in the order of the `[[DEVICE]]` entries in the computer configuration.
The bundled RASP configuration supplies these connections. Both tapes accept integer symbols only.

- Fetches instructions and reads operands from the same memory.
- Uses the accumulator for arithmetic and separate tapes for input and output.

## Status panel

In the following image, you can see the status panel of `rasp-cpu`.

![RASP CPU status panel]({{ site.baseurl }}/assets/rasp/rasp-cpu-status.png?capture=2){: style="max-width: 380px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **R0**. Inspect the accumulator. |
| <span class="circle">2</span> | **IP**. Inspect the next instruction address. |
| <span class="circle">3</span> | **Next input**. Preview the next input symbol. |
| <span class="circle">4</span> | **Last output**. Inspect the most recently written output symbol. |

**Internal status** shows `R0` (the accumulator) and `IP` (the instruction pointer). `IP` is the memory address of the next
instruction.

The input/output section shows the next unread symbol ("next input") and the last symbol written to the output tape
("last output"). The tape windows show the same values.

**Run state** shows the emulation state, as in other emuStudio CPU plugins. The state "breakpoint" means execution is paused.

## Configuration

This plugin has no plugin-specific configuration keys.
