---
layout: default
title: Example code
nav_order: 1
parent: BrainDuck
permalink: /brainduck/examples
---

{% include analytics.html category="BrainDuck" %}

# Example code

Learn how the compiler, CPU, memory, and terminal work together with short programs. This page starts with a bundled
example and lists the others. It then shows two programs to step through, a run in the console, and the rules for programs
from other sources.

## How to run Hello, World! in BrainDuck {#run-a-bundled-example}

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

Compile the program in the source editor, then load it into memory. The program needs no input.

1. Open **BrainDuck** from the computer chooser.
1. Open `examples/brainduck/hello1.b` in the source editor.
1. Click **Save & Compile source file**. The heading changes to **Compiled to hello1.hex**.
1. Click **Load to memory**. The list below the source reports **Loaded to memory**.
1. In **Emulator**, click **Reset**. The reset clears the tape and moves `P` to the first cell after the program.
1. In **Peripheral devices**, select **VT100 terminal** and click **Show device...**.
1. Click **Run**. The terminal displays `Hello, World!` and the run state changes to **stopped**.

To follow individual instructions, click **Reset** and then **Step forward**.

## Try the other bundled programs

The [bundled source directory][bundled]{:target="_blank"} contains three groups of programs. Run each of them with the
steps above.

The first group prints a result without any input:

| Program | Result |
|:--|:--|
| `hello1.b`, `hello2.b` | The same greeting, printed in two ways: with one cell and with several cells and loops. |
| `square.b`, `square2.b` | The squares from 0 to 10000. |
| `fibo.b` | Fibonacci numbers. Results above 233 are wrong because they do not fit in a byte. |
| `fact.b` | The factorials from `0!` to `6!`. The result of `6!` is wrong for the same reason. |
| `sierpinski.b` | A Sierpinski triangle. |
| `mandelbrot.b` | The Mandelbrot set. It needs the bundled terminal size of 130 columns and 50 rows, and takes several seconds. |
| `hanoi.b` | An animated solution of the Towers of Hanoi. |

The second group reads input. Click the terminal screen before you type:

| Program | Input | Result |
|:--|:--|:--|
| `print_three.b` | Three characters | The same characters. |
| `print_reverse.b` | A text and <kbd>Enter</kbd> | The text in reverse order. |
| `print_string.b` | A text and <kbd>Ctrl</kbd>+<kbd>D</kbd> | The same text. |
| `rot13.b` | A text, then <kbd>Ctrl</kbd>+<kbd>D</kbd> to stop | The text with letters shifted by 13 positions. |
| `factor.b` | A positive integer and <kbd>Enter</kbd> | Its prime factors. |
| `tictactoe.b` | The number of an empty space and <kbd>Enter</kbd> | A game of tic-tac-toe against the computer. |
| `life.b` | A row letter, a column letter, and <kbd>Enter</kbd> to change a cell; only <kbd>Enter</kbd> for the next generation; `q` to quit | Conway’s Game of Life. |

The third group tests the emulator. `long.b` runs for several seconds and prints one byte, and `overflow_test.b` prints
nothing.

{: .warning}
Click **Reset** before you run a program again. Otherwise, the program finds old data on the tape, and its result can be
wrong.

## Small programs to single-step

