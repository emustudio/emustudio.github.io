---
layout: default
title: Plugin basics
nav_order: 3
has_children: true
has_toc: false
permalink: /plugin_basics/
---

{% include analytics.html category="developer_basics" %}

# Plugin basics

A plugin is a JAR with a root class and a descriptor. This page covers what every plugin has in common: its name, its
root class, its descriptor, its dependencies, and its place in the emuStudio build. The pages below it cover one topic
each.

- [Loading and initialization]({{ site.baseurl }}/plugin_basics/loading) lists what emuStudio calls and when.
- [Plugin contexts]({{ site.baseurl }}/plugin_basics/context) connect plugins with each other. The
  [context catalog]({{ site.baseurl }}/plugin_basics/context_catalog) lists all contexts of bundled plugins.
- [Plugin settings]({{ site.baseurl }}/plugin_basics/settings) hold what users configure for each computer.
- [GUI]({{ site.baseurl }}/plugin_basics/gui) builds windows and dialogs.
- [Automation and console]({{ site.baseurl }}/plugin_basics/automation) run a plugin without a user.
- [Annotations]({{ site.baseurl }}/plugin_basics/annotations) attach labels, comments, and breakpoints to addresses.
- [Utility classes]({{ site.baseurl }}/plugin_basics/utility_classes) and
  [File loaders]({{ site.baseurl }}/plugin_basics/file_loaders) save you from writing common code.

Samples in this documentation come from the plugins of the [SSEM][ssem]{:target="_blank"} computer unless the text says
otherwise. They are small, and together they cover all plugin types.

{:.table-responsive}
{:.table .table-stripped}
|---
| Plugin | Type | Shows
|-|-|-
| [`as-ssem`][as-ssem]{:target="_blank"} | Compiler | Lexer, parser, code generation, command-line runner
|---
| [`ssem-cpu`][ssem-cpu]{:target="_blank"} | CPU | Instruction emulation, generated decoder, debugger symbols
|---
| [`ssem-mem`][ssem-mem]{:target="_blank"} | Memory | Thread-safe memory, program loader, window with a table
|---
| [`ssem-display`][ssem-display]{:target="_blank"} | Device | Memory listener, text screen, console output
|===

## Naming conventions

Use the naming convention for your plugin type and append `.jar`. Include the model, computer, or language the
plugin supports. Add the manufacturer when it helps identify the model.

{:.table-responsive}
{:.table .table-stripped}
|---
| Plugin type | Naming convention | Examples
|-|-|-
| Compiler | `as-[cpu type]` for assemblers, or a language/computer abbreviation | `as-8086`, `as-ssem`, `brainc-brainduck`, `ramc-ram`
|---
| CPU | `[cpu model]-cpu`, or `[computer type]-cpu` | `8080-cpu`, `z80-cpu`, `ram-cpu`, `ssem-cpu`
|---
| Memory | `[some feature]-mem`, or `[computer type]-mem` | `byte-mem`, `ram-mem`, `ssem-mem`
|---
| Device | `[device model]-[device type]` | `88-floppy`, `88-sio`, `adm3A-terminal`, `simh-pseudo`, `vt100-terminal`
|===

Plugin JAR names use letters, digits, hyphens and underscores, as in `z80-cpu.jar` and `audio-ay3_8910-chip.jar`.
Use the actual filename when setting the plugin's `path` in a computer config file; filenames can be case-sensitive.

## Plugin structure

A plugin needs a root class and a descriptor which names it. emuStudio reads the descriptor first, so it can list the
plugin in the schema editor without loading any class.

The root class must:

- be public, with a public constructor which takes `long`, [ApplicationApi][applicationApi]{:target="_blank"}, and
  [PluginSettings][pluginSettings]{:target="_blank"}, in this order,
- implement the interface of its type: [Compiler][compiler]{:target="_blank"}, [CPU][cpu]{:target="_blank"},
  [Memory][memory]{:target="_blank"}, or [Device][device]{:target="_blank"}.

[AbstractPlugin][abstractPlugin]{:target="_blank"} keeps the constructor arguments in protected fields and reads the
descriptor. CPUs and compilers extend `AbstractCPU` and `AbstractCompiler`, which are based on it. This is a complete
device which does nothing:

