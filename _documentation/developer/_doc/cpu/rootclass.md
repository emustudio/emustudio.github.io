---
layout: default
title: Plugin Root
nav_order: 1
parent: Writing a CPU
permalink: /cpu/rootclass
---

{% include analytics.html category="developer" %}

# Plugin root class

Implement [CPU][cpu]{:target="_blank"} on a [plugin root]({{ site.baseurl }}/plugin_basics/#plugin-structure).
Extend [AbstractCPU][abstractCPU]{:target="_blank"} to use the standard handling for Run, Step, Reset, and
CPU state notifications.

## Sample implementation

Follow the [8080 CPU plugin][cpu-8080]{:target="_blank"} for a complete example.

1. Register your context under `CPUContext` in the constructor and return the same object from `cpuContext()`.
2. In `initialize()`, look up the memory context and connect it to your engine and decoder. If the CPU needs byte
   memory, request `Byte.class` so the lookup checks the cell type.
3. Have `stepInternal()` execute one instruction and `executeInternal()` run the engine until it stops.
   Set up the CPU state and instruction address in `resetInternal(location)`.
4. Return the number of addressable cells from `getAddressSpaceSize()`. For a 16-bit address bus, return `0x10000`,
   even when the connected memory has a different storage size.
5. In `destroyInternal()`, release resources owned by the CPU. See [Run states]({{ site.baseurl }}/cpu/runstate)
   for the host's execution and stop behavior.

## Optional debugger support

The debugger shows address, mnemonic, and encoding columns using the CPU decoder. Override
`getDebuggerColumns(Decoder)` if your CPU needs a different display. For example, use `DebuggerColumn.text()`
to add a read-only column based on the instruction address. See [DebuggerColumn][debugger-column]{:target="_blank"}
for custom values and editing.

Use [Optional machine debugging]({{ site.baseurl }}/cpu/debugging) to add watches or report what the CPU executed.

## CPU Context

Extend `CPUContext` when a device needs CPU-specific operations. For example, the
[8080 context][context-8080]{:target="_blank"} lets devices attach to I/O ports. Register the object under
`CPUContext` for the host and under your custom interface for devices. See
[Plugin contexts]({{ site.baseurl }}/plugin_basics/context).

8080-style devices receive the full I/O address. Attach the device to each low-byte port slot it responds to.
The ZX Spectrum bus also supports read and write predicates for matching the full address.

## Cycle listeners

`CPUContext.isPassedCyclesSupported()` tells a device whether it can subscribe to CPU timing. Register a
`CPUContext.PassedCyclesListener` with `addPassedCyclesListener()` during initialization and remove it during
destruction. `passedCycles(long cyclesDelta)` advances device time by the elapsed cycles. The overload
`passedCycles(int address, int cycles)` also identifies the address driven during passive memory-bus cycles, allowing
machine-specific contention handling. The CPU already accounts for the base cycles.

`getCPUFrequency()` returns kHz; multiply by `1000` when a device requires hertz. Listeners run with CPU execution,
so audio playback, file encoding, and Swing updates must not block that thread.


[cpu]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/cpu/CPU.html
[abstractCPU]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/cpu/AbstractCPU.html
[debugger-column]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/application/ui/debugger/DebuggerColumn.html
[cpu-8080]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/8080-cpu/src/main/java/net/emustudio/plugins/cpu/intel8080/CpuImpl.java
[context-8080]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/8080-cpu/src/main/java/net/emustudio/plugins/cpu/intel8080/api/Context8080.java
