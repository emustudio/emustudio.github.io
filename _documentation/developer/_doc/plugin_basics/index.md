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

Package each plugin as a JAR and put it in the matching `compiler/`, `cpu/`, `memory/`, or `device/` directory
of the emuStudio installation. Bundled plugin sources are grouped by type under `plugins/` in the emuStudio
repository.

## Naming conventions

Use the naming convention for your plugin type and append `.jar`. Include the model, computer, or language the
plugin supports. Add the manufacturer when it helps identify the model.

{:.table-responsive}
{:.table .table-stripped}
|---
| Plugin type | Naming convention | Examples
|-|-|-
| Compiler | `as-[cpu type]` for assemblers, or a language/computer abbreviation | `as-8080`, `as-z80`, `brainc-brainduck`, `ramc-ram`, `raspc-rasp`
|---
| CPU | `[cpu model]-cpu`, or `[computer type]-cpu` | `8080-cpu`, `z80-cpu`, `ram-cpu`, `brainduck-cpu`
|---
| Memory | `[some feature]-mem`, or `[computer type]-mem` | `byte-mem`, `ram-mem`, `rasp-mem`
|---
| Device | `[device model]-[device type]` | `88-dcdd`, `88-sio`, `adm3a-terminal`, `simh-pseudo`, `vt100-terminal`
|===

Plugin JAR names use letters, digits, hyphens and underscores, as in `z80-cpu.jar` and `audio-ay3_8910-chip.jar`.
Use the actual filename when setting the plugin's `path` in a computer configuration; filenames can be case-sensitive.

## Plugin structure

emuStudio reads `META-INF/emustudio/plugin.toml` from the plugin JAR to show the plugin in the computer editor
before it creates an instance of the class named in `pluginClass`.

- Define the plugin's `title`, `description`, `documentationUrl`, `version`, and `copyright` in the descriptor.
  emuStudio uses this file as the sole source of plugin metadata.
- The root class must be public and concrete. It must implement [CPU][cpu]{:target="_blank"}, [Device][device]{:target="_blank"},
  [Memory][memory]{:target="_blank"}, or [Compiler][compiler]{:target="_blank"}.
- Set `type` to `cpu`, `device`, `memory`, or `compiler` to match the interface.
- Provide a public constructor with parameters `long`, [ApplicationApi][applicationApi]{:target="_blank"}, and [PluginSettings][pluginSettings]{:target="_blank"}, in that order. emuStudio passes these values when it creates the plugin.

This device example uses `AbstractPlugin` to keep the constructor arguments available to its lifecycle methods.

{:.code-example}
```java
package org.example.terminal;

public class SamplePlugin extends AbstractPlugin implements Device {

    public SamplePlugin(long pluginId, ApplicationApi applicationApi, PluginSettings settings) {
        super(pluginId, applicationApi, settings);
    }

    // Implement the Device methods here.
}
```

[AbstractPlugin][abstractPlugin]{:target="_blank"} stores the constructor arguments in three protected fields.

Use `getPluginDescriptor()` to read metadata from a plugin instance. To read a descriptor before creating the plugin,
use `PluginDescriptor.forClass(...)` when the class is available or `PluginDescriptor.read(...)` when you have its JAR.

- Pass the assigned `pluginID` to operations that identify the caller, such as registering or looking up a context.
- Use `applicationApi` to access host services such as the context pool, dialogs, and shared Swing controls.
- Use `settings` to read plugin settings and save user choices.

Use the [MachineControl][machineControl]{:target="_blank"} service from `applicationApi.getMachineControl()` for controls
that start, pause, step, or reset the CPU. Submit commands after initialization and handle their asynchronous results.

See [Loading and initialization]({{ site.baseurl }}/plugin_basics/loading) for when to set up the plugin and
register or look up [plugin contexts]({{ site.baseurl }}/plugin_basics/context).

### Plugin descriptor

Put the descriptor at `src/main/resources/META-INF/emustudio/plugin.toml` in a Gradle module. Use a short
`title` and describe what the user can do with the plugin in `description`. Computer Information shows the description
and uses `documentationUrl` for its **User documentation** button. The Schema Editor searches the title, purpose,
category, JAR name, and tags.

```toml
pluginClass = "org.example.terminal.SamplePlugin"
type = "device"
title = "Sample terminal"
description = "Displays guest output over a serial channel."
documentationUrl = "https://example.org/sample-terminal"
version = "1.2.3"
copyright = "Copyright 2026 Example Author"
category = "peripheral"
tags = ["display", "serial"]
provides = []

[[requires]]
interface = "net.emustudio.emulib.plugin.device.DeviceContext"
readType = "java.lang.Byte"
writeType = "java.lang.Byte"

[settings.columns]
label = "Columns"
type = "integer"
default = 80
```

Choose one device category. A `peripheral` represents an endpoint, a `controller` operates a peripheral or
performs a machine operation, an `interconnect` routes requests, and a `composite` models several device
roles. Devices with no declared category appear under **Other**. Add tags for traits such as `audio` or `input`.

