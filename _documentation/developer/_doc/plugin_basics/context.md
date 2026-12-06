---
layout: default
title: Plugin contexts
nav_order: 2
parent: Plugin basics
permalink: /plugin_basics/context
---

{% include analytics.html category="developer" %}

# Plugin contexts

A context lets one plugin call another through a Java interface. For example, a CPU uses `MemoryContext` to read
instructions from memory. See [Loading and initialization]({{ site.baseurl }}/plugin_basics/loading) for when to
register and look up contexts. Use the same thread that calls `initialize()` for operations on the
[ContextPool][contextPool]{:target="_blank"}.

A custom context interface extends [Context][context]{:target="_blank"} or a standard interface such as
[MemoryContext][memoryContext]{:target="_blank"}, [CPUContext][cpuContext]{:target="_blank"}, or
[DeviceContext][deviceContext]{:target="_blank"}. Extend a standard interface when consumers also need its methods.

Implement `Context#getName()` on each context. Use a short, descriptive name such as `"Serial input"`
that stays stable for the context's lifetime. Startup logs use it to identify the endpoint. Multiple instances
may share a name.

Register the context object under every interface its consumers look up. The pool matches the exact interface.
For example, a CPU plugin can register its context under `CPUContext`.

```java
// In the CPU plugin's constructor
ContextPool pool = applicationApi.getContextPool();
pool.register(pluginID, context, CPUContext.class);
```

In [`Plugin.initialize()`][pluginInitialize]{:target="_blank"}, a device can look up the CPU context using its own
plugin ID and the same interface.

```java
cpu = applicationApi.getContextPool().get(pluginID, CPUContext.class);
```

Use `getMemory(pluginID, Byte.class)` when you need byte memory. It checks the cell type during lookup.
For a required context, let `ContextNotFoundException` fail initialization. For an optional context, catch it and skip
the feature that needs it. See [ContextPool][contextPool]{:target="_blank"} for indexed lookup and registration errors.

[contextPool]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/application/ContextPool.html
[pluginInitialize]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/Plugin.html#initialize()
[context]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/Context.html
[deviceContext]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/device/DeviceContext.html
[cpuContext]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/cpu/CPUContext.html
[memoryContext]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/memory/MemoryContext.html
