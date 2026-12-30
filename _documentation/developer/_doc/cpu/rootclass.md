---
layout: default
title: Plugin root
nav_order: 1
parent: Writing a CPU
permalink: /cpu/rootclass
---

{% include analytics.html category="developer_cpu" %}

# Plugin root class

The root class of a CPU connects instructions with emuStudio. It extends [AbstractCPU][abstractCPU]{:target="_blank"},
which does what all CPUs have in common: running and pausing, breakpoints, speed, and listeners. Your class adds what is
special: registers and instructions.

This page describes the plugin and writes the root class of the SSEM CPU. After that, it explains the speed of a CPU,
contexts for devices, and cycle listeners. The whole class is in [CpuImpl][ssemCpu]{:target="_blank"}.

## Describe the plugin

A CPU provides `CPUContext` and requires a memory. This is the descriptor of the SSEM CPU:

{:.code-example}
```yaml
type: cpu
pluginClass: net.emustudio.plugins.cpu.ssem.CpuImpl
title: SSEM CPU
version: "@project.version@"

provides:
  - context: net.emustudio.emulib.plugin.cpu.CPUContext
requires:
  - context: net.emustudio.emulib.plugin.memory.MemoryContext
    cellType: java.lang.Byte

settings:
  - name: frequency_khz
    label: CPU frequency (kHz)
    type: float
    default: 2.8
  - name: output_file
    label: Accumulator, CI and memory after the program ends (automation only; an existing file is overwritten)
    type: file
    default: ssem.out
```

