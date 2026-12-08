---
layout: default
title: Abstract tape
nav_order: 5
parent: RAM
permalink: /ram/abstract-tape
---

{% include analytics.html category="RAM" %}

# Abstract tape

Use the input tape to supply a sequence of symbols, the output tape to read the program's results, and the storage tape to inspect registers on the RAM machine.

There are several properties which an abstract tape might have:

- Bounded, one-side bounded or unbounded
- Random access to cells or sequential access by moving a head
- Specific or any cell content type (e.g. cells are integers, or strings, or can be any value?)
- Read-only, write-only, or read/write access
- Purpose of the tape (title)

The virtual computer's CPU plugin sets these properties at startup. They are not user settings. Plugin developers can
use the context API described in [Using abstract tapes in your emulator](#using-abstract-tapes-in-your-emulator).

Currently, there are just two virtual computers utilizing this plugin:

- RAM machine
- RASP machine

RAM assigns three tapes to storage, input, and output; RASP assigns two tapes to input and output. All are left-bounded.
The input tape is editable in the GUI, while the output tape is controlled by the CPU. RAM's storage tape is also editable.

## Original manuals

- [Stephen Cook and Robert Reckhow, Time Bounded Random Access Machines (1973)](https://www.cs.toronto.edu/~sacook/homepage/rams.pdf)
- [Calvin Elgot and Abraham Robinson, Random-Access Stored-Program Machines (1964)](https://research.ibm.com/publications/random-access-stored-program-machines-an-approach-to-programming-languages)

<span id="load-and-edit-tape-symbols"></span>

## Abstract tape Window

To open a tape, select it in the peripheral device list on the **Emulator** tab and click **Show device...**.

![Abstract tape window (Input tape of the RAM machine)]({{ site.baseurl }}/assets/ram/ram-input.png){: style="max-width: 172px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Prepend**. Add a symbol before the first cell; disabled for left-bounded RAM and RASP tapes. |
| <span class="circle">2</span> | **Symbols**. The red entry marks the tape head; click an entry to select it. |
| <span class="circle">3</span> | **Append**. Add a symbol after the last cell. |
| <span class="circle">4</span> | **Remove symbol**. Remove the selected symbol. |
| <span class="circle">5</span> | **Edit symbol**. Change the selected symbol. |
| <span class="circle">6</span> | **Clear tape**. Remove all tape symbols. |

1. Choose the lower **Add symbol** button and enter a symbol to append.
2. Click an entry to select it. The blue selection identifies the symbol that **Edit symbol** or **Remove symbol** targets.
3. Edit or remove the selected entry. The red entry still identifies the tape head.

![Selected symbol in the abstract tape]({{ site.baseurl }}/assets/ram/ram-input-selection.png){: style="max-width: 172px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Prepend**. Add a symbol before the first cell; disabled for left-bounded RAM and RASP tapes. |
| <span class="circle">2</span> | **Symbols**. The red entry marks the tape head; click an entry to select it. |
| <span class="circle">3</span> | **Append**. Add a symbol after the last cell. |
| <span class="circle">4</span> | **Remove symbol**. Remove the selected symbol. |
| <span class="circle">5</span> | **Edit symbol**. Change the selected symbol. |
| <span class="circle">6</span> | **Clear tape**. Remove all tape symbols. |

## Automatic emulation

In automation, `inputFileName` reads one symbol per UTF-8 line after CPU reset. Set `outputFileName` to write the
current symbols and subsequent writes as `position symbol` lines. Use
[`--set`]({{ site.baseurl }}/application/automation#override-plugin-settings) to select an individual tape.

Headless tapes without a file input or output setting derive their log name from the tape title.

- Leading and trailing whitespace is removed
- Remaining whitespace is replaced with an underscore (`_`)
- Then, all invalid characters are replaced with an underscore
- Every character is converted to lower-case
- Finally, the `.out` extension is added at the end.

Invalid characters are the following: `*`, `.`, `#`, `%`, `&`, `+`, `!`, `~`, `/`, `?`, `<`, `>`, `,`, `|`, `{`, `}`
, `[`, `]`, `\`, `"`, `'`, backtick, `=`

## Using abstract tapes in your emulator

{: .note}
> This section is for developers of emulators.

The Abstract tape plugin can be used in various computers. Besides standard operations which are provided
by `net.emustudio.emulib.plugin.device.DeviceContext` interface, it provides custom context API.

Usually, the tapes are used by CPU plugins, but it is of course possible to use it in any other plugin. You can obtain
the context during the [Plugin.initialize()][pluginInitialize]{:target="_blank"} method of the plugin root class. The
context is named `net.emustudio.plugins.device.abstracttape.api.AbstractTapeContext`:

{:.code-example}
```java
public class YourPlugin extends AbstractPlugin implements Device {

    ...

    public void initialize() throws PluginInitializationException {
        AbstractTapeContext tape = applicationApi.getContextPool().get(pluginID, AbstractTapeContext.class);
        ...
    }

    ...
}
```

The public Java interface defines the tape operations and symbol types. [AbstractTapeContext source](https://github.com/emustudio/emuStudio/blob/develop/plugins/device/abstract-tape/src/main/java/net/emustudio/plugins/device/abstracttape/api/AbstractTapeContext.java).

## Configuration

### Settings

To open the tape settings, select the tape in the peripheral device list on the **Emulator** tab and click
**Show settings...**:

![Abstract tape settings]({{ site.baseurl }}/assets/ram/ram-input-settings.png){: style="max-width: 170px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Always on top**. Keep the tape window above other windows. |
| <span class="circle">2</span> | **Show GUI at startup**. Open this tape when the virtual computer opens. |
| <span class="circle">3</span> | **Save**. Save the tape-window preferences. |

<span id="configuration-file"></span>

The following table shows all the possible settings of Abstract tape plugin:

|---
|Name | Default value | Valid values | Description
|-|-|-|-
|`showAtStartup`   | false | true, false | If the tape should be shown automatically after emuStudio is started
|`alwaysOnTop`     | false | true, false | Whether the tape GUI should not allow to fall behind other windows
|---

[pluginInitialize]: /documentation/developer/emulib_javadoc/net/emustudio/emulib/plugin/Plugin.html#initialize()
