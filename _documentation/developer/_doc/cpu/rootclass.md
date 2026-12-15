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
CPU state notifications. The root handles registration and lifecycle. Put registers and instruction execution
in the [emulator engine]({{ site.baseurl }}/cpu/engine).

## Sample implementation

Wire up the plugin in this order. The [8080 CPU root][cpu-8080]{:target="_blank"} and its
[plugin descriptor][descriptor-8080]{:target="_blank"} show the Java calls and the corresponding declarations.

1. Declare the provided `CPUContext` and required `MemoryContext` in `META-INF/emustudio/plugin.toml`. Set
   `cellType = "java.lang.Byte"` for a byte-addressed CPU. Use the actual cell type for a symbolic machine.
   Connect the CPU and memory in the computer configuration. See [Plugin contexts]({{ site.baseurl }}/plugin_basics/context).
2. In the constructor, create a CPU-specific `AbstractCPUContext` and register it with
   `applicationApi.getContextPool().register(pluginId, context, CPUContext.class)`. Return the same instance from
   `cpuContext()`. Implement `getInstructionLocation()` on the context so state notifications report the engine's PC.
3. In `initialize()`, call `getMemory(pluginId, Byte.class)` on the context pool for byte memory. Give that memory
   to the engine and give the decoder an inspection view of the same address mapping. If you have more than one
   memory connection of the same type, use named ports to select each provider explicitly.
4. Route `stepInternal()` and `executeInternal()` to the engine. In `resetInternal(location)`, initialize registers,
   flags, pending requests, and cached state as appropriate for the CPU, and set its instruction address from `location`.
   In `setInstructionLocationInternal(location)`, apply the CPU's addressing rules, update the engine's PC, and
   return whether the requested location was accepted. This lets the debugger move execution to a selected address.
5. Return the number of CPU-addressable cells from `getAddressSpaceSize()`. For the 8080, return `0x10000`, even if
   only part of that space maps to installed memory. Return your inspection decoder from `getDecoder()`.
6. In `destroyInternal()`, remove listeners and detach devices owned by the CPU context. emuStudio stops execution
   before it destroys the plugin. See [Run states]({{ site.baseurl }}/cpu/runstate).

The 8080 root delegates engine and decoder construction to `InitializerFor8080`. A small plugin can construct both
in `initialize()` directly. Keep the CPU's live context available for headless execution too.

## Optional debugger support

Implement `getStatusPanel()` to show the parts of the CPU state a user needs to inspect, such as registers and
flags. Cache the panel if you create it on first use. Check for GUI support before constructing Swing components
and schedule Swing updates on the event-dispatch thread.

The debugger shows address, mnemonic, and encoding columns using the CPU decoder. Override
`getDebuggerColumns(Decoder)` if the instruction set needs a different display, such as a separate operand column.
Use `DebuggerColumn.text()` for a read-only value computed from the instruction address. See
[DebuggerColumn][debugger-column]{:target="_blank"} for custom values and editing.

Use [Optional machine debugging]({{ site.baseurl }}/cpu/debugging) to add watches or report what the CPU executed.

## CPU Context

Extend `CPUContext` when a device needs CPU-specific operations. For example, the
[8080 context][context-8080]{:target="_blank"} lets devices attach to I/O ports. Register the object under
`CPUContext` for the host and under your custom interface for devices. See
[Plugin contexts]({{ site.baseurl }}/plugin_basics/context).

For example, the 8080 context selects a device by the low byte of the I/O address and passes the full address
to that device. A device that responds at several low-byte addresses must be attached at each of those slots.
The ZX Spectrum bus also supports read and write predicates for devices that match selected bits of a full address.

## Cycle listeners

`CPUContext.isPassedCyclesSupported()` tells a device whether it can subscribe to CPU timing. Register a
`CPUContext.PassedCyclesListener` with `addPassedCyclesListener()` during initialization and remove it during
destruction. `passedCycles(long cyclesDelta)` advances device time by the elapsed cycles. The overload
`passedCycles(int address, int cycles)` also identifies the address driven during passive memory-bus cycles, allowing
machine-specific contention handling. Report elapsed time from the engine at the granularity required by the
devices. If a bus adds wait cycles, include them in the elapsed guest time without charging the base cycles again.

`getCPUFrequency()` returns kHz; multiply by `1000` when a device requires hertz. Listeners run with CPU execution,
so audio playback, file encoding, and Swing updates must not block that thread.


[cpu]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/cpu/CPU.html
[abstractCPU]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/cpu/AbstractCPU.html
[debugger-column]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/application/ui/debugger/DebuggerColumn.html
[cpu-8080]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/8080-cpu/src/main/java/net/emustudio/plugins/cpu/intel8080/CpuImpl.java
[descriptor-8080]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/8080-cpu/src/main/resources/META-INF/emustudio/plugin.toml
[context-8080]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/8080-cpu/src/main/java/net/emustudio/plugins/cpu/intel8080/api/Context8080.java
