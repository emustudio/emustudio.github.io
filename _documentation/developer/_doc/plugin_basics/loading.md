---
layout: default
title: Loading and initialization
nav_order: 1
parent: Plugin basics
permalink: /plugin_basics/loading
---

{% include analytics.html category="developer" %}

# Loading and initialization

Opening a virtual computer constructs all its plugins, then initializes them. Closing it destroys them. This page
describes the three phases in the order in which they happen, and which thread calls the plugin in each of them.

![Life of plugins: read descriptors, load classes, construct plugins, initialize them, attach the CPU, reset, run, and destroy]({{ site.baseurl }}/assets/plugin-lifecycle.svg)

## Loading and construction

emuStudio loads plugins of the computer config file in these steps:

1. It reads the [descriptor]({{ site.baseurl }}/plugin_basics/#plugin-descriptor) of each plugin JAR. A JAR without a
   valid descriptor cannot be loaded.
2. It creates one `URLClassLoader` for all JARs of the virtual computer, so plugins can use classes of each other. The
   loader also follows the manifest `Class-Path` of each JAR, see
   [Plugin dependencies]({{ site.baseurl }}/plugin_basics/#plugin-dependencies).
3. It loads the root class of each plugin and checks that the class implements the interface of its `type`.
4. It calls the constructor of each plugin.

If any step fails, the computer does not open, and emuStudio shows which plugin caused it.

Because of the shared class loader, class names must be unique among plugins. Put classes of a plugin into its own
package.

### What to do in the constructor

Register [contexts]({{ site.baseurl }}/plugin_basics/context) and create objects which do not need other plugins.
The registration closes when the constructor ends. Other plugins may not exist yet, so do not look up contexts here.

The SSEM memory does only this:

{:.code-example}
```java
public MemoryImpl(long pluginId, ApplicationApi applicationApi, PluginSettings settings) {
    super(pluginId, applicationApi, settings);
    applicationApi.getContextPool().register(MemoryContext.class, context);
}
```

## Initialization

When all plugins exist, emuStudio calls [`initialize()`][pluginInitialize]{:target="_blank"} on each of them, once:

1. the compiler,
2. the memory,
3. the CPU,
4. devices, in the order of the computer config file.

After the last one, emuStudio compiles expressions which plugins added to the
[debugger]({{ site.baseurl }}/cpu/debugging), takes control of the CPU, and resets the computer. The reset calls `reset()`
of all plugins. The computer is now ready to run.

In automation, emuStudio first asks each plugin with `isAutomationSupported()`. If any plugin returns `false`, the
computer does not start.

### What to do in `initialize()`

Look up contexts of connected plugins, read [settings]({{ site.baseurl }}/plugin_basics/settings), and start threads if
the plugin needs any. For example, the SSEM display starts to listen to changes of the memory:

{:.code-example}
```java
MemoryContext<Byte> memory = applicationApi.getContextPool().getOrThrow(MemoryContext.class);
Crt newCrt = new Crt(memory);
memory.addMemoryListener(newCrt::memoryChanged);
crt = newCrt;
```

If the plugin cannot work, throw `PluginInitializationException`. Users see its message. `getOrThrow` throws a subclass
of it when a context is missing, so required contexts need no other code.

Do not reset or start the computer from `initialize()`. The commands of `MachineControl` have a CPU to control only after
the initialization.

## Destruction

Closing the computer calls `destroy()` in the opposite order: devices from the last one, the CPU, the memory, and the
compiler. Afterwards emuStudio closes the class loader.

`destroy()` must release all threads, files, and other resources the plugin holds. It is called even if `initialize()`
of this or another plugin failed, so check for `null` those fields which `initialize()` sets. Windows made with the
[GUI]({{ site.baseurl }}/plugin_basics/gui) are closed by emuStudio.

## Threads which call the plugin

Each kind of a call has its thread:

{:.table-responsive}
{:.table .table-stripped}
|---
| Thread | Calls
|-|-
| The thread which opens the computer | Constructor, `initialize()`, `destroy()`
|---
| Emulation thread | CPU instructions, therefore also `read` and `write` of memory and device contexts during a run, memory listeners, listeners of passed cycles, and `reset()`
|---
| UI thread | `showGUI()`, callbacks of widgets, table models
|===

A plugin is usually called from more of them. Make shared fields `volatile` or `final`, or guard them with a lock. Never
block the emulation thread or the UI thread. If a device needs to wait, for example for a file or a key, let its own
thread do it.

[pluginInitialize]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/Plugin.html#initialize()
