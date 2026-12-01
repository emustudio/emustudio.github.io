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

A class which is to be plugin root, must:

- implement some plugin interface (i.e. [CPU][cpu]{:target="_blank"}, [Device][device]{:target="_blank"}, [Memory][memory]{:target="_blank"} or [Compiler][compiler]{:target="_blank"})
- annotate the class with [PluginRoot][pluginRoot]{:target="_blank"} annotation
- implement a public constructor with three arguments of types (`long`, [ApplicationApi][applicationApi]{:target="_blank"}, [PluginSettings][pluginSettings]{:target="_blank"})

A sample plugin root class might look like this:

{:.code-example}
```java
@PluginRoot(type = PLUGIN_TYPE.DEVICE, title = "Sample device", description = "Does nothing useful")
public class SamplePlugin extends AbstractPlugin implements Device {

    public SamplePlugin(long pluginId, ApplicationApi emustudio, PluginSettings settings) {
        super(pluginId, emustudio, settings);
    }

    ...
}
```

[AbstractPlugin][abstractPlugin]{:target="_blank"} stores the constructor arguments in the protected fields
`pluginID`, `applicationApi` and `settings`. They have the following meaning:

- `pluginID` is a unique plugin identification, assigned by emuStudio. Some operations require it as an input argument.
- `applicationApi` is a runtime API implementation, provided by emuStudio application, to be used by plugins.
- `settings` are plugin's settings. A plugin can use it for reading/writing its custom or emuStudio settings.
  Updated settings are saved immediately in the configuration file, in the same thread.

If more classes implement some plugin interface, just one of them has to be annotated with `PluginRoot`.
If there are more classes like this, the plugin might not work correctly.

