---
layout: default
title: BrainDuck
description: "BrainDuck (Brainfuck) emulator in emuStudio — a Turing-complete abstract computer with minimalistic 8-instruction programming language."
nav_order: 7
has_children: true
has_toc: false
permalink: /brainduck/
---

{% include analytics.html category="BrainDuck" %}

# BrainDuck

[Urban Müller][miller]{:target="_blank"} designed brainfuck around eight instructions and one data pointer. BrainDuck
compiles these instructions into machine code for an abstract CPU and adds `;` as an explicit halt instruction. It is a
[von Neumann][vonneumann]{:target="_blank"} computer: the program and its data share one memory.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 1718px">
  <img src="{{ site.baseurl }}/assets/brainduck/vt100-terminal.png" alt="VT100 terminal window with the Mandelbrot set drawn by a bundled brainfuck program">
  <span class="circle" style="left: 50%; top: 47%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 8.48%; top: 97.32%;" aria-hidden="true">2</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Output of the program**. Letters draw the Mandelbrot set. |
| <span class="circle">2</span> | **Waiting for input**. The lamp is dark, because the program does not read any keys. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **VT100 terminal** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>F12</kbd> returns to the main screen. The window needs a terminal of
at least 133 × 54 characters.

<figure class="guide-screenshot" style="--screenshot-width: 1209px">
  <img src="{{ site.baseurl }}/assets/brainduck/vt100-terminal-terminal.png" alt="VT100 window in the terminal version with the Mandelbrot set drawn by a bundled brainfuck program">
  <span class="circle" style="left: 60%; top: 29.8%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 16.7%; top: 93.9%;" aria-hidden="true">2</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Output of the program**. Letters draw the Mandelbrot set. |
| <span class="circle">2</span> | **Waiting for input**. The lamp is dark, because the program does not read any keys. |

</div>
</div>

## Supported in emuStudio

![Computer schema for BrainDuck]({{ site.baseurl }}/assets/computer-schemas/BrainDuck.png){: style="max-width: 389px; width: 100%; height: auto;" }

The compiler loads programs into byte memory, and the CPU runs them there. The terminal supplies the input of the program and
displays its output.

| Item | Notes |
| --- | --- |
| [`brainc-brainduck`]({{ site.baseurl }}/brainduck/compiler) | Translates brainfuck source into instructions for the BrainDuck CPU. Provides syntax highlighting in the source editor and runs from the command line, too. |
| [`brainduck-cpu`]({{ site.baseurl }}/brainduck/cpu) | Executes the compiled program. The status panel shows the instruction pointer, the data pointer, the current cell, and the loop level. |
| [`byte-mem`]({{ site.baseurl }}/brainduck/byte-mem) | Holds the program and its tape in 65,536 bytes. Use the memory window to inspect and edit the cells. |
| [`vt100-terminal`]({{ site.baseurl }}/brainduck/terminal) | Displays the output and reads the keyboard. It understands VT100 control sequences, so programs can use colors and move the cursor. |

## How BrainDuck runs brainfuck

Brainfuck implementations differ in several [portability issues][portability]{:target="_blank"}. Check these rules before
you run a program written for another implementation:

| Topic | In BrainDuck |
| --- | --- |
| Cell size | One byte. Values wrap between 0 and 255. |
| Tape size | The memory that remains after the program. The bundled computer has 65,536 bytes for both. |
| End of line | <kbd>Enter</kbd> sends one line feed (`0Ah`). On output, a line feed also returns the cursor to the first column. |
| End of input | `,` stores `0`. In the terminal window, press <kbd>Ctrl</kbd>+<kbd>D</kbd> to end the input. |

The [compiler guide]({{ site.baseurl }}/brainduck/compiler#additional-details) explains each rule with an example.

## Original manuals

- [Urban Müller’s original brainfuck distribution and examples](https://aminet.net/package/dev/lang/brainfuck-2)
- [DEC VT100 user and technical documentation](https://vt100.net/)

[brainfuck]: http://en.wikipedia.org/wiki/Brainfuck
[miller]: http://esolangs.org/wiki/Urban_M%C3%BCller
[vonneumann]: http://en.wikipedia.org/wiki/Von_Neumann_architecture
[portability]: http://en.wikipedia.org/wiki/Brainfuck#Portability_issues
