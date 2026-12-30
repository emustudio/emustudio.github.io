---
layout: default
title: Device "vt100-terminal"
nav_order: 16
parent: MITS Altair8800
permalink: /altair8800/vt100-terminal
---

{% include analytics.html category="Altair8800" %}

# VT100 Terminal for Altair8800

The `vt100-terminal` plugin emulates the DEC VT100, a video terminal that Digital Equipment Corporation introduced in 1978.
This page describes the device window, connection to the Altair, programming examples, and the settings.

The VT100 was one of the first terminals with ANSI escape codes. It became so popular that its codes are now a standard:
terminal programs such as xterm still use them.

Compared with the [ADM-3A]({{ site.baseurl }}/altair8800/adm3a-terminal), the VT100 offers:

- **Colors** - ANSI foreground and background colors.
- **Text attributes** - bold, italic, underline, inverse video, and more.
- **Screen control** - richer cursor movement and screen-clearing sequences.

Choose the VT100 for software that uses ANSI escape codes, such as some CP/M programs or your own applications.
Choose the ADM-3A for software written for that terminal. Many CP/M programs let you select the terminal in their
installation program.

{: .note }
The original VT100 had no color support. emuStudio adds colors and some newer attributes, such as italic and
strikethrough, from later ANSI-compatible terminals.

For the full reference of supported control codes, escape sequences, SGR attributes, and the color palette, see the
[VT100 terminal guide]({{ site.baseurl }}/brainduck/terminal).

![DEC VT100 terminal with a keyboard]({{ site.baseurl }}/assets/brainduck/DEC_VT100_terminal.jpg)

