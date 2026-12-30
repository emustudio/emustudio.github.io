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

## How to run Factorial in Random-Access Stored Program (RASP)

The bundled RASP program computes the factorial of the number on the input tape.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 553px">
  <img src="{{ site.baseurl }}/assets/rasp/rasp-tapes.png" alt="RASP tapes after the factorial run: 5 on the input tape and 120 on the output tape">
  <span class="circle" style="left: 22.91%; top: 31.97%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 75.62%; top: 31.97%;" aria-hidden="true">2</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Input tape**. The program read the number `5`. |
| <span class="circle">2</span> | **Output tape**. The program wrote the factorial of 5. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), open the tapes one after
another from **Plugin windows**, and switch between them with <kbd>F12</kbd>. The following image shows the two windows
below each other.

<figure class="guide-screenshot" style="--screenshot-width: 732px">
  <img src="{{ site.baseurl }}/assets/rasp/rasp-tapes-terminal.png" alt="Windows of the input and output tape in the terminal version after the factorial example">
  <span class="circle" style="left: 4.8%; top: 23.5%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 7.3%; top: 75.6%;" aria-hidden="true">2</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Input tape**. The program read the number `5`. |
| <span class="circle">2</span> | **Output tape**. The program wrote the factorial of 5. |

</div>
</div>

Compile the program and load it into memory. The source contains no input, so type the number on the input tape before
the run.

1. Open **Random-Access Stored Program (RASP)** from the computer chooser.
1. Open `examples/rasp/factorial.rasp` and click **Save & Compile source file**.
1. Click **Load to memory**. The list below the source reports **Loaded to memory**.
1. In **Emulator**, select **Abstract tape (Input tape)** in **Peripheral devices** and click **Show device...**.
1. Double-click the first cell in the **Symbol** column, type `5`, and press <kbd>Enter</kbd>.
1. Click **Reset**. The CPU moves to the start of the program, address 5, and the input tape keeps your number.
1. Click **Run**. The run state changes to **stopped**.
1. Open **Abstract tape (Output tape)** in the same way. The tape contains `120`, the factorial of `5`.

To try another number, change it on the input tape, then click **Reset** and **Run** again.

</article>

</div>

<script src="{{ site.baseurl }}/assets/software-picker.js" defer></script>

[More programs and automation]({{ site.baseurl }}/rasp/automation)