The following programs are short enough to watch each change of `P` and of the cells in the
[status panel]({{ site.baseurl }}/brainduck/cpu#status-panel). The first one only prints, and the second one also reads.

### Print one letter

Save this as `letter-a.b`, compile it, load it into memory, and reset the computer:

```text
++++++++[>++++++++<-]>+.
```

Click **Step forward** repeatedly. The program changes the cells as follows:

1. It sets the first cell to 8.
2. Each pass of the loop adds 8 to the second cell and subtracts 1 from the first cell. After 8 passes, the second cell
   contains 64 and the first cell contains 0.
3. It adds 1 to the second cell and prints it. The terminal displays `A` (ASCII 65).

### Read and echo three characters

Save this as `echo-three.b`:

```text
,.,.,.
```

Each `,` reads one byte, and each `.` writes it. Run the program and type a character when **Waiting for input** in the
terminal window turns green. After you type `A`, `B`, and `C`, the terminal displays `ABC` and the program stops. For keys
that send other bytes, see [Type the input]({{ site.baseurl }}/brainduck/terminal#type-the-input).

## Run without windows

You can also run a program in the console. The following command runs the greeting from the installation directory:

```sh
./emuStudio -cf config/BrainDuck.toml -i examples/brainduck/hello1.b auto --no-gui
```

The console displays `Hello, World!` among the log messages. For `echo-three.b`, send the input through a pipe:

```sh
printf ABC | ./emuStudio -cf config/BrainDuck.toml -i echo-three.b auto --no-gui
```

The program prints `ABC`. For files, longer runs, and Windows, see
[Automation for BrainDuck]({{ site.baseurl }}/brainduck/automation).

## More program sources

The following collections contain brainfuck programs and explanations of how they work:

- [Daniel B. Cristofani's program collection][cristofani]{:target="_blank"}. Try `sierpinski.b` for an ASCII triangle,
  `squares.b` for square numbers, or `fib.b` for a stream of Fibonacci numbers. The collection also includes sorting,
  games, interpreters, and notes on program data layouts.
- [Get good at brainfuck][tutorial]{:target="_blank"}. Cristofani explains his programs in detail, including Fibonacci
  numbers, a random-number generator, factorials, and Conway's Game of Life. Start here to learn how the programs
  arrange and move data.
- [fabianishere/brainfuck examples][fabianishere]{:target="_blank"}. A broad collection with greetings, byte-copying
  programs, ROT13, Hanoi, and directories for mathematics, sorting, ASCII art, and interpreters.
- [The Brainfuck Archive's program directory][archive]{:target="_blank"}. Historical source files such as
  `hello_world.b`, `mandelbrot.b`, `rot13.b`, and `triangle.bf`, alongside commented listings and larger experiments.
- [pablojorge/brainfuck programs][pablojorge]{:target="_blank"}. A smaller collection with `hello.bf`, `primes.bf`,
  `sierpinski.bf`, `rot13.bf`, and interpreter examples.

The authors wrote these programs for various interpreters. Before you run one, check it against the following rules.

## Adapt external programs

BrainDuck differs from other interpreters mainly in comments, memory, and the end of input. Check these points before you
compile a program from another source:

- **File**. Save the source as a `.b` file. Keep the name of the author and the license.
- **Comments**. A comment starts with the first character that is not an instruction or whitespace, and continues to the
  end of the line. For example, `label ++++.` compiles no instructions, and `++++. label` compiles all five. Move
  instructions in front of the comment.
- **Instructions in comments**. A comment that starts with a bracket, comma, full stop, or semicolon compiles as code. Put
  `#` before it. A semicolon stops the program in BrainDuck.
- **Cell size**. A cell is one byte and wraps between 0 and 255. Programs for wider cells print wrong numbers.
- **Memory**. The program and the tape share 65,536 bytes. A program that moves left of its first cell changes its own
  instructions.
- **End of input**. After the input ends, `,` stores 0. A program that expects −1 or an unchanged cell does not stop.
- **Brackets**. The compiler does not check that each `[` has its `]`. See
  [Brackets]({{ site.baseurl }}/brainduck/compiler#brackets).
- **Screen size**. Programs that draw pictures can need more columns or rows. Change them in the
  [terminal settings]({{ site.baseurl }}/brainduck/terminal#configuration).

[bundled]: https://github.com/emustudio/emuStudio/tree/develop/plugins/compiler/brainc-brainduck/src/main/examples
[cristofani]: https://brainfuck.org/
[tutorial]: https://brainfuck.org/ggab.html
[fabianishere]: https://github.com/fabianishere/brainfuck/tree/master/examples
[archive]: https://esoteric.sange.fi/brainfuck/bf-source/prog/
[pablojorge]: https://github.com/pablojorge/brainfuck/tree/master/programs
