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
Use **File** and **Edit** for the full command lists, and **Project** to view the computer schema or compiler settings.

Compiling and loading are separate steps. **Save & Compile source file** translates the source and writes the output
file. A **Load to …** button then copies that output into the virtual computer.

![Source editor after loading a compiled 8080 program. The compiler output reads Loaded to memory, with a Load to memory button and a disabled Load to 88-DCDD button]({{ site.baseurl }}/assets/application/source-code-editor.png)

{: .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Editor toolbar**. Open and save files, find text, compile the active file, and adjust font zoom. |
| <span class="circle">2</span> | **File tabs**. Switch between open files. An asterisk marks an unsaved change. |
| <span class="circle">3</span> | **Source view**. Edit the active file with syntax highlighting and line numbers. |
| <span class="circle">4</span> | **Compiler output**. Read the compiler's messages and the output file path. Drag the divider to resize this pane, or click a divider arrow to collapse or restore it. |
| <span class="circle">5</span> | **Load buttons**. Copy the compiled program into memory or into a device. The status beside **Compiler output** reports the last result, here **Loaded to memory**. |

### Compile and load a program

1. Open a file that the selected virtual computer's compiler supports.
2. Save modified include files so the compiler reads their current contents from disk.
3. If the compiler offers several output formats, choose an extension in the box beside **Save & Compile source file**.
4. Click **Save & Compile source file**. The status reads **Compiled**. The line below shows the output file and its
   entry point, for example `hello-world-8080.hex · Entry point 0x0000`.
5. Click **Load to memory**. emuStudio stops the CPU if it is running, copies the program into memory, and resets the
   CPU to the entry point. The status changes to **Loaded to memory**.
6. Switch to **Emulator** and choose **Run** or **Step**.

The loaded program stays in place for later runs: **Reset** restarts the CPU at the same entry point. After you edit
the source, compile and load it again.

{: .note}
If compilation fails, the status reads **Compilation failed**. Select an error and press <kbd>Enter</kbd>, or
double-click it, to open its source line.

### Know what loading replaces

**Load to memory** treats existing contents in one of two ways, depending on the computer:

- **Overlay**. 8080, Z80 and 8086 programs write only the addresses they use. Every other byte keeps its value.
- **Replace**. BrainDuck, RAM, RASP and SSEM programs clear writable program memory first.

### Load into a device

Some computers offer more load targets beside **Load to memory**. The MITS Altair 8800, for example, shows
**Load to 88-DCDD**, which [saves the program as a CP/M `.COM` file]({{ site.baseurl }}/altair8800/88-dcdd#save-to-cpm-disk)
on a mounted disk image. A device target does not reset the CPU. emuStudio disables a target button when that device
cannot accept the program.

See [Source editing]({{ '/application/source-editing' | relative_url }}) for tabs, selections, and shortcuts.

## View computer and plugin information

Choose **Project → View computer…** to open **Computer information preview**. Use the toolbar to select the
compiler, CPU, memory, or devices. For devices, choose a plugin from the list.

![Computer information preview showing Intel 8080 CPU details and the User documentation button]({{ site.baseurl }}/assets/application/computer-information.png)

{: .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin toolbar**. Select the compiler, CPU, memory, or devices. |
| <span class="circle">2</span> | **Plugin details**. Read the name, version, plugin JAR path, copyright, and description. |
| <span class="circle">3</span> | **User documentation**. Open the guide when the plugin provides one. |

## Run and inspect the virtual computer {#run-and-inspect-the-computer}

The **Emulator** tab puts execution controls above the workspace. **Debugger** shows live instructions and
**Recording** shows captured execution. CPU status, **Watches**, and **Peripheral devices** sit to the right.

![Emulator workspace with the execution toolbar, instruction listing, status, watches, and devices]({{ site.baseurl }}/assets/application/debugger-workspace.png)

{: .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Execution toolbar**. Reset, run, pause, step, set the PC or a breakpoint, and open operating memory. |
| <span class="circle">2</span> | **Debugger and Recording**. Switch between live disassembly and captured execution. |
| <span class="circle">3</span> | **Instruction listing**. Inspect instructions, breakpoints, labels, and observed branches. |
| <span class="circle">4</span> | **CPU status**. Read registers, flags, and execution state. Each CPU supplies its own panel. |
| <span class="circle">5</span> | **Watches**. Evaluate expressions when execution stops or pauses. |
| <span class="circle">6</span> | **Peripheral devices**. Select a device, then choose **Show device…** or **Show settings…** when available. |

Drag a divider to resize the panels on either side. Click a divider arrow to collapse the panel it points toward.
Click the remaining arrow to restore the panel. See [Debugger inspection]({{ '/application/debugger-analysis' | relative_url }})
for breakpoints, annotations, watches, and recordings.

### Use the execution toolbar

Choose **Run** for continuous execution, **Run timed…** to advance at a set interval, or **Step** to execute one
instruction. Pause execution to inspect the next instruction and the current CPU state.

![Execution toolbar with numbered controls]({{ site.baseurl }}/assets/application/emulator-debugger-toolbar.png)

{: .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Reset**. Reset the CPU, memory, and devices. |
| <span class="circle">2</span> | **Jump to beginning**. Set the program counter to address zero. |
| <span class="circle">3</span> | **Move program counter backward**. Set the PC to the debugger's estimated previous instruction. Registers and memory retain their current values. |
| <span class="circle">4</span> | **Stop**. End the current run. |
| <span class="circle">5</span> | **Pause**. Suspend a continuous or timed run. |
| <span class="circle">6</span> | **Run**. Start or resume execution from the current PC. |
| <span class="circle">7</span> | **Run timed…**. Enter the interval between instructions in milliseconds. |
| <span class="circle">8</span> | **Step**. Execute one instruction. |
| <span class="circle">9</span> | **Jump to address**. Enter the address of the next instruction to execute. |
| <span class="circle">10</span> | **Set breakpoint…**. Set or unset a breakpoint at an address. |
| <span class="circle">11</span> | **Show operating memory**. Open the memory plugin's window. |

{: .warning}
Load boot images and apply memory patches after **Reset**. A subsequent reset can replace memory contents according to
the computer configuration.

## Change the theme

Choose **View → Theme**, then select **Light** or **Dark**. The main window and source editor update immediately.
emuStudio saves your choice in `emuStudio.toml` and uses it the next time it starts.
