---
layout: default
title: Original software
nav_order: 2
parent: RAM
permalink: /ram/software
---

# Original software for Random Access Machine (RAM)

These assembly-language examples demonstrate register operations, jumps, and sequential input and output on the abstract RAM model.

- [Bundled RAM program sources](https://github.com/emustudio/emuStudio/tree/develop/plugins/compiler/ramc-ram/src/main/examples)
- [Cook and Reckhow’s original RAM model and example algorithms](https://www.cs.toronto.edu/~sacook/homepage/rams.pdf)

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

## How to run Factorial in Random Access Machine (RAM)

The bundled RAM program computes the factorial of the first input symbol.

![RAM headless factorial run writing 40320 to the output tape]({{ site.baseurl }}/assets/ram/headless-automation.png)

Compile the program, then load the instructions into program memory. RAM reads the supplied input from its input tape.

1. Open **Random Access Machine (RAM)** from the computer chooser.
1. Open `examples/ram/factorial.ram` and click **Save & Compile source file**.
1. Click **Load to memory**.
1. In **Emulator**, click **Run**.
1. Open the output tape and read `40320` for the supplied input `8`.

</article>

</div>

<script src="{{ site.baseurl }}/assets/software-picker.js" defer></script>

[More programs and automation]({{ site.baseurl }}/ram/automation)
