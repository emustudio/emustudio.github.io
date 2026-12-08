---
layout: default
title: Device "vt100-terminal"
nav_order: 16
parent: MITS Altair8800
permalink: /altair8800/vt100-terminal
---

{% include analytics.html category="Altair8800" %}

# VT100 Terminal for Altair8800

The `vt100-terminal` device emulates the DEC VT100, a video terminal introduced by Digital Equipment Corporation
in 1978. It was one of the first terminals to support ANSI escape codes, and it became so widespread that its
control sequences turned into a de facto standard. Modern terminal emulators, such as xterm, still build on them.

Compared with the [ADM-3A]({{ site.baseurl }}/altair8800/adm3a-terminal), the VT100 offers:

- **Colors** - ANSI foreground and background colors.
- **Text attributes** - bold, italic, underline, inverse video, and more.
- **Screen control** - richer cursor movement and screen-clearing sequences.

Choose the VT100 for software that uses ANSI escape codes, such as some CP/M programs or your own applications.
Choose the ADM-3A for software written for that terminal.

{: .note }
The original VT100 had no color support. emuStudio adds colors and some newer attributes, such as italic and
strikethrough, from later ANSI-compatible terminals.

For the full reference of supported control codes, escape sequences, SGR attributes, and the color palette, see the
[VT100 terminal guide]({{ site.baseurl }}/brainduck/terminal).

![VT100-terminal]({{ site.baseurl }}/assets/brainduck/DEC_VT100_terminal.jpg)

[Original photograph and license](https://commons.wikimedia.org/wiki/File:DEC_VT100_terminal.jpg).

## Original manuals

- [DEC VT100 user and technical documentation](https://vt100.net/)

## VT100 Window

On the **Emulator** tab, double-click `vt100-terminal` in the device list.

![VT100-terminal window]({{ site.baseurl }}/assets/brainduck/vt100-terminal.png){: style="max-width: 900px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Terminal display**. Read the virtual computer’s output and type input when prompted. |
| <span class="circle">2</span> | **Input indicator**. A red indicator means the virtual computer is waiting for input. |
| <span class="circle">3</span> | **ASCII input**. Enter space-separated byte values instead of typing characters. |

Each `.` (dot) instruction sends a byte from the BrainDuck CPU to the terminal for display.

Input cannot be entered anytime. In brainfuck, the input is requested through `,` instruction. Only when CPU
encounters `,` (comma) instruction, the user is asked to enter input. This situation is marked with a red icon in the
bottom-left corner:

![Input is enabled in VT100-terminal window]({{ site.baseurl }}/assets/brainduck/vt100-terminal-input.png){: style="max-width: 900px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Terminal display**. Read the virtual computer’s output and type input when prompted. |
| <span class="circle">2</span> | **Input indicator**. A red indicator means the virtual computer is waiting for input. |
| <span class="circle">3</span> | **ASCII input**. Enter space-separated byte values instead of typing characters. |

Next to the icon, there is a blue "ASC" button. This button can be used for entering binary values as input. A special
little dialog will appear asking the user to enter space-separated numbers, representing ASCII codes of the input.

While its window is visible, the display repaints at approximately 60 Hz with double-buffering to avoid flicker.
A block cursor tracks the current write position.

## Connect to an Altair8800

Connect `vt100-terminal` to the [88-SIO serial board]({{ site.baseurl }}/altair8800/88-sio). In a computer configuration
that uses an ADM-3A, replace `adm3A-terminal` with `vt100-terminal` and connect it to `88-sio`.

![Computer schema of MITS Altair8800 with a VT100 terminal connected to 88-SIO]({{ site.baseurl }}/assets/altair8800/altair-vt100-schema.png?capture=2){:style="max-width:471px; width:100%"}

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

## Configuration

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

| Setting | Default | Description |
| --- | --- | --- |
| `columns` | `80` | Columns. Type is integer. |
| `inputFileName` | `"vt100-terminal.in"` | Input file. Type is string. |
| `inputReadDelayMillis` | `0` | Input delay (ms). Type is integer. |
| `outputFileName` | `"vt100-terminal.out"` | Output file. Type is string. |
| `rows` | `24` | Rows. Type is integer. |
| `windowTitle` | `""` | Window title. Type is string. |
