---
layout: default
title: Terminal "vt100-terminal"
nav_order: 6
parent: BrainDuck
permalink: /brainduck/terminal
---

{% include analytics.html category="BrainDuck" %}

# Terminal `vt100-terminal`

The VT100 terminal provides keyboard input and screen output for BrainDuck and MITS Altair8800. It supports ANSI escape
sequences and can read input and write output through host files in headless mode.

DEC introduced the VT100 terminal in 1978. Its cursor movement, screen controls and other functions use ASCII control
sequences, many of which are also supported by modern terminals.

![VT100-terminal]({{ site.baseurl }}/assets/brainduck/DEC_VT100_terminal.jpg)
(Author: Jason Scott – Flickr: IMG_9976, CC BY 2.0, [available here][vt100-image]{:target="_blank"})

VT100-terminal plugin for emuStudio implements a substantial portion of the VT100/ANSI escape-sequence set, following the
[DEC ANSI parser model][dec-parser]{:target="_blank"}. Supported features include:

- Full VT100/ANSI state-machine parser for escape sequences
- 16-color ANSI palette (8 standard + 8 bright colors) for foreground and background
- Text attributes: bold, dim/faint, italic, underline, blink, inverse, hidden, strikethrough
- Cursor movement (up, down, forward, backward, absolute positioning)
- Erase operations (display, line, character)
- Insert/delete operations (lines and characters)
- Save/restore cursor position (including graphic rendition)
- Scroll up/down with configurable scrolling region (DECSTBM)
- Configurable display size (columns × rows)
- Keyboard input; binary codes can be entered with special dialog
- Automation support (file-based I/O for headless mode)

## Connect to an Altair8800

Connect `vt100-terminal` to the [88-SIO serial board]({{ site.baseurl }}/altair8800/88-sio). In a computer configuration
that uses an ADM-3A, replace `adm3A-terminal` with `vt100-terminal` and connect it to `88-sio`.

![Abstract schema of MITS Altair8800 with a VT100 terminal connected to 88-SIO]({{ site.baseurl }}/assets/altair8800/altair-vt100-schema.png)

## Original manual

[Digital Equipment Corporation VT100 User Guide (EK-VT100-UG-001, August 1978, PDF)][manual]{:target="_blank"}
describes keyboard operation, setup, and host control sequences. Chapter 3 contains the programmer's reference.
The tables below describe the sequences and extensions supported by the emuStudio plugin.

## Open the display

On the **Emulator** tab, double-click `vt100-terminal` in the device list.

