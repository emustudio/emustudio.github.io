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
Find the interface, its defining JAR, providers, and a lookup example in the
[Context catalog]({{ site.baseurl }}/plugin_basics/context_catalog).

A custom context interface extends [Context][context]{:target="_blank"} or a standard interface such as
[MemoryContext][memoryContext]{:target="_blank"}, [CPUContext][cpuContext]{:target="_blank"}, or
[DeviceContext][deviceContext]{:target="_blank"}. Extend a standard interface when consumers also need its methods.

Implement `Context#getName()` on each context. Use a short, descriptive name such as `"Intel 8253 PIT"`
that stays stable for the context's lifetime. Startup logs use it to identify the endpoint. Multiple instances
may share a name.

Register the context object under every interface its consumers look up. The pool matches the exact interface.
The 8080 plugin uses this to expose `CPUContext` to the host and `Context8080` to devices that attach to CPU ports.

```java
// In the CPU plugin's constructor
ContextPool pool = applicationApi.getContextPool();
pool.register(pluginID, context, CPUContext.class);
pool.register(pluginID, context, Context8080.class);
```

Pass the requesting plugin's ID when you look up a context. For example, an Altair device looks up its connected CPU
in [`Plugin.initialize()`][pluginInitialize]{:target="_blank"}.

```java
cpu = applicationApi.getContextPool().get(pluginID, Context8080.class);
```

Use `getMemory(pluginID, Byte.class)` when you need byte memory. It checks the cell type during lookup.
For a required context, let `ContextNotFoundException` fail initialization. For an optional context, catch it and skip
the feature that needs it. See [ContextPool][contextPool]{:target="_blank"} for indexed lookup and registration errors.

## Describe lookups in the plugin descriptor

Use the fully qualified Java interface name. A `provides` index counts registrations of that interface within one
plugin, starting at zero. A `requires` index counts registrations of that interface across the virtual computer,
including providers the requesting plugin cannot access. The host constructs the compiler, CPU, and memory, then
constructs devices in computer config order. Register contexts in the constructor in the order you declare them.

Use `index = -1` for the first accessible context. The pool follows a connection from the requester to the provider.
A bidirectional connection lets either endpoint look up the other's contexts. Typed lookups validate the selected
registration's cell type or read and write types. A **Context match** confirms this lookup from the known declarations.
The host still checks plugin initialization and I/O port ownership when the computer starts.

When part of a contract depends on a setting, omit the corresponding static list. A bundled plugin can add
`[[contextNotes]]` entries for the catalog with an `interface`, `direction` (`provides` or `requires`),
`mode`, and `purpose`. Give a mode entry its actual lookup `index` where applicable and set
`documentationUrl` to link to the plugin guide.

[contextPool]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/application/ContextPool.html
[pluginInitialize]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/Plugin.html#initialize()
[context]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/Context.html
[deviceContext]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/device/DeviceContext.html
[cpuContext]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/cpu/CPUContext.html
[memoryContext]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/memory/MemoryContext.html
