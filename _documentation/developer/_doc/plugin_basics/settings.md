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

Settings are a list in the [descriptor]({{ site.baseurl }}/plugin_basics/#plugin-descriptor). These four are from the
byte memory:

{:.code-example}
```yaml
settings:
  - name: size
    label: Size
    description: Number of bytes from 1 to 16M, e.g. 48K, 1M or 0x4000. A program which uses addresses above it stops.
    type: string
    default: 64K
  - name: banks
    label: Number of banks
    section: Banks
    type: integer
    min: 1
    max: 256
    default: 1
  - name: common_boundary
    label: Common boundary
    description: First address shared by all banks. It must not be greater than the size.
    section: Banks
    type: integer
    format: hex
    min: 0
    max: 0x1000000
    default: 0
  - name: images
    label: Image files
    section: Images loaded at start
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
| `description` | no | Explanation for users, shown below the label
|---
| `default` | no | Value for a new plugin
|---
| `section` | no | Title of a group. Settings with the same section are shown together
|---
| `choices` | no | Allowed values. Users choose one from a list
|---
| `presets` | no | Values of other settings for each choice, see [below](#fill-in-related-settings)
|---
| `min`, `max` | no | The lowest and the highest allowed number, for `integer`
|---
| `format` | no | `hex` shows an `integer` in hexadecimal, for example a port or an address
|---
| `extensions` | no | File extensions without a dot, for `file`
|---
| `itemType` | lists | Type of list items
|---
| `itemLabels` | no | Names of positions in a list, such as `[Drive A, Drive B]`
|===

For a list, the keys `choices`, `min`, `max`, `format`, and `extensions` apply to each item.

With `itemLabels`, users set or clear each position separately. An empty position before a used one is stored as an empty
text or path, `0`, or `false`. The plugin must treat it as a missing item.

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
| `key` | `get(name, Key.Code.class)` | `Key.Code`. Users set it by pressing the key
|---
| `list` | `getList(name, itemType)` | `List` of the type of its items
|===

### Fill in related settings

Some settings belong together, such as the model of a board and its usual port. With `presets`, a choice fills in the other
settings, and users can still change them. This is from the Altair parallel board:

{:.code-example}
```yaml
    type: string
    choices: [88-4PIO, 88-PIO]
    presets:
      88-4PIO: {base_port: 0xA0}
      88-PIO: {base_port: 0x04}
```

Presets work only in the **Settings** dialog. The plugin reads `base_port` as any other setting.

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

`set` checks the value the same way as the **Settings** dialog. A value with a wrong type, out of `choices`, or out of
the range causes `IllegalArgumentException`.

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
