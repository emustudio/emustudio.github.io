---
layout: default
title: Device "adm3a-terminal"
nav_order: 14
parent: MITS Altair8800
permalink: /altair8800/adm3a-terminal
---

{% include analytics.html category="Altair8800" %}

# Terminal LSI ADM-3A

The `adm3A-terminal` plugin emulates the Lear Siegler ADM-3A, a screen with a keyboard. This page describes the device
window, the keys and control codes, drawing of boxes, and the settings.

Lear Siegler introduced the ADM-3A in 1976 as the "Dumb Terminal". It only showed the characters that a computer sent over
a serial line, and sent back the pressed keys. Its low price made it popular with universities and early microcomputer
users, including owners of the MITS Altair 8800.

The ADM-3A also has a lasting connection with Unix: Bill Joy used it at the University of California, Berkeley,
when he developed the vi text editor around 1976. In his [1984 interview](https://archive.org/details/interview-with-bill-joy){:target="_blank"}, Joy recalled that obtaining
ADM-3A terminals prompted work on screen editing.

Its keyboard explains vi's famous movement keys. The ADM-3A had no separate arrow keys; instead, arrows were printed
on **H (left), J (down), K (up), and L (right)**. Vi used these letters for movement, and Vim still does. The `Esc`
key sat where `Tab` is today, making it easy to reach.

![LSI ADM-3A terminal]({{ site.baseurl }}/assets/altair8800/adm3a.jpg)

*LSI ADM-3A terminal. Photo from [Wikipedia][gui]{:target="_blank"}.*

## Original manuals

- [Lear Siegler ADM-3A User's Reference Manual (DP2880486F, April 1986, PDF)][manual2]{:target="_blank"}
- [Lear Siegler ADM-3A Maintenance Manual (PDF)][manual1]{:target="_blank"}

<span id="display"></span>

## ADM-3A Window

In **Emulator → Peripheral devices**, select **LSI ADM-3A terminal** and choose **Show device...**. The screen has 24 rows
of 80 characters. On the real terminal, 24 rows were an option, because memory was expensive: the basic model had 12.

![ADM-3A window with the CP/M directory on the screen and the status bar below it]({{ site.baseurl }}/assets/altair8800/adm3a-gui.png){: style="max-width: 1044px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Screen**. Read the output of the program. Click the window and type to send keys to the program. |
| <span class="circle">2</span> | **Waiting for input**. The lamp is green when the program waits for a key. |
| <span class="circle">3</span> | **Clear screen**. Erase the screen. The program does not notice. |
| <span class="circle">4</span> | **Half duplex**. Show each typed key on the screen. Turn it on only for programs that do not send the typed characters back. If you see each character twice, turn it off. |
| <span class="circle">5</span> | **No artwork**. Show only the text, without the picture of the terminal. |
| <span class="circle">6</span> | **Font**. Choose the `original` font of the ADM-3A or a `modern` one. |
| <span class="circle">7</span> | **Always on top**. Keep the window above the other windows. The bundled computers have it on. |

emuStudio remembers these options. A reset of the computer clears the screen.

## Keyboard and control codes {#keyboard}

The terminal uses the same codes in both directions: a key sends a code to the program, and a code from the program prints a
character or controls the screen. A key alone does not change the screen, unless **Half duplex** is on. The program must
send its code back.

### Type control codes

Letters, digits, and punctuation send their ASCII codes. The following keys send control codes:

| Key | Code | Meaning |
|---|---|---|
| <kbd>Enter</kbd> | `0Dh` | Carriage return |
| <kbd>Backspace</kbd>, <kbd>←</kbd> | `08h` | Cursor left |
| <kbd>→</kbd> | `0Ch` | Cursor right |
| <kbd>↑</kbd> | `0Bh` | Cursor up |
| <kbd>↓</kbd> | `0Ah` | Cursor down |
| <kbd>Tab</kbd> | `09h` | Tabulator |
| <kbd>Esc</kbd> | `1Bh` | Escape |
| <kbd>Delete</kbd> | `7Fh` | Delete |
| <kbd>Ctrl</kbd>+<kbd>A</kbd> to <kbd>Ctrl</kbd>+<kbd>Z</kbd> | `01h` to `1Ah` | For example, <kbd>Ctrl</kbd>+<kbd>C</kbd> restarts CP/M. |
| <kbd>Ctrl</kbd>+<kbd>Space</kbd> | `00h` | Null |

If a program does not understand <kbd>Backspace</kbd>, let the
[88-SIO]({{ site.baseurl }}/altair8800/88-sio#change-characters-and-interrupts) board replace its code.

### Control the screen {#control-codes}

A program controls the screen with these codes. The terminal ignores all other codes below `20h`.

| Code | ASCII name | Effect |
|---|---|---|
| `05h` | `ENQ` | Print the identification `LSI ADM-3A Terminal` |
| `08h` | `BS` | Move the cursor left |
| `0Ah` | `LF` | Move the cursor down. In the last row, the screen scrolls up. |
| `0Bh` | `VT` | Move the cursor up |
| `0Ch` | `FF` | Move the cursor right |
| `0Dh` | `CR` | Move the cursor to the start of the row |
| `1Ah` | `SUB` | Clear the screen and move the cursor to the top left corner |
| `1Bh` | `ESC` | Start of the [cursor position](#set-the-cursor-position) sequence |
| `1Eh` | `RS` | Move the cursor to the top left corner |

Codes from `80h` to `FFh` print the characters of the [code page 437][cp437]{:target="_blank"}, such as lines and blocks.
The real terminal could not do that. It had only the 7-bit ASCII characters and also a bell and a keyboard lock, which the
emulator does not have.

### Set the cursor position

To move the cursor to any place, send four bytes: `ESC`, `=`, the row, and the column. Rows and columns start at 0. Add
`20h` to both, so they become printable characters.

For example, row 10 is `2Ah` (`*`) and column 20 is `34h` (`4`). This program prints `HERE` at that position:

```asm
lxi h, text
next:
mov a, m
inx h
ora a          ; zero ends the text
jz done
out 11h
jmp next
done: hlt
text: db 1Ah, 1Bh, "=*4HERE", 0
```

The first byte, `1Ah`, clears the screen.

## Draw message boxes {#drawing-message-boxes}

The [code page 437][cp437]{:target="_blank"} contains characters for drawing boxes. They join in both fonts. Replace the
text in the previous program with this one:

```asm
text:
db 1Ah
db 201, 205, 205, 205, 205, 205, 205, 205, 205, 205, 205, 205, 205, 187, 10, 13
db 186, "Hello world!", 186, 10, 13
db 200, 205, 205, 205, 205, 205, 205, 205, 205, 205, 205, 205, 205, 188
db 0
```

The program prints a text in a box:

![ADM-3A screen with the text Hello world! in a box with double lines]({{ site.baseurl }}/assets/altair8800/hello.png){: style="max-width: 1044px; width: 100%; height: auto;" }

{: .note}
If you see letters instead of lines, turn off **Clear bit 8 of output** in the
[88-SIO window]({{ site.baseurl }}/altair8800/88-sio#change-characters-and-interrupts).

## Configuration

Change the half duplex, artwork, and font in the [device window](#adm-3a-window). To redirect the input and output, choose
**Emulation → Settings...** and select **LSI ADM-3A terminal**. The changes take effect when you open the computer next
time.

![Settings dialog with LSI ADM-3A terminal selected, showing the input file, output file, half duplex, font and artwork]({{ site.baseurl }}/assets/altair8800/adm3a-settings.png){: style="max-width: 734px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **LSI ADM-3A terminal** under **Devices**. |
| <span class="circle">2</span> | **Input file**. Type the content of a file for you. Keep `-` to use only the keyboard. |
| <span class="circle">3</span> | **Output file**. Save a copy of the output to a file. Keep `-` to use only the screen. |
| <span class="circle">4</span> | **Half duplex**. Show each typed key on the screen. |
| <span class="circle">5</span> | **Font**. Choose the font of the screen. |
| <span class="circle">6</span> | **No artwork**. Show only the text in the window. |
| <span class="circle">7</span> | **Save**. Save the settings to the computer configuration file. |

### Input and output files

An input file works as a script. The terminal types the next character only when the program waits for a key, so you can
prepare answers for a longer dialog. End each line with the code that the program expects, usually `0Dh`. Your own keys have precedence. After the last character, use the keyboard. Reset
starts the file from the beginning.

The output file contains all bytes that the program sent, including control codes. The terminal overwrites the file when
you reset the computer.

In [automation]({{ site.baseurl }}/altair8800/automation), the value `-` means the console: the terminal reads the
standard input and prints to the standard output.

### Configuration file

The same settings are in the `settings` table of the device in the computer configuration file.

|---
|Name | Default value | Valid values | Description
|-|-|-|-
|`input_file`  | `"-"` | Path to a file, `"-"`, or `""` | File with the input. `"-"` means the console in automation, otherwise the keyboard. `""` means no input in automation.
|`output_file` | `"-"` | Path to a file, `"-"`, or `""` | File for a copy of the output. `"-"` means the console in automation, otherwise only the screen. `""` means no output in automation.
|`half_duplex` | `false` | `true`/`false` | Show each typed key on the screen
|`font`        | `"original"` | `"original"`, `"modern"` | Font of the screen
|`no_artwork`  | `false` | `true`/`false` | Show only the text, without the picture of the terminal
|---

Relative paths start in the directory where you run emuStudio.

[manual1]: https://bitsavers.org/pdf/learSiegler/ADM_3/ADM3A_Maint.pdf
[manual2]: https://bitsavers.org/pdf/learSiegler/ADM_3/DP2880486F_ADM3A_UM_Apr86.pdf
[gui]: https://en.wikipedia.org/wiki/ADM-3A#/media/File:Adm3aimage.jpg
[cp437]: https://en.wikipedia.org/wiki/Code_page_437
