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
the feature that needs it. See [ContextPool][contextPool]{:target="_blank"} for registration and lookup errors.

## Describe lookups in the plugin descriptor

Use the fully qualified Java interface name in `[[provides]]` and `[[requires]]`. Set `port` when the plugin
registers or looks up a context on a named port. IDs start with a lowercase ASCII letter and contain up to
32 lowercase ASCII letters, digits, or hyphens. Each plugin instance may register an interface once per port.

Omit `port` in `[[provides]]` for a registration on `default`. Omit it in `[[requires]]` for an ordinary lookup,
which returns the first accessible context. An explicit `port = "default"` in `[[requires]]` uses named lookup and
requires a single matching provider on the requester's `default` port. Typed lookups check the selected
registration's cell type or read and write types.

When migrating a descriptor, remove `index` from `[[provides]]` and `[[requires]]`. For a lookup that needs a
specific provider, declare a named port and connect it to that provider in the computer config file.

When part of a contract depends on a setting, omit the corresponding static list. A bundled plugin can add
`[[contextNotes]]` entries for the catalog with an `interface`, `direction` (`provides` or `requires`),
`mode`, and `purpose`. Include `port` for a named endpoint and set
`documentationUrl` to link to the plugin guide.

## Connect named ports in a computer config file

The RASP CPU declares an `output` requirement in its descriptor. An abstract tape registers the same interface
on `default`, so the computer config file can assign any abstract tape instance to that role.

```toml
[[requires]]
interface = "net.emustudio.plugins.device.abstracttape.api.AbstractTapeContext"
port = "output"
label = "Output tape"
```

The RASP CPU looks up the context using its own plugin ID, the interface, and its local port.

```java
outputTape = pool.get(pluginID, AbstractTapeContext.class, "output");
```

In the bundled RASP computer, this connection joins the output tape to the CPU. `from` and `to` identify the
plugin instances. `from_port` and `to_port` name their endpoints and each defaults to `default` when omitted.

```toml
[[connections]]
bidirectional = true
from = "c6bbc8b5-fed7-4940-8d08-fb5ecd3f41bc" # Tape
to = "f6e16d46-1c77-4ac9-9029-1a8652bc0f68"   # RASP CPU
points = []
to_port = "output"
```

A one-way connection lets `from` look up contexts on `to`. A bidirectional connection lets either endpoint
look up the other's contexts. The pool follows the CPU's `output` connection and looks for one
`AbstractTapeContext` on the tape's `default` port. Use distinct CPU ports for `input` and `output` so device
order can change without changing tape roles.

The Schema Editor shows both port IDs and checks the wiring against the plugin descriptors. It reports
missing, ambiguous, or incompatible connections. The host checks context registrations and I/O port ownership
when the computer starts.

[contextPool]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/application/ContextPool.html
[pluginInitialize]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/Plugin.html#initialize()
[context]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/Context.html
[deviceContext]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/device/DeviceContext.html
[cpuContext]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/cpu/CPUContext.html
[memoryContext]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/memory/MemoryContext.html