![VT100-terminal window]({{ site.baseurl }}/assets/brainduck/vt100-terminal.png){: style="max-width: 900px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Terminal display**. Read the emulated computer’s output and type input when the computer requests it. |
| <span class="circle">2</span> | **Input indicator**. A red indicator means the emulated computer is waiting for input. |
| <span class="circle">3</span> | **ASCII input**. Enter space-separated byte values instead of typing characters. |

Each `.` (dot) instruction sends a byte from the BrainDuck CPU to the terminal for display.

Input cannot be entered anytime. In brainfuck, the input is requested through `,` instruction. Only when CPU
encounters `,` (comma) instruction, the user is asked to enter input. This situation is marked with a red icon in the
bottom-left corner:

![Input is enabled in VT100-terminal window]({{ site.baseurl }}/assets/brainduck/vt100-terminal-input.png){: style="max-width: 900px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Terminal display**. Read the emulated computer’s output and type input when the computer requests it. |
| <span class="circle">2</span> | **Input indicator**. A red indicator means the emulated computer is waiting for input. |
| <span class="circle">3</span> | **ASCII input**. Enter space-separated byte values instead of typing characters. |

Next to the icon, there is a blue "ASC" button. This button can be used for entering binary values as input. A special
little dialog will appear asking the user to enter space-separated numbers, representing ASCII codes of the input.

While its window is visible, the display repaints at approximately 60 Hz with double-buffering to avoid flicker.
A block cursor tracks the current write position.

## Display

The plugin defaults to **80 columns × 24 rows**; the bundled BrainDuck configuration sets **130 × 50**. Both dimensions
are configurable in settings. The display manages a character buffer
(video memory) and a parallel attribute buffer of the same size. Each cell carries its own video attribute
(foreground color, background color, and style flags).

The display supports scrolling — it rolls up when the cursor moves past the bottom row, and rolls down on reverse index
at the top row.

## Control codes

The following table shows C0 control codes handled by the terminal:

|---
| Code | ASCII mnemonic | Function
|-|-|-
| `0x05` | `ENQ` | Sends answerback message
| `0x07` | `BEL` | Bell (no audible beep yet)
| `0x08` | `BS`  | Backspace — moves cursor one position to the left
| `0x09` | `HT`  | Horizontal tabulation — moves cursor forward by 4 positions
| `0x0A` | `LF`  | Line feed — moves cursor down one row and performs carriage return
| `0x0B` | `VT`  | Vertical tabulation — same as line feed
| `0x0C` | `FF`  | Form feed — same as line feed
| `0x0D` | `CR`  | Carriage return — moves cursor to the beginning of current line
| `0x0E` | `SO`  | Shift out (Lock shift G1) — recognized but no action
| `0x0F` | `SI`  | Shift in (Lock shift G0) — recognized but no action
| `0x11` | `DC1` | Device control 1 (XON) — recognized but no action
| `0x13` | `DC3` | Device control 3 (XOFF) — recognized but no action
| `0x18` | `CAN` | Cancel — aborts current escape sequence
| `0x1A` | `SUB` | Substitute — aborts current escape sequence, displays `¿`
| `0x1B` | `ESC` | Escape — begins an escape sequence
|---

### C1 control codes (8-bit)

|---
| Code | Name | Function
|-|-|-
| `0x84` | IND  | Index — moves cursor down, scrolls if at bottom
| `0x85` | NEL  | Next line — moves cursor down (scrolls if needed) and performs carriage return
| `0x88` | HTS  | Horizontal tab set
| `0x8D` | RI   | Reverse index — moves cursor up, scrolls down if at top
| `0x8E` | SS2  | Single shift 2 — recognized; character-set switching is not implemented
| `0x8F` | SS3  | Single shift 3 — recognized; character-set switching is not implemented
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
| `1`  | Bold (also maps standard foreground color to its bright variant) | `22`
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

The terminal supports extended color selection using the `38;5;n` (foreground) and `48;5;n` (background) sequences,
where `n` is a color index. Only the first 16 color indices (0–15) are supported, mapping to the standard and bright
ANSI colors listed above. Color indices 16–255 are silently ignored. Truecolor sequences (`38;2;r;g;b` and
`48;2;r;g;b`) are parsed but not rendered.

### Color palette

The following 16 colors are available:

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

## Altair8800 programming examples

When using the VT100 terminal with Altair8800, ANSI escape sequences are sent as raw bytes through the 88-SIO data
port (default `0x11`). An escape sequence typically starts with the ESC character (ASCII `0x1B`, decimal `27`), followed
by `[` (ASCII `0x5B`, decimal `91`), then parameters and a final command character.

The following examples are written in the `as-8080` assembler.

### Utility: print procedure

Each example includes this procedure for printing a null-terminated string.

{:.code-example}
```
; Procedure for printing text to terminal.
; Input: pair HL must contain the address of the ASCIIZ string
print:
    mov a, m  ; load character from HL
    inx h     ; increment HL
    cpi 0     ; is the character = 0?
    rz        ; yes; return
    out 11h   ; otherwise; send to terminal via 88-SIO
    jmp print ; and repeat
```

### Example 1: Red text

This example prints "Hello!" in red on the default (black) background, and resets attributes afterwards.

{:.code-example}
```
    lxi sp, 0FF00h ; stack in writable memory
    lxi h, red_hello
    call print
    hlt

; ESC[31m sets red foreground, ESC[0m resets all attributes
red_hello: db 27,'[31m','Hello!',27,'[0m',0

print:
    mov a, m
    inx h
    cpi 0
    rz
    out 11h
    jmp print
```

### Example 2: Green text on white background

{:.code-example}
```
    lxi sp, 0FF00h ; stack in writable memory
    lxi h, green_msg
    call print
    hlt

; ESC[32;47m = green foreground + white background
green_msg: db 27,'[32;47m','Green on white',27,'[0m',0

print:
    mov a, m
    inx h
    cpi 0
    rz
    out 11h
    jmp print
```

### Example 3: Bold and underlined text

{:.code-example}
```
    lxi sp, 0FF00h ; stack in writable memory
    lxi h, bold_msg
    call print
    hlt

; ESC[1;4m = bold + underline
bold_msg: db 27,'[1;4m','Bold & Underlined',27,'[0m',0

print:
    mov a, m
    inx h
    cpi 0
    rz
    out 11h
    jmp print
```

### Example 4: Multiple colors in one program

This example shows several colored lines, each with a different color, and resets after each line.

{:.code-example}
```
    lxi sp, 0FF00h ; stack in writable memory
    lxi h, line1
    call print
    lxi h, line2
    call print
    lxi h, line3
    call print
    lxi h, line4
    call print
    lxi h, line5
    call print
    lxi h, reset
    call print
    hlt

; Red text
line1: db 27,'[31m','Red line',10,13,0
; Green text
line2: db 27,'[32m','Green line',10,13,0
; Yellow bold text
line3: db 27,'[1;33m','Yellow bold line',27,'[0m',10,13,0
; Blue on cyan background
line4: db 27,'[34;46m','Blue on cyan',27,'[0m',10,13,0
; Bright magenta, italic
line5: db 27,'[3;95m','Bright magenta italic',27,'[0m',10,13,0
; Reset all attributes
reset: db 27,'[0m',0

print:
    mov a, m
    inx h
    cpi 0
    rz
    out 11h
    jmp print
```

### Example 5: Clear screen and position cursor

This example clears the screen, positions the cursor at row 10, column 20, and prints a message in bright cyan.

{:.code-example}
```
    lxi sp, 0FF00h ; stack in writable memory
    lxi h, cls
    call print
    lxi h, pos_msg
    call print
    hlt

; ESC[2J = clear entire screen
; ESC[H  = move cursor to home (top-left)
cls: db 27,'[2J',27,'[H',0

; ESC[10;20H = move cursor to row 10, column 20
; ESC[96m    = bright cyan foreground
pos_msg: db 27,'[10;20H',27,'[96m','Hello from row 10, col 20!',27,'[0m',0

print:
    mov a, m
    inx h
    cpi 0
    rz
    out 11h
    jmp print
```

### Example 6: Inverse video and strikethrough

{:.code-example}
```
    lxi sp, 0FF00h ; stack in writable memory
    lxi h, inverse_msg
    call print
    lxi h, newline
    call print
    lxi h, strike_msg
    call print
    hlt

; ESC[7m = inverse (swaps foreground and background)
inverse_msg: db 27,'[7m','Inverse video',27,'[0m',0
newline: db 10,13,0
; ESC[9m = strikethrough
strike_msg: db 27,'[9m','Strikethrough text',27,'[0m',0

print:
    mov a, m
    inx h
    cpi 0
    rz
    out 11h
    jmp print
```

## Keyboard

The terminal captures key events from the terminal window and sends ASCII bytes to the connected CPU or device.
Keys with character codes above `0xFF` are ignored.

When the CPU is waiting for input, a red status icon appears in the bottom-left corner of the terminal window. An "ASC"
button next to it allows entering raw ASCII codes via a dialog — useful for sending control characters or binary values
that are not easily typed on the host keyboard.

## VT100-terminal Settings

Select `vt100-terminal` in the device list and click **Show settings…**.

![VT100-terminal settings]({{ site.baseurl }}/assets/brainduck/vt100-terminal-settings.png){: style="max-width: 394px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Columns**. Set the number of character columns. |
| <span class="circle">2</span> | **Default columns**. Restore the standard width. |
| <span class="circle">3</span> | **Rows**. Set the number of character rows. |
| <span class="circle">4</span> | **Default rows**. Restore the standard height. |
| <span class="circle">5</span> | **Input file**. Supply input for headless automation. |
| <span class="circle">6</span> | **Browse input**. Choose the input file. |
| <span class="circle">7</span> | **Output file**. Save output during headless automation. |
| <span class="circle">8</span> | **Browse output**. Choose the output file. |
| <span class="circle">9</span> | **Input delay**. Set the delay between bytes read from the input file. |
| <span class="circle">10</span> | **Save**. Apply and save the terminal settings. |

## Automation / headless mode

Terminal behaves differently when emuStudio is run in automatic "No GUI" mode. At that moment, input is redirected
to be read from a file (instead of keyboard), and output is redirected to be written to a file. File names are
configurable in the settings. Input and output file names are not allowed to point to the same file.

## Known limitations

- DCS, OSC, SOS, PM, and APC string payloads are parsed or discarded but have no effect.
- Bell (`BEL`) does not produce audible sound.
- Truecolor and 256-color palette indices above 15 are not supported.
- Shift Out / Shift In do not switch character sets.

## Configuration file

Set these keys in the existing `[DEVICE.settings]` table for `vt100-terminal` in the computer's TOML file.
Relative file paths resolve against emuStudio's working directory. Reopen the computer to apply edits made to the file.

|---
|Name | Default value | Valid values | Description
|-|-|-|-
|`inputFileName`       | `vt100-terminal.in`  | Path to readable file | File for reading input (when redirected)
|`outputFileName`      | `vt100-terminal.out` | Path to writable file | File created or truncated for writing output (when redirected)
|`inputReadDelayMillis`| 0                    | >= 0 | How long the terminal should wait until it reads next input character from the file (in milliseconds)
|`columns`             | 80                   | > 0  | Number of terminal columns 
|`rows`                | 24                   | > 0  | Number of terminal rows
|---

[vt100-image]: https://commons.wikimedia.org/w/index.php?curid=29457452
[dec-parser]: https://vt100.net/emu/dec_ansi_parser
[manual]: https://bitsavers.org/pdf/dec/terminal/vt100/EK-VT100-UG-001_VT100_User_Guide_Aug78.pdf
