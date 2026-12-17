---
layout: default
title: Original software
nav_order: 2
parent: BrainDuck
permalink: /brainduck/software
---

# Original software for BrainDuck

Compile and run brainfuck programs with the BrainDuck CPU and VT100 terminal. Most programs use byte cells and read or write one byte at a time.

- [Urban Müller’s original brainfuck distribution](https://aminet.net/package/dev/lang/brainfuck-2)
- [Daniel B. Cristofani’s program collection](https://brainfuck.org/)
- [Bundled BrainDuck examples](https://github.com/emustudio/emuStudio/tree/develop/plugins/compiler/brainc-brainduck/src/main/examples)

<div data-software-guide markdown="1">
  <div class="software-picker">
    <label for="software-category">Select category</label>
    <select id="software-category">
      <option value="">Select category</option>
    </select>
    <label for="software-entry">Select software</label>
    <select id="software-entry">
      <option value="">Select software</option>
    </select>
  </div>

<article id="run-hello-world" data-category="Examples" data-software="Hello, World!" markdown="1">

## How to run Hello, World! in BrainDuck

The bundled greeting prints a line to the VT100 terminal.

![BrainDuck headless run displaying Hello, World!]({{ site.baseurl }}/assets/brainduck/headless-automation.png)

Compile the source, then load it into memory. The program writes to the terminal and needs no input.

1. Open **BrainDuck** from the computer chooser.
1. Open `examples/brainduck/hello1.b` in the source editor.
1. Click **Save & Compile source file**.
1. Click **Load to memory**.
1. Open the VT100 device window. In **Emulator**, click **Run** and check for `Hello, World!`.

</article>

</div>

<script src="{{ site.baseurl }}/assets/software-picker.js" defer></script>

[More programs and automation]({{ site.baseurl }}/brainduck/examples)