Set [`documentationUrl`]({{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/annotations/PluginRoot.html#documentationUrl%28%29)
on `@PluginRoot` to add a **User documentation** button below the plugin description in Computer Information.
[`Plugin.getDocumentationUrl()`]({{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/Plugin.html#getDocumentationUrl%28%29)
reads this optional value. Keep the description in `description` or override `getDescription()`
when the text depends on plugin settings.

### Version and copyright metadata

`Plugin` provides default `getVersion()` and `getCopyright()` methods, inherited by all plugin types and their abstract
base classes. Put a `version.properties` resource in the concrete plugin root class package:

{:.code-example}
```properties
version=1.2.3
copyright=Copyright 2026 Example Author
```

The default methods load `<plugin package>.version` through the concrete plugin's classloader, so resources are found in
the plugin JAR. A missing bundle or key returns `(unknown)`. Override the methods only when metadata cannot be represented by
that bundle; duplicating the standard resource lookup in every plugin is unnecessary.

### Settings

`PluginSettings` provides typed getters returning `Optional`, a single `set(key, value)` method, arrays, and nested
settings. Unprefixed keys belong to the plugin's TOML settings table. `set` persists changes immediately; setting
`null` removes the key.

Keys beginning with `emustudio.` read application settings and are read-only to plugins.
`PluginSettings.EMUSTUDIO_NO_GUI` reports whether the running application is headless. Create Swing windows only when
GUI mode is enabled, and close resources acquired by the plugin during destruction.

```java
boolean headless = settings.getBoolean(PluginSettings.EMUSTUDIO_NO_GUI).orElse(false);
int scale = settings.getInt("scale").orElse(2);
settings.set("scale", scale);
```

### Automatic emulation

During automatic emulation, emuStudio calls
[`Plugin.startAutomation()`]({{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/Plugin.html#startAutomation%28%29)
after reset in both windowed and headless runs.
Complete its future when the plugin is ready for the first guest instruction. At the end of the run, emuStudio calls
[`Plugin.stopAutomation()`]({{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/Plugin.html#stopAutomation%28%29)
and waits for its future before destroying the machine. Return promptly from this hook and
complete the future after the plugin's workers have stopped accessing the machine. The stop hook can also be called
after failed or skipped startup. Both default implementations complete immediately.

### Shared Swing helpers

`applicationApi.getGUI()` returns a factory of host-styled Swing components: labels, buttons, text fields, toolbars,
split and scroll panes, MigLayout panels and titled sections. `gui.styleTable(table)` applies the host's table style;
applying it repeatedly does not keep increasing row height. Keep long-running file operations off Swing's
event-dispatch thread (EDT), e.g. with a `SwingWorker`.

`DialogBase` refreshes its layout against actual native window insets whenever it is shown, including modal dialogs
and dialogs reopened after disposal. For other Swing windows, call `GUI.relayoutOnShow(window)`
once on the EDT before the first show. The helper prevents temporary decoration gaps
without changing the window size or repacking its contents.

For paths and other long labels, `GUI.shortenToFit(text, component, width)` measures the component's font and inserts a
middle ellipsis, keeping Unicode characters intact. Call it again after the value, font, or width changes. Zero or
negative widths produce empty text; very narrow widths show only the dots that fit. Keep the full value available
through a tooltip or another appropriate control.

### GUI icons

Use `GUI.loadIcon("icons/clear.png", MyPanel.class)` to load an icon from the plugin JAR; relative paths are resolved
against the given class. For sharper rendering on high-resolution displays, include `icons/clear@2x.png` at twice the
base image's width and height. The loader combines both images in a `BaseMultiResolutionImage` wrapped in an
`ImageIcon`, keeping the base icon's logical size. If the `@2x` resource is absent, it uses the base image; if the base
resource is absent, it returns `null`.

Package icons in the application or plugin that uses them, including artwork used by several modules.
Reference the owning module's resources directly, for example `GUI.loadIcon("icons/open-file.png", MyPanel.class)`.
emuLib provides icon loading and high-resolution support; it contains no application or plugin artwork.
The emuStudio repository's `resources/icons/manifest.json` maps each module's packaged resources to SVG sources.

`gui.toolbarButton(action)` takes its icon from the action's `SMALL_ICON`, and its tooltip and accessible name from
`SHORT_DESCRIPTION`. Supply a descriptive short description for icon-only buttons.

## Third-party dependencies

Bundle private third-party libraries in the plugin JAR. emuStudio supplies these shared libraries.

- [emuLib][emulib]{:target="_blank"}
- [ANTLR4 runtime][antlr-runtime]{:target="_blank"}
- [SLF4J logging][slf4j]{:target="_blank"}
- [Picocli][picoli]{:target="_blank"} for command-line parsing

Plugins that want to use the dependencies above should specify them as "provided" in the project.
The current emuStudio build uses `net.emustudio:emulib:12.1.0-SNAPSHOT`, ANTLR runtime `4.13.2`, SLF4J `2.0.17`, and
Picocli `4.7.7`. Use the versions declared in emuStudio's `build.gradle` when building a plugin for that checkout.

## Plugin dependencies

Gradle writes direct dependencies on other emuStudio plugins to the `Plugin-Dependencies` field in
`META-INF/MANIFEST.MF`. For example, the Z80 CPU declares `cpuLib project(":plugins:cpu:8080-cpu")` in Gradle, so its
manifest contains `Plugin-Dependencies: cpu:8080-cpu`.

For manually packaged plugins, list each dependency as `type:artifact`, separated by spaces. Use the JAR filename
without `.jar` as the artifact name. emuStudio resolves `cpu:8080-cpu` to `cpu/8080-cpu.jar` under the configured
plugin root. The loader rejects plugin JARs containing a manifest `Class-Path` field or a `META-INF/INDEX.LIST` file.

## Incorporating a plugin in emuStudio

Add the plugin module under `plugins/<type>/<name>` and register it in `settings.gradle`. The application distribution
collects the plugin JAR automatically under its type directory, such as `compiler/`.

If a plugin is part of a new computer, the new configuration should be created (in [TOML][toml]{:target="_blank"} format)
and put in `application/src/main/files/config` directory.

Declare extra files using a `distributionFiles` copy spec in the plugin's build. The shared ANTLR compiler convention
already packages `src/main/examples` under `examples/<plugin-name>/`. The application includes each plugin's copy spec
alongside its JAR.

Set `moduleMainClass` in the plugin's build to generate launchers named after the module. For example, `as-z80` declares:

{:.code-example}
```groovy
ext {
    moduleMainClass = 'net.emustudio.plugins.compiler.asZ80.Runner'
}
```

The build puts both launchers in `bin/` with the plugin JAR and application libraries on their classpath. If the tool
also needs another plugin, declare that project in `toolPluginLib`, as the RAM compiler does for `ram-mem`.
The JVM options variable defaults to the uppercased launcher name with hyphens replaced by underscores and `_OPTS`
appended, for example `AS_Z80_OPTS`. Set `moduleJvmOptions` to choose another variable name.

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
[toml]: https://toml.io/en/v0.5.0
