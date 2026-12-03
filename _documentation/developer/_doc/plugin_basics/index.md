---
layout: default
title: Plugin basics
nav_order: 3
has_children: true
permalink: /plugin_basics/
---

{% include analytics.html category="developer_basics" %}

# Plugin basics

Each plugin is a separate Java module (source code can be written in any JVM language), compiled into a single JAR file.
The JAR file is then placed in the proper directory (e.g. `compiler/`, `cpu/`, `memory/`, and `device/`) in emuStudio
installation.

In the source code, plugins are located in `plugins/` subdirectory, then branched further by plugin type.

## Naming conventions

Plugin names are derived from JAR file names. A naming convention defines how the name should be picked. Each plugin
type has a different naming convention. General idea is that the JAR file name should say clearly what the plugin is
about.

A plugin JAR file name should be in the form of:

{:.code-example}
```
[specific abbreviation]-[plugin type].jar
```

where `[specific abbreviation]` means some custom abbreviation of the real world "device" the plugin emulates or is part of,
optionally preceded with the manufacturer (e.g. `intel-8080`, `adm-3A`, etc.).
Then `[plugin type]` follows, but in a form, as it is shown in the following table:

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

A plugin must contain a public class which is considered as _plugin root_. The plugin root is automatically found, then
instantiated by emuStudio, then assigned into a virtual computer and used.

- The root class must implement [CPU][cpu]{:target="_blank"}, [Device][device]{:target="_blank"},
  [Memory][memory]{:target="_blank"}, or [Compiler][compiler]{:target="_blank"}.
- Annotate that class with [@PluginRoot][pluginRoot]{:target="_blank"}. Set `type` to match the interface and supply a `title`. Each plugin JAR must have exactly one annotated root class.
- Provide a public constructor with parameters `long`, [ApplicationApi][applicationApi]{:target="_blank"}, and [PluginSettings][pluginSettings]{:target="_blank"}, in that order. emuStudio passes these values when it creates the plugin.

This device example uses `AbstractPlugin` to keep the constructor arguments available to its lifecycle methods.

{:.code-example}
```java
@PluginRoot(type = PLUGIN_TYPE.DEVICE, title = "Sample terminal", description = "Displays guest output")
public class SamplePlugin extends AbstractPlugin implements Device {

    public SamplePlugin(long pluginId, ApplicationApi applicationApi, PluginSettings settings) {
        super(pluginId, applicationApi, settings);
    }

    // Implement the Device methods here.
}
```

[AbstractPlugin][abstractPlugin]{:target="_blank"} stores the constructor arguments in three protected fields.

- Pass the assigned `pluginID` to operations that identify the caller, such as registering or looking up a context.
- Use `applicationApi` to access host services such as the context pool, dialogs, and shared Swing controls.
- Use `settings` to read plugin configuration and save user choices.

Register your own [plugin contexts]({{ site.baseurl }}/plugin_basics/context) in the constructor so other plugins can
find them. Look up connected plugins' contexts in `initialize()`, after emuStudio has constructed all the plugins.
See [Loading and initialization]({{ site.baseurl }}/plugin_basics/loading) for the full lifecycle.

