---
layout: default
title: Original software
nav_order: 2
parent: BrainDuck
permalink: /brainduck/software
---

# Original software for BrainDuck

These sources contain brainfuck programs that you can compile and run in BrainDuck. The guide below the list shows how to
run one of them. For programs from other sources, first check the
[differences between interpreters]({{ site.baseurl }}/brainduck/examples#adapt-external-programs).

- [Urban Müller’s original brainfuck distribution](https://aminet.net/package/dev/lang/brainfuck-2)
- [Daniel B. Cristofani’s program collection](https://brainfuck.org/)
- [Bundled BrainDuck examples](https://github.com/emustudio/emuStudio/tree/develop/plugins/compiler/brainc-brainduck/src/main/examples)

<div data-software-guide markdown="1">
  <div class="software-picker">
    <label for="software-category">Category</label>
    <select id="software-category">
      <option value="">Select category</option>
    </select>
    <label for="software-entry">Software</label>
    <select id="software-entry">
      <option value="">Select software</option>
    </select>
  </div>

<article id="run-hello-world" data-category="Examples" data-software="Hello, World!" markdown="1">

## How to run Hello, World! in BrainDuck

The bundled greeting prints a line to the VT100 terminal.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 1068px">
  <img src="{{ site.baseurl }}/assets/brainduck/hello-world.png" alt="VT100 terminal displaying Hello, World!">
  <span class="circle" style="left: 26%; top: 6%;" aria-hidden="true">1</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Output of the program**. The greeting is on the first row of the screen. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **VT100 terminal** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>F12</kbd> returns to the main screen.

The window needs a terminal of at least 133 × 54 characters, because the bundled computer has a screen of 130 columns
and 50 rows. For a smaller terminal, [change the size of the screen]({{ site.baseurl
}}/brainduck/terminal#configuration-file), as in the following image.

<figure class="guide-screenshot" style="--screenshot-width: 759px">
  <img src="{{ site.baseurl }}/assets/brainduck/hello-world-terminal.png" alt="VT100 window in the terminal version displaying Hello, World!">
  <span class="circle" style="left: 18.9%; top: 5.9%;" aria-hidden="true">1</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Output of the program**. The greeting is on the first row of the screen. |

</div>
</div>

Compile the source, then load it into memory. The program writes to the terminal and needs no input.

1. Open **BrainDuck** from the computer chooser.
1. Open `examples/brainduck/hello1.b` in the source editor.
1. Click **Save & Compile source file**. The heading changes to **Compiled to hello1.hex**.
1. Click **Load to memory**. The list below the source reports **Loaded to memory**.
1. In **Emulator**, click **Reset**. The reset clears the tape and moves `P` to the first cell after the program.
1. In **Peripheral devices**, select **VT100 terminal** and click **Show device...**.
1. Click **Run**. The terminal displays `Hello, World!` and the run state changes to **stopped**.

</article>

</div>

<script src="{{ site.baseurl }}/assets/software-picker.js" defer></script>

[More programs and automation]({{ site.baseurl }}/brainduck/examples)