Declare each static context registration in `provides` and each static lookup in `requires`. Use an empty
array for a side with no contexts. Omit a list when the contract depends on a setting or on runtime behavior.
Set `optional = true` on a lookup the plugin can skip when no provider is accessible. See
[Plugin contexts]({{ site.baseurl }}/plugin_basics/context) for named ports and connection direction, and the
[Context catalog]({{ site.baseurl }}/plugin_basics/context_catalog) for examples. Keep these declarations in sync with
the plugin's calls to the context pool. See [PluginDescriptor][pluginDescriptor]{:target="_blank"} for the full contract.

Declare editable instance settings under `settings`. Use the same keys the plugin reads from
`PluginSettings`. Give each entry a `label` and a `type`, with a `default` or `choices` where applicable.
Define list item types under `items` and table keys under `keys`.

```toml
[settings.palette]
label = "Palette"
type = "list"
items = { type = "string" }

[settings.serial]
label = "Serial options"
type = "table"

[settings.serial.keys.baud]
label = "Baud rate"
type = "integer"
choices = [9600, 19200]
```

Use `string`, `boolean`, `integer`, `float`, `list`, or `table` for standard TOML values. Date and
time values use `local-date`, `local-time`, `local-date-time`, or `offset-date-time`. The descriptor holds
the definitions. The computer config file holds the values for each plugin instance.

### Version and copyright metadata

Put `version` and `copyright` in the plugin descriptor. Bundled Gradle modules use `version = "@project.version@"`.
Gradle expands the token with the same `project.version` as the JAR manifest's `Implementation-Version`.
Computer Information and automation logs read the metadata from the descriptor in each plugin's own JAR.

### Settings

Use `PluginSettings` for options users set per computer, such as a display scale or input file. Store them under
unprefixed keys in the plugin's settings table in the computer config file. Use typed getters and supply defaults for missing `Optional`
values so the plugin can start with an empty settings table. Match the defaults declared in the plugin descriptor.
Use `getArray()` for lists of strings and `getSubSettings()` for groups of related options.

Call `set(key, value)` after validating and accepting a change. It saves immediately on the calling thread.
Pass `null` to remove a setting and let the next read use the default.

```java
int scale = settings.getInt("scale").orElse(2);
// After the user applies a valid new scale:
settings.set("scale", selectedScale);
```

Read `emustudio.*` keys to adapt to application settings. These keys are read-only to plugins.
Check `settings.getBoolean(PluginSettings.EMUSTUDIO_NO_GUI).orElse(false)` before creating Swing windows. During
`auto --no-gui`, emuStudio sets this flag and enables AWT headless mode before constructing plugins. Keep machine logic
usable without a window and release plugin resources in `destroy()`.

### Automatic emulation

