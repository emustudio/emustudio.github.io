---
layout: default
title: Debugger inspection
nav_order: 7
parent: emuStudio Application
permalink: /application/debugger-analysis
---

{% include analytics.html category="Application" %}

# Debugger inspection

The debugger shows what the program does now, and a recording shows what it did before. Open **Emulator → Debugger** to
browse instructions, set breakpoints, and annotate addresses. Open **Emulator → Recording** to capture instructions
while they execute. Both tabs share the CPU status and watches.

{: .note}
emuStudio saves breakpoints, watches, and annotations of each computer and
[restores them]({{ site.baseurl }}/application/configuration-file#breakpoints-watches-and-annotations) when you open it again.
Annotations and recordings can also be saved to files.

## Browse the instruction listing

The listing shows the program in memory as instructions, starting around the program counter (PC). Compile and load a
program first, as described in
[Write and compile a program]({{ '/application/main-window#write-and-compile-a-program' | relative_url }}).

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

![8080 instruction listing with a breakpoint, the current instruction, a flow arrow, and an annotated range]({{ site.baseurl }}/assets/application/debugger-demo-instructions.png){: style="max-width: 800px; width: 100%; height: auto;" }

{: .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Breakpoint**. A diamond in the first column marks an instruction with a breakpoint. |
| <span class="circle">2</span> | **Current instruction**. The arrow and colored row show the instruction to be executed next. |
| <span class="circle">3</span> | **Flow**. Arrows connect the instructions of executed jumps. |
| <span class="circle">4</span> | **Annotated range**. A tinted background marks addresses with your annotation. |
| <span class="circle">5</span> | **Page controls**. Browse memory, return to the current instruction, or fold repeated instructions. |
| <span class="circle">6</span> | **Annotation controls**. Find, add, edit, remove, open, or save annotations. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), the listing is in the
**Debugger** tab.

<figure class="guide-screenshot" style="--screenshot-width: 588px">
  <img src="{{ site.baseurl }}/assets/application/debugger-instructions-terminal.png" alt="Instruction listing of the terminal version with a breakpoint at the current instruction, labels, opcodes, and comments">
  <span class="circle" style="left: 1.38%; top: 27.29%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 41.58%; top: 28.55%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 59.95%; top: 28.55%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 61.48%; top: 94.16%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 22.81%; top: 97.94%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Breakpoint**. An asterisk in the first column marks an instruction with a breakpoint. Press <kbd>Enter</kbd> on a row to add or remove one. |
| <span class="circle">2</span> | **Current instruction**. The colored row is the instruction to be executed next. |
| <span class="circle">3</span> | **Comment**. Press <kbd>Enter</kbd> in this column to write or edit a comment. |
| <span class="circle">4</span> | **Page buttons**. Browse memory, or return to the current instruction. |
| <span class="circle">5</span> | **Breakpoints**. Open the list of [all breakpoints](#set-and-clear-breakpoints). |

</div>
</div>

Labels and comments come from the compiled source code. Bytes which are not a valid instruction appear as `unknown`.

{: .note}
The listing is hidden while the CPU runs. Pause or stop the CPU to see it again. It stays visible in timed emulation.

### Move through the listing

Browsing does not affect the CPU. These controls change only what you see:

- **Page controls** move by one page or by several pages. The button for the current page returns to the current
  instruction.
- **Fold identical repeats** joins a run of the same instructions into one row, for example `nop × 1,000`. Click the
  arrow beside the address, or press <kbd>Right</kbd> and <kbd>Left</kbd>, to expand and collapse the row.
- **Flow arrows** show jumps which the CPU already executed. Point at an arrow to read both addresses. Click an arrow
  which leaves the page to see its other end.

To change the PC itself, use **Jump to address** in the
[execution toolbar]({{ '/application/main-window#use-the-execution-toolbar' | relative_url }}).

### Go to the source code

Double-click an instruction, or right-click it and choose **Go to source code**. The editor opens the source file at the
line which produced the instruction. In the other direction, move the caret to a line in the editor and the listing
shows its instruction.

Source positions come from the last compilation, so compile and load again after changing the source. A program loaded
from a memory image has no source positions.

See [the memory window]({{ '/altair8800/byte-mem' | relative_url }}) for searching, bank selection, and editing of byte
memory.

## Set and clear breakpoints

A breakpoint stops the CPU before the instruction at its address. Set it in the listing, or manage all breakpoints in
one window.

**In the listing**, click the first column of an instruction. A diamond appears. Click it again to remove the
breakpoint. You can also right-click the row and choose **Add breakpoint** or **Remove breakpoint**.

**In the Breakpoints window**, you see every breakpoint with its address, label, and source line. Open the window with
**Show all breakpoints** in the execution toolbar. **Add...** asks for an address, **Remove** removes the selected
breakpoint, and **Jump** moves the PC to it.

{: .warning}
**Jump** and a double-click in the **Breakpoints** window change the PC. The CPU continues from that address.

To try a breakpoint:

1. Pause the CPU and find the instruction in the listing.
2. Click its first column. The diamond appears.
3. Choose **Run**. The CPU stops at the breakpoint and the row becomes the current instruction.
4. Inspect the CPU status and watches, then choose **Run** or **Step forward** to continue.

Plugins can set breakpoints too. The **Set by** column shows who set each breakpoint. You cannot remove a breakpoint
set by a plugin.

You can also set breakpoints
[in the source editor]({{ '/application/source-editing#set-breakpoints-in-the-source-code' | relative_url }}).

## Annotate instructions and data

An annotation is your note for one address or a range of addresses. It appears in the **Comment** column and colors its
rows, so you can recognize a routine or a block of data.

1. Select an instruction in the listing.
2. Choose **Annotate the selected address**. The **New annotation** editor opens.
3. Fill in **From**, **To**, and **Text**. The range includes both addresses. Choose a color, or keep **Automatic**.
4. Choose **Save**. The rows get a tinted background and show the text.

To return to an annotation, type a part of its text into **Search annotations**. To change it, select one of its rows and
choose **Edit the selected annotation** or **Remove the selected annotation**. A double-click on the comment also opens
the editor. Annotations may overlap.

### Save annotations to a file

**Save annotations** writes your annotations to a `.properties` file and **Open annotations** reads them back. Opening
a file replaces annotations which start at the same address and keeps the others.

You can edit the file in a text editor. This example annotates the addresses `03FB`–`0409`:

```properties
annotation.0.address=1019
annotation.0.end=1034
annotation.0.label=text to print
annotation.0.color=#FFD080
```

Addresses are decimal numbers. `end` is the address after the last one in the range. `color` is optional.

## Watch registers and memory

A watch shows the value of an expression each time the CPU stops. Use watches to follow the few registers and memory
cells which matter while you step.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

![Watches with three expressions and their values]({{ site.baseurl }}/assets/application/debugger-demo-watches.png){: style="max-width: 380px; width: 100%; height: auto;" }

{: .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Expression**. Type an expression and press <kbd>Enter</kbd> to add it. |
| <span class="circle">2</span> | **Remove**. Remove the selected watch. |
| <span class="circle">3</span> | **Symbols...**. List registers and functions which you can use with this CPU. |
| <span class="circle">4</span> | **Watches**. Read the values. Edit an expression in the table to change it, or clear it to remove the watch. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), the watches are on the right
side of the main screen.

<figure class="guide-screenshot" style="--screenshot-width: 399px">
  <img src="{{ site.baseurl }}/assets/application/debugger-watches-terminal.png" alt="Watches section of the terminal version with three expressions and their values">
  <span class="circle" style="left: 46.62%; top: 15.78%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 75.94%; top: 25.18%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 47.74%; top: 27.53%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 38.13%; top: 78.22%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 78.2%; top: 73.51%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Expression**. Type an expression in the empty row and press <kbd>Enter</kbd> to add it. |
| <span class="circle">2</span> | **Symbols**. List registers and functions which you can use with this CPU. |
| <span class="circle">3</span> | **Watches**. Read the values. |
| <span class="circle">4</span> | **Format**. Choose how to show the selected value. |
| <span class="circle">5</span> | **Up, Down, and Remove**. Move or remove the selected watch. |

</div>
</div>

1. Type an expression, for example `hex(hl, 16)`, and press <kbd>Enter</kbd>. The watch appears in the table.
2. Choose **Step forward**. The value updates, and turns bold if it changed.
3. If the value is red, read the error and correct the expression.

While the CPU runs, the values are muted and do not update.

### Write an expression

Expressions use the operators of the C language, such as `a + 1`, `flag_z == 0`, or `mem(hl) & 0x0F`. Names ignore
case. Numbers can be decimal (`42`), hexadecimal (`0x2A` or `2Ah`), binary (`0b101010`), or a character (`'*'`).
Calculations are unsigned with 64 bits.

Every CPU offers these functions and values:

| Expression | Value |
|:--|:--|
| `pc`, `state`, `freq` | Program counter, run state, and frequency of the CPU |
| `instr(a)`, `opcode(a)`, `len(a)`, `next(a)` | Instruction at address `a`, its bytes, length, and the following address |
| `label(a)`, `comment(a)` | Label and comment at address `a` |
| `hex(x, bits)`, `bin(x, bits)`, `dec(x)` | Hexadecimal, binary, and decimal format |
| `sdec(x, bits)`, `flt(x, bits)`, `chr(x)` | Signed number, floating-point number, and character |

Registers and memory depend on the CPU. **Symbols...** shows the complete list:

| CPU | Examples |
|:--|:--|
| 8080 | `a`, `hl`, `sp`, `flag_z`, `mem(hl)`, `mem16(sp)` |
| Z80 | `a`, `hl`, `sp`, and alternate registers such as `a_` |
| RAM | `acc`, `r(1)` |
| RASP | `acc`, `mem(20)` |
| SSEM | `acc`, `ci`, `pi`, `line(5)` |
| BrainDuck | `p`, `level(p)` |

On the 8080, `mem(a)` reads one byte. `mem16(a)` reads two bytes with the lower byte first.

## Record executed instructions

A recording keeps the executed instructions together with the registers and memory they changed. Record a run when you
need to find out how the program got into its current state.

### Capture a run

1. Open **Emulator → Recording** and choose **Record executed instructions...**. The **New recording** dialog opens.
2. Choose how many instructions to keep, as described below, and choose **Record**.
3. Run or step the program with the execution toolbar.
4. Pause or stop the CPU. The recorded instructions appear in the table.
5. Choose **Stop the recording** to finish it.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

![New recording dialog with a choice of instructions to keep]({{ site.baseurl }}/assets/application/recording-dialog.png){: style="max-width: 390px; width: 100%; height: auto;" }

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

The [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal) cannot record execution. Instead,
set a breakpoint before the interesting place, then go through the instructions with <kbd>F7</kbd> and follow the
**CPU** and **Watches** sections.

</div>
</div>

The dialog offers three ways to limit a recording:

- **Last** keeps the most recent instructions and forgets older ones. Use it to see what led to an error.
- **First** keeps instructions from the start and stops recording at the limit. Use it to study how a program begins.
- **All, to a file** writes every instruction to an `.emutrace` file. Use it for long runs which do not fit into memory.

**Last** and **First** keep 1,000 instructions by default and 1,000,000 at most. To record only a part of the program,
turn on **Only instructions at addresses** and enter the range.

{: .note}
Recording slows the emulation down. **Pause the recording** interrupts it while the CPU continues. Choose it again to
continue with the same recording.

### Inspect recorded state

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

![Recording with a table of executed instructions and the registers before and after the selected one]({{ site.baseurl }}/assets/application/debugger-demo-history.png){: style="max-width: 900px; width: 100%; height: auto;" }

{: .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Recording toolbar**. Record, pause, and stop. Select, open, save, rename, or remove a recording. |
| <span class="circle">2</span> | **Recorded instructions**. Read the order, address, instruction, and changes of each step. |
| <span class="circle">3</span> | **Page controls**. Browse longer recordings, or fold repeated instructions. |
| <span class="circle">4</span> | **State**. Compare registers and memory before and after the selected instruction. |
| <span class="circle">5</span> | **State toolbar**. Show unchanged registers, or find the previous write to a memory cell. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

The [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal) has no **Recording** tab. The
**CPU** and **Watches** sections show the state at the current instruction only.

</div>
</div>

1. Select a recording, then select an instruction in its table. The state shows what the instruction changed.
2. Turn on **Show also registers which did not change** to see all registers.
3. To find where a value in memory came from, select the memory cell in the state and choose
   **Find previous write...**. The table moves to the instruction which wrote it. Without a selected cell, emuStudio
   asks for an address.

Inspecting a recording does not change the state of the CPU or memory.

### Keep recordings

Recordings stay in the list until you remove them or close emuStudio. **Save the recording...** writes the selected one
to an `.emutrace` file. **Open a recording...** loads such a file. If the file is cut off, for example because emuStudio
was terminated, a message says how many instructions it still contains.