Set `description` on `@PluginRoot` so users can see what the plugin does in Computer Information. Override
`getDescription()` when the text depends on plugin settings. Set
[`documentationUrl`]({{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/annotations/PluginRoot.html#documentationUrl%28%29)
to link to your user guide from the **User documentation** button below the description.
[`Plugin.getDocumentationUrl()`]({{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/Plugin.html#getDocumentationUrl%28%29)
reads this optional value.

### Version and copyright metadata

Package `version.properties` in the same package as the concrete plugin root class so users can identify the installed
version and see the copyright. In a Gradle module, put the file under `src/main/resources` in the subdirectory that
matches the class's package.

{:.code-example}
```properties
version=1.2.3
copyright=Copyright 2026 Example Author
```

The default `getVersion()` and `getCopyright()` methods load `<plugin package>.version` through the concrete plugin's
classloader. A missing bundle or key returns `(unknown)`. Override the methods only if the metadata needs to come from
another source.

### Settings

Use `PluginSettings` for options users set per computer, such as a display scale or input file. Store them under
unprefixed keys in the plugin's TOML settings table. Use typed getters and supply defaults for missing `Optional`
values so the plugin can start with an empty settings table. Use `getArray()` for lists of strings and
`getSubSettings()` for groups of related options.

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
after reset in both windowed and headless runs. Use this hook to prepare the configured work for the run, such as loading
tape input, opening an output log, or starting a background worker. Keep this setup independent of `showGUI()`. Complete
the future once the plugin is ready for the first guest instruction. If setup fails, complete the future exceptionally.

At the end of the run, emuStudio calls
[`Plugin.stopAutomation()`]({{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/Plugin.html#stopAutomation%28%29)
and waits for its future before destroying the machine. Cancel pending automation events and signal any automation workers
to stop. Return promptly, then complete the future once those workers have stopped accessing the machine. Handle cleanup
even if startup failed partway through or was skipped.

Both default implementations complete immediately.

### Shared Swing helpers

Get the [GUI][gui]{:target="_blank"} factory from `applicationApi.getGUI()` to build controls that match emuStudio,
such as buttons, text fields, toolbars, and titled panels. Call `gui.styleTable(table)` to apply the host's style to
a `JTable`. Reapplying it preserves the styled row height. Create and update Swing controls on the event-dispatch
thread (EDT). For a button that loads a large file, do the file work in a `SwingWorker` so the window stays responsive.

Use [DialogBase][dialogBase]{:target="_blank"} for plugin dialogs. It refreshes their layout against the native window
insets each time they appear, including modal dialogs and dialogs reopened after disposal. For other Swing windows,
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
at runtime. emuStudio 0.50 provides the following versions.

- [emuLib][emulib]{:target="_blank"} `net.emustudio:emulib:12.1.0` for the plugin API
- [ANTLR4 runtime][antlr-runtime]{:target="_blank"} `4.13.2` for generated parsers
- [SLF4J][slf4j]{:target="_blank"} `2.0.17` for logging
- [Picocli][picoli]{:target="_blank"} `4.7.7` for command-line parsing

Use the versions declared in the target emuStudio checkout's `build.gradle` when building for that checkout.

## Plugin dependencies

Declare a plugin dependency when your plugin uses classes from another plugin JAR. For example, the Z80 CPU uses
`Context8080` from the 8080 CPU. In the emuStudio build, it declares `cpuLib project(":plugins:cpu:8080-cpu")`.
Gradle writes the direct dependency to `META-INF/MANIFEST.MF` as `Plugin-Dependencies: cpu:8080-cpu` so the loader
can make those classes available to the Z80 CPU. To add a plugin instance to the machine, select it separately in the
computer configuration.

If you package the JAR yourself, write the `Plugin-Dependencies` entry in its manifest. List each dependency as
`type:artifact`, separated by spaces, with the JAR's base name as the artifact. Install each dependency JAR at the
corresponding location under the configured plugin root. For example, emuStudio looks for `cpu:8080-cpu` at
`cpu/8080-cpu.jar`. The loader rejects plugin JARs containing a manifest `Class-Path` field or a `META-INF/INDEX.LIST`
file.

## Incorporating a plugin in emuStudio

To ship a plugin with emuStudio, add its module under `plugins/<type>/<name>` and register it in `settings.gradle`.
The application build then installs the plugin JAR under its type directory, such as `compiler/`.

When the plugin is part of a new bundled computer, add its [TOML][toml]{:target="_blank"} configuration to
`application/src/main/files/config` so users can select the computer with its plugins and settings in place.

Use a `distributionFiles` copy spec to install files users open directly from the distribution, such as sample source.
The application includes each plugin's copy spec alongside its JAR. If the plugin uses the shared ANTLR compiler
convention, put sample programs in `src/main/examples` and the build installs them under `examples/<plugin-name>/`.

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
[pluginRoot]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/annotations/PluginRoot.html
[abstractPlugin]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/AbstractPlugin.html
[gui]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/application/ui/GUI.html
[dialogBase]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/ui/components/DialogBase.html
[toml]: https://toml.io/en/v0.5.0
