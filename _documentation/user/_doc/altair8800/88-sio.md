---
layout: default
title: Device "88-sio"
nav_order: 13
parent: MITS Altair8800
permalink: /altair8800/88-sio
---
{% include analytics.html category="Altair8800" %}

# Serial board 88-SIO

The `88-sio` plugin connects a serial device, usually a [terminal]({{ site.baseurl }}/altair8800/adm3a-terminal), to the
CPU of the Altair 8800. This page describes the original boards, the device window, programming of the board, and its
settings.

MITS made two serial boards with the RS-232 interface. The [88-SIO][sio]{:target="_blank"} had one serial port, which
occupied two CPU ports. The 88-2SIO had two serial ports, so it could connect two devices at the same time. Terminals,
line printers, and teletypes with a paper tape reader and punch were the usual devices.

The plugin emulates a board with one serial port. It can decode the control register of either board, so it runs software
written for both.

![Serial board MITS 88-2SIO with two serial ports]({{ site.baseurl }}/assets/altair8800/88-sio-2.png)

*Serial board MITS 88-2SIO.*

<span id="original-manual"></span>

## Original manuals

- [MITS 88-SIO Serial I/O Board Documentation (1975, PDF)][manual]{:target="_blank"}

## 88-SIO Window

In **Emulator → Peripheral devices**, select **MITS 88-SIO** and choose **Show device...**. The **Status** tab shows
how the board is connected and what it is doing. The **Options** tab changes how the board transforms characters and
sends interrupts.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 435px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-sio.png" alt="Status tab of the 88-SIO window with the connected terminal, CPU ports and registers">
  <span class="circle" style="left: 17.97%; top: 21.25%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 22.56%; top: 36.1%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 26.7%; top: 40.05%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 41.88%; top: 59.4%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 96.02%; top: 66.35%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 91.07%; top: 78.75%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 97.63%; top: 96.32%;" aria-hidden="true">7</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Device**. Read the name of the device connected to the serial port. |
