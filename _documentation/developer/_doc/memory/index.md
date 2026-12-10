---
layout: default
title: Writing a memory
nav_order: 6
permalink: /memory/
---

{% include analytics.html category="developer_memory" %}

# Writing a memory

A memory plugin root usually extends [AbstractPlugin][abstractPlugin]{:target="_blank"} and implements
[Memory][memory]{:target="_blank"}. Register the memory context in the constructor under `MemoryContext` (and any
custom interface), so that other plugins can obtain it with `contextPool.getMemory(pluginID, cellType)`.

Choose the cell type that matches the virtual computer. Byte-addressed memory uses `Byte`. A virtual computer that executes typed
instructions can store those objects directly. Extend [AbstractMemoryContext][abstractMemoryContext]{:target="_blank"}
to use its listener support. Notify listeners when memory changes so views can refresh.

## Cell type, size, and annotations

Count addresses and ranges in cells. Implement `getCellTypeClass()` so consumers can check the type when they
look up the context. Implement `getSize()` for the provider's storage. The debugger uses `CPU.getAddressSpaceSize()`
to validate CPU-visible addresses, which can differ from the current storage size.

Override `MemoryContext.peek(address)` when ordinary reads trigger timing, device effects, or access events.
Use the same address mapping as an ordinary CPU read. The debugger can then inspect the current value without
changing the virtual computer.

Read labels and source mappings through `ApplicationApi.getAnnotations()`. Annotations use CPU-visible addresses and
ranges whose end address is excluded. All plugins in the virtual computer see the same annotations.

An annotation has an owner ID and an entry ID. After a successful compilation and load, a compiler can atomically
replace its own source mappings, preserving annotations from other owners:

```java
MemoryAnnotations annotations = applicationApi.getAnnotations();
MemoryAnnotations.Entry mapping = new MemoryAnnotations.Entry(
        pluginID, entryId, address, address + 1, "source", "",
        SourceCodePosition.of(line, column, sourcePath.toString()));
annotations.replaceOwner(pluginID, List.of(mapping));
```

This example replaces the compiler's entries with one mapping. Supply the entire set in a real compilation.
See [source-position coordinates]({{ site.baseurl }}/compiler/#source-position-coordinates) for line and column rules.

## Guest accesses

Use memory-change listeners to refresh a view. For the instruction address, read `CPUContext.getInstructionLocation()`
and treat `-1` as unavailable. Remove listeners when the view closes and send Swing updates to the event-dispatch
thread.

Guest access watchpoints use the CPU's [execution callbacks]({{ site.baseurl }}/cpu/debugging#engine-integration).
Instruction fetches count as reads. Write events record attempts, including writes rejected by ROM. Reading memory
from a debugger view should produce no guest access events.

## Shared GUI actions

Implement the clear-and-refresh, image load, and dump actions that your memory plugin offers in its own Swing interface.
Run file and other blocking work outside the event-dispatch thread
(e.g. with a `SwingWorker`), disabling the triggering action until the work and its result handling finish.

[memory]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/memory/Memory.html
[memoryContext]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/memory/MemoryContext.html
[abstractPlugin]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/AbstractPlugin.html
[abstractMemoryContext]: {{ site.baseurl}}/emulib_javadoc/net/emustudio/emulib/plugin/memory/AbstractMemoryContext.html