During automatic emulation, emuStudio calls
[`Plugin.startAutomation()`]({{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/Plugin.html#startAutomation%28%29)
after reset in both windowed and headless runs. Load configured input, open output logs, or start workers here.
Keep this work independent of `showGUI()`. Complete the future once the plugin is ready for the first guest instruction.
Complete it exceptionally if setup fails.

Use `inputFileName` and `outputFileName` for a plugin's primary automation files when it has them. Give additional
files names that describe what they contain.

At the end of the run, emuStudio calls
[`Plugin.stopAutomation()`]({{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/Plugin.html#stopAutomation%28%29)
and waits for its future before closing the virtual computer. Cancel pending automation events and signal any automation workers
to stop. Return promptly, then complete the future once those workers have stopped accessing the virtual computer. Handle cleanup
even if startup failed partway through or was skipped.

Both default implementations complete immediately.

### Shared Swing helpers

Use the [GUI][gui]{:target="_blank"} factory from `applicationApi.getGUI()` to build Swing controls that match
emuStudio. If the factory is unavailable, skip window creation. Use `gui.styleTable(table)` for an existing `JTable`.
Create and update controls on the event-dispatch thread. Use a `SwingWorker` for tasks such as loading a large file.

Use [DialogBase][dialogBase]{:target="_blank"} for plugin dialogs. It refreshes their layout against the native window
insets each time they appear, including modal dialogs and dialogs reopened after disposal. Escape closes the dialog
when the focused control leaves the key available. Override `shouldCloseOnEscape()` for windows that forward Escape
to an emulated keyboard. For other Swing windows,
call `GUI.relayoutOnShow(window)` once on the EDT before showing the window for the first time. The helper prevents
temporary gaps around the contents while preserving the window size.

Use `GUI.shortenToFit(text, component, width)` when a long file path must fit in a label. It measures the component's
font and inserts a middle ellipsis, so users can still recognize the start of the path and the filename. Recalculate
the text when the value, font, or available width changes. At very narrow widths, it returns only the dots that fit,
or an empty string. Keep the full path in a tooltip or another control.

### GUI icons

Package the icon in each module that uses it so it is available from that module's JAR. For example, put `clear.png`
in the `icons` resource directory relative to `MyPanel`'s package and load it with
`GUI.loadIcon("icons/clear.png", MyPanel.class)`. Look up the SVG source for bundled artwork in the emuStudio
repository's `resources/icons/manifest.json`.

Include `clear@2x.png` next to `clear.png` at twice the width and height for sharper rendering on high-resolution
displays. When both files are present, `loadIcon()` returns an `ImageIcon` backed by a `BaseMultiResolutionImage`,
which preserves the base icon's logical size. The base image works on its own. If it is missing, `loadIcon()` returns
`null`.

When using `gui.toolbarButton(action)` for an icon-only button, put the icon in `Action.SMALL_ICON` and the operation
name, such as `Clear output`, in `Action.SHORT_DESCRIPTION`. The factory uses the description for the tooltip and
accessible name so users can identify the button without interpreting the icon.

## Third-party dependencies

Bundle private third-party libraries in the plugin JAR so users can install it as a single file. Mark the libraries
emuStudio provides as compile-time dependencies, such as Gradle `compileOnly`, so the plugin uses the host's copies
at runtime. emuStudio bundles the following libraries.

- [emuLib][emulib]{:target="_blank"} `net.emustudio:emulib` for the plugin API
- [ANTLR4 runtime][antlr-runtime]{:target="_blank"} `4.13.2` for generated parsers
- [SLF4J][slf4j]{:target="_blank"} `2.0.17` for logging
- [Picocli][picoli]{:target="_blank"} `4.7.7` for command-line parsing

Use the versions declared in the target emuStudio checkout's `build.gradle` when building for that checkout.

## Plugin dependencies

Declare a plugin dependency when your plugin uses classes from another plugin JAR. For example, the Z80 CPU uses
`Context8080` from the 8080 CPU. In the emuStudio build, it declares `cpuLib project(":plugins:cpu:8080-cpu")`.
Gradle writes the direct dependency to `META-INF/MANIFEST.MF` as `Plugin-Dependencies: cpu:8080-cpu` so the loader
can make those classes available to the Z80 CPU. To add a plugin instance to the virtual computer, select it separately in the
computer configuration.

If you package the JAR yourself, write the `Plugin-Dependencies` entry in its manifest. List each dependency as
`type:artifact`, separated by spaces, with the JAR's base name as the artifact. Install each dependency JAR at the
corresponding location under the configured plugin root. For example, emuStudio looks for `cpu:8080-cpu` at
`cpu/8080-cpu.jar`. The loader rejects plugin JARs containing a manifest `Class-Path` field or a `META-INF/INDEX.LIST`
file.

## Incorporating a plugin in emuStudio

To ship a plugin with emuStudio, add its module under `plugins/<type>/<name>` and register it in `settings.gradle`.
The application build then installs the plugin JAR under its type directory, such as `compiler/`.

When the plugin is part of a new bundled virtual computer, add the computer config file to
`application/src/main/files/config` so users can select the virtual computer with its plugins and settings in place.

Use a `distributionFiles` copy spec to install files users open directly from the distribution, such as sample source.
The application includes each plugin's copy spec alongside its JAR. Group sample programs by virtual computer under
`examples/<computer>/`. If the plugin uses the shared ANTLR compiler convention, put sample programs in
`src/main/examples` and set `examplesDirectory` to the virtual computer's directory under `examples/`, such as
`brainduck` or `altair8800/8080`.

If users should be able to run the plugin's tool directly from the command line, set `moduleMainClass` to the class
with its `main` method. The build generates Unix and Windows launchers named after the module. For example, `as-z80`
uses this entry point for its assembler.

{:.code-example}
```groovy
ext {
    moduleMainClass = 'net.emustudio.plugins.compiler.asZ80.Runner'
}
```

The launchers in `bin/` put the plugin JAR and application libraries on the classpath. If the tool calls code from
another plugin, add that project to `toolPluginLib` so the launcher includes its JAR. The RAM compiler uses this for
`ram-mem`. To pass JVM flags, users can set the launcher's options variable. Its default name is the uppercased
launcher name with hyphens replaced by underscores and `_OPTS` appended, as in `AS_Z80_OPTS`. Set `moduleJvmOptions`
if the launcher needs a different variable name.

[emulib]: https://central.sonatype.com/artifact/net.emustudio/emulib
[antlr-runtime]: https://www.antlr.org/
[slf4j]: https://www.slf4j.org/
[picoli]: https://picocli.info/

[pluginSettings]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/application/settings/PluginSettings.html
[applicationApi]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/application/ApplicationApi.html
[cpu]: {{ site.baseurl}}/emulib_javadoc/net/emustudio/emulib/plugin/cpu/CPU.html
[device]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/device/Device.html
[memory]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/memory/Memory.html
[compiler]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/Compiler.html
[pluginDescriptor]: https://github.com/emustudio/emuLib/blob/3b1cb8bd659821a959aa2deeb1a802d0ee285f57/src/main/java/net/emustudio/emulib/plugin/PluginDescriptor.java
[machineControl]: https://github.com/emustudio/emuLib/blob/3220ca5d080bcfc51dcb7a6879b99931c1dce8f5/src/main/java/net/emustudio/emulib/application/MachineControl.java
[abstractPlugin]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/AbstractPlugin.html
[gui]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/application/ui/GUI.html
[dialogBase]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/ui/components/DialogBase.html
