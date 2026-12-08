---
layout: default
title: Loading and initialization
nav_order: 1
parent: Plugin basics
permalink: /plugin_basics/loading
---

{% include analytics.html category="developer" %}

# Loading and initialization

emuStudio instantiates and initializes plugins in one thread. Each virtual computer owns one `URLClassLoader` shared
by its plugins and their dependencies. Classes and resources need unique package names within that virtual computer.
The application and emuLib APIs are provided by the parent classloader.

## Plugin instantiation

The loader starts with the plugin JARs selected in the computer config file. It follows their `Plugin-Dependencies` entries
transitively from the configured plugin root and adds each JAR to the classpath once, including when dependencies form
a cycle. If a dependency is missing, loading stops before any plugin is constructed. The error names the requesting
plugin and the expected plugin JAR path.

emuStudio instantiates only the plugin roots selected in the computer config file. For example, a Z80 virtual computer can use
`Context8080` from `8080-cpu.jar` while instantiating only the Z80 CPU. The loader reads the class name and type
from each selected JAR's [plugin descriptor]({{ site.baseurl }}/plugin_basics/#plugin-descriptor) and verifies that the class
implements the declared type.

### Constructor

Read the plugin's settings, create objects the plugin will reuse, and register any
[contexts]({{ site.baseurl }}/plugin_basics/context) it provides. Registering them now lets other plugins find them
during initialization.

## Plugin initialization

After constructing every plugin, emuStudio calls [`Plugin.initialize()`][pluginInitialize]{:target="_blank"} in
this order.

1. Compiler
2. Memory
3. CPU
4. Devices in the order as they are defined in the computer configuration

### Initialize the plugin

Look up the contexts your plugin needs from connected plugins and use them to finish setup. For example, a CPU
obtains the memory it will execute from. If a required context is missing, let initialization fail.

## Destruction

Closing a virtual computer destroys devices in reverse configuration order, then the CPU, memory, and compiler.
It closes the shared plugin classloader and computer configuration after plugin cleanup. A plugin's `destroy()` must
release its listeners, worker threads, audio resources, and windows. Plugins must leave closing the shared classloader
to the application. Loading or construction failures also close the loader.

[pluginInitialize]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/Plugin.html#initialize()
