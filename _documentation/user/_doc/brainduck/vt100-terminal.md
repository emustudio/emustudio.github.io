---
layout: default
title: Device "vt100-terminal"
nav_order: 6
parent: BrainDuck
permalink: /brainduck/terminal
---

{% include analytics.html category="BrainDuck" %}

# Device `vt100-terminal` {#terminal-vt100-terminal}

Use the VT100 terminal to read the output of a brainfuck program and to type its input. Programs can also send control
sequences to change colors, move the cursor, and clear the screen.

This page first shows the window and the keyboard. It then lists the control codes and sequences that a program can send,
and describes the settings. DEC introduced the original VT100 in 1978, and modern terminals still use many of its sequences.

![VT100-terminal]({{ site.baseurl }}/assets/brainduck/DEC_VT100_terminal.jpg)
(Author: Jason Scott – Flickr: IMG_9976, CC BY 2.0, [available here][vt100-image]{:target="_blank"})

The plugin implements a large part of the VT100 and ANSI control sequences, following the
[DEC ANSI parser model][dec-parser]{:target="_blank"}:

- Cursor movement and absolute positioning
- Erasing, inserting, and deleting of characters and lines
- Scrolling, with a configurable scrolling region
- Text styles: bold, dim, italic, underline, blink, inverse, hidden, and strikethrough
- 256 foreground and background colors
- Configurable number of columns and rows
- Input and output through the console or files in [automation]({{ site.baseurl }}/brainduck/automation)

<span id="original-manual"></span>

## Original manuals

- [Digital Equipment Corporation VT100 User Guide (EK-VT100-UG-001, August 1978, PDF)][manual]{:target="_blank"}

<span id="open-the-display"></span>

## VT100 Window

To open the window, select **VT100 terminal** in **Peripheral devices** on the **Emulator** tab and click **Show
device...**. The following image shows the bundled tic-tac-toe game, which waits for your move.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 1068px">
  <img src="{{ site.baseurl }}/assets/brainduck/vt100-terminal-input.png" alt="VT100 terminal window with a tic-tac-toe board, the cursor behind the prompt, and the green lamp Waiting for input">
  <span class="circle" style="left: 50%; top: 40%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 12.8%; top: 94.81%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 97.53%; top: 94.49%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Screen**. Read the output of the program. Click here before you type. The block is the cursor, where the next character appears. |
| <span class="circle">2</span> | **Waiting for input**. The lamp is green while the program waits for a key, and dark otherwise. |
| <span class="circle">3</span> | **Clear screen**. Clears the screen. The waiting input and the output file do not change. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **VT100 terminal** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>F12</kbd> returns to the main screen. <kbd>Down</kbd> or
<kbd>Shift</kbd>+<kbd>Tab</kbd> moves from the screen to the buttons below it. On a button, <kbd>Esc</kbd> closes the
window.