*DEC VT100 terminal. [Original photograph and license](https://commons.wikimedia.org/wiki/File:DEC_VT100_terminal.jpg){:target="_blank"}.*

## Original manuals

- [DEC VT100 user and technical documentation](https://vt100.net/){:target="_blank"}

## VT100 Window

On the **Emulator** tab, select **VT100 terminal** in **Peripheral devices** and click **Show device...**.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 1068px">
  <img src="{{ site.baseurl }}/assets/altair8800/vt100-terminal.png" alt="VT100 terminal window with the CP/M directory on the screen and the status bar below it">
  <span class="circle" style="left: 80%; top: 12%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 12.8%; top: 94.81%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 91.63%; top: 94.49%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 97.43%; top: 94.7%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 96.03%; top: 86.86%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 97.39%; top: 80.83%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Screen**. Read the output of the Altair and type the input. |
| <span class="circle">2</span> | **Waiting for input**. The lamp is green when the program waits for a key. |
| <span class="circle">3</span> | **ASCII codes**. Send characters by their codes. Separate the codes with spaces, for example `27 0x5B`. |
| <span class="circle">4</span> | **End input**. Tell the program that no more input comes. The input stays ended until reset. |
| <span class="circle">5</span> | **Clear screen**. Erase the screen. The program and the output file do not change. |
| <span class="circle">6</span> | **Always on top**. Keep the window above the other windows. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **VT100 terminal** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>F12</kbd> returns to the main screen. <kbd>Down</kbd> or
<kbd>Shift</kbd>+<kbd>Tab</kbd> moves from the screen to the buttons below it. On a button, <kbd>Esc</kbd> closes the
window.

<figure class="guide-screenshot" style="--screenshot-width: 759px">
  <img src="{{ site.baseurl }}/assets/altair8800/vt100-terminal-terminal.png" alt="VT100 window in the terminal version with the CP/M directory on the screen and the status bar below it">
  <span class="circle" style="left: 34.3%; top: 8.5%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 26%; top: 88.4%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 48.8%; top: 88.4%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 67.2%; top: 86.7%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 81.4%; top: 86.7%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Screen**. Read the output of the Altair and type the input. |
| <span class="circle">2</span> | **Waiting for input**. The lamp `●` is lit when the program waits for a key. |
| <span class="circle">3</span> | **ASCII codes**. Send characters by their codes. Separate the codes with spaces, for example `27 0x5B`. |
| <span class="circle">4</span> | **End input**. Tell the program that no more input comes. The input stays ended until reset. |
| <span class="circle">5</span> | **Clear screen**. Erase the screen. The program and the output file do not change. |

</div>
</div>

Click the screen and type when the program waits for input. A key alone does not change the screen. The program must send
the character back through the [88-SIO board]({{ site.baseurl }}/altair8800/88-sio). For keys that send control codes, see
[Type the input]({{ site.baseurl }}/brainduck/terminal#type-the-input).

{: .tip}
The <kbd>Enter</kbd> key sends a line feed (`0Ah`), while the ADM-3A sends a carriage return (`0Dh`). CP/M accepts both.
If a program ignores <kbd>Enter</kbd>, for example Microsoft BASIC, set **Enter key** to `CR` in the
[settings](#configuration), or press <kbd>Ctrl</kbd>+<kbd>M</kbd>.

## Connect to an Altair8800

The bundled Altair computers have the ADM-3A terminal. To use the VT100 instead:

1. Open the [computer schema]({{ site.baseurl }}/application/computer-schema) of the Altair.
2. Delete `adm3A-terminal` and add `vt100-terminal`.
3. Connect it to `88-sio`, as the following image shows, and save the schema.
4. Open the computer. **Peripheral devices** now lists **VT100 terminal**.

![Computer schema of MITS Altair8800 with a VT100 terminal connected to 88-SIO]({{ site.baseurl }}/assets/altair8800/altair-vt100-schema.png?capture=2){: style="max-width: 544px; width: 100%; height: auto;" }

## Altair8800 programming examples

To change colors or move the cursor, a program sends an escape sequence through the data port of the 88-SIO, `11h`. The
sequence starts with the `ESC` character (`27`) and `[`, continues with numbers, and ends with a letter that selects the
command. For example, `ESC[31m` turns the text red.

The following examples start with colors and text attributes, then clear the screen and move the cursor. They are written
for the [Intel 8080 assembler]({{ site.baseurl }}/altair8800/as-8080).

### Print procedure

Each example contains this procedure, which prints a text that ends with a zero.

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

This example prints "Hello!" in red and then resets the attributes.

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

One sequence can set more attributes. Separate their numbers with a semicolon.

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

Text attributes work the same way as colors.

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

This example prints two lines with less common attributes.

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

Choose **Emulation → Settings...** and select **VT100 terminal**. The changes take effect when you open the computer next
time.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 680px">
  <img src="{{ site.baseurl }}/assets/altair8800/vt100-terminal-settings.png" alt="Settings dialog with VT100 terminal selected, showing the input file, output file, screen size, Enter key and window title">
  <span class="circle" style="left: 21.64%; top: 38.92%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 40.02%; top: 18.62%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 41.42%; top: 28.31%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 40.54%; top: 37.43%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 37.67%; top: 43.67%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 40.91%; top: 50.28%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 44.66%; top: 62.38%;" aria-hidden="true">7</span>
  <span class="circle" style="left: 88.78%; top: 96.09%;" aria-hidden="true">8</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **VT100 terminal** under **Devices**. |
| <span class="circle">2</span> | **Input file**. Read the input from a file instead of the keyboard. Keep `-` to use the keyboard. |
| <span class="circle">3</span> | **Output file**. Save a copy of the output to a file. Keep `-` to use only the screen. |
| <span class="circle">4</span> | **Columns**. Set the number of characters in a row. |
| <span class="circle">5</span> | **Rows**. Set the number of rows. |
| <span class="circle">6</span> | **Enter key**. Choose the code that the <kbd>Enter</kbd> key sends. A real VT100 sends `CR`. |
| <span class="circle">7</span> | **Window title**. Give the window a name, for example if the computer has more terminals. |
| <span class="circle">8</span> | **Save**. Save the settings to the computer configuration file. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#change-settings-in-a-terminal), choose
**Settings** on the main screen and select **VT100 terminal** in the list.

<figure class="guide-screenshot" style="--screenshot-width: 894px">
  <img src="{{ site.baseurl }}/assets/altair8800/vt100-terminal-settings-terminal.png" alt="Settings dialog in the terminal version with VT100 terminal selected and its settings on the right side">
  <span class="circle" style="left: 17.21%; top: 17.93%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 25.34%; top: 24.29%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 25.34%; top: 34.72%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 25.34%; top: 44.91%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 25.34%; top: 52.55%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 33.39%; top: 50%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 25.34%; top: 70.38%;" aria-hidden="true">7</span>
  <span class="circle" style="left: 81.71%; top: 88.2%;" aria-hidden="true">8</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **VT100 terminal** under **Devices**. |
| <span class="circle">2</span> | **Input file**. Read the input from a file instead of the keyboard. Keep `-` to use the keyboard. |
| <span class="circle">3</span> | **Output file**. Save a copy of the output to a file. Keep `-` to use only the screen. |
| <span class="circle">4</span> | **Columns**. Set the number of characters in a row. |
| <span class="circle">5</span> | **Rows**. Set the number of rows. |
| <span class="circle">6</span> | **Enter key**. Choose the code that the <kbd>Enter</kbd> key sends. A real VT100 sends `CR`. |
| <span class="circle">7</span> | **Window title**. Give the window a name, for example if the computer has more terminals. |
| <span class="circle">8</span> | **Save**. Save the settings to the computer configuration file. |

</div>
</div>

### Configuration file

The same settings are in the `settings` table of the device in the computer configuration file.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `input_file` | `string` | `"-"` | Path to a file with the input. `"-"` means the console in automation, otherwise the keyboard. `""` means no input in automation. |
| `output_file` | `string` | `"-"` | Path to a file for a copy of the output. `"-"` means the console in automation, otherwise only the screen. `""` means no output in automation. |
| `columns` | `integer` | `80` | Number of character columns. Use a positive integer. |
| `rows` | `integer` | `24` | Number of character rows. Use a positive integer. |
| `enter_key` | `string` | `"LF"` | Character that the <kbd>Enter</kbd> key sends: `"LF"` or `"CR"`. |
| `window_title` | `string` | (empty) | Title of the window. If it is empty, the window has the name of the plugin. |
