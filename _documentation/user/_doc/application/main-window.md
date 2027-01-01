---
layout: default
title: Main window
nav_order: 5
parent: emuStudio Application
permalink: /application/main-window
---

{% include analytics.html category="Application" %}

# Main window

Use **Source code editor** to write, compile, and load a program. Use **Emulator** to run it, inspect the CPU and
memory, or open the virtual computer's peripheral devices.

## Write, compile, and load a program {#write-and-compile-a-program}

The editor keeps each open file in its own tab. The toolbar provides file, undo, search, and compilation commands.
Use **File** and **Edit** for the full command lists.

Compiling and loading are separate steps. **Save & Compile source file** saves the changed files, translates the source
and writes the output file. A **Load to …** button then copies that output into the virtual computer.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

![Source editor after saving a compiled 8080 program to a CP/M disk. The compiler output has the buttons Load to memory and Load to CP/M disk]({{ site.baseurl }}/assets/application/source-code-editor.png)

{: .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Editor toolbar**. Open and save files, find text, compile the active file, and adjust font zoom. |
| <span class="circle">2</span> | **File tabs**. Switch between open files. An asterisk marks an unsaved change. |
| <span class="circle">3</span> | **Source view**. Edit the active file with syntax highlighting and line numbers. |
| <span class="circle">4</span> | **Compiler output**. Read the compiler's messages and the output file path. Drag the divider to resize this pane, or click a divider arrow to collapse or restore it. |
| <span class="circle">5</span> | **Load buttons**. Copy the compiled program into memory or into a device. The list below reports the result, here **Loaded to CP/M disk**. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

The [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal) has the editor in the
**Program** tab.

<figure class="guide-screenshot" style="--screenshot-width: 1002px">
  <img src="{{ site.baseurl }}/assets/application/program-tab-terminal.png" alt="Program tab of the terminal version with hello.asm in the editor, compiled and loaded to memory">
  <span class="circle" style="left: 44.16%; top: 9.71%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 15.8%; top: 13.1%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 32.49%; top: 34.32%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 53.14%; top: 74.09%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 26.25%; top: 79.13%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 60.33%; top: 94.25%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Editor buttons**. Create, open, and save files, undo and copy, and [find or replace text]({{ site.baseurl }}/application/find-replace). |
| <span class="circle">2</span> | **File**. The position of the caret and the name of the file. The editor holds one file at a time. |
| <span class="circle">3</span> | **Source view**. Edit the file. Press <kbd>Esc</kbd> to leave the editor, because <kbd>Tab</kbd> types a tab. |
| <span class="circle">4</span> | **Compile** (<kbd>F3</kbd>). Compile the file. The output format and the result are next to the button. |
| <span class="circle">5</span> | **Messages**. Read the output of the compiler and the result of loading. |
| <span class="circle">6</span> | **Load** (<kbd>Shift+F3</kbd>). Choose memory or a device in the list and copy the program there. Loading does not reset the computer. |

</div>
</div>

### Compile and load a program

1. Open a file that the selected virtual computer's compiler supports.
2. If the compiler offers several output formats, choose an extension in the box beside **Save & Compile source file**.
3. Click **Save & Compile source file**. emuStudio first saves every changed file which already has a name, so include
   files are up to date. The heading below the source then reads **Compiled to** with the name of the output file. The
   list shows its path and the program start address.
   In a [project]({{ site.baseurl }}/application/projects), the button compiles the main file of the project.
4. Click **Load to memory**. emuStudio pauses the CPU if it is running and copies the program into memory. The list
   reports **Loaded to memory** and the address where the program starts after the next reset.
5. Switch to **Emulator**, click **Reset**, and choose **Run** or **Step forward**.

The loaded program stays in place for later runs: **Reset** restarts the CPU at the same entry point. After you edit
the source, compile and load it again.

{: .note}
If compilation fails, the status reads **Compilation failed** with the number of errors. Click an error to open its
source line.

### Know what loading replaces

**Load to memory** treats existing contents in one of two ways, depending on the computer:

- **Overlay**. 8080, Z80, 8086 and BrainDuck programs write only the addresses they use. Every other byte keeps its
  value. In BrainDuck, **Reset** then clears the data after the program.
- **Replace**. RAM, RASP and SSEM programs replace the whole content of the memory.

### Load into a device

Some computers offer more load targets beside **Load to memory**. The MITS Altair 8800, for example, shows
**Load to CP/M disk**, which [saves the program as a CP/M `.COM` file]({{ site.baseurl }}/altair8800/88-floppy#save-to-cpm-disk)
on a mounted disk image. A device target leaves the CPU and memory unchanged. The button appears only when the device can accept the
program.

See [Source editing]({{ '/application/source-editing' | relative_url }}) for tabs, selections, and shortcuts.

## View computer and plugin information

Choose **Emulation → View computer...** to see which plugins the open virtual computer has. The **Computer info** tab
describes them one by one. The **Abstract schema** tab shows the computer schema and saves it as an image.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

![Computer information preview showing Intel 8080 CPU details and the User documentation button]({{ site.baseurl }}/assets/application/computer-information.png){: style="max-width: 800px; width: 100%; height: auto;" }

{: .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin toolbar**. Select the compiler, CPU, memory, or devices. For devices, choose a plugin from the list. |
| <span class="circle">2</span> | **Plugin details**. Read the name, version, plugin file, copyright, and description. |
| <span class="circle">3</span> | **User documentation**. Open the guide when the plugin provides one. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), choose **Computer** on the
main screen. The abstract schema is only in the graphical version.

<figure class="guide-screenshot" style="--screenshot-width: 822px">
  <img src="{{ site.baseurl }}/assets/application/computer-information-terminal.png" alt="Computer dialog of the terminal version with the list of plugins and the details of Intel 8080 Assembler">
  <span class="circle" style="left: 16.98%; top: 29.18%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 63.69%; top: 25.51%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 34.12%; top: 50%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugins**. Select a plugin with the arrow keys. |
| <span class="circle">2</span> | **Plugin details**. Read the name, version, plugin file, copyright, and description. |
| <span class="circle">3</span> | **Documentation**. The address of the guide when the plugin provides one. |

</div>
</div>

## Change plugin settings

Choose **Emulation → Settings...** to change the settings of all plugins of the open virtual computer in one dialog.
The settings are stored in the computer config file.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 900px">
  <img src="{{ site.baseurl }}/assets/application/settings-dialog.png" alt="Settings dialog with the page of Byte memory selected in the plugin tree">
</figure>

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#change-settings-in-a-terminal), choose
**Settings** on the main screen.

<figure class="guide-screenshot" style="--screenshot-width: 849px">
  <img src="{{ site.baseurl }}/assets/application/settings-dialog-terminal.png" alt="Settings dialog of the terminal version with Intel 8080 Assembler selected">
  <span class="circle" style="left: 24.03%; top: 9.66%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 17%; top: 25.77%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 77.56%; top: 40.31%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 80.74%; top: 88.78%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Search**. Type a part of the name of a setting to find it. |
| <span class="circle">2</span> | **Plugins**. Select a plugin with the arrow keys. |
| <span class="circle">3</span> | **Settings of the plugin**. Change the values. The list scrolls. |
| <span class="circle">4</span> | **Save**. Save the changes and close the dialog. **Cancel** drops them. |

</div>
</div>

1. Select a plugin in the tree, or type a part of a setting's name into **Search settings**.
2. Change the values. A description below a field explains it. **Browse…** picks a file. Lists have buttons to add,
   edit, remove and reorder items.
3. Click **Save**. The button is disabled while a value is invalid, and a message explains what is wrong.
4. Close emuStudio and open the virtual computer again. The new settings take effect.

{: .note}
To change a setting for a single command-line run, use
[`--set`]({{ '/application/automation#override-plugin-settings' | relative_url }}).

## Run and inspect the virtual computer {#run-and-inspect-the-computer}

The **Emulator** tab puts execution controls above the workspace. **Debugger** shows live instructions and
**Recording** shows captured execution. CPU status, **Watches**, and **Peripheral devices** sit to the right.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

![Emulator workspace with the execution toolbar, instruction listing, status, watches, and devices]({{ site.baseurl }}/assets/application/debugger-workspace.png)

{: .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Execution toolbar**. Reset, run, pause, step, jump to an address, list breakpoints, and open operating memory. |
| <span class="circle">2</span> | **Debugger and Recording**. Switch between live disassembly and captured execution. |
| <span class="circle">3</span> | **Instruction listing**. Inspect instructions, breakpoints, labels, comments, and executed jumps. |
| <span class="circle">4</span> | **CPU status / registers**. Read registers and flags. Each CPU supplies its own panel. **Run control** below them shows the run state, CPU frequency, and next instruction. |
| <span class="circle">5</span> | **Watches**. Evaluate expressions when execution stops or pauses. |
| <span class="circle">6</span> | **Peripheral devices**. Select a device and choose **Show device...**, or double-click it, to open its window. |

</div>
<div class="ui-tab" id="terminal-main-window" data-tab="Terminal" markdown="1">

The [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal) shows the same parts in one
window. <kbd>Tab</kbd> moves between them.

<figure class="guide-screenshot" style="--screenshot-width: 1002px">
  <img src="{{ site.baseurl }}/assets/application/debugger-workspace-terminal.png" alt="Main window of the terminal version with the execution buttons, instruction listing, CPU registers, watches, and plugin windows">
  <span class="circle" style="left: 54.04%; top: 4.66%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 20.6%; top: 6.3%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 36.08%; top: 32.08%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 77.4%; top: 9.15%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 88.17%; top: 49.44%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 78.29%; top: 85.85%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 2.9%; top: 88.65%;" aria-hidden="true">7</span>
  <span class="circle" style="left: 87.28%; top: 92.01%;" aria-hidden="true">8</span>
  <span class="circle" style="left: 56.79%; top: 94.81%;" aria-hidden="true">9</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Execution buttons**. Run, pause, stop, step, jump to an address, and reset. The run state is at the right side, before **Quit**. |
| <span class="circle">2</span> | **Debugger and Program**. Switch between the instructions and the [editor and compiler](#write-and-compile-a-program). Recording is not available. |
| <span class="circle">3</span> | **Instruction listing**. Inspect instructions, labels, opcodes, and comments. An asterisk marks a breakpoint. The colored row is the next instruction. |
| <span class="circle">4</span> | **CPU**. Read registers and flags. Scroll the section to see all of them. Change the [frequency](#change-the-cpu-frequency) below them. |
| <span class="circle">5</span> | **Watches**. Type an expression in the first row to add it. **Symbols** lists the names which you can use. |
| <span class="circle">6</span> | **Plugin windows**. Press <kbd>Enter</kbd> on a plugin to open its window. The memory is in the list, too. |
| <span class="circle">7</span> | **Page buttons and Breakpoints**. Browse the memory, or return to the current instruction. **Breakpoints** shows all breakpoints. |
| <span class="circle">8</span> | **Settings, Computer, and About**. [Change plugin settings](#change-settings-in-a-terminal), or read about the computer and emuStudio. |
| <span class="circle">9</span> | **Hint**. What the selected control does. |

</div>
</div>

Drag a divider to resize the panels on either side. Click a divider arrow to collapse the panel it points toward.
Click the remaining arrow to restore the panel. See [Debugger inspection]({{ '/application/debugger-analysis' | relative_url }})
for breakpoints, annotations, watches, and recordings.

### Change the CPU frequency

**Run control** shows two frequencies. **CPU frequency** is the speed the CPU should keep, and **Runtime frequency** is
the speed it reached. The first one appears only for CPUs which can change it.

In the terminal version, both are in the **CPU** section and have the name **Frequency**. The row among the registers is
the speed the CPU reached, and the field at the bottom of the section is the speed it should keep.

Type a number with `kHz`, `MHz` or `GHz`, for example `4 MHz`, or type `unlimited` to run as fast as possible. A number
without a unit is in kHz. Press <kbd>Enter</kbd> to apply the value. Some CPUs offer a list of frequencies instead.

### Use the execution toolbar

Choose **Run** for continuous execution, **Run "timed"** to advance at a set interval, or **Step forward** to execute one
instruction. Pause execution to inspect the next instruction and the current CPU state.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

![Execution toolbar with numbered controls]({{ site.baseurl }}/assets/application/emulator-debugger-toolbar.png){: style="max-width: 375px; width: 100%; height: auto;" }

{: .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Reset**. Reset the CPU, memory, and devices. |
| <span class="circle">2</span> | **Jump to beginning**. Set the program counter to address zero. |
| <span class="circle">3</span> | **Step back**. Set the PC to the debugger's estimated previous instruction. Registers and memory retain their current values. |
| <span class="circle">4</span> | **Stop**. End the current run. |
| <span class="circle">5</span> | **Pause**. Suspend a continuous or timed run. |
| <span class="circle">6</span> | **Run**. Start or resume execution from the current PC. |
| <span class="circle">7</span> | **Run "timed"**. Enter the interval between instructions in milliseconds. The default is 500. |
| <span class="circle">8</span> | **Step forward**. Execute one instruction. |
| <span class="circle">9</span> | **Jump to address**. Enter the address of the next instruction to execute. |
| <span class="circle">10</span> | **Show all breakpoints**. List, add, and remove breakpoints. |
| <span class="circle">11</span> | **Show operating memory**. Open the memory plugin's window. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

The [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal) has a button and a key for each
command. Commands which cannot be used in the current state are gray.

<figure class="guide-screenshot" style="--screenshot-width: 525px">
  <img src="{{ site.baseurl }}/assets/application/execution-buttons-terminal.png" alt="Execution buttons of the terminal version with numbered controls">
  <span class="circle" style="left: 5.4%; top: 80.4%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 17.4%; top: 80.4%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 31.1%; top: 80.4%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 44%; top: 80.4%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 56%; top: 80.4%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 68%; top: 80.4%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 80%; top: 80.4%;" aria-hidden="true">7</span>
  <span class="circle" style="left: 92.9%; top: 80.4%;" aria-hidden="true">8</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Run** (<kbd>F5</kbd>). Start or resume execution from the current PC. |
| <span class="circle">2</span> | **Timed** (<kbd>Shift+F5</kbd>). Enter the interval between instructions in milliseconds. |
| <span class="circle">3</span> | **Pause** (<kbd>F6</kbd>). Suspend a continuous or timed run. |
| <span class="circle">4</span> | **Stop** (<kbd>F9</kbd>). End the current run. |
| <span class="circle">5</span> | **Step** (<kbd>F7</kbd>). Execute one instruction. |
| <span class="circle">6</span> | **Back** (<kbd>F8</kbd>). Set the PC to the estimated previous instruction. Registers and memory retain their current values. |
| <span class="circle">7</span> | **Jump** (<kbd>F4</kbd>). Enter the address of the next instruction to execute. |
| <span class="circle">8</span> | **Reset** (<kbd>F2</kbd>). Reset the CPU, memory, and devices. |

To see all breakpoints, choose **Breakpoints** below the listing. To open the memory, select it in **Plugin windows**.

</div>
</div>

{: .warning}
Load boot images and apply memory patches after **Reset**. A subsequent reset can replace memory contents according to
the computer configuration.

## Change the theme

Choose **View → Theme**, then select **Light** or **Dark**. The main window and source editor update immediately.
emuStudio saves your choice in `emuStudio.toml` and uses it the next time it starts.

## Work in a terminal

Start emuStudio with `--no-gui` to use a text version of the main window, for example over SSH. It runs in a terminal and
needs no display. Use it to write, compile, run, and debug programs, and to use the devices of the computer. To build a
virtual computer, use the graphical version.

    ./emuStudio --no-gui -cn "MITS Altair8800" -i hello.asm

Without a computer selection, emuStudio asks for one. To see the window, open the
[**Terminal** tab of the main window picture](#terminal-main-window). It has these parts:

- **Debugger** shows the instructions. Press <kbd>Enter</kbd> on a row to add or remove a breakpoint, or on a comment to
  edit it.
- **Program** has the source editor. It compiles the file and loads the result into memory or a device.
- The right side shows the CPU registers, watches, and plugin windows. Press <kbd>Enter</kbd> on a plugin to open its
  window.
- **Settings**, **Computer**, and **About** below the plugin windows open the dialogs of the graphical version.

Move between controls with <kbd>Tab</kbd> and the arrow keys. In a plugin window, <kbd>Esc</kbd> closes the window and
<kbd>F12</kbd> switches to the next one. A terminal device, such as the
[VT100]({{ site.baseurl }}/altair8800/vt100-terminal), passes <kbd>Esc</kbd> to the program, so leave it with
<kbd>F12</kbd>. To reach the buttons of its window, press <kbd>Shift</kbd>+<kbd>Tab</kbd>. <kbd>F11</kbd> shows only
the screen of the device, and pressing it again brings the window back. These keys work anywhere in the main window:

| Key | Command |
|:--|:--|
| <kbd>F2</kbd> | Reset |
| <kbd>F3</kbd> / <kbd>Shift+F3</kbd> | Compile / load the program |
| <kbd>F4</kbd> | Jump to address |
| <kbd>F5</kbd> / <kbd>Shift+F5</kbd> | Run / run timed |
| <kbd>F6</kbd> | Pause |
| <kbd>F7</kbd> / <kbd>F8</kbd> | Step forward / step back |
| <kbd>F9</kbd> | Stop |
| <kbd>F10</kbd> | Quit |

### Edit source code in a terminal

The editor in the **Program** tab holds one file. Press <kbd>Esc</kbd> to leave it, because <kbd>Tab</kbd> types a tab.
Use these keys in the tab:

| Key | Command |
|:--|:--|
| <kbd>Ctrl+N</kbd> / <kbd>Ctrl+O</kbd> / <kbd>Ctrl+S</kbd> | New file / open / save |
| <kbd>Ctrl+Z</kbd> / <kbd>Ctrl+Y</kbd> | Undo / redo |
| <kbd>Ctrl+X</kbd> / <kbd>Ctrl+C</kbd> / <kbd>Ctrl+V</kbd> | Cut / copy / paste |
| <kbd>Ctrl+A</kbd> | Select all |
| <kbd>Ctrl+F</kbd> / <kbd>Ctrl+G</kbd> / <kbd>Ctrl+R</kbd> | Find / find next / replace |

### Change settings in a terminal

The terminal version has the same plugin settings as the graphical one. To change them:

1. Choose **Settings** below the plugin windows.
2. Select a plugin with the arrow keys. To find a setting by its name, type a part of it into **Search**.
3. Press <kbd>Tab</kbd> to move to the settings and between them. Then change the values:
   - **Browse…** picks a file or a directory.
   - **Add…**, **Edit…**, **Remove**, **Move up**, and **Move down** change a list.
   - **Set default** returns the default value.
4. Choose **Save**. The dialog closes, and the values are in the [configuration file]({{ site.baseurl
   }}/application/configuration-file).
5. Quit emuStudio and open the computer again. The new settings take effect.

{: .note}
The terminal version needs a real terminal. To redirect input or output, use
[automation]({{ '/application/automation' | relative_url }}).