See [Plugin descriptor]({{ site.baseurl }}/plugin_basics/#plugin-descriptor) for all keys.

## Write the class

Follow these steps:

1. Declare registers. Make them `volatile` if the debugger reads them, because it works on another thread.
2. Register a context in the constructor.
3. Find the memory in `initialize()`.
4. Implement the methods of `AbstractCPU`.

The first three steps look like this:

{:.code-example}
```java
public class CpuImpl extends AbstractCPU {
    // Written only by the emulation thread, or while the CPU is not running; symbols read them from any thread
    private volatile int a;
    private volatile int ci = LINE_MASK;
    private volatile int pi;

    private MemoryContext<Byte> memory;
    private MemoryContext<Byte> dataMemory; // the same memory, but it reports reads
    private volatile Decoder decoder;

    public CpuImpl(long pluginId, ApplicationApi applicationApi, PluginSettings settings) {
        super(pluginId, applicationApi, settings);
        applicationApi.getContextPool().register(CPUContext.class, new Context());
    }

    @Override
    @SuppressWarnings("unchecked")
    public void initialize() throws PluginInitializationException {
        memory = applicationApi.getContextPool().getOrThrow(MemoryContext.class);
        dataMemory = observeReads(memory);
        decoder = new DecoderImpl(memory);
        // ... symbols for the debugger
    }
```

The CPU fetches instructions from `memory` and reads their data from `dataMemory`, so users can see the data in a
[recording]({{ site.baseurl }}/cpu/debugging#report-memory-reads).

`AbstractCPU` leaves these methods to you:

{:.table-responsive}
{:.table .table-stripped}
|---
| Method | What it does
|-|-
| `stepInternal()` | Executes one instruction and returns a [run state]({{ site.baseurl }}/cpu/runstate)
|---
| `resetInternal(address)` | Sets registers to values after a reset, and PC to the address
|---
| `getInstructionLocation()` | Returns the address of the next instruction. Any thread can call it
|---
| `setInstructionLocationInternal(address)` | Sets PC, when users jump to an address in the debugger
|---
| `getAddressSpaceSize()` | Returns the number of addresses, for example `0x10000` for the 8080
|===

SSEM has the number of the current line in the register CI, and increments it before it reads an instruction. The debugger
works with addresses of bytes, so the methods convert between the two:

{:.code-example}
```java
@Override
protected void resetInternal(int address) {
    a = 0;
    pi = 0;
    setInstructionLocationInternal(address);
}

@Override
protected int getInstructionLocation() {
    return ((ci + 1) & LINE_MASK) * 4;
}

@Override
protected void setInstructionLocationInternal(int address) {
    ci = (address / 4 - 1) & LINE_MASK;
}

@Override
public int getAddressSpaceSize() {
    return LINES * 4;
}
```

Instructions themselves are on the page [Emulator engine]({{ site.baseurl }}/cpu/engine). SSEM has them directly in the
root class. Larger CPUs move them with registers to a separate class.

### Change registers safely

Other plugins and tests can change registers only when the CPU does not run. `whileStopped` checks this, and tells the
debugger about the change:

{:.code-example}
```java
void setAccumulator(int value) {
    whileStopped(() -> {
        a = value;
        return null;
    });
}
```

If the CPU is running, it throws `IllegalStateException`.

## CPU speed

Real programs often depend on the speed of the CPU. To have a speed, a CPU needs two things:

- *the setting `frequency_khz`* of the type `float` in the descriptor, and
- *a call of `addCycles`* after each instruction, with the number of cycles which it took.

`AbstractCPU` then waits when the CPU is ahead of real time. Users see the measured speed in the status panel and can
change the required one while the program runs. A CPU without the setting runs as fast as it can. Abstract machines such as
RAM work this way.

See [Emulating accurate timing]({{ site.baseurl }}/cpu/engine#emulating-accurate-timing) for details.

## CPU context {#cpu-context}

[`CPUContext`][cpuContext]{:target="_blank"} is what other plugins see of the CPU. Extend `AbstractCPUContext`, where only
one method is missing:

{:.code-example}
```java
private final class Context extends AbstractCPUContext {
    Context() {
        super(CpuImpl.this);
    }

    @Override
    public Decoder getDecoder() {
        Decoder current = decoder;
        if (current == null) {
            throw new IllegalStateException("The CPU is not initialized");
        }
        return current;
    }
}
```

If devices should work with the CPU, extend the interface. The 8080 has [Context8080][context8080]{:target="_blank"} with
these methods:

{:.code-example}
```java
public interface Context8080 extends CPUContext {

    boolean attachDevice(int port, DeviceContext<Byte> device);

    void detachDevice(int port);

    void signalInterrupt(byte[] data);
}
```

Register the same object under both interfaces, and name both in the descriptor. A CPU can also provide an interface of
another CPU: Z80 provides `Context8080`, so devices for the 8080 work with it.

Any thread can call `signalInterrupt`. It only remembers the request, and `stepInternal` accepts the interrupt before the
next instruction.

## Cycle listeners

Devices measure time with cycles of the CPU. They add a listener in `initialize()`:

{:.code-example}
```java
CPUContext cpu = applicationApi.getContextPool().getOrThrow(CPUContext.class);
cpu.addPassedCyclesListener(cycles -> elapsedCycles += cycles);
```

`addCycles` calls the listeners, so the CPU needs no other code. Listeners also run when users step instruction by
instruction. They have three limits:

- They run on the emulation thread, so they must be fast.
- A CPU without cycles never calls them. `isPassedCyclesSupported()` tells whether it counts them.
- They learn about cycles after the instruction, or after a group of instructions if the CPU is fast.

If a device must know what happens inside an instruction, the CPU needs a richer context. Z80 has one, see
[Advance time at bus accesses]({{ site.baseurl }}/cpu/engine#advance-time-at-bus-accesses).

[abstractCPU]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/cpu/AbstractCPU.html
[cpuContext]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/cpu/CPUContext.html
[ssemCpu]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/ssem-cpu/src/main/java/net/emustudio/plugins/cpu/ssem/CpuImpl.java
[context8080]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/8080-cpu/src/main/java/net/emustudio/plugins/cpu/intel8080/api/Context8080.java
