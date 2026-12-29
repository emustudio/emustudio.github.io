---
layout: default
title: Plugin settings
nav_order: 4
parent: Plugin basics
permalink: /plugin_basics/settings
---

{% include analytics.html category="developer" %}

# Plugin settings

Plugin settings are values which users choose before they turn the computer on, such as the size of a memory or the
speed of a CPU. A plugin declares them in its descriptor and reads them in the code. emuStudio does the rest: it makes
the **Settings** dialog, checks values, and stores them in the computer config file.

Use settings only for this purpose. What users change while the computer runs, such as a disk image in a drive, belongs
to the window of the plugin.

## Declare a setting

Settings are a list in the [descriptor]({{ site.baseurl }}/plugin_basics/#plugin-descriptor). These three are from the
byte memory:

{:.code-example}
```yaml
settings:
  - name: size_kb
    label: Size (kB)
    type: integer
    choices: [64, 1024]
    default: 64
  - name: banks
    label: Number of banks
    description: 1 - 256
    type: integer
    default: 1
  - name: images
    label: Images loaded at start
    type: list
    itemType: file
    extensions: [hex, bin, com, out, rom, tap, tzx]
```

Each setting has these keys:

{:.table-responsive}
{:.table .table-stripped}
|---
| Key | Required | Meaning
|-|-|-
| `name` | yes | Name in the code and in the computer config file
|---
| `label` | yes | Name in the **Settings** dialog
|---
| `type` | yes | Type of the value, see below
|---
| `description` | no | Hint for users, such as the allowed range
|---
| `default` | no | Value for a new plugin
|---
| `choices` | no | Allowed values. Users choose one from a list
|---
| `extensions` | no | File extensions without a dot, for `file`
|---
| `itemType` | lists | Type of list items
|---
| `itemLabels` | no | Labels of items in a list with a fixed length, such as `[Drive A, Drive B]`
|===

The type decides how users edit the setting and which method reads it:

{:.table-responsive}
{:.table .table-stripped}
|---
| `type` | Method | Java type
|-|-|-
| `string` | `getString` | `String`
|---
| `integer` | `getInt`, `getLong` | `Integer`, `Long`
|---
| `float` | `getDouble` | `Double`
|---
| `boolean` | `getBoolean` | `Boolean`
|---
| `file`, `directory` | `getPath` | `Path`
|---
| `local_date`, `local_time`, `local_date_time`, `offset_date_time` | `getLocalDate`, `getLocalTime`, `getLocalDateTime`, `getOffsetDateTime` | Classes of `java.time`
|---
| `list` | `getList(name, itemType)` | `List` of the type of its items
|===

## Read a setting

Read settings from the field `settings` of the plugin, usually in `initialize()`. Getters return an `Optional`. This is
how the VT100 terminal reads its size:

{:.code-example}
```java
int columns = settings.getInt(COLUMNS).orElse(DEFAULT_COLUMNS);
int rows = settings.getInt(ROWS).orElse(DEFAULT_ROWS);
```

Always handle the empty value. emuStudio writes defaults to the computer config file when users add the plugin to a
computer. If somebody deletes a value later, or writes one with a wrong type, the getter returns nothing, not the
default. Use the same value in `orElse` as in the descriptor.

A getter throws `IllegalArgumentException` if the descriptor does not declare the setting, or if it declares another
type. This is a mistake in the plugin, not in the configuration.

A CPU does not read its speed. If it declares `frequency_khz`, `AbstractCPU` reads and stores it, see
[CPU root class]({{ site.baseurl }}/cpu/rootclass#cpu-speed).

## Save a setting

A plugin can remember what users did in its window. `set` stores a value and `remove` deletes it:

{:.code-example}
```java
settings.set("rows", 25);
settings.remove("rows");
```

Both save the computer config file at once. In automation, changes last only until the end of the run.

`set` checks the value the same way as the **Settings** dialog. A value with a wrong type or out of `choices` causes
`IllegalArgumentException`.

## Where the values are

Values are in the computer config file, in the table `settings` of the plugin. For example, the CPU of a computer with a
faster SSEM has:

{:.code-example}
```toml
[CPU]
path = "ssem-cpu.jar"
name = "ssem-cpu"
# ...

[CPU.settings]
frequency_khz = 5.6
```

[Automation]({{ site.baseurl }}/plugin_basics/automation) can replace a value for one run with
`--set cpu.frequency_khz=5.6`.

See [PluginSettings][pluginSettings]{:target="_blank"} and [PluginSetting][pluginSetting]{:target="_blank"} for full
contracts.

[pluginSettings]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/application/PluginSettings.html
[pluginSetting]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/PluginSetting.html
