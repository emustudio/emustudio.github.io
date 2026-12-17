---
layout: default
title: 'PC Serial Port'
nav_order: 21
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/pc-serial
---

{% include analytics.html category="IBMPCXT" %}

# PC Serial Port

PC Serial Port emulates the 8250 UART of the IBM Asynchronous Communications Adapter. The PC/XT preset installs two
of them: COM1 at `3F8h` and COM2 at `2F8h`. Each one is connected to its own VT100 terminal, so you can run DOS or
your own program over a serial line.

![8250 UART soldered to a serial interface card]({{ site.baseurl }}/assets/ibmpcxt/8250-uart.jpg)

[Photo by wdwd](https://commons.wikimedia.org/wiki/File:UART_8250_Microchip.jpg){:target="_blank"}, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/){:target="_blank"}.

- **TERMINAL** connects the port to a VT100 terminal window.
- **FILES** reads received bytes from one file and writes sent bytes to another.
- **LOOPBACK** returns every sent byte to the port's own receiver.
- The baud rate divisor sets the real transfer speed, measured in emulated CPU cycles.
- The port raises IRQ 4 (COM1) or IRQ 3 (COM2) through the [PC Interrupt Controller]({{ site.baseurl }}/ibmpcxt/pc-pic).
- The 8250 has no FIFO, and parity is not computed. Line status errors other than overrun never occur.

## Original manuals

- [IBM Personal Computer XT Technical Reference, including adapter diagrams and software listings](https://www.pcjs.org/documents/manuals/ibm/#pc-xt-model-5160){:target="_blank"}
- [DEC VT100 user and technical documentation](https://vt100.net/){:target="_blank"}

## Use DOS over COM1

PC DOS can move its console from the monitor to a serial port with the `ctty` command. This recipe moves it to the
COM1 terminal and back.

1. Boot PC DOS on the preset, as described in
   [Run PC DOS 2.00]({{ site.baseurl }}/ibmpcxt/software#boot-pc-dos-from-floppy), and wait for the `A>` prompt.
2. On the **Emulator** tab, double-click **VT100 (vt100-com1)** in **Peripheral devices**. The **COM1 Terminal**
   window opens.
3. Click the **IBM CGA display** window, type `ctty aux`, and press <kbd>Enter</kbd>. No new prompt appears on the
   CGA screen. Instead, the `A>` prompt appears in **COM1 Terminal**.
4. Click **COM1 Terminal**, type `ver`, and press <kbd>Ctrl</kbd>+<kbd>M</kbd>. DOS prints its version in the
   terminal.
5. Next, type `dir /w` and press <kbd>Ctrl</kbd>+<kbd>M</kbd>. The directory listing appears in the terminal.
6. To return the console to the monitor, type `ctty con` and press <kbd>Ctrl</kbd>+<kbd>M</kbd>. The `A>` prompt
   appears on the CGA screen again.

<figure class="guide-screenshot" style="--screenshot-width: 684px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-serial-vt100.png" alt="COM1 Terminal showing the PC DOS 2.00 version and a wide directory listing of drive A, ending with the A> prompt">
  <span class="circle" style="left: 10.2%; top: 8.4%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 52.3%; top: 18.3%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 14.3%; top: 28.2%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 51.2%; top: 77.6%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 8%; top: 87.6%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Typed command**. DOS echoes `ver` back over the serial line. The terminal itself doesn't echo keys. |
| <span class="circle">2</span> | **Command output**. The version text travels from the 8250 to the terminal byte by byte. |
| <span class="circle">3</span> | **Second command**. `dir /w` lists drive A: in five columns. |
| <span class="circle">4</span> | **End of the listing**. DOS ends each line with CR LF, which the VT100 interprets. |
| <span class="circle">5</span> | **Prompt**. DOS waits for the next command over COM1. |

{: .warning }
> Don't press <kbd>Enter</kbd> in **COM1 Terminal**. The VT100 sends LF (`0Ah`) for <kbd>Enter</kbd>, but DOS ends a
> command line only on CR (`0Dh`), which <kbd>Ctrl</kbd>+<kbd>M</kbd> sends. Keys without a character, such as the
> arrow keys, send nothing. If you pressed <kbd>Enter</kbd> by mistake, press <kbd>Ctrl</kbd>+<kbd>M</kbd> to finish
> the line.

The terminal window and its controls are described in [VT100 Window]({{ site.baseurl }}/brainduck/terminal#vt100-window).

## Choose a connection mode

The **Connection** setting decides where the port sends and receives bytes. The three modes are `TERMINAL`, `FILES`,
and `LOOPBACK`. The table compares them; the subsections explain each one.

| Mode | Sent bytes go to | Received bytes come from | Use it to |
|:-----|:-----------------|:-------------------------|:----------|
| `TERMINAL` | The connected VT100 window | Keys typed in the VT100 window | Work interactively over a serial line |
| `FILES` | The raw output file | The raw input file | Run serial programs with prepared input and keep the output |
| `LOOPBACK` | The port's own receiver | The port's own sent bytes | Test a serial program without a peer |

To change the mode, set **Connection** in the settings (see [Configuration](#configuration)), click **Save**, and
reopen the virtual computer.

### Talk to a VT100 terminal

`TERMINAL` is the preset mode. Each byte the guest sends appears in the VT100 window. Each key typed in that window
waits in an input queue of up to 4096 bytes and arrives at the guest at the programmed baud rate. When the queue is
full, further keys are lost and the overrun bit is set.

### Exchange data through files

`FILES` replaces the terminal with two files. The VT100 window stays connected but receives nothing, and typed keys
are ignored.

1. Prepare the **Raw input file** with the exact bytes the guest should receive. Leave the field empty if the guest
   receives nothing.
2. Set **Raw output file** to the file that should collect the sent bytes. Leave it empty to discard them.
3. Save the settings and reopen the virtual computer. The input file is read into memory, and the output file is
   created or truncated to zero length.
4. Run the program. After the guest programs a baud rate divisor, the input bytes arrive one by one at that rate.
   Each sent byte is written to the output file when its character time ends.

The input file must be a regular file. Otherwise, the computer doesn't open and reports `Input is not a regular file`.
A reset starts the input again from the first byte. After the last byte, no more data arrives.

For example, `dir > aux` at the DOS prompt writes the 1040-byte directory listing, with CR LF line ends, to the
output file.

{: .note }
> Input bytes flow as soon as the baud rate divisor is set, whether or not the guest reads them. With DOS, the divisor
> is already set when the prompt appears, so a multi-byte input file overruns the receiver before you type a command.
> `copy aux con` then fails with `Read fault error reading device AUX`. Use file input with programs that program the
> port and then read it continuously.

When the output file can't be written, the port drops the carrier: the modem status changes from `B0h` to `00h`, and
the settings dialog shows `Serial file error:` with the reason.

### Test with `LOOPBACK`

`LOOPBACK` connects the transmitter to the receiver, like a test plug that wires the transmit line to the receive
line. Each sent byte goes back into the input queue and arrives after one more character time. The VT100 window
receives nothing, and typed keys are ignored.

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

The connected port reports CTS, DSR, and DCD, so modem status reads `B0h`. In internal loop mode, DTR appears as DSR,
RTS as CTS, OUT1 as RI, and OUT2 as DCD. The parity bit lengthens each character, but no parity is computed or
checked. Line status bits 2–4 (parity, framing, break) are always 0.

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

In `TERMINAL` mode, `Hello, COM1!` appears in **COM1 Terminal**. In `FILES` mode, the output file holds the same
14 bytes. The final loop waits for line status bit 6, because the last character is still being shifted out when
the transmit holding register becomes empty. Without it, `hlt` would stop the computer before the last byte arrives.

## Configuration

Each serial port has its own settings. On the **Emulator** tab, select **PC Serial Port (pc-serial-com1)** or
**PC Serial Port (pc-serial-com2)** and click **Show settings...**.

<figure class="guide-screenshot" style="--screenshot-width: 437px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-serial-settings.png" alt="PC Serial Port settings with Serial port COM1, Connection TERMINAL, empty raw input and output files, and Cancel and Save buttons">
  <span class="circle" style="left: 68.6%; top: 12.4%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 68.6%; top: 27%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 68.6%; top: 41.9%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 68.6%; top: 57%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 78.9%; top: 70.2%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 59.7%; top: 87.6%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Serial port**. **COM1** (`3F8h`, IRQ 4) or **COM2** (`2F8h`, IRQ 3). Give the two serial devices different ports. |
| <span class="circle">2</span> | **Connection**. **TERMINAL**, **FILES**, or **LOOPBACK**, as described in [Choose a connection mode](#choose-a-connection-mode). |
| <span class="circle">3</span> | **Raw input file**. Bytes the guest receives in `FILES` mode. **Browse…** opens a file chooser. |
| <span class="circle">4</span> | **Raw output file**. Bytes the guest sends in `FILES` mode. The file is truncated when the computer opens. |
| <span class="circle">5</span> | **Note**. Changes apply after the virtual computer is reopened. After a failed write, a `Serial file error:` line appears above this note. |
| <span class="circle">6</span> | **Cancel** and **Save**. **Save** stores the settings in the computer configuration. |

| Setting | Default | Description |
|:--------|:--------|:------------|
| `port` | `"COM1"` | `"COM1"` or `"COM2"`. The preset sets `"COM2"` for `pc-serial-com2`. |
| `mode` | `"TERMINAL"` | `"TERMINAL"`, `"FILES"`, or `"LOOPBACK"`. |
| `inputFileName` | `""` | Raw input file for `FILES` mode. Empty means no input. |
| `outputFileName` | `""` | Raw output file for `FILES` mode. Empty discards sent bytes. |
