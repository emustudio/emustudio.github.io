---
layout: default
title: Original software
nav_order: 1
parent: SSEM
permalink: /ssem/software
---

{% include analytics.html category="SSEM" %}

# Original software for Small Scale Experimental Machine (SSEM)

Run reconstructions of the Manchester Baby’s original programs or try a modern example that animates its 32-word store.

- [Computer Conservation Society SSEM software archive](https://computerconservationsociety.org/software/ssem/base.htm)
- [University of Manchester's original Baby program and reconstruction notes](https://curation.cs.manchester.ac.uk/computer50/www.computer50.org/mark1/new.baby.html)
- [Bundled SSEM source programs](https://github.com/emustudio/emuStudio/tree/develop/plugins/compiler/as-ssem/src/main/examples)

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

<article id="run-store-display" data-category="Examples" data-software="Store display" markdown="1">

## How to run Store display in Small Scale Experimental Machine (SSEM)

The bundled display program animates letters in the Manchester Baby’s store.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 444px">
  <img src="{{ site.baseurl }}/assets/ssem/ssem-display.png" alt="Store display in emuStudio">
  <span class="circle" style="left: 90%; top: 30%;" aria-hidden="true">1</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Store display**. Each row is a store line, from line 0 at the top to line 31 at the bottom. A lit dot is a set bit. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **SSEM CRT display** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window.

<figure class="guide-screenshot" style="--screenshot-width: 327px">
  <img src="{{ site.baseurl }}/assets/ssem/ssem-display-terminal.png" alt="SSEM CRT display in the terminal version with the program in the upper rows and the letters SSEM in the lower rows">
  <span class="circle" style="left: 69.3%; top: 36.6%;" aria-hidden="true">1</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Store display**. Each row is a store line, from line 0 at the top to line 31 at the bottom. A lit dot is a set bit. |

</div>
</div>

The assembler writes words directly into the 32-word store. The CRT display shows those words as light and dark bits.

1. Open **SSEM (Baby)** from the computer chooser.
1. Open `examples/ssem/ssem.ssem` in the source editor and click **Save & Compile source file**.
1. Click **Load to memory** in the compiler output.
1. Switch to **Emulator** and click **Reset emulation**.
1. Select **SSEM CRT display** in **Peripheral devices** and click **Show device...**.
1. Click **Run emulation**. The letters “SSEM” move across the lower part of the display.

</article>

</div>

<script src="{{ site.baseurl }}/assets/software-picker.js" defer></script>

<details markdown="1">
<summary>Detailed setup, more programs, and troubleshooting</summary>

## Run a bundled example

1. Open the **SSEM (Baby)** virtual computer.
2. Open a `.ssem` file from `examples/ssem/` in your emuStudio installation.
3. Click **Save & Compile source file**. The compiler output reports the line where the program starts.
4. Click **Load to memory**. The program replaces the contents of the store.
5. Switch to **Emulator** and click **Reset emulation**. The CPU moves to the start of the program.
6. Use **Step forward** to follow individual instructions, or **Run emulation** to execute continuously.
7. Inspect numerical results in the [memory window]({{ site.baseurl }}/ssem/ssem-mem). For graphical examples, open the
   [display]({{ site.baseurl }}/ssem/ssem-display#open-the-display).

{: .note}
**Reset emulation** keeps the store. Many examples change their own instructions or overwrite their input data, so click
**Load to memory** again before a fresh run.

The [bundled source directory][examples]{:target="_blank"} includes these programs. Each source file describes its inputs,
results, and any timing settings.

| Program | What to try |
|:--|:--|
| `addition.ssem` | Add two numbers and read the sum in line 31. A good first program to single-step. |
| `dec-till-negative.ssem` | Follow a countdown loop using a conditional skip and an indirect jump. |
| `highest-factor.ssem` | Explore a reconstruction of the first stored program. Line 27 holds the highest factor. [Correct it first](#correct-the-jump-constants). |
| `highest-common-factor.ssem` | Find the highest common factor of two integers in line 30. If line 31 holds 1, they have no common factor. [Correct it first](#correct-the-jump-constants). |
| `bcs-division.ssem` | Perform integer division. Lines 30 and 31 hold the quotient and remainder. |
| `square-root.ssem` | Calculate a square root, rounded up, by subtracting successive odd numbers. Line 31 holds the result. [Correct it first](#correct-the-jump-constants). |
| `primegen.ssem` | Generate the next prime number in line 21. Reset and run again, without loading, to get the following one. |
| `parabola.ssem` | Plot a curve in the unused bits of instruction words. |
| `medclock.ssem`, `noodle-timer.ssem` | Explore a clock and a timer. Their timing depends on execution speed. |
| `ssem.ssem`, `the-fraj.ssem`, `nightmare.ssem` | Watch text and picture animations in the store display. |
| `virpet.ssem` | Keep a virtual pet fed by changing its food supply in memory. |

### Correct the jump constants

Three bundled programs contain a jump constant that is one too high, so each loop skips an instruction and the result is
wrong. `JMP` reads its target from a store line and execution continues on the line **after** it. Change the constant
before you compile:

| Program | Replace | With | Result for the bundled input |
|:--|:--|:--|:--|
| `highest-factor.ssem` | `22 NUM 5` | `22 NUM 4` | 7 is the highest factor of 35 |
| `highest-common-factor.ssem` | `00 NUM 1` | `00 NUM 0` | 1 in line 31: no common factor |
| `square-root.ssem` | `26 NUM 5` | `26 NUM 4` | 32 is the square root of 1000, rounded up |

### First program: add two numbers

Save this as `addition.ssem`, then compile, load, reset, and run it:

```text
00 START
01 LDN 29  ; A = -5
02 SUB 30  ; A = -5 - 3 = -8
03 STO 31  ; Store the negative sum
04 LDN 31  ; A = 8
05 STO 31  ; Store the sum
06 STP

29 NUM 5
30 NUM 3
31 NUM 0
```

When the CPU stops, the accumulator and memory line **31** contain **8**. Change the values on lines 29 and 30,
then compile, load, reset, and run again. SSEM has no addition instruction, so the program forms a negative sum and negates it.
See the [assembler guide]({{ site.baseurl }}/ssem/as-ssem) for the instruction set and source syntax.

### Store display example

The bundled [ssem.ssem][ssem-ssem]{:target="_blank"} animates the text “SSEM” by changing memory words:

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 444px">
  <img src="{{ site.baseurl }}/assets/ssem/ssem-display.png" alt="SSEM store display running the bundled text animation">
  <span class="circle" style="left: 90%; top: 30%;" aria-hidden="true">1</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Store display**. Each row represents a store line; lit dots show set bits in the 32-bit words. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **SSEM CRT display** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window.

<figure class="guide-screenshot" style="--screenshot-width: 327px">
  <img src="{{ site.baseurl }}/assets/ssem/ssem-display-terminal.png" alt="SSEM CRT display in the terminal version with the program in the upper rows and the letters SSEM in the lower rows">
  <span class="circle" style="left: 69.3%; top: 36.6%;" aria-hidden="true">1</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Store display**. Each row is a store line, from line 0 at the top to line 31 at the bottom. A lit dot is a set bit. |

</div>
</div>

<details markdown="1">
<summary>Play the SSEM store animation</summary>

![The bundled SSEM program changes the store words to animate the letters SSEM]({{ site.baseurl }}/assets/ssem/ssem-ssem.gif)

</details>

## More program sources

These sources provide listings, explanations, or software collections. Programs written for other assemblers may need
the changes described in the next section.

- [Manchester's 1998 competition prizewinners][prizewinners]{:target="_blank"}. Listings and author notes for integer
  division, prime generation, a medieval clock, a parabola, *Tom Kilburn's Nightmare*, and the winning noodle timer.
  Several have already been adapted in the bundled examples.
- [An Introduction to Programming the “Baby” Mark 1][introduction]{:target="_blank"}. A worked highest-common-factor
  program with an assembly listing and a binary snapshot. Its example calculates the HCF of 3,141,593 and 5,214,
  leaving **79** in line 30.
- [Neil Croft's Technical Introduction to Programming the Baby (PDF)][tutorial]{:target="_blank"}. A beginner's guide
  with addition and subtraction examples, single-stepping exercises, and a discussion of the original 1948 program.
  Its control-panel instructions refer to David Sharp's simulator.
- [`gobaby` examples][gobaby]{:target="_blank"}. Three compact assembly listings: `simple_calc.asm`, `factor.asm`, and
  `primegen.asm`. Compare their source syntax with `as-ssem` before compiling.
- [SSEM Programmer's Reference Manual][reference]{:target="_blank"}. Instruction details and examples of addition,
  indirect jumps, instruction modification, and counters stored in spare instruction bits.
- [Computer Conservation Society's SSEM collection][ccs]{:target="_blank"}. Historical context and downloadable
  simulators. Use it to explore other implementations; their program formats and controls differ from emuStudio's.

## Adapt programs for emuStudio

Use the [as-ssem syntax]({{ site.baseurl }}/ssem/as-ssem#language-syntax) when transcribing an external listing.

- Give each instruction or data word a line number from **0 to 31**. Drop the colon after a snapshot row's line number
  ([Brendan Campbell's integer division][division-snapshot]{:target="_blank"},
  [Yasuaki Watanabe's noodle timer][noodle-snapshot]{:target="_blank"}).
- Drop the standalone word count when converting a snapshot. For example, the leading `22` counts the rows that follow
  ([Manchester's highest-common-factor snapshot][hcf-snapshot]{:target="_blank"}).
- Use `STP` or `HLT` for a halt. Replace `STOP` if the source uses that spelling. `CMP` and `SKN` are accepted names
  for the conditional skip ([Programmer's Reference Manual, Appendix A1.1, lines 7 and 9][jump-example]{:target="_blank"}).
- Execution begins on line **1** by default. Use `line START` to set a different initial control line. `JMP n` reads
  the control line from memory line `n`, so store one less than the next line to execute
  ([Manchester's highest-common-factor assembly listing, lines 0 and 15][hcf-assembly]{:target="_blank"}).
- Use `NUM` for decimal constants and `BNUM` for complete binary words. SSEM listings show the least significant bit
  on the **left**. Keep that order when copying a snapshot row. For example, `0028:10000000000000000000000000000000`
  becomes `28 BNUM 10000000000000000000000000000000` and stores the value 1
  ([John Deane's Medieval Analog Clock, line 28][clock-snapshot]{:target="_blank"},
  [amended 1948 highest-factor snapshot, Figure 10][factor-snapshot]{:target="_blank"}).
- Preserve all 32 bits in graphical or self-modifying programs. Spare instruction bits can hold pictures, counters,
  or data, so replacing a whole word with a mnemonic can change the program
  ([Frank Hurley's Tom Kilburn's Nightmare][nightmare-snapshot]{:target="_blank"}).

Compile the adapted `.ssem` source to produce an emuStudio `.bssem` image. A snapshot from another simulator, such as
a text `.snp` file, needs conversion. If a listing executes the historical subtraction opcode `101`, use the ordinary
`SUB` opcode `001` on those instruction words ([Programmer's Reference Manual, §2.6][reference]{:target="_blank"}).

[examples]: https://github.com/emustudio/emuStudio/tree/develop/plugins/compiler/as-ssem/src/main/examples
[ssem-ssem]: https://github.com/emustudio/emuStudio/blob/develop/plugins/compiler/as-ssem/src/main/examples/ssem.ssem
[prizewinners]: https://www.curation.cs.manchester.ac.uk/computer50/www.computer50.org/mark1/prog98/prizewinners.html
[introduction]: https://curation.cs.manchester.ac.uk/computer50/www.computer50.org/mark1/prog98/intro.html
[tutorial]: https://www.davidsharp.com/baby/NeilCroft-TechnicalIntroductionToProgrammingTheBabyv4.0.pdf
[hcf-assembly]: https://curation.cs.manchester.ac.uk/computer50/www.computer50.org/mark1/prog98/intro.html#AssPro
[hcf-snapshot]: https://curation.cs.manchester.ac.uk/computer50/www.computer50.org/mark1/prog98/intro.html#run
[jump-example]: https://curation.cs.manchester.ac.uk/computer50/www.computer50.org/mark1/prog98/ssemref.html#A1
[division-snapshot]: https://www.curation.cs.manchester.ac.uk/computer50/www.computer50.org/mark1/prog98/prizewinners.html#uksw
[clock-snapshot]: https://www.curation.cs.manchester.ac.uk/computer50/www.computer50.org/mark1/prog98/prizewinners.html#clock
[nightmare-snapshot]: https://www.curation.cs.manchester.ac.uk/computer50/www.computer50.org/mark1/prog98/prizewinners.html#nightmare
[noodle-snapshot]: https://www.curation.cs.manchester.ac.uk/computer50/www.computer50.org/mark1/prog98/prizewinners.html#win
[factor-snapshot]: https://www.davidsharp.com/baby/NeilCroft-TechnicalIntroductionToProgrammingTheBabyv4.0.pdf#page=19
[gobaby]: https://github.com/jcla1/gobaby/tree/master/examples
[reference]: https://curation.cs.manchester.ac.uk/computer50/www.computer50.org/mark1/prog98/ssemref.html
[ccs]: https://www.computerconservationsociety.org/software/ssem/base.htm

</details>
