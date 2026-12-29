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
    <label for="software-category">Category</label>
    <select id="software-category">
      <option value="">Select category</option>
    </select>
    <label for="software-entry">Software</label>
    <select id="software-entry">
      <option value="">Select software</option>
    </select>
  </div>

<article id="run-factorial" data-category="Examples" data-software="Factorial" markdown="1">

## How to run Factorial in Random Access Machine (RAM)

The bundled RAM program computes the factorial of the first input symbol.

![RAM tapes after the factorial run: 8 on the input tape, 40320 on the output tape, and the registers]({{ site.baseurl }}/assets/ram/ram-tapes.png)

Compile the program, then load it into program memory. The reset puts the input symbol `8` from the source on the input
tape.

1. Open **Random Access Machine (RAM)** from the computer chooser.
1. Open `examples/ram/factorial.ram` and click **Save & Compile source file**.
1. Click **Load to memory**. The list below the source reports **Loaded to memory**.
1. In **Emulator**, click **Reset**. Without the reset, the input tape stays empty and the result is wrong.
1. Click **Run**. The run state changes to **stopped**.
1. In **Peripheral devices**, select **Abstract tape (Output tape)** and click **Show device...**. The tape contains
   `40320`, the factorial of `8`.

To try another number, edit the `<input>` line in the source, then compile, load, and reset again.

</article>

</div>

<script src="{{ site.baseurl }}/assets/software-picker.js" defer></script>

[More programs and automation]({{ site.baseurl }}/ram/automation)