{:.code-example}
```java
package org.example.terminal;

public class SamplePlugin extends AbstractPlugin implements Device {

    public SamplePlugin(long pluginId, ApplicationApi applicationApi, PluginSettings settings) {
        super(pluginId, applicationApi, settings);
    }

    @Override
    public boolean isAutomationSupported() {
        return true;
    }

    @Override
    public boolean isGuiSupported() {
        return false;
    }

    @Override
    public void initialize() throws PluginInitializationException {
    }

    @Override
    public void showGUI() {
    }

    @Override
    public void reset() {
    }

    @Override
    public void destroy() {
    }
}
```

The three arguments have these roles:

- `pluginId` is a unique number of this instance. Use it to tell apart several instances of one plugin, for example in a
  log.
- `applicationApi` offers services of emuStudio, see the table below.
- `settings` hold values from the computer config file.

`ApplicationApi` gives each plugin its own view of the services, so no method asks who calls it.

{:.table-responsive}
{:.table .table-stripped}
|---
| Method | Service
|-|-
| `getContextPool()` | [Contexts]({{ site.baseurl }}/plugin_basics/context) of connected plugins
|---
| `getMachineControl()` | [Starting, pausing, and resetting]({{ site.baseurl }}/cpu/runstate#control-the-cpu-from-a-plugin) the computer
|---
| `getDebugging()` | [Symbols, columns, and entries]({{ site.baseurl }}/cpu/debugging) of the debugger and the CPU panel
|---
| `getAnnotations()` | [Labels, comments, and breakpoints]({{ site.baseurl }}/plugin_basics/annotations)
|---
| `getGUI()`, `getDialogs()` | [Windows and dialogs]({{ site.baseurl }}/plugin_basics/gui)
|---
| `getRunMode()`, `getConsole()` | [Automation]({{ site.baseurl }}/plugin_basics/automation)
|===

## Plugin descriptor

The descriptor is the only source of plugin metadata. Put it at `src/main/resources/META-INF/emustudio/plugin.yaml` in a
Gradle module. This is the descriptor of the SSEM CPU:

{:.code-example}
```yaml
type: cpu
pluginClass: net.emustudio.plugins.cpu.ssem.CpuImpl
title: SSEM CPU
version: "@project.version@"
description: Emulator of SSEM machine
documentationUrl: https://www.emustudio.net/documentation/user/ssem/
copyright: © Copyright 2006-@today.year@, Peter Jakubčo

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

The keys fall into three groups: metadata, contexts, and settings. An unknown key is an error, so emuStudio reports
typing mistakes.

{:.table-responsive}
{:.table .table-stripped}
|---
| Key | Required | Meaning
|-|-|-
| `type` | yes | `compiler`, `cpu`, `memory`, or `device`
|---
| `pluginClass` | yes | Full name of the root class
|---
| `title` | yes | Name of the plugin as users see it
|---
| `version` | yes | Version of the plugin. Quote a version which looks like a number, such as `"1.0"`
|---
| `category` | devices only | `bus`, `cpu`, `storage`, `communication`, `display`, `sound`, `input`, or `other`
|---
| `description` | no | What the user can do with the plugin
|---
| `documentationUrl` | no | Page with user documentation
|---
| `copyright` | no | Copyright notice
|---
| `provides`, `requires` | no | Contexts which the plugin [registers and looks up]({{ site.baseurl }}/plugin_basics/context)
|---
| `settings` | no | [Plugin settings]({{ site.baseurl }}/plugin_basics/settings) which users can edit
|===

The emuStudio build replaces `@project.version@` with the version of emuStudio and `@today.year@` with the current year.

`getDescriptor()` returns the parsed descriptor of a plugin instance. Take texts from it instead of repeating them; the
SSEM display uses `getDescriptor().getTitle()` as the title of its window. See
[PluginDescriptor][pluginDescriptor]{:target="_blank"} for the full contract.

## Third-party dependencies

A plugin sees three groups of classes: the Java platform, the libraries which emuStudio shares, and JARs of plugins in
the same virtual computer. The shared libraries are:

- [emuLib][emulib]{:target="_blank"} `net.emustudio:emulib` with the plugin API,
- [ANTLR runtime][antlr-runtime]{:target="_blank"} for generated parsers,
- [SLF4J][slf4j]{:target="_blank"} for logging,
- the libraries of emuLib for YAML and video files.

Declare the shared libraries as `compileOnly`, so the plugin uses the copies of emuStudio. Their versions are in the
`libs` table of the root [`build.gradle`][buildGradle]{:target="_blank"}. The root build does this for emuLib and SLF4J
in all bundled plugins; compilers add the ANTLR runtime.

Bundle any other library in the plugin JAR, so users can install the plugin as a single file. Other classes of
emuStudio are hidden from plugins, so a bundled library cannot clash with a version which emuStudio uses. All plugins of
a virtual computer share one class loader. If two plugins could bundle different versions of the same library, relocate
its packages.

## Plugin dependencies

A plugin which implements or uses an interface from another plugin depends on its JAR. Two steps are possible: the first
is needed always, the second only sometimes.

1. Add the other plugin to the compile classpath. The SSEM plugins need only emuLib, but a device for the Altair
   computer uses `Context8080` from the 8080 CPU:

   {:.code-example}
   ```groovy
   dependencies {
     compileOnly project(':plugins:cpu:8080-cpu')
   }
   ```

   This is enough if the other plugin is always in the same virtual computer, because plugins of a virtual computer can
   use classes of each other.

2. List the JAR in the manifest `Class-Path` if the plugin needs the classes even when the other plugin is not in the
   virtual computer. The path is relative to the plugin JAR. The Z80 CPU does it, because its `ContextZ80` extends
   `Context8080` and no computer has both CPUs:

   {:.code-example}
   ```groovy
   jar {
     manifest {
       attributes('Class-Path': '8080-cpu.jar')
     }
   }
   ```

`Class-Path` makes classes available. It does not add an instance of the other plugin to the virtual computer; users do
that in the schema editor.

## Incorporating a plugin in emuStudio

emuStudio installs every module of its Gradle build which has the path `:plugins:<type>:<name>`. To ship a plugin with
emuStudio:

1. Put its module to `plugins/<type>/<name>`. Its `build.gradle` contains only what is specific for the plugin, because
   the root `build.gradle` configures all plugins.
2. Add `include ':plugins:<type>:<name>'` to `settings.gradle`. The distribution now has the JAR in the directory of its
   type, for example `cpu/ssem-cpu.jar`.
3. If the plugin belongs to a new virtual computer, add the computer config file to `application/src/main/files/config`.
   The computer now appears in the **Open computer** dialog.
4. Run `./gradlew :application:installDist` and start emuStudio from `application/build/install/emuStudio`.

Three optional parts of a module also get to the distribution:

- *Example programs* of a compiler are in `src/main/examples`. Set `ext.examplesDirectory = 'ssem'` to install them to
  `examples/ssem`.
- *Other files* in `src/main/files` are copied to the root of the distribution with their directories.
- *A command-line launcher* is generated for each plugin JAR with a `Main-Class`:

  {:.code-example}
  ```groovy
  jar {
    manifest {
      attributes('Main-Class': 'net.emustudio.plugins.compiler.ssem.Runner')
    }
  }
  ```

  Unix and Windows launchers are in `bin/` and have the name of the JAR, here `bin/as-ssem`. Their classpath contains
  the JAR, plugins from its `compileOnly` dependencies, and `lib`. Users pass JVM options in a variable with the name of
  the launcher, here `AS_SSEM_OPTS`. Set `ext.moduleJvmOptions` to rename it.

[ssem]: https://www.emustudio.net/documentation/user/ssem/
[as-ssem]: https://github.com/emustudio/emuStudio/tree/develop/plugins/compiler/as-ssem
[ssem-cpu]: https://github.com/emustudio/emuStudio/tree/develop/plugins/cpu/ssem-cpu
[ssem-mem]: https://github.com/emustudio/emuStudio/tree/develop/plugins/memory/ssem-mem
[ssem-display]: https://github.com/emustudio/emuStudio/tree/develop/plugins/device/ssem-display
[buildGradle]: https://github.com/emustudio/emuStudio/blob/develop/build.gradle

[emulib]: https://central.sonatype.com/artifact/net.emustudio/emulib
[antlr-runtime]: https://www.antlr.org/
[slf4j]: https://www.slf4j.org/

[pluginSettings]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/application/PluginSettings.html
[applicationApi]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/application/ApplicationApi.html
[cpu]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/cpu/CPU.html
[device]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/device/Device.html
[memory]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/memory/Memory.html
[compiler]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/Compiler.html
[pluginDescriptor]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/PluginDescriptor.html
[abstractPlugin]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/AbstractPlugin.html
