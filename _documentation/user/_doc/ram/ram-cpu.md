---
layout: default
title: CPU "ram-cpu"
nav_order: 3
parent: RAM
permalink: /ram/ram-cpu
---

{% include analytics.html category="RAM" %}

# CPU "ram-cpu"

Use the CPU status panel to read the instruction pointer and follow tape activity as a RAM program executes. The program listing and the storage tape show the code and register contents.

![RAM CPU and memory layout]({{ site.baseurl }}/assets/ram/ram-machine.svg)

The `ram-cpu` plugin executes RAM instructions. Although RAM is an abstract machine, emuStudio uses the same CPU plugin
interface as it does for physical processors.

The plugin requires `ram-mem` and three instances of `abstract-tape`. At startup, the CPU assigns them to storage, input,
and output, in the order of the `[[DEVICE]]` entries in the computer configuration.
The bundled RAM configuration supplies these connections.

- Executes arithmetic, direct and indirect register access, and conditional branches.
- Reads sequential input and writes results to separate tapes.

## Status panel

In the following image, you can see the status panel of `ram-cpu`.

![RAM CPU status panel]({{ site.baseurl }}/assets/ram/ram-cpu-status.png?capture=2){: style="max-width: 380px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **R0**. Inspect the accumulator. |
| <span class="circle">2</span> | **IP**. Inspect the next instruction position. |
| <span class="circle">3</span> | **Next input**. Preview the symbol at the input-tape head. |
| <span class="circle">4</span> | **Last output**. Inspect the most recently written output symbol. |

**Internal status** shows `R0` (the accumulator) and `IP` (the instruction pointer). `IP` is the address of the next
instruction in program memory.

The input/output section shows the next unread symbol ("next input") and the last symbol written to the output tape
("last output"). The tape windows show the same values.

**Run state** shows the emulation state, as in other emuStudio CPU plugins. The state "breakpoint" means execution is paused.

## Configuration

This plugin has no plugin-specific configuration keys.
