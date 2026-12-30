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

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 830px">
  <img src="{{ site.baseurl }}/assets/ram/ram-tapes.png" alt="RAM tapes after the factorial run: 8 on the input tape, 40320 on the output tape, and the registers">
  <span class="circle" style="left: 15.4%; top: 31.41%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 52.09%; top: 31.41%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 85.46%; top: 43.24%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Input tape**. The program read the symbol `8`. |
| <span class="circle">2</span> | **Output tape**. The program wrote the factorial of 8. |
| <span class="circle">3</span> | **Registers**. Each row is a register. The register `2` holds the result. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), open the tapes one after
another from **Plugin windows**, and switch between them with <kbd>F12</kbd>. The following image shows the three
windows below each other.

<figure class="guide-screenshot" style="--screenshot-width: 624px">
  <img src="{{ site.baseurl }}/assets/ram/ram-tapes-terminal.png" alt="Windows of the input tape, output tape, and registers in the terminal version after the factorial example">
  <span class="circle" style="left: 5.6%; top: 13.8%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 11.4%; top: 48.1%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 28.7%; top: 83.8%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Input tape**. The program read the symbol `8`. |
| <span class="circle">2</span> | **Output tape**. The program wrote the factorial of 8. |
| <span class="circle">3</span> | **Registers**. Each row is a register. The register `2` holds the result. |

</div>
</div>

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
