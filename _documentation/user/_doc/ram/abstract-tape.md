---
layout: default
title: Abstract tape
nav_order: 6
parent: RAM
permalink: /ram/abstract-tape
---

{% include analytics.html category="RAM" %}

# Abstract tape

Edit the input symbols of a RAM or RASP program, read its results, and inspect the RAM registers. Each abstract tape is a
row of cells with a head that marks the current cell. A cell is empty or holds one symbol: a number or a text.

This page first describes the tapes of each computer and the tape window. It then shows how to read and save a tape
automatically, and how to use the tape in your own plugin.

The CPU sets up its tapes when the computer opens:

- **Input tape** (RAM, RASP): supplies symbols to the program. You can edit it.
- **Output tape** (RAM, RASP): collects the results. Only the program writes to it.
- **Registers** (RAM): holds register _R<sub>i</sub>_ in cell _i_. You can edit it.

All these tapes start at cell 0 and have no end. RAM accepts numbers and text, RASP accepts only numbers. A CPU reset
clears the registers and the output tape. It moves the input tape back to cell 0 and keeps its symbols, unless the
program or a file supplies new ones.

## Original manuals

- [Stephen Cook and Robert Reckhow, Time Bounded Random Access Machines (1973)](https://www.cs.toronto.edu/~sacook/homepage/rams.pdf)
- [Calvin Elgot and Abraham Robinson, Random-Access Stored-Program Machines (1964)](https://research.ibm.com/publications/random-access-stored-program-machines-an-approach-to-programming-languages)

<span id="load-and-edit-tape-symbols"></span>

## Abstract tape Window

To open a tape, select it in **Peripheral devices** on the **Emulator** tab and click **Show device...**. The following
image shows the input tape of the bundled `copy.ram` example after two `READ` instructions.

<figure class="guide-screenshot" style="--screenshot-width: 287px">
  <img src="{{ site.baseurl }}/assets/ram/ram-input.png" alt="Input tape with the symbols 3, 4, hello and world. The head is at cell 2 and the symbol in cell 0 is selected">
  <span class="circle" style="left: 47.2%; top: 7.7%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 75%; top: 7.7%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 14%; top: 38%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 70%; top: 25.3%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 70%; top: 50.3%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Edit buttons**, from the left. **Add** puts a symbol after the last one, **Insert** puts it before the selected cell, **Remove** deletes the selected cell, and **Clear** empties the tape. |
| <span class="circle">2</span> | **File buttons**. **Load** reads the symbols from a text file and **Save** writes them to one. |
| <span class="circle">3</span> | **Head**. The arrow marks the cell that the program reads or writes next. The input and output tapes also highlight its row. |
| <span class="circle">4</span> | **Selected symbol**. **Insert** and **Remove** work with this cell. If you select nothing, they use the cell at the head. |
| <span class="circle">5</span> | **Empty cell**. Type here to add a symbol at the end of the tape. |

### Edit the symbols

1. Reset the CPU. If the program has `<input>` values, the reset puts them on the input tape and discards your changes,
   so edit the tape after the reset.
2. Double-click a cell in the **Symbol** column.
3. Type a number or a text and press <kbd>Enter</kbd>. To store digits as text, quote them: `'5'`. To empty the cell,
   delete its content.
4. Click **Run** or **Step**. The program reads the new symbols.

{: .note}
**Insert** moves the following symbols one cell to the right, and **Remove** moves them one cell to the left. On the
**Registers** tape, this changes the numbers of the registers. Edit the symbol instead if you want to change one register.

### Load and save symbols

**Load** (<kbd>Ctrl</kbd>+<kbd>O</kbd>) and **Save** (<kbd>Ctrl</kbd>+<kbd>S</kbd>) use a UTF-8 text file with one symbol
on each line. An empty line is an empty cell. The following file fills the tape in the image above:

```
3
4
hello
world
```

**Load** replaces all symbols on the tape. To repeat it at each reset, set the
[input file](#read-and-save-a-tape-automatically).

### Watch several tapes together

Open the other tapes to see them side by side in one window. The following image shows the
[factorial example]({{ site.baseurl }}/ram/software) after it wrote `40320`.

![Input tape, Output tape and Registers docked in one window after the factorial example]({{ site.baseurl }}/assets/ram/ram-tapes.png){: style="max-width: 863px; width: 100%; height: auto;" }

Click the paperclip in the header of a tape to move it to its own window. Click it again to dock the tape back.

<span id="automatic-emulation"></span>

## Read and save a tape automatically

A tape can exchange its symbols with files on the host in both directions:

- **Input file**. The tape reads the file at each CPU reset. The file takes precedence over the `<input>` values of the
  program.
- **Output file**. The tape saves its symbols to the file each time the emulation stops or pauses. The file always
  contains the whole tape and replaces the previous content.

Both files use the same [format](#load-and-save-symbols) as the tape window. Set them in the
[tape settings](#configuration), or for one run with
[`--set`]({{ site.baseurl }}/application/automation#override-plugin-settings).

Without a graphical interface (`auto --no-gui`), each tape also prints its symbols to the console when the program stops.
See [RAM automation]({{ site.baseurl }}/ram/automation) for an example.

## Using abstract tapes in your emulator

{: .note}
This section is for developers of emulators.

Any plugin can use an abstract tape through its context, `AbstractTapeContext`. The context extends `DeviceContext` from
emuLib with operations for moving the head, setting up the tape, and accessing its cells.

Obtain the context in the [Plugin.initialize()][pluginInitialize]{:target="_blank"} method. If your plugin uses more
tapes, tell them apart by the ID of the connection:

{:.code-example}
```java
@Override
public void initialize() throws PluginInitializationException {
    AbstractTapeContext tape = applicationApi.getContextPool().getOrThrow(AbstractTapeContext.class, "input");
    tape.setTitle("Input tape");
    tape.setLeftBounded(true);
    tape.setEditable(true);
}
```

The calls after `getOrThrow` set up the tape:

- `setTitle`: name of the tape in the user interface
- `setLeftBounded`: whether the head stops at cell 0
- `setEditable`: whether the user can edit the symbols
- `setAcceptTypes`: whether cells accept numbers, text, or both
- `setClearAtReset`: whether a reset clears the tape or only moves the head to cell 0
- `setHighlightHeadPosition`: whether the window highlights the cell at the head

For the complete interface, see the
[AbstractTapeContext source](https://github.com/emustudio/emuStudio/blob/develop/plugins/device/abstract-tape/src/main/java/net/emustudio/plugins/device/abstracttape/api/AbstractTapeContext.java).

## Configuration

Each tape has its own settings. To change them, choose **Emulation → Settings…** and select the tape.

<figure class="guide-screenshot" style="--screenshot-width: 776px">
  <img src="{{ site.baseurl }}/assets/ram/ram-input-settings.png" alt="Settings dialog with the input tape selected and ram-input.txt set as its input file">
  <span class="circle" style="left: 30.8%; top: 36%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 55%; top: 48.5%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 55%; top: 67.8%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 77%; top: 91%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Tape**. The name in parentheses tells the tapes apart. |
| <span class="circle">2</span> | **Read the tape from a file at each reset**. Path to the input file. |
| <span class="circle">3</span> | **Save the tape to a file when the emulation stops**. Path to the output file. |
| <span class="circle">4</span> | **Save**. Store the settings. They take effect when you open the computer next time. |

<span id="configuration-file"></span>

The settings have the following names in the computer configuration file:

| Name | Default value | Description |
| --- | --- | --- |
| `input_file` | — | Path to the file with input symbols. If empty, the tape does not read any file. |
| `output_file` | — | Path to the file for the final symbols. If empty, the tape does not write any file. |

In summary, set `input_file` on the input tape to supply data, and `output_file` on the output tape to keep the results.

[pluginInitialize]: /documentation/developer/emulib_javadoc/net/emustudio/emulib/plugin/Plugin.html#initialize()
