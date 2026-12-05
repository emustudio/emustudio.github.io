---
layout: default
title: Emulator engine
nav_order: 3
parent: Writing a CPU
permalink: /cpu/engine
---

{% include analytics.html category="developer" %}

# Emulator engine

The engine reads and executes instructions. A CPU might fetch bytes from memory, while an abstract machine
might read instruction objects. In both cases, a step executes one instruction and updates the program counter,
registers, memory, or devices as required by that instruction.

Use the same instruction logic for Run and Step. During Run, check for thread interruption between instructions so
the host can pause, stop, reset, or close the virtual computer. Return the engine's stop reason. See
[Run states]({{ site.baseurl }}/cpu/runstate) for the host's behavior and
[Optional machine debugging]({{ site.baseurl }}/cpu/debugging#engine-integration) for reporting instructions
and memory accesses.

## Data-driven opcode dispatch

When adding an opcode to the bundled 8080 or Z80, update the CPU's `dispatch-tables.txt` alongside the engine
handler. The file maps hexadecimal opcodes to method names. The loader checks the resource and resolves the methods
at startup, so a missing handler prevents the engine from loading.

## Emulating accurate timing

To run at the emulated CPU's clock rate, divide the number of executed cycles by the CPU frequency in hertz.
For example, four cycles at 3.5 MHz represent about 1.14 microseconds of guest time. Pace groups of instructions
against elapsed host time so timing does not depend on how quickly the host runs each instruction.

Use [AccurateFrequencyRunner][frequency-runner]{:target="_blank"} to do this in the Run loop. Pass the configured
frequency in kHz and a callback that executes an instruction. Call `addExecutedCycles()` with the cycle count.
The runner groups cycles into time slots and waits if execution gets ahead of the target rate. Report elapsed
cycles to any [device cycle listeners]({{ site.baseurl }}/cpu/rootclass#cycle-listeners) so they can time audio,
video, or other activity.

See the [8080 engine][engine-8080]{:target="_blank"} for the loop, cycle accounting, and stop handling.

[frequency-runner]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/cpu/AccurateFrequencyRunner.html
[engine-8080]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/8080-cpu/src/main/java/net/emustudio/plugins/cpu/intel8080/EmulatorEngine.java
