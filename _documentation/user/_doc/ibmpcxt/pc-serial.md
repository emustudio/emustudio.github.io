---
layout: default
title: 'PC serial port'
nav_order: 21
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/pc-serial
---

{% include analytics.html category="IBMPCXT" %}

# PC serial port

PC serial port emulates the 8250 UART of the IBM Asynchronous Communications Adapter. The PC/XT preset installs two
of them: **PC serial port #1** is COM1 at `3F8h` and **PC serial port #2** is COM2 at `2F8h`. Each one is connected to its
own VT100 terminal, so you can run DOS or your own program over a serial line. The window of the port shows its
[line settings and registers](#check-the-state-of-the-port).

![8250 UART soldered to a serial interface card]({{ site.baseurl }}/assets/ibmpcxt/8250-uart.jpg)

[Photo by wdwd](https://commons.wikimedia.org/wiki/File:UART_8250_Microchip.jpg){:target="_blank"}, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/){:target="_blank"}.

- **TERMINAL** connects the port to a VT100 terminal window.
- **FILES** reads received bytes from one file and writes sent bytes to another.
- **LOOPBACK** returns every sent byte to the port's own receiver.
- The baud rate divisor sets the real transfer speed, measured in emulated CPU cycles.
- The port raises IRQ 4 (COM1) or IRQ 3 (COM2) through the [8259A PIC]({{ site.baseurl }}/ibmpcxt/pc-pic).
- The 8250 has no FIFO, and parity is not computed. Line status errors other than overrun never occur.

## Original manuals

- [IBM Personal Computer XT Technical Reference, including adapter diagrams and software listings](https://www.pcjs.org/documents/manuals/ibm/#pc-xt-model-5160){:target="_blank"}
- [DEC VT100 user and technical documentation](https://vt100.net/){:target="_blank"}

## Use DOS over COM1

PC DOS can move its console from the PC display to a serial port with the `ctty` command. This recipe moves it to the
COM1 terminal and back.

1. Boot PC DOS on the preset, as described in
   [Run PC DOS 2.00]({{ site.baseurl }}/ibmpcxt/software#boot-pc-dos-from-floppy), and wait for the `A>` prompt.
2. On the **Emulator** tab, select **VT100 terminal #1** in **Peripheral devices** and click **Show device...**. The
   **COM1 terminal** window opens. **VT100 terminal #2** belongs to COM2.
3. Click the **PC display - CGA** window, type `ctty aux`, and press <kbd>Enter</kbd>. No new prompt appears on the
   CGA screen. Instead, the `A>` prompt appears in the COM1 terminal.
4. Click the COM1 terminal, type `ver`, and press <kbd>Enter</kbd>. DOS prints its version in the terminal.
5. Next, type `dir /w` and press <kbd>Enter</kbd>. The directory listing appears in the terminal.
6. To return the console to the PC display, type `ctty con` and press <kbd>Enter</kbd>. The `A>` prompt appears
   on the CGA screen again.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 1068px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-serial-vt100.png" alt="VT100 terminal of COM1 showing the PC DOS 2.00 version and a wide directory listing of drive A, ending with the A> prompt">
  <span class="circle" style="left: 8.12%; top: 14.98%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 49.78%; top: 22.25%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 12.37%; top: 29.34%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 48.56%; top: 66.1%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 6.44%; top: 73.94%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Typed command**. DOS echoes `ver` back over the serial line. The terminal itself doesn't echo keys. |
| <span class="circle">2</span> | **Command output**. The version text travels from the 8250 to the terminal byte by byte. |
| <span class="circle">3</span> | **Second command**. `dir /w` lists drive A: in five columns. |
| <span class="circle">4</span> | **End of the listing**. DOS ends each line with CR LF, which the VT100 interprets. |
| <span class="circle">5</span> | **Prompt**. DOS waits for the next command over COM1. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), use the same commands. Only
the steps to open and leave the windows differ:

1. In **Plugin windows**, select **PC display** and press <kbd>Enter</kbd>. Type `ctty aux` and press <kbd>Enter</kbd>.
2. Press <kbd>F12</kbd> to leave the display, select **VT100 terminal #1**, and press <kbd>Enter</kbd>. The `A>` prompt
   appears, and you can type.
3. Press <kbd>F12</kbd> to return to the main screen.

<figure class="guide-screenshot" style="--screenshot-width: 759px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-serial-vt100-terminal.png" alt="COM1 terminal in the terminal version with the PC DOS 2.00 version and a wide directory listing of drive A, ending with the A> prompt">
  <span class="circle" style="left: 9.4%; top: 15.51%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 42.29%; top: 21.19%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 12.96%; top: 29.04%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 48.81%; top: 63.97%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 5.85%; top: 70.96%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Typed command**. DOS echoes `ver` back over the serial line. The terminal itself doesn't echo keys. |
| <span class="circle">2</span> | **Command output**. The version text travels from the 8250 to the terminal byte by byte. |
| <span class="circle">3</span> | **Second command**. `dir /w` lists drive A: in five columns. |
| <span class="circle">4</span> | **End of the listing**. DOS ends each line with CR LF, which the VT100 interprets. |
| <span class="circle">5</span> | **Prompt**. DOS waits for the next command over COM1. |

</div>
</div>

{: .note }
> DOS ends a command line only on CR (`0Dh`). The preset therefore sets **Enter key** of both terminals to `CR`; the
> plugin default is LF (`0Ah`). If DOS ignores <kbd>Enter</kbd> in your own computer, change the setting `enter_key` of
> `vt100-terminal`, or press <kbd>Ctrl</kbd>+<kbd>M</kbd>. Keys without a character, such as the arrow keys, send
> nothing.

The terminal window and its controls are described in [VT100 Window]({{ site.baseurl }}/brainduck/terminal#vt100-window).

## Check the state of the port

The window of the port shows how the program set up the line. Use it when a terminal shows wrong characters or nothing at
all. The screenshot shows COM1 while DOS uses it as the console.

1. On the **Emulator** tab, select **PC serial port #1** in **Peripheral devices**.
2. Click **Show device...**. The window refreshes while the computer runs.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 625px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-serial-status.png" alt="PC serial port window: port 0x3F8, IRQ 4, connected to VT100 terminal, 2400 Bd, divisor 48, 8 data bits, no parity, 1 stop bit, no pending interrupt, and a table of five registers with their bits">
  <span class="circle" style="left: 35.95%; top: 8.93%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 40.43%; top: 14.56%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 27.07%; top: 24.71%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 18.58%; top: 36.77%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 97.39%; top: 36.42%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Port** and **Connected to**. The first I/O port, the interrupt line, and the [connection mode](#choose-a-connection-mode). |
| <span class="circle">2</span> | **Speed** and **Frame**. The baud rate with its divisor, the data bits, the parity, and the stop bits. |
| <span class="circle">3</span> | **Pending interrupt**. The reason of the interrupt which the port requests, or **None**. |
| <span class="circle">4</span> | **Registers**. One register per row and one bit per column. A bold name is a bit with the value 1. |
| <span class="circle">5</span> | **Value**. The whole register. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **PC serial port #1**
in **Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window.

<figure class="guide-screenshot" style="--screenshot-width: 741px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-serial-status-terminal.png" alt="PC serial port window in the terminal version with the line settings and the register table">
  <span class="circle" style="left: 43.93%; top: 17.83%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 51.21%; top: 25.16%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 31.78%; top: 42.66%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 22.97%; top: 57.34%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 98.58%; top: 50%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Port** and **Connected to**. The first I/O port, the interrupt line, and the [connection mode](#choose-a-connection-mode). |
| <span class="circle">2</span> | **Speed** and **Frame**. The baud rate with its divisor, the data bits, the parity, and the stop bits. |
| <span class="circle">3</span> | **Pending interrupt**. The reason of the interrupt which the port requests, or **None**. |
| <span class="circle">4</span> | **Registers**. One register per row and one bit per column. A bold name is a bit with the value 1. |
| <span class="circle">5</span> | **Value**. The whole register. |

</div>
</div>

## Choose a connection mode

The setting **What is connected to the port** decides where the port sends and receives bytes. The three modes are
`TERMINAL`, `FILES`, and `LOOPBACK`. The table compares them; the subsections explain each one.

| Mode | Sent bytes go to | Received bytes come from | Use it to |
|:-----|:-----------------|:-------------------------|:----------|
| `TERMINAL` | The connected VT100 window | Keys typed in the VT100 window | Work interactively over a serial line |
| `FILES` | **File for transmitted bytes** | **File with bytes to receive** | Run serial programs with prepared input and keep the output |
| `LOOPBACK` | The port's own receiver | The port's own sent bytes | Test a serial program without a peer |

To change the mode, choose **Emulation → Settings...**, select **PC serial port #1** or **#2**, and set **What is connected
to the port** (see [Configuration](#configuration)). Click **Save**, then exit emuStudio and open the computer again.

### Talk to a VT100 terminal

`TERMINAL` is the preset mode. Each byte the guest sends appears in the VT100 window. Each key typed in that window
waits in the terminal and arrives at the guest at the programmed baud rate. If the guest doesn't read a byte before
the next one arrives, the byte is lost and the overrun bit is set.

### Exchange data through files

`FILES` replaces the terminal with two files. The VT100 window receives nothing, and keys typed there are ignored.

1. Prepare a file with the exact bytes the guest should receive and choose it in **File with bytes to receive**. Leave
   the field empty if the guest receives nothing.
2. Set **File for transmitted bytes** to the file that should collect the sent bytes. Leave it empty to discard them.
3. Click **Save**, then exit emuStudio and open the computer again. emuStudio reads the input file into memory and
   creates the output file, or empties it if it exists.
4. Run the program. After the guest programs a baud rate divisor, the input bytes arrive one by one at that rate.
   Each sent byte is written to the output file when its character time ends.

A reset starts the input again from the first byte. After the last byte, no more data arrives.

For example, `dir > aux` at the DOS prompt writes the 1040-byte directory listing, with CR LF line ends, to the
output file.

{: .note }
> Input bytes flow as soon as the baud rate divisor is set, whether or not the guest reads them. With DOS, the divisor
> is already set when the prompt appears, so a multi-byte input file overruns the receiver before you type a command.
> `copy aux con` then fails with `Read fault error reading device AUX`. Use file input with programs that program the
> port and then read it continuously.

If a file can't be used, an error dialog appears when the computer opens. The computer still runs, but nothing is
connected to the port, and the modem status reads `00h`. In automation, the run fails instead. These are the reasons:

| Message | Solution |
|:--------|:---------|
| `COM1: Input is not a regular file: ...` | The file with bytes to receive doesn't exist or is a directory. Correct the path. |
| `COM1: Output is not a regular file: ...` | The path for transmitted bytes is a directory or a device. Choose a file. |
| `COM1: Input and output must be different files: ...` | Choose two different files. |

If the output file can't be written during the run, the port drops the carrier: the modem status changes from `B0h` to
`00h`, and the log has a `Cannot write to ...` message.

### Test with `LOOPBACK`

`LOOPBACK` connects the transmitter to the receiver, like a test plug that wires the transmit line to the receive
line. Each sent byte goes back into an input queue of up to 4096 bytes and arrives after one more character time.
The VT100 window receives nothing, and keys typed there are ignored.

A program can use it to check its send and receive code. After it sets the baud rate divisor, it writes a byte to
the transmit register, waits until bit 0 of the line status register is set, and reads the same byte back.

{: .tip }
> The 8250 also has an internal loop mode, enabled by bit 4 of the modem control register. It works in every
> connection mode and also connects the modem control outputs to the modem status inputs. While it is on, bytes from
> the terminal or the input file are not received.

## Programming reference

This section lists the port addresses and registers, explains the baud rate timing, and ends with an example that
sends text to COM1.

### Ports and interrupts

Both ports use the same eight registers, starting at their base address.

| Port | Base address | Registers | IRQ | Interrupt vector |
|:-----|:-------------|:----------|:----|:-----------------|
| COM1 | `3F8h` | `3F8h`–`3FFh` | 4 | `0Ch` |
| COM2 | `2F8h` | `2F8h`–`2FFh` | 3 | `0Bh` |

The port requests an interrupt only while bit 3 (OUT2) of the modem control register is 1, as on the IBM adapter.

### Registers

The register at each offset depends on the read or write direction and on the divisor latch access bit (DLAB), which
is bit 7 of the line control register.

| Offset | Read | Write | With DLAB = 1 |
|:-------|:-----|:------|:--------------|
| 0 | Receive buffer. Returns `00h` when empty. | Transmit holding register | Divisor low byte |
| 1 | Interrupt enable | Interrupt enable, bits 3–0 | Divisor high byte |
| 2 | Interrupt identification | Ignored | — |
| 3 | Line control | Line control | — |
| 4 | Modem control | Modem control, bits 4–0 | — |
| 5 | Line status | Ignored | — |
| 6 | Modem status | Ignored | — |
| 7 | Scratch | Scratch | — |

The interrupt enable register selects the events that raise an interrupt. The interrupt identification register
reports the highest-priority pending event.

| Interrupt enable bit | Event | Identification value | Cleared by |
|:---------------------|:------|:---------------------|:-----------|
| 2 | Overrun | `06h` | Reading line status |
| 0 | Byte received | `04h` | Reading the receive buffer |
| 1 | Transmit holding register empty | `02h` | Reading `02h` or writing a byte |
| 3 | Modem status change | `00h` | Reading modem status |
| — | Nothing pending | `01h` | — |

The status and control registers use these bits.

| Register | Bits |
|:---------|:-----|
| Line control | Bits 1–0: 5, 6, 7, or 8 data bits. Bit 2: 2 stop bits (1.5 with 5 data bits). Bit 3: parity bit on. Bit 7: DLAB. |
| Modem control | Bit 0 DTR, bit 1 RTS, bit 2 OUT1, bit 3 OUT2 (interrupt enable), bit 4 internal loop mode |
| Line status | Bit 0: byte received. Bit 1: overrun, cleared when read. Bit 5: transmit holding register empty. Bit 6: transmitter empty. |
| Modem status | Bit 4 CTS, bit 5 DSR, bit 6 RI, bit 7 DCD. Bits 3–0 flag changes and clear when read. |

With a terminal, files, or the loopback connected, the port reports CTS, DSR, and DCD, so modem status reads `B0h`. In internal loop mode, DTR appears as DSR,
RTS as CTS, OUT1 as RI, and OUT2 as DCD. The parity bit lengthens each character, but no parity is computed or
checked. Line status bits 2–4 (parity, framing, break) are always 0. Line control bits 4–6 (parity type and break) are stored but have
no effect.

### Baud rate and timing

The divisor sets the speed: baud rate = 115200 / divisor. For example, divisor `0Ch` gives 9600 baud and `60h` gives
1200 baud. One character takes a start bit, the data bits, the optional parity bit, and the stop bits. At 9600 baud
with 8 data bits, no parity, and 1 stop bit, a character takes about 1.04 ms, or about 4970 cycles of the
4.77 MHz CPU.

- Sending works even before a divisor is set. A divisor of 0 then counts as 1.
- Receiving starts only after the guest writes a nonzero divisor.
- A received byte that the guest doesn't read before the next one arrives is lost, and line status bit 1 reports the
  overrun.

### Send text to COM1

This program sets COM1 to 9600 baud with 8 data bits, no parity, and 1 stop bit, and sends `Hello, COM1!` with
CR LF. Run it as described in
[Assemble and run a program]({{ site.baseurl }}/ibmpcxt/as-8086#assemble-and-run-a-program).

```asm
.8086
org 100h

COM1 EQU 3F8h

start:
    xor ax, ax
    mov ds, ax
    cld

    mov dx, COM1 + 3
    mov al, 80h              ; LCR: DLAB = 1
    out dx, al
    mov dx, COM1
    mov al, 0Ch              ; divisor 000Ch = 9600 baud
    out dx, al
    inc dx
    xor al, al
    out dx, al
    mov dx, COM1 + 3
    mov al, 03h              ; LCR: 8 data bits, no parity, 1 stop bit
    out dx, al

    mov si, OFFSET message
next:
    lodsb
    or al, al
    jz done
    mov ah, al
    mov dx, COM1 + 5
wait_thr:
    in al, dx
    test al, 20h             ; LSR: THR empty?
    jz wait_thr
    mov al, ah
    mov dx, COM1
    out dx, al
    jmp next

done:
    mov dx, COM1 + 5
wait_sent:
    in al, dx
    test al, 40h             ; LSR: last byte sent?
    jz wait_sent
    cli
    hlt

message db 'Hello, COM1!', 0Dh, 0Ah, 0
```

In `TERMINAL` mode, `Hello, COM1!` appears in the COM1 terminal. In `FILES` mode, the output file holds the same
14 bytes. The final loop waits for line status bit 6, because the last character is still being shifted out when
the transmit holding register becomes empty. Without it, `hlt` would stop the computer before the last byte arrives.

## Configuration

Each serial port has its own settings. To change them, choose **Emulation → Settings...** and select
**PC serial port #1** (COM1) or **PC serial port #2** (COM2). The changes take effect when you open the computer next time.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 724px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-serial-settings.png" alt="Settings dialog with PC serial port #1 selected. The serial port is COM1, TERMINAL is connected to the port, and both file fields are empty.">
  <span class="circle" style="left: 21.57%; top: 66.05%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 41.53%; top: 20.7%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 55.89%; top: 27.74%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 52.65%; top: 34.78%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 52.65%; top: 45.55%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 89.46%; top: 95.65%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Plugin**. Select **PC serial port #1** or **PC serial port #2** under **Devices**. |
| <span class="circle">2</span> | **Serial port**. **COM1** (`3F8h`, IRQ 4) or **COM2** (`2F8h`, IRQ 3). Give the two serial devices different ports. |
| <span class="circle">3</span> | **What is connected to the port**. **TERMINAL**, **FILES**, or **LOOPBACK**, as described in [Choose a connection mode](#choose-a-connection-mode). |
| <span class="circle">4</span> | **File with bytes to receive**. Bytes the guest receives in `FILES` mode. An empty field means no input. |
| <span class="circle">5</span> | **File for transmitted bytes**. Bytes the guest sends in `FILES` mode. The file is overwritten when the computer opens. An empty field discards the bytes. |
| <span class="circle">6</span> | **Save**. Store the settings of all plugins. **Cancel** discards the changes. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#change-settings-in-a-terminal), choose
**Settings** on the main screen and select **PC serial port #1** in the list.

<figure class="guide-screenshot" style="--screenshot-width: 831px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-serial-settings-terminal.png" alt="Settings dialog in the terminal version with PC serial port #1 selected and its settings on the right side">
  <span class="circle" style="left: 21.68%; top: 61.34%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 25.09%; top: 26.84%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 25.09%; top: 34.4%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 44.58%; top: 44.33%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 47.83%; top: 44.33%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 80.32%; top: 86.87%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **PC serial port #1** or **PC serial port #2** under **Devices**. |
| <span class="circle">2</span> | **Serial port**. **COM1** (`3F8h`, IRQ 4) or **COM2** (`2F8h`, IRQ 3). Give the two serial devices different ports. |
| <span class="circle">3</span> | **What is connected to the port**. **TERMINAL**, **FILES**, or **LOOPBACK**, as described in [Choose a connection mode](#choose-a-connection-mode). |
| <span class="circle">4</span> | **File with bytes to receive**. Bytes the guest receives in `FILES` mode. An empty field means no input. |
| <span class="circle">5</span> | **File for transmitted bytes**. Bytes the guest sends in `FILES` mode. The file is overwritten when the computer opens. An empty field discards the bytes. |
| <span class="circle">6</span> | **Save**. Store the settings of all plugins. **Cancel** discards the changes. |

</div>
</div>

### Edit the configuration file

The same settings are in the `settings` tables of the `pc-serial-com1` and `pc-serial-com2` devices in
`config/IBMPCXT5160.toml`. Close the computer before you edit the file. This example keeps the bytes sent to COM1 in a
file:

```toml
[DEVICE.settings]
port = "COM1"
mode = "FILES"
output_file = "com1.bin"
```

| Setting | Type | Default | Valid values | Description |
|:--------|:-----|:--------|:-------------|:------------|
| `port` | `string` | `"COM1"` | `"COM1"`, `"COM2"` | Serial port. The preset sets `"COM2"` for `pc-serial-com2`. |
| `mode` | `string` | `"TERMINAL"` | `"TERMINAL"`, `"FILES"`, `"LOOPBACK"` | What is connected to the port. |
| `input_file` | `string` | None | Path to a file | Bytes to receive in `FILES` mode. |
| `output_file` | `string` | None | Path to a file | File for transmitted bytes in `FILES` mode. |

Relative paths start in the current directory. In automation, set the same names with `--set`, for example
`--set 'device:pc-serial-com1.mode="FILES"'`.
