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

![Source editor after saving a compiled 8080 program to a CP/M disk. The compiler output has the buttons Load to memory and Load to CP/M disk]({{ site.baseurl }}/assets/application/source-code-editor.png)

{: .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Editor toolbar**. Open and save files, find text, compile the active file, and adjust font zoom. |
| <span class="circle">2</span> | **File tabs**. Switch between open files. An asterisk marks an unsaved change. |
| <span class="circle">3</span> | **Source view**. Edit the active file with syntax highlighting and line numbers. |
| <span class="circle">4</span> | **Compiler output**. Read the compiler's messages and the output file path. Drag the divider to resize this pane, or click a divider arrow to collapse or restore it. |
| <span class="circle">5</span> | **Load buttons**. Copy the compiled program into memory or into a device. The list below reports the result, here **Loaded to CP/M disk**. |

### Compile and load a program

1. Open a file that the selected virtual computer's compiler supports.
2. If the compiler offers several output formats, choose an extension in the box beside **Save & Compile source file**.
3. Click **Save & Compile source file**. emuStudio first saves every changed file which already has a name, so include
   files are up to date. The heading below the source then reads **Compiled to** with the name of the output file. The
   list shows its path and the program start address.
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

![Computer information preview showing Intel 8080 CPU details and the User documentation button]({{ site.baseurl }}/assets/application/computer-information.png){: style="max-width: 800px; width: 100%; height: auto;" }

{: .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin toolbar**. Select the compiler, CPU, memory, or devices. For devices, choose a plugin from the list. |
| <span class="circle">2</span> | **Plugin details**. Read the name, version, plugin file, copyright, and description. |
| <span class="circle">3</span> | **User documentation**. Open the guide when the plugin provides one. |

## Change plugin settings

Choose **Emulation → Settings...** to change the settings of all plugins of the open virtual computer in one dialog.
The settings are stored in the computer config file.

![Settings dialog with the page of Byte memory selected in the plugin tree]({{ site.baseurl }}/assets/application/settings-dialog.png){: style="max-width: 900px; width: 100%; height: auto;" }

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

Drag a divider to resize the panels on either side. Click a divider arrow to collapse the panel it points toward.
Click the remaining arrow to restore the panel. See [Debugger inspection]({{ '/application/debugger-analysis' | relative_url }})
for breakpoints, annotations, watches, and recordings.

### Change the CPU frequency

**Run control** shows two frequencies. **CPU frequency** is the speed the CPU should keep, and **Runtime frequency** is
the speed it reached. The first one appears only for CPUs which can change it.

Type a number with `kHz`, `MHz` or `GHz`, for example `4 MHz`, or type `unlimited` to run as fast as possible. A number
without a unit is in kHz. Press <kbd>Enter</kbd> to apply the value. Some CPUs offer a list of frequencies instead.

### Use the execution toolbar

Choose **Run** for continuous execution, **Run "timed"** to advance at a set interval, or **Step forward** to execute one
instruction. Pause execution to inspect the next instruction and the current CPU state.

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

{: .warning}
Load boot images and apply memory patches after **Reset**. A subsequent reset can replace memory contents according to
the computer configuration.

## Change the theme

Choose **View → Theme**, then select **Light** or **Dark**. The main window and source editor update immediately.
emuStudio saves your choice in `emuStudio.toml` and uses it the next time it starts.

## Work in a terminal

Start emuStudio with `--no-gui` to use a text version of the main window, for example over SSH. It runs in a terminal and
needs no display. Use it to compile, run and debug programs. To write source code or build a virtual computer, use the
graphical version.

    ./emuStudio --no-gui -cn "MITS Altair8800" -i hello.asm

![Terminal user interface with the Debugger tab, CPU registers, watches, and plugin windows]({{ site.baseurl }}/assets/application/terminal-ui.png){: style="max-width: 900px; width: 100%; height: auto;" }

Without a computer selection, emuStudio asks for one. The window has these parts:

- **Debugger** shows the instructions. Press <kbd>Enter</kbd> on a row to add or remove a breakpoint, or on a comment to
  edit it.
- **Program** compiles the source file and loads the result into memory or a device.
- The right side shows the CPU registers, watches, and plugin windows. Press <kbd>Enter</kbd> on a plugin to open its
  window.

Move between controls with <kbd>Tab</kbd> and the arrow keys. These keys work anywhere in the window:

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

{: .note}
The terminal version needs a real terminal. To redirect input or output, use
[automation]({{ '/application/automation' | relative_url }}).