The window needs a terminal of at least 133 × 54 characters, because the bundled computer has a screen of 130 columns
and 50 rows. For a smaller terminal, [change the size of the screen](#configuration-file), as in the following image.

<figure class="guide-screenshot" style="--screenshot-width: 759px">
  <img src="{{ site.baseurl }}/assets/brainduck/vt100-terminal-input-terminal.png" alt="VT100 window in the terminal version with a tic-tac-toe board, the prompt, and the lit lamp Waiting for input">
  <span class="circle" style="left: 7%; top: 20.4%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 26%; top: 88.4%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 48.8%; top: 88.4%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 67.2%; top: 86.7%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 81.4%; top: 86.7%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Screen**. Read the output of the program and type. |
| <span class="circle">2</span> | **Waiting for input**. The lamp `●` is lit while the program waits for a key. |
| <span class="circle">3</span> | **ASCII codes**. Send characters by their codes. Separate the codes with spaces, for example `27 0x5B`. |
| <span class="circle">4</span> | **End input**. Tell the program that no more input comes. The input stays ended until reset. |
| <span class="circle">5</span> | **Clear screen**. Erase the screen. The program and the output file do not change. |

</div>
</div>

When you **Reset** the computer, the terminal clears the screen and discards the keys that the program has not read.

<span id="keyboard"></span>

## Type the input

A program reads one byte with each `,` instruction. To supply it:

1. Run the program and wait until **Waiting for input** turns green.
2. Click the screen and type a character. The program continues.
3. If the program reads a whole line, press <kbd>Enter</kbd> at its end.
4. If the program reads until the end of input, press <kbd>Ctrl</kbd>+<kbd>D</kbd>. From now on, each `,` stores 0. To type
   again, reset the computer.

You can also type ahead: the terminal keeps the keys until the program reads them.

{: .note}
The terminal does not show the keys you type. A character appears only if the program prints it.

The following table lists the keys that send control codes:

| Key | Byte |
| --- | --- |
| <kbd>Enter</kbd> | `0Ah` (line feed), or `0Dh` (carriage return) if you change the [setting](#configuration) `enter_key` |
| <kbd>Backspace</kbd> | `08h` |
| <kbd>Tab</kbd> | `09h` |
| <kbd>Esc</kbd> | `1Bh` |
| <kbd>Delete</kbd> | `7Fh` |
| <kbd>Ctrl</kbd>+<kbd>A</kbd> … <kbd>Ctrl</kbd>+<kbd>Z</kbd> | `01h` … `1Ah`, except <kbd>Ctrl</kbd>+<kbd>D</kbd>, which ends the input |
| <kbd>Ctrl</kbd>+<kbd>Space</kbd> | `00h` |

The terminal ignores characters with a code above `FFh`. To send arbitrary bytes, read them from an
[input file](#configuration).

## Display

The bundled BrainDuck computer has a screen of 130 columns and 50 rows. You can change the size in the
[settings](#configuration).

The terminal displays characters with codes `20h`–`7Eh`. After the last column, the next character continues on the next
row. When the cursor moves below the last row, the screen scrolls up.

## Control codes

A program controls the terminal with single-byte codes and with longer sequences. This section lists the single-byte codes;
the next two sections describe the sequences.

### C0 control codes

|---
| Code | ASCII mnemonic | Function
|-|-|-
| `0x08` | `BS`  | Backspace: moves the cursor one column to the left
| `0x09` | `HT`  | Horizontal tab: moves the cursor to the next tab stop. Initially, there is a stop every 8 columns.
| `0x0A` | `LF`  | Line feed: moves the cursor to the first column of the next row
| `0x0B` | `VT`  | Vertical tab: same as line feed
| `0x0C` | `FF`  | Form feed: same as line feed
| `0x0D` | `CR`  | Carriage return: moves the cursor to the first column
| `0x18` | `CAN` | Cancel: ends the current sequence without executing it
| `0x1A` | `SUB` | Substitute: ends the current sequence and displays `¿`
| `0x1B` | `ESC` | Escape: starts an escape sequence
|---

The terminal ignores the other codes below `0x20`, including the bell (`BEL`).

### C1 control codes (8-bit)

|---
| Code | Name | Function
|-|-|-
| `0x84` | IND  | Index — moves cursor down, scrolls if at bottom
| `0x85` | NEL  | Next line — moves cursor down (scrolls if needed) and performs carriage return
| `0x88` | HTS  | Horizontal tab set — sets a tab stop at the cursor column
| `0x8D` | RI   | Reverse index — moves cursor up, scrolls down if at top
| `0x90` | DCS  | Begins a device control string; the payload is parsed but has no effect
| `0x98` | SOS  | Begins a start-of-string payload, which is ignored
| `0x9B` | CSI  | Begins a control sequence (equivalent to `ESC [`)
| `0x9C` | ST   | Terminates a DCS, OSC, SOS, PM, or APC string
| `0x9D` | OSC  | Begins an operating-system command; the payload is parsed but has no effect
| `0x9E` | PM   | Begins a privacy-message payload, which is ignored
| `0x9F` | APC  | Begins an application-program-command payload, which is ignored
|---

## Escape sequences

The following escape sequences are recognized (triggered by `ESC` followed by a character):

|---
| Sequence | Name | Function
|-|-|-
| `ESC D` | IND (Index) | Moves cursor down one row; scrolls display up if at bottom row
| `ESC M` | RI (Reverse Index) | Moves cursor up one row; scrolls display down if at top row
| `ESC E` | NEL (Next Line) | Moves cursor down (scrolls if needed) and performs carriage return
| `ESC H` | HTS (Horizontal Tab Set) | Sets a tab stop at the cursor column
| `ESC 7` | DECSC (Save Cursor) | Saves current cursor position and graphic rendition
| `ESC 8` | DECRC (Restore Cursor) | Restores previously saved cursor position and graphic rendition
|---

## CSI (Control Sequence Introducer) sequences

CSI sequences are introduced by `ESC [` (or the 8-bit code `0x9B`), followed by optional parameters separated by
semicolons, and a final character that identifies the function.

### Cursor movement

|---
| Sequence | Name | Function
|-|-|-
| `CSI n A` | CUU (Cursor Up) | Moves cursor up by `n` rows (default 1)
| `CSI n B` | CUD (Cursor Down) | Moves cursor down by `n` rows (default 1)
| `CSI n C` | CUF (Cursor Forward) | Moves cursor forward by `n` columns (default 1)
| `CSI n D` | CUB (Cursor Backward) | Moves cursor backward by `n` columns (default 1)
| `CSI row ; col H` | CUP (Cursor Position) | Moves cursor to row and column (default 1;1 = top-left)
| `CSI row ; col f` | HVP (Horizontal and Vertical Position) | Same as CUP
|---

CUP and HVP count rows and columns from 1. An omitted or zero row or column defaults to 1.

### Tab stops

|---
| Sequence | Name | Function
|-|-|-
| `CSI 0 g` | TBC (Tab Clear) | Clears the tab stop at the cursor column
| `CSI 3 g` | TBC | Clears all tab stops
|---

To set a tab stop, use `ESC H`.

### Erase operations

|---
| Sequence | Name | Function
|-|-|-
| `CSI 0 J` | ED (Erase in Display) | Erase from cursor to end of screen
| `CSI 1 J` | ED | Erase from beginning of screen to cursor
| `CSI 2 J` | ED | Erase entire screen
| `CSI 0 K` | EL (Erase in Line) | Erase from cursor to end of line
| `CSI 1 K` | EL | Erase from beginning of line to cursor
| `CSI 2 K` | EL | Erase entire line
| `CSI n X` | ECH (Erase Character) | Erase `n` characters from cursor position (default 1)
|---

### Insert and delete operations

|---
| Sequence | Name | Function
|-|-|-
| `CSI n L` | IL (Insert Line) | Inserts `n` blank lines at cursor row (default 1); lines below shift down
| `CSI n M` | DL (Delete Line) | Deletes `n` lines at cursor row (default 1); lines below shift up
| `CSI n @` | ICH (Insert Character) | Inserts `n` blank characters at cursor position (default 1); characters to the right shift
| `CSI n P` | DCH (Delete Character) | Deletes `n` characters at cursor position (default 1); characters to the right shift left
|---

IL and DL work inside the [scrolling region](#scrolling-region). They do nothing when the cursor is outside it.

### Scrolling region

|---
| Sequence | Name | Function
|-|-|-
| `CSI Pt ; Pb r` | DECSTBM (Set Top and Bottom Margins) | Sets the scrolling region from row `Pt` (top, default 1) to row `Pb` (bottom, default last row). Rows are 1-based. Cursor moves to home position after this command. Scroll, insert/delete line, and line-feed operations are confined to the scrolling region.
|---

### Select Graphic Rendition (SGR)

SGR sequences set text attributes and colors. Introduced by `CSI` followed by one or more parameters separated by
semicolons, and terminated by `m`. Multiple parameters can be combined in a single sequence, for example
`CSI 1;31;42 m` sets bold, red foreground, and green background.

#### Text attributes

|---
| Code | Function | Reset code
|-|-|-
| `0`  | Reset all attributes to default | —
| `1`  | Bold (also changes a standard foreground color to its bright variant) | `22`
| `2`  | Dim / faint (halves the foreground color intensity) | `22`
| `3`  | Italic | `23`
| `4`  | Underline | `24`
| `5`  | Blink (slow) | `25`
| `6`  | Blink (rapid) — treated same as slow | `25`
| `7`  | Inverse / reverse video (swaps foreground and background) | `27`
| `8`  | Hidden / invisible | `28`
| `9`  | Strikethrough | `29`
|---

#### Foreground colors

|---
| Code | Color | Bright variant code | Bright color
|-|-|-|-
| `30` | Black   | `90`  | Dark gray
| `31` | Red     | `91`  | Bright red
| `32` | Green   | `92`  | Bright green
| `33` | Yellow  | `93`  | Bright yellow
| `34` | Blue    | `94`  | Bright blue
| `35` | Magenta | `95`  | Bright magenta
| `36` | Cyan    | `96`  | Bright cyan
| `37` | White (light gray) | `97` | Bright white
| `39` | Default foreground | — | —
|---

#### Background colors

|---
| Code | Color | Bright variant code | Bright color
|-|-|-|-
| `40` | Black   | `100` | Dark gray
| `41` | Red     | `101` | Bright red
| `42` | Green   | `102` | Bright green
| `43` | Yellow  | `103` | Bright yellow
| `44` | Blue    | `104` | Bright blue
| `45` | Magenta | `105` | Bright magenta
| `46` | Cyan    | `106` | Bright cyan
| `47` | White (light gray) | `107` | Bright white
| `49` | Default background | — | —
|---

#### Extended colors

Use `38;5;n` for the foreground and `48;5;n` for the background, with `n` from 0 to 255. You can set both in one
sequence. For example, `CSI 38;5;123;48;5;201 m` selects foreground 123 and background 201.

### Color palette

Indices 0–15 are the standard and bright ANSI colors below. Indices 16–231 form the xterm color cube, and
indices 232–255 form its grayscale ramp.

|---
| Index | Name | RGB
|-|-|-
| 0  | Black        | (0, 0, 0)
| 1  | Red          | (170, 0, 0)
| 2  | Green        | (0, 170, 0)
| 3  | Yellow       | (170, 170, 0)
| 4  | Blue         | (0, 0, 170)
| 5  | Magenta      | (170, 0, 170)
| 6  | Cyan         | (0, 170, 170)
| 7  | White        | (170, 170, 170)
| 8  | Bright black (dark gray) | (85, 85, 85)
| 9  | Bright red   | (255, 85, 85)
| 10 | Bright green | (85, 255, 85)
| 11 | Bright yellow | (255, 255, 85)
| 12 | Bright blue  | (85, 85, 255)
| 13 | Bright magenta | (255, 85, 255)
| 14 | Bright cyan  | (85, 255, 255)
| 15 | Bright white | (255, 255, 255)
|---

## Brainfuck examples

Save each block as a separate `.b` file, then [compile and run it]({{ site.baseurl }}/brainduck/examples#run-a-bundled-example)
with the VT100 window open. Each `.` sends one byte to the terminal. The byte values 27 and 91 send `ESC` and `[`,
which begin the control sequences in these examples.

### Print in red

```text
+++++++++[>+++>++++++++++>+++++>++++++++++++>++++++++<<<<<-]
>.>+.>++++++.--.>+.
>.+.
<<<<.>.>-.>.
```

The program sends `ESC[31m`, prints `HI` in red, then sends `ESC[0m` to restore the default text style.

### Clear the screen and position the cursor

```text
+++++++++[>+++>++++++++++>+++++>++++++++>++++++>++++++++++<<<<<<-]
>.>+.>+++++.>++.
<<<.>.>+.>>+++++.<<++.>--.
>>--.
```

The program sends `ESC[2J` to clear the display and `ESC[3;5H` to move the cursor to row 3, column 5. It then prints `X`.

## Known limitations

The terminal differs from a real VT100 and from modern terminals in these points:

- The bell (`BEL`) makes no sound.
- Requests for 24-bit colors (`38;2;r;g;b` and `48;2;r;g;b`) do not change the color.
- There is one character set. Codes that switch sets (`SO`, `SI`, `SS2`, `SS3`) have no effect.
- The content of DCS, OSC, SOS, PM, and APC strings is ignored.

## Configuration

To change the size of the screen or to use files for input and output, choose **Emulation → Settings...** and select
**VT100 terminal**. The changes take effect when you open the computer next time.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 645px">
  <img src="{{ site.baseurl }}/assets/brainduck/vt100-terminal-settings.png" alt="Settings dialog with VT100 terminal selected, showing the input file, the output file, 130 columns, and 50 rows">
  <span class="circle" style="left: 22.82%; top: 18.81%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 36.77%; top: 18.62%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 38.24%; top: 28.31%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 37.31%; top: 37.43%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 34.29%; top: 43.67%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 88.17%; top: 96.09%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **VT100 terminal** under **Devices**. |
| <span class="circle">2</span> | **Input file**. Read the input from a file instead of the keyboard. Keep `-` to use the keyboard. |
| <span class="circle">3</span> | **Output file**. Save a copy of the output to a file. Keep `-` to use only the screen. |
| <span class="circle">4</span> | **Columns**. Set the number of characters in a row. |
| <span class="circle">5</span> | **Rows**. Set the number of rows. |
| <span class="circle">6</span> | **Save**. Save the settings to the computer configuration file. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#change-settings-in-a-terminal), choose
**Settings** on the main screen and select **VT100 terminal** in the list.

<figure class="guide-screenshot" style="--screenshot-width: 894px">
  <img src="{{ site.baseurl }}/assets/brainduck/vt100-terminal-settings-terminal.png" alt="Settings dialog in the terminal version with VT100 terminal selected and its settings on the right side">
  <span class="circle" style="left: 17.21%; top: 17.93%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 25.34%; top: 24.29%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 25.34%; top: 34.72%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 25.34%; top: 44.91%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 25.34%; top: 52.55%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 81.71%; top: 88.2%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **VT100 terminal** under **Devices**. |
| <span class="circle">2</span> | **Input file**. Read the input from a file instead of the keyboard. Keep `-` to use the keyboard. |
| <span class="circle">3</span> | **Output file**. Save a copy of the output to a file. Keep `-` to use only the screen. |
| <span class="circle">4</span> | **Columns**. Set the number of characters in a row. |
| <span class="circle">5</span> | **Rows**. Set the number of rows. |
| <span class="circle">6</span> | **Save**. Save the settings to the computer configuration file. |

</div>
</div>

Each reset starts the input file from its beginning and empties the output file.

### Configuration file

You can also edit the `[DEVICE.settings]` table of `vt100-terminal` in the computer configuration file:

|---
|Name | Type | Default value | Valid values | Description
|-|:-----|-|-|-
|`input_file`  | `string` | `"-"` | `"-"`, `""` or a path to a file | Source of the input. `"-"` means the console in automation, otherwise the keyboard. `""` means no input in automation, so a program which reads it waits.
|`output_file` | `string` | `"-"` | `"-"`, `""` or a path to a file | Copy of the output. `"-"` means the console in automation, otherwise only the screen. `""` means no output in automation.
|`columns`     | `integer` | 80    | > 0 | Number of columns. The bundled BrainDuck computer sets 130.
|`rows`        | `integer` | 24    | > 0 | Number of rows. The bundled BrainDuck computer sets 50.
|`enter_key`   | `string` | `"LF"` | `"LF"`, `"CR"` | Character that the <kbd>Enter</kbd> key sends. Brainfuck programs expect LF. A real VT100 sends CR.
|`window_title` | `string` | (empty) | Any text | Title of the window. If it is empty, the window has the name of the plugin.
|---

Relative paths start in the directory where you run emuStudio. If the input file cannot be read, the input is empty and the
log contains an error.

For example, the following settings read the input from a file and use a smaller screen:

```toml
[DEVICE.settings]
input_file = "input.txt"
output_file = "-"
columns = 80
rows = 24
```

{: .note}
emuStudio 0.52 renamed some settings. See
[Renamed and removed settings]({{ site.baseurl }}/application/configuration-file#renamed-and-removed-settings) before you
use your own computer configuration file from an older version.

[vt100-image]: https://commons.wikimedia.org/w/index.php?curid=29457452
[dec-parser]: https://vt100.net/emu/dec_ansi_parser
[manual]: https://bitsavers.org/pdf/dec/terminal/vt100/EK-VT100-UG-001_VT100_User_Guide_Aug78.pdf
