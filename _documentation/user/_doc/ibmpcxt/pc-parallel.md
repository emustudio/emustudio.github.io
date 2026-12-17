---
layout: default
title: 'PC Parallel Printer'
nav_order: 20
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/pc-parallel
---

{% include analytics.html category="IBMPCXT" %}

# PC Parallel Printer

PC Parallel Printer emulates the IBM parallel printer ports together with a printer that never runs out of paper.
It captures every byte that software prints. You can then save the bytes, print them as DOS text on a host printer,
or send them unchanged to a host print queue.

![IBM monochrome display and parallel printer adapter]({{ site.baseurl }}/assets/ibmpcxt/ibm-printer-adapter.jpg)

[Photo by German](https://commons.wikimedia.org/wiki/File:IBM_PC_Original_Monochrome_Display_and_Parallel_Printer_Adapter.jpg){:target="_blank"}, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/){:target="_blank"}.

- Three ports at `3BCh`, `378h`, and `278h`, all enabled in the preset. GLaBIOS names them LPT1, LPT2, and LPT3.
- Each port keeps up to 16 MiB of captured bytes in memory and can also append them to a capture file.
- **Print DOS text…** prints the capture as code page 437 text with page breaks; **Send raw bytes…** passes
  printer control codes to a compatible host queue.
- The printer completes each byte in 15 µs and can raise IRQ 7.
- There is no paper-out or offline state. The printer reports an error only when its buffer is full.

## Original manuals

- [IBM Personal Computer XT Technical Reference, including adapter diagrams and software listings](https://www.pcjs.org/documents/manuals/ibm/#pc-xt-model-5160){:target="_blank"}

## Print from DOS

PC DOS sends output to the printer device `PRN`, which is LPT1. This recipe prints a directory listing and checks
the result.

1. Boot PC DOS on the preset, as described in
   [Run PC DOS 2.00]({{ site.baseurl }}/ibmpcxt/software#boot-pc-dos-from-floppy), and wait for the `A>` prompt.
2. Type `dir > prn` and press <kbd>Enter</kbd>. DOS prints the listing instead of showing it, and the `A>` prompt
   returns.
3. Next, on the **Emulator** tab, double-click **PC Parallel Printer** in **Peripheral devices**. The
   **PC Parallel Printer** window opens with **I/O port** set to **3BCh**. It reports `1040 bytes captured`.
4. Click **Print DOS text…** to print the listing on a host printer, or **Save capture…** to keep the bytes in a
   file. The buttons are described in [PC Parallel Printer Window](#pc-parallel-printer-window).

To print a text file, use `copy` instead, for example `copy readme.txt prn`. The bytes go to the same capture.

{: .note }
> LPT1 is `3BCh`, not `378h`. During start-up, GLaBIOS probes `3BCh`, `378h`, and `278h` in this order and numbers
> the ports it finds. Its start-up screen lists them as `LPT [ 03BC 0378 0278 ]`, so `PRN` and `LPT1` use `3BCh`,
> `LPT2` uses `378h`, and `LPT3` uses `278h`. If you disable `3BCh`, `378h` becomes LPT1.

## Capture to a file

A capture file keeps the printed bytes after the virtual computer closes. Each port can have its own file.

1. On the **Emulator** tab, select **PC Parallel Printer** and click **Show settings...**. The settings are described
   in [Configuration](#configuration).
2. In the **3BCh** row, type a path in **Capture file** or click **Browse…**. Click **Save**.
3. Reopen the virtual computer. The file is created if it doesn't exist.
4. Print from the guest, for example with `dir > prn`. Each printed byte is appended to the file. The window
   still shows the bytes captured since the computer opened.

The file is never truncated, so output from earlier sessions stays at its start. Each enabled port needs its own
file, and the path must be a regular file. Otherwise, the computer doesn't open and reports the problem, for example
`Each printer port needs its own capture file`.

{: .warning }
> The in-memory capture holds at most 16 MiB per port, even with a capture file. When it is full, the printer stays
> busy and reports an error, and the window shows `· Buffer full`. Click **Clear capture…** to free the buffer;
> the capture file keeps its contents.

## PC Parallel Printer Window

The window shows what each port has captured and offers four ways to use the bytes. Open it by double-clicking
**PC Parallel Printer** on the **Emulator** tab. If all ports are disabled, emuStudio shows
`All printer ports are disabled.` instead.

<figure class="guide-screenshot" style="--screenshot-width: 515px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-parallel-window.png" alt="PC Parallel Printer window with I/O port 3BCh, 1040 bytes captured, and the Save capture, Print DOS text, Send raw bytes, and Clear capture buttons">
  <span class="circle" style="left: 37.9%; top: 24.4%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 26.7%; top: 50%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 13.3%; top: 94.4%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 37%; top: 94.4%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 61.9%; top: 94.4%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 86.5%; top: 94.4%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **I/O port**. Select an enabled port. The status and buttons below apply to this port. |
| <span class="circle">2</span> | **Status**. The number of bytes captured since the computer opened. It updates four times per second. `· Buffer full` or `· Capture file error:` with the reason can follow. |
| <span class="circle">3</span> | **Save capture…**. Save the captured bytes unchanged to a new file. If the file exists, emuStudio asks before it replaces it. The capture file of a port can't be chosen. |
| <span class="circle">4</span> | **Print DOS text…**. Open the host print dialog and print the bytes as text in a 10-point fixed-width font. See the list below. |
| <span class="circle">5</span> | **Send raw bytes…**. Choose a host print queue in **Send raw printer bytes** and send the bytes unchanged. Use this for printer control codes and graphics. |
| <span class="circle">6</span> | **Clear capture…**. After confirmation, empty the in-memory capture of the selected port. The capture file is not changed. |

The four buttons are available only when the selected port has captured bytes and no print job is running.

**Print DOS text…** converts the bytes as follows:

- Characters are decoded as code page 437, so box-drawing characters print correctly.
- CR, LF, and CR LF end a line. Lines longer than the page width wrap.
- Form feed (`0Ch`) starts a new page.
- Tab (`09h`) moves to the next multiple of 8 columns.
- Other control codes, including printer escape sequences, are dropped.

**Send raw bytes…** lists every host print queue on hosts with CUPS, such as Linux and macOS, and submits the job with
`lp -o raw`. On Windows, it lists only the queues that accept raw data. If no queue qualifies, emuStudio reports
`No system print queue accepts raw bytes.` After a successful job, it reports `Bytes submitted to` and the queue name.

{: .tip }
> Clear the capture before you print a new document. The buttons always use all bytes captured for the port.

## Programming reference

This section lists the port registers, explains the handshake, and ends with an example that prints text without
the BIOS.

### Registers

Each port has three registers at consecutive addresses.

| Address | Register | Read | Write |
|:--------|:---------|:-----|:------|
| Base (`3BCh`, `378h`, `278h`) | Data | The last byte written | Byte to print |
| Base + 1 | Status | Printer status bits, below | Ignored |
| Base + 2 | Control | Bits 4–0 as written, with bits 7–5 set | Control bits, below |

The status register reports the printer state. Bits 2–0 read as 0.

| Bit | Signal | Value in emuStudio |
|:----|:-------|:-------------------|
| 7 | BUSY, inverted | 1 when the printer can accept a byte: selected, not handshaking, and with buffer room |
| 6 | ACK, inverted | 0 during the 10 µs acknowledge pulse |
| 5 | Paper end | Always 0 |
| 4 | Select | 1 while control bits 2 and 3 are both 1 |
| 3 | ERROR, inverted | 1 while the buffer has room |

An idle, selected printer reads `D8h`.

The control register drives the printer. After a reset it is `0Ch` and reads back as `ECh`.

| Bit | Signal | Effect in emuStudio |
|:----|:-------|:--------------------|
| 0 | STROBE | Changing it from 0 to 1 prints the data byte when the printer can accept it |
| 1 | AUTO FEED | No effect |
| 2 | INIT, inverted | 0 cancels the current handshake and deselects the printer |
| 3 | SELECT IN | 1 selects the printer |
| 4 | IRQ enable | 1 raises IRQ 7 at the start of each acknowledge pulse |

### Handshake and interrupt

Each printed byte follows the same sequence.

1. The program writes the byte to the data register.
2. It sets control bit 0 and then clears it. The printer stores the byte and turns BUSY on.
3. After 5 µs, the acknowledge pulse starts, and status bit 6 drops to 0. With control bit 4 set, the port raises
   IRQ 7 (interrupt vector `0Fh`) through the [PC Interrupt Controller]({{ site.baseurl }}/ibmpcxt/pc-pic).
4. After 10 more µs, BUSY and ACK end. Status bit 7 returns to 1, and the printer accepts the next byte.

The whole cycle takes 15 µs, about 72 cycles of the 4.77 MHz CPU. All three ports share IRQ 7. A reset doesn't
clear the capture.

### Print text on LPT1

This program prints `Hello, printer!` followed by CR, LF, and a form feed on `3BCh`. Run it as described in
[Assemble and run a program]({{ site.baseurl }}/ibmpcxt/as-8086#assemble-and-run-a-program).

```asm
.8086
org 100h

LPT1 EQU 3BCh

start:
    xor ax, ax
    mov ds, ax
    cld
    mov si, OFFSET message
next:
    lodsb
    or al, al
    jz done
    mov dx, LPT1
    out dx, al               ; data register
    inc dx                   ; status register
wait_ready:
    in al, dx
    test al, 80h             ; bit 7 = 1: not busy
    jz wait_ready
    inc dx                   ; control register
    mov al, 0Dh              ; STROBE on, /INIT high, SELECT IN on
    out dx, al
    mov al, 0Ch              ; STROBE off
    out dx, al
    jmp next

done:
    cli
    hlt

message db 'Hello, printer!', 0Dh, 0Ah, 0Ch, 0
```

The **PC Parallel Printer** window then reports `18 bytes captured` for **3BCh**. With a capture file set, each run
appends the same 18 bytes to it.

## Configuration

The settings choose the enabled ports and their capture files. On the **Emulator** tab, select
**PC Parallel Printer** and click **Show settings...**.

<figure class="guide-screenshot" style="--screenshot-width: 439px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-parallel-settings.png" alt="PC Parallel Printer settings with ports 3BCh, 378h, and 278h enabled, empty capture file fields with Browse buttons, and Cancel and Save buttons">
  <span class="circle" style="left: 17.2%; top: 24.3%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 70.6%; top: 24.6%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 59.8%; top: 87.3%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Enabled port**. Clear a check box to remove the port. The BIOS then doesn't find it, and the remaining ports move up to lower LPT numbers. |
| <span class="circle">2</span> | **Capture file**. The file that collects the bytes printed on this port. **Browse…** opens a file chooser. Empty means memory only. |
| <span class="circle">3</span> | **Cancel** and **Save**. **Save** stores the settings. As the dialog note says, bytes are appended and changes apply after the computer is reopened. |

| Setting | Default | Description |
|:--------|:--------|:------------|
| `enabled3bc` | `true` | Enables the port at `3BCh`. |
| `enabled378` | `true` | Enables the port at `378h`. |
| `enabled278` | `true` | Enables the port at `278h`. |
| `captureFile3bc` | `""` | Capture file for `3BCh`. Bytes are appended. |
| `captureFile378` | `""` | Capture file for `378h`. Bytes are appended. |
| `captureFile278` | `""` | Capture file for `278h`. Bytes are appended. |