| <span class="circle">2</span> | **Status ports and data ports**. Read the CPU ports of the board. All ports in a row lead to the same register. |
| <span class="circle">3</span> | **Control register**. See which board defines the meaning of control writes, 88-SIO or 88-2SIO. |
| <span class="circle">4</span> | **Status**. Read the value that a program gets from the [control channel](#control-channel-port-1). |
| <span class="circle">5</span> | **Input and output lamps**. See whether a received byte waits, whether the board can send, and which interrupts the program enabled. |
| <span class="circle">6</span> | **Clear buffer**. Discard the received byte that waits for the CPU. The byte is shown on the left. |
| <span class="circle">7</span> | **Always on top**. Keep the window above the other windows. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **MITS 88-SIO** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window. <kbd>Left</kbd> and <kbd>Right</kbd> on
a tab switch the tabs.

<figure class="guide-screenshot" style="--screenshot-width: 615px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-sio-terminal.png" alt="Status tab of the 88-SIO window in the terminal version with the connected terminal, CPU ports, and registers">
  <span class="circle" style="left: 58.8%; top: 23.5%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 63.2%; top: 34%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 58.8%; top: 43.6%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 32.4%; top: 62.8%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 61.7%; top: 72.4%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 86.6%; top: 82%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Device**. Read the name of the device connected to the serial port. |
| <span class="circle">2</span> | **Status ports and data ports**. Read the CPU ports of the board. All ports in a row lead to the same register. |
| <span class="circle">3</span> | **Control register**. See which board defines the meaning of control writes, 88-SIO or 88-2SIO. |
| <span class="circle">4</span> | **Status**. Read the value that a program gets from the [control channel](#control-channel-port-1). |
| <span class="circle">5</span> | **Input and output lamps**. See whether a received byte waits, whether the board can send, and which interrupts the program enabled. |
| <span class="circle">6</span> | **Clear buffer**. Discard the received byte that waits for the CPU. The byte is shown on the left. |

</div>
</div>

### Change characters and interrupts

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 435px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-sio-options.png" alt="Options tab of the 88-SIO window with character conversions and interrupts">
  <span class="circle" style="left: 39.46%; top: 28.88%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 38.66%; top: 35.56%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 31.3%; top: 50.95%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 40.03%; top: 66.35%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 27.16%; top: 77.93%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Clear bit 8 of input / output**. Send only 7-bit characters to the CPU or to the device. MITS BASIC and Altair DOS mark the last letter of a message with bit 8, so turn on the output option for them. |
| <span class="circle">2</span> | **Input to upper case**. Convert the letters you type. Old software often understands only upper-case commands. |
| <span class="circle">3</span> | **Map DEL and Map BS**. Replace the Delete and Backspace characters with the one that the software expects. |
| <span class="circle">4</span> | **Interrupts supported**. Allow the board to interrupt the CPU when the program enables it. |
| <span class="circle">5</span> | **Input interrupt and Output interrupt**. Choose the `RST` instructions sent to the CPU. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), move to the tab **Options**
with <kbd>Right</kbd>. <kbd>Space</kbd> changes a check box and <kbd>Enter</kbd> opens a list.

<figure class="guide-screenshot" style="--screenshot-width: 345px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-sio-options-terminal.png" alt="Options tab of the 88-SIO window in the terminal version with character conversions and interrupts">
  <span class="circle" style="left: 75.4%; top: 28.3%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 70.2%; top: 37.2%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 83.2%; top: 40.4%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 72.8%; top: 69.2%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 49.3%; top: 75.6%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Clear bit 8 of input / output**. Send only 7-bit characters to the CPU or to the device. MITS BASIC and Altair DOS mark the last letter of a message with bit 8, so turn on the output option for them. |
| <span class="circle">2</span> | **Input to upper case**. Convert the letters you type. Old software often understands only upper-case commands. |
| <span class="circle">3</span> | **Map DEL and Map BS**. Replace the Delete and Backspace characters with the one that the software expects. |
| <span class="circle">4</span> | **Interrupts supported**. Allow the board to interrupt the CPU when the program enables it. |
| <span class="circle">5</span> | **Input interrupt and Output interrupt**. Choose the `RST` instructions sent to the CPU. |

</div>
</div>

The options take effect at once and emuStudio saves them to the computer configuration.

{: .tip}
If a message ends with a strange character, for example `MEMORY SIZ┼`, turn on **Clear bit 8 of output**.

## Programming

A program uses two channels of the board: it reads the status from one and transfers bytes through the other. The board
only moves bytes. The connected terminal interprets cursor and display commands. The port descriptions below are followed
by [program examples](#program-example).

### CPU Ports

Each channel is available on several CPU ports. Programs usually use `0x10` and `0x11`.

|---
|Channel | Address | Input | Output
|-|-|-|-
|Control (port 1) | `0x10`, `0x14`, `0x16`, `0x18`  | Read board status | Enable or disable interrupts
|Data (port 2)    | `0x11`, `0x15`, `0x17`, `0x19`  | Read data | Write data
|---

The bits of a byte are numbered as follows:

    D7 D6 D5 D4 D3 D2 D1 D0

where `D7` is the most significant bit, and `D0` the least significant bit.

### Control channel (port 1)

*WRITE*:

The control byte enables interrupts. Its meaning depends on the emulated board: the bundled computers use the
88-2SIO, a custom computer uses the 88-SIO unless you change the
[`use_2sio_control_register`](#configuration-file) setting.

With the [88-2SIO control bits][2sio-manual]{:target="_blank"}:

- `D7` set to 1 enables input interrupts. For example, `91h`.
- `D6 D5` set to `01` enables output interrupts. For example, `31h`.
- `D1 D0` set to `11` resets the board, which disables both.

With the 88-SIO control bits:

- `D0` set to 1 enables input interrupts.
- `D1` set to 1 enables output interrupts.

The other bits are ignored in both cases.

An interrupt is an `RST` instruction with the configured vector, `RST 7` by default. An input interrupt comes with each
received byte, an output interrupt after each sent byte. With the 88-2SIO control bits, the board also sends an output
interrupt at the moment when you enable it, because it is ready to send.

*READ*:

Read the status of the board. The value is `02h`, or `23h` when a received byte waits.

- `D7`: always 0. On the original board, 0 means that the output device is ready.
- `D6`: always 0.
- `D5`: 1 when a received byte waits, the same as `D0`.
- `D4 D3 D2`: always 0. On the original board, they report a lost byte, a framing error, and a parity error.
- `D1`: always 1. The board can send, because it passes each byte to the device immediately.
- `D0`: 1 when a received byte waits. Read it from the data channel.

To wait for input, repeat `IN 10h` and `ANI 1` until the result is not zero, then read the byte with `IN 11h`.

### Data channel (port 2)

*WRITE*:

Send a byte to the connected device.

*READ*:

Get the received byte, or `00h` if none waits. The board holds one byte. The terminal keeps further keys until the
program reads the byte, so none is lost.

### Program example

The following examples print text, read keys, and react to an interrupt. They use the ports `0x10` and `0x11` and the
88-2SIO control bits of the bundled computers.

#### Print a character on screen

The board is always ready to send, so it is enough to write to the data channel:

{:.code-example}
```
mvi a, 'H'
out 11h
mvi a, 'i'
out 11h
hlt
```

#### Print a string on screen

For longer text, use a procedure that sends characters until it finds a zero.

{:.code-example}
```
lxi sp, 0FF00h ; initialize stack in writable RAM
lxi h, text  ; load address of 'text' label to HL
call print   ; print text
hlt          ; halt CPU

text: db 'Hello, world!',0

; Procedure for printing text to terminal.
; Input: pair HL must contain the address of the ASCIIZ string
print:
    mov a, m  ; load character from HL
    inx h     ; increment HL
    cpi 0     ; is the character = 0?
    rz        ; yes; quit
    out 11h   ; otherwise; show it
    jmp print ; and repeat from the beginning
```

#### Read a character from the keyboard {#reading-character-from-keyboard}

Poll the control channel until bit 0 is 1, then read the character from the data channel.

{:.code-example}
```
; Procedure will read a single character from terminal
; Input: none
; Output: register A will contain the character.
getchar:
    in 10h     ; read Port 1
    ani 1      ; is data ready ?
    jz getchar ; not; try again
    in 11h     ; yes; read it (into A register)
    ret
```

#### Read a line from the keyboard {#reading-text-from-keyboard}

This program reads a line into memory at the address in `DE`, then prints it. The procedure handles the Backspace and
Enter keys. Append the `print` procedure from the [string example](#print-a-string-on-screen). The 30-byte buffer
allows up to 27 characters plus CR, LF, and NUL.

{:.code-example}
```
lxi sp, 0FF00h     ; initialize stack in writable RAM
lxi h, text        ; load address of 'text' label to HL
xchg               ; DE <-> HL
call getline       ; read line from the keyboard into DE

lxi h, text        ; load 'text' address again
call print         ; print the text on screen

hlt                ; halt CPU

text: ds 30        ; here will be stored the read text

;Procedure for reading a text from keyboard.
;Input: DE = address, where the text should be put after reading
;       B, C = used internally; buffer must have at least 30 bytes
getline:
    mvi c, 0       ; register C will be used as a counter of
                   ; read characters
next_char:
    in 10h         ; read Port 1: status
    ani 1          ; is the char ready for reading?
    jz next_char   ; not; try again
    in 11h         ; yes; read it to A register

    ; now ENTER and Backspace will be interpreted
    cpi 10         ; LF (VT100 ENTER or Unix input file)?
    jz getline_ret
    cpi 13         ; CR (ADM-3A ENTER)?
    jz getline_ret ; yes; it means end of input
    cpi 8          ; Backspace ?
    jnz save_char  ; if not; store the character

    ; Backspace interpretation
    mov a, c       ; A <- number of read characters
    cpi 0          ; are we at the beginning?
    jz next_char   ; yes; ignore the backspace

    dcx d          ; not; decrement DE
    dcr c          ; decrement count of read characters
    mvi a,8        ; "show" the backspace (terminal will
                   ; interpret this by moving the cursor
                   ; to the left by 1 char)
    out 11h
    mvi a, 32      ; "clear" the current character on screen
                   ; by a space character (ASCII code 32)
    out 11h

    mvi a,8        ; and move the cursor back again
    out 11h
    jmp next_char  ; jump to next char

save_char:         ; stores a character into memory at DE
    mov b, a       ; retain the received character
    mov a, c
    cpi 27         ; reserve CR, LF and NUL in the 30-byte buffer
    jnc next_char  ; discard characters when the buffer is full
    mov a, b
    out 11h        ; show the character in A register
    stax d         ; store it at address DE
    inx d          ; increment DE
    inr c          ; increment number of read characters
    jmp next_char  ; jump to next char

getline_ret:       ; end of input
                   ; ENTER will be stored as CRLF
    mvi a,13       ; CR (Carriage Return)
    stax d         ; store the char
    inx d          ; increment DE
    mvi a, 10      ; LF (Line Feed)
    stax d         ; store the char
    inx d          ; increment DE
    mvi a, 0       ; char 0 (End-Of-Input)
    stax d         ; store the char
    ret            ; return
```

#### Get notified when a key is pressed

In this example, each key press interrupts the program, which prints a message.

{:.code-example}
```
; Tests signalling interrupts on input
lxi sp, 0FF00h ; initialize stack in writable RAM
mvi a, 91h    ; 88-2SIO: enable receive interrupts
out 0x10

ei            ; enable CPU interrupts
loop:
jmp loop      ; do this forever (or until...)

; interrupt handler
org 0x38      ; assuming interrupt vector is set to 7
push psw
push h
in 0x11       ; read char from 88-SIO (and ignore it)
lxi h, key    ; load address of 'key' label to HL
call print    ; print "key pressed"
pop h
pop psw
ei            ; allow subsequent interrupts
ret           ; return from the interrupt

key: db 'Key pressed!',10,13,0

; Procedure for printing text to terminal.
; Input: pair HL must contain the address of the ASCIIZ string
print:
    mov a, m  ; load character from HL
    inx h     ; increment HL
    cpi 0     ; is the character = 0?
    rz        ; yes; quit
    out 11h   ; otherwise; show it
    jmp print ; and repeat from the beginning
```

## Configuration

To change the CPU ports, the control register, or the options of the [device window](#change-characters-and-interrupts),
choose **Emulation → Settings...** and select **MITS 88-SIO**. The changes take effect when you open the computer next
time.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 680px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-sio-settings.png" alt="Settings dialog with MITS 88-SIO selected, showing character conversions, CPU ports and interrupts">
  <span class="circle" style="left: 19.73%; top: 17.93%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 66.79%; top: 9.13%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 50.98%; top: 13.95%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 64.51%; top: 23.31%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 48.26%; top: 26.4%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 60.98%; top: 34.36%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 59.8%; top: 49.34%;" aria-hidden="true">7</span>
  <span class="circle" style="left: 54.29%; top: 70.46%;" aria-hidden="true">8</span>
  <span class="circle" style="left: 51.64%; top: 74.81%;" aria-hidden="true">9</span>
  <span class="circle" style="left: 88.78%; top: 98.03%;" aria-hidden="true">10</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **MITS 88-SIO** under **Devices**. |
| <span class="circle">2</span> | **Decode control writes as the 88-2SIO**. Choose the meaning of [control bits](#control-channel-port-1). |
| <span class="circle">3</span> | **Clear bit 8 of input / output**. Pass only 7-bit characters. |
| <span class="circle">4</span> | **Convert input letters to upper case**. Convert the letters you type. |
| <span class="circle">5</span> | **Map DEL and Map BS**. Choose the characters that replace Delete and Backspace. |
| <span class="circle">6</span> | **CPU ports of the status channel**. Add, edit, or remove ports. |
| <span class="circle">7</span> | **CPU ports of the data channel**. Change them the same way. |
| <span class="circle">8</span> | **Interrupts supported**. Allow the board to interrupt the CPU. |
| <span class="circle">9</span> | **Input and output interrupt vector**. Choose the `RST` instructions sent to the CPU. |
| <span class="circle">10</span> | **Save**. Save the settings to the computer configuration file. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#change-settings-in-a-terminal), choose
**Settings** on the main screen and select **MITS 88-SIO** in the list. Two pictures show the settings, because they
need scrolling.

<figure class="guide-screenshot" style="--screenshot-width: 903px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-sio-settings-terminal.png" alt="Settings dialog in the terminal version with MITS 88-SIO selected and its settings on the right side">
  <span class="circle" style="left: 14.06%; top: 33.04%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 67.94%; top: 21.93%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 51.99%; top: 33.04%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 66.94%; top: 50%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 25.08%; top: 57.27%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 26.08%; top: 71.81%;" aria-hidden="true">6</span>
</figure>

<figure class="guide-screenshot" style="--screenshot-width: 903px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-sio-settings-terminal-2.png" alt="Settings dialog in the terminal version with MITS 88-SIO selected, scrolled down to the next settings">
  <span class="circle" style="left: 26.08%; top: 12.24%;" aria-hidden="true">7</span>
  <span class="circle" style="left: 52.99%; top: 66.96%;" aria-hidden="true">8</span>
  <span class="circle" style="left: 26.08%; top: 76.66%;" aria-hidden="true">9</span>
  <span class="circle" style="left: 81.89%; top: 88.78%;" aria-hidden="true">10</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **MITS 88-SIO** under **Devices**. |
| <span class="circle">2</span> | **Decode control writes as the 88-2SIO**. Choose the meaning of [control bits](#control-channel-port-1). |
| <span class="circle">3</span> | **Clear bit 8 of input / output**. Pass only 7-bit characters. |
| <span class="circle">4</span> | **Convert input letters to upper case**. Convert the letters you type. |
| <span class="circle">5</span> | **Map DEL and Map BS**. Choose the characters that replace Delete and Backspace. |
| <span class="circle">6</span> | **CPU ports of the status channel**. Add, edit, or remove ports. |
| <span class="circle">7</span> | **CPU ports of the data channel**. Change them the same way. |
| <span class="circle">8</span> | **Interrupts supported**. Allow the board to interrupt the CPU. |
| <span class="circle">9</span> | **Input and output interrupt vector**. Choose the `RST` instructions sent to the CPU. |
| <span class="circle">10</span> | **Save**. Save the settings to the computer configuration file. |

</div>
</div>

### CPU ports {#cpu-ports-settings}

Altair software was written for various serial boards, so it does not always use the same ports. The plugin can listen on
several of them at once, as if more boards were connected to the same terminal. The default ports suit most Altair
software:

- Status channel: `0x10`, `0x14`, `0x16`, `0x18`
- Data channel: `0x11`, `0x15`, `0x17`, `0x19`

If your software does not respond to the keyboard, check which board it expects and add its ports. For example, the
[CompuPro System Support board][compupro-1]{:target="_blank"} has the status port `0x5C` and the data port `0x5D`. Other
serial boards of S-100 computers include:

- [CompuPro Interfacer 4][compupro-if4]{:target="_blank"} with 8 CPU ports ([manual][compupro-if4-manual]{:target="_blank"})
- [Cromemco TU-ART][cromemco]{:target="_blank"}
- [IMS C00480 4-line board][ims-c00480]{:target="_blank"} and [IMS I/O board][ims-io-board]{:target="_blank"}
- [IMSAI SIO][imsai-sio]{:target="_blank"}
- [Intersystems 6-SIO][intersystems-6-sio]{:target="_blank"}

A port can belong to one channel of one device only. Otherwise the computer does not open. The plugin emulates the registers of the MITS boards, so software that depends on
other registers of these boards does not work.

### Configuration file

The same settings are in the `settings` table of the device in the computer configuration file.

|---
|Name | Type | Default value | Valid values | Description
|-|:-----|-|-|-
|`status_ports` | list of `integer` | `[0x10, 0x14, 0x16, 0x18]` | List of numbers 0–255 | CPU ports of the status channel
|`data_ports`   | list of `integer` | `[0x11, 0x15, 0x17, 0x19]` | List of numbers 0–255 | CPU ports of the data channel
|`use_2sio_control_register` | `boolean` | `false` | `true`/`false` | Decode control writes as the 88-2SIO. The bundled computers use `true`.
|`clear_input_bit8`   | `boolean` | `false` | `true`/`false` | Clear bit 8 of bytes sent to the CPU
|`clear_output_bit8`  | `boolean` | `false` | `true`/`false` | Clear bit 8 of bytes sent to the device
|`input_to_upper_case` | `boolean` | `false` | `true`/`false` | Convert input letters to upper case
|`map_delete_char`    | `string` | `"unchanged"` | `"unchanged"`, `"backspace"`, `"delete"`, `"underscore"` | Character that replaces DEL (`7Fh`) in input and output
|`map_backspace_char` | `string` | `"unchanged"` | `"unchanged"`, `"backspace"`, `"delete"`, `"underscore"` | Character that replaces BS (`08h`) in input and output
|`interrupts_supported`| `boolean` | `true` | `true`/`false` | Allow interrupts. If `false`, a program cannot enable them.
|`input_interrupt_vector`  | `integer` | 7 | 0–7 | Number of the `RST` instruction sent when a byte is received
|`output_interrupt_vector` | `integer` | 7 | 0–7 | Number of the `RST` instruction sent when a byte is sent
|---

[sio]: http://www.s100computers.com/Hardware%20Folder/MITS/SIO-B/SIO.htm
[manual]: https://deramp.com/downloads/altair/hardware/sio_serial_interface/88-SIO%20Rev%200%20&%201.pdf
[2sio-manual]: https://www.bitsavers.org/pdf/mits/8800/Altair_88-2-SIO_Documentation_197703.pdf#page=11
[compupro-1]: http://www.s100computers.com/Hardware%20Manuals/CompuPro/CompuPro%20System%20Support%201%20Manual.pdf
[compupro-if4]: http://www.s100computers.com/Hardware%20Folder/CompuPro/Interfacer%204/Interfacer%204.htm
[compupro-if4-manual]: http://www.s100computers.com/Hardware%20Manuals/CompuPro/CompuPro%20Interface%204%20Manual.pdf
[cromemco]: http://www.s100computers.com/Hardware%20Folder/Cromemco/TU-ART/TU-ART.htm
[ims-c00480]: http://www.s100computers.com/Hardware%20Folder/IMS/4%20Line%20Serial/4%20Line%20(480)%20Serial%20Board.htm
[ims-io-board]: http://www.s100computers.com/Hardware%20Folder/IMS/IO%20Board/IO%20Board.htm
[imsai-sio]: http://www.s100computers.com/Hardware%20Folder/IMSAI/SIO/SIO.htm
[intersystems-6-sio]: http://www.s100computers.com/Hardware%20Folder/Intersystems/6SIO/6-SIO.htm
