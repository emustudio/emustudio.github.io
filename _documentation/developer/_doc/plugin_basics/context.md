---
layout: default
title: Plugin contexts
nav_order: 2
parent: Plugin basics
permalink: /plugin_basics/context
---

{% include analytics.html category="developer" %}

# Plugin contexts

A context is an object through which one plugin serves other plugins. Its type is a Java interface. For example, the
CPU reads instructions with the `MemoryContext` of the memory. This page explains how to provide a context, how to look
one up, and how connections decide which one the plugin gets.

Three terms repeat below:

- *Context type* is the interface under which a plugin registers the context and others look it up.
- *Context ID* tells apart several contexts of one type. It is `default` if you do not set it.
- *Connection* is a line in the computer schema. A plugin sees only contexts of plugins it is connected to.

[Context catalog]({{ site.baseurl }}/plugin_basics/context_catalog) lists context types of all bundled plugins.

## Choose a context type

Use a standard type of emuLib whenever it is enough, because any plugin can then work with yours. When it is not
enough, define your own interface.

**Standard types** are [`MemoryContext`][memoryContext]{:target="_blank"}, [`CPUContext`][cpuContext]{:target="_blank"},
[`DeviceContext`][deviceContext]{:target="_blank"}, and [`CompilerContext`][compilerContext]{:target="_blank"}. The first and
the third have a type parameter for the data they carry, such as `Byte`.

**Custom types** extend [Context][context]{:target="_blank"} or a standard type. For example, `Context8080` of the 8080
CPU adds ports and interrupts. Put the interface into a separate `api` package of the plugin. Plugins which use it then
depend on [the plugin JAR]({{ site.baseurl }}/plugin_basics/#plugin-dependencies).

## Provide a context

Providing a context takes two steps, and they must match.

1. Declare the context in the descriptor. The SSEM memory provides bytes:

   {:.code-example}
   ```yaml
   provides:
     - context: net.emustudio.emulib.plugin.memory.MemoryContext
       cellType: java.lang.Byte
   ```

2. Register it in the constructor of the plugin:

   {:.code-example}
   ```java
   applicationApi.getContextPool().register(MemoryContext.class, context);
   ```

Other plugins can now look the context up. The registration fails if the descriptor does not declare the context, if
its `cellType` differs from what `getCellType()` or `getDataType()` of the context returns, or if the constructor has
already ended.

A lookup finds only the exact type of the registration. If your context implements more interfaces which others may
want, declare and register each of them. The Z80 CPU registers one object as `CPUContext`, `Context8080`, and
`ContextZ80`, so devices made for the 8080 CPU work with it.

## Look up a context

A lookup also takes two steps.

1. Declare the context in the descriptor. The SSEM CPU needs a memory, and the SSEM memory can use a compiler:

   {:.code-example}
   ```yaml
   # SSEM CPU
   requires:
     - context: net.emustudio.emulib.plugin.memory.MemoryContext
       cellType: java.lang.Byte
   ```

   {:.code-example}
   ```yaml
   # SSEM memory
   requires:
     - context: net.emustudio.emulib.plugin.compiler.CompilerContext
       optional: true
   ```

2. Get it from the [ContextPool][contextPool]{:target="_blank"} in `initialize()`. Use `getOrThrow` for a context without
   which the plugin cannot work, and `get` for an optional one:

   {:.code-example}
   ```java
   // SSEM CPU
   memory = applicationApi.getContextPool().getOrThrow(MemoryContext.class);

   // SSEM memory
   applicationApi.getContextPool().get(CompilerContext.class)
           .ifPresent(compiler -> compiler.addProgramLoader("memory", new Loader()));
   ```

If no connected plugin has the context, `getOrThrow` throws `ContextNotFoundException` and `get` returns an empty
`Optional`. If more of them match, both throw `AmbiguousContextException`.

The schema editor reads `requires` and warns users about a computer which cannot work. Keep the list the same as the
lookups in the code. An entry has these keys:

{:.table-responsive}
{:.table .table-stripped}
|---
| Key | Meaning
|-|-
| `context` | Full name of the context type. Write a nested type with `$`
|---
| `id` | Context ID, `default` if missing. At most 32 lowercase letters, digits, and hyphens, starting with a letter
|---
| `cellType` | Full name of the Java type of memory cells or device data
|---
| `label` | Name of the context for users
|---
| `optional` | `true` if the plugin works without the context. Allowed only in `requires`
|===

{: .warning }
> `get(PioContext.class)` needs the class `PioContext` even when no plugin provides it. If an optional context comes from
> another plugin, that JAR may not be in the virtual computer, and the lookup ends with `NoClassDefFoundError`. List the
> JAR in the manifest `Class-Path`, or make the lookup only when users ask for the feature.

## Tell apart contexts of one type

A CPU with two tapes needs to know which one is the input. Context IDs solve it: the CPU names its needs, and
connections assign a plugin to each name. The RASP CPU declares two of them:

{:.code-example}
```yaml
requires:
  - context: net.emustudio.plugins.device.abstracttape.api.AbstractTapeContext
    id: input
    cellType: net.emustudio.plugins.device.abstracttape.api.TapeSymbol
    label: Input tape
  - context: net.emustudio.plugins.device.abstracttape.api.AbstractTapeContext
    id: output
    cellType: net.emustudio.plugins.device.abstracttape.api.TapeSymbol
    label: Output tape
```

Each tape registers its context as `default`. In the computer config file, a connection has an ID at both ends:

{:.code-example}
```toml
[[connections]]
bidirectional = true
from = "c6bbc8b5-fed7-4940-8d08-fb5ecd3f41bc" # abstract tape
to = "f6e16d46-1c77-4ac9-9029-1a8652bc0f68"   # RASP CPU
points = []
to_port = "output"
```

`from_port` and `to_port` are the IDs, and a missing one means `default`. The CPU then calls
`getOrThrow(AbstractTapeContext.class, "output")` and gets the context `default` of this tape.

![The RASP CPU looks up "input" and "output". Each connection leads from this ID to the context "default" of one tape]({{ site.baseurl }}/assets/context-lookup.svg)

## How a lookup works

The pool searches for a type and an ID in these steps:

1. It takes the connections of the plugin. A plugin at the `from` end sees the plugin at the `to` end. A
   bidirectional connection works both ways.
2. If some of them have the wanted ID at the end of the plugin, only these are followed. Each leads to one context: the
   one with the wanted type, and with the ID at the other end of the connection.
3. Otherwise the pool looks for a context with the wanted type and ID in all plugins from step 1.
4. One context found is the result. None means a missing context, and more of them an ambiguous one.

Most computers do not need IDs at all: every connection has `default` at both ends, and types are enough to find the
right context.

[contextPool]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/application/plugins/ContextPool.html
[context]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/Context.html
[deviceContext]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/device/DeviceContext.html
[cpuContext]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/cpu/CPUContext.html
[memoryContext]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/memory/MemoryContext.html
[compilerContext]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/CompilerContext.html
