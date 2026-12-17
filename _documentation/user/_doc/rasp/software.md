---
layout: default
title: Original software
nav_order: 2
parent: RASP
permalink: /rasp/software
---

# Original software for Random-Access Stored Program (RASP)

Use these assembly programs to explore a machine where instructions and data share memory. Read inputs and results on the attached tapes.

- [Bundled RASP program sources](https://github.com/emustudio/emuStudio/tree/develop/plugins/compiler/raspc-rasp/src/main/examples)
- [Elgot and Robinson’s original RASP model and programming examples](https://research.ibm.com/publications/random-access-stored-program-machines-an-approach-to-programming-languages)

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

<article id="run-factorial" data-category="Examples" data-software="Factorial" markdown="1">

## How to run Factorial in Random-Access Stored Program (RASP)

The bundled RASP program computes a factorial using shared program and data memory.

![RASP headless factorial run writing 120 to the output tape]({{ site.baseurl }}/assets/rasp/headless-automation.png)

This program reads the number from the input tape. Add the tape contents to the source before compiling.

1. Open **Random-Access Stored Program (RASP)** from the computer chooser.
1. Open a copy of `examples/rasp/factorial.rasp`. Insert `<input> 5` before `org 5`.
1. Click **Save & Compile source file**, then **Load to memory**.
1. In **Emulator**, click **Run**.
1. Open the output tape and read `120`.

</article>

</div>

<script src="{{ site.baseurl }}/assets/software-picker.js" defer></script>

[More programs and automation]({{ site.baseurl }}/rasp/automation)
