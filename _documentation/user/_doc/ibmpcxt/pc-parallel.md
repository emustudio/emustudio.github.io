---
layout: default
title: 'PC parallel printer'
nav_order: 20
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/pc-parallel
---

{% include analytics.html category="IBMPCXT" %}

# PC parallel printer

PC parallel printer emulates the IBM parallel printer ports together with a printer that never runs out of paper.
It keeps every byte that software prints. You can then save the bytes, print them as text on a printer of your
computer, or send them unchanged to a printer that understands their control codes.

![IBM monochrome display and parallel printer adapter]({{ site.baseurl }}/assets/ibmpcxt/ibm-printer-adapter.jpg)

[Photo by German](https://commons.wikimedia.org/wiki/File:IBM_PC_Original_Monochrome_Display_and_Parallel_Printer_Adapter.jpg){:target="_blank"}, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/){:target="_blank"}.

- Three ports at `3BCh`, `378h`, and `278h`, all installed in the preset. GLaBIOS names them LPT1, LPT2, and LPT3.
- Each port keeps up to 16 MiB of printed bytes in memory and can also append them to an output file.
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
3. Next, on the **Emulator** tab, double-click **PC parallel printer** in **Peripheral devices**. The
   **PC parallel printer** window opens with **I/O port** set to **3BCh**. It reports `1040 bytes printed`.
4. Click **Print text...** to print the listing on a printer, or **Save...** to keep the bytes in a file. The buttons are
   described in [PC parallel printer window](#pc-parallel-printer-window).

To print a text file, use `copy` instead, for example `copy readme.txt prn`. The bytes go to the same port.

{: .note }
> LPT1 is `3BCh`, not `378h`. During start-up, GLaBIOS probes `3BCh`, `378h`, and `278h` in this order and numbers
> the ports it finds. Its start-up screen lists them as `LPT [ 03BC 0378 0278 ]`, so `PRN` and `LPT1` use `3BCh`,
> `LPT2` uses `378h`, and `LPT3` uses `278h`. If you turn off `3BCh`, `378h` becomes LPT1.

<span id="capture-to-a-file"></span>

## Print to a file

An output file keeps the printed bytes after the computer closes. Each port can have its own file.

1. Choose **Emulation → Settings...** and select **PC parallel printer**. The dialog is shown in
   [Configuration](#configuration).
2. Type a path in **File for bytes printed to port 3BCh** or click **Browse...**. Click **Save**.
3. Exit emuStudio and open the computer again. emuStudio creates the file if it doesn't exist.
4. Print from the guest, for example with `dir > prn`. Each printed byte is appended to the file. The window
   still shows the bytes printed since the computer opened.

emuStudio never empties the file, so output from earlier sessions stays at its start.

If a file can't be used, an error dialog appears when the computer opens. The computer still runs, and the port keeps
the bytes only in memory. In automation, the run fails instead. These are the usual reasons:

| Message | Solution |
|:--------|:---------|
| `output_file_378: Each port needs its own file: ...` | Two ports have the same file. Choose another one. |
| `output_file_378: Not a regular file: ...` | The path is a directory or a device. Choose a file. |

{: .warning }
> The memory holds at most 16 MiB per port, even with an output file. When it is full, the printer stays busy and reports
> an error, and the window shows `, the buffer is full`. Click **Clear** to free the memory; the output file keeps its
> contents.

## PC parallel printer window

The window shows how much each port has printed and offers four ways to use the bytes. Open it by double-clicking
**PC parallel printer** on the **Emulator** tab. If no port is installed, the device has no window.

<figure class="guide-screenshot" style="--screenshot-width: 438px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-parallel-window.png" alt="PC parallel printer window with I/O port 3BCh, 1040 bytes printed, and the Save, Print text, Send to a printer, and Clear buttons">
  <span class="circle" style="left: 36%; top: 22.6%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 35%; top: 50%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 10.5%; top: 97%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 32%; top: 97%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 62.5%; top: 97%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 89.5%; top: 97%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **I/O port**. Select an installed port. The status and buttons below apply to this port. |
| <span class="circle">2</span> | **Status**. The number of bytes printed since the computer opened or since the last **Clear**. It updates four times per second. `, the buffer is full` or `, cannot write the output file: ...` can follow. |
| <span class="circle">3</span> | **Save...**. Save the printed bytes unchanged to a file. You can't choose the output file of a port. |
| <span class="circle">4</span> | **Print text...**. Open the print dialog of your system and print the bytes as text. See [Print the bytes as text](#print-the-bytes-as-text). |
| <span class="circle">5</span> | **Send to a printer...**. Choose a printer and send the bytes unchanged. See [Send the bytes to a printer](#send-the-bytes-to-a-printer). |
| <span class="circle">6</span> | **Clear**. After confirmation, remove the bytes of the selected port from memory. The output file doesn't change. |

The four buttons work only when the selected port has printed bytes and no print job is running.

{: .tip }
> Click **Clear** before you print a new document. The buttons always use all bytes of the port.

Two buttons print on a real printer: **Print text...** and **Send to a printer...**. The first one suits plain text on any
printer. The second one suits output with control codes or graphics on a printer that understands them.

### Print the bytes as text

**Print text...** prints the bytes in a 10-point fixed-width font. It converts them as follows:

- Characters are decoded as code page 437, so box-drawing characters print correctly.
- CR, LF, and CR LF end a line. Lines longer than the page width wrap.
- Form feed (`0Ch`) starts a new page.
- Tab (`09h`) moves to the next multiple of 8 columns.
- Other control codes, including printer escape sequences, are dropped.

If your system has no printer, emuStudio shows `This computer has no printer.`

### Send the bytes to a printer

**Send to a printer...** sends the original bytes, including control codes. Select the printer in the **Printer** list of the
**Print** dialog. On systems with CUPS, such as Linux and macOS, the list has all printers, and emuStudio submits the job
with `lp -o raw`. On Windows, it has only the printers that accept raw data. If there is none, emuStudio shows
`This computer has no printer which accepts the original bytes.`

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
   IRQ 7 (interrupt vector `0Fh`) through the [8259A PIC]({{ site.baseurl }}/ibmpcxt/pc-pic).
4. After 10 more µs, BUSY and ACK end. Status bit 7 returns to 1, and the printer accepts the next byte.

The whole cycle takes 15 µs, about 72 cycles of the 4.77 MHz CPU. All three ports share IRQ 7. A reset doesn't
remove the printed bytes.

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

The **PC parallel printer** window then reports `18 bytes printed` for **3BCh**. With an output file set, each run
appends the same 18 bytes to it.

## Configuration

The settings choose the installed ports and their output files. To change them, choose **Emulation → Settings...** and
select **PC parallel printer**. The changes take effect when you open the computer next time.

<figure class="guide-screenshot" style="--screenshot-width: 737px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-parallel-settings.png" alt="Settings dialog with PC parallel printer selected. The printer ports 3BCh, 378h, and 278h are installed, and their output file fields are empty.">
  <span class="circle" style="left: 24.6%; top: 50.6%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 63.5%; top: 19.7%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 75%; top: 30%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 76%; top: 95.8%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Plugin**. Select **PC parallel printer** under **Devices**. |
| <span class="circle">2</span> | **Printer port 3BCh is installed**. Clear it to remove the port. The BIOS then doesn't find it, and the remaining ports move up to lower LPT numbers. Ports 378h and 278h have the same option. |
| <span class="circle">3</span> | **File for bytes printed to port 3BCh**. Printed bytes are appended to this file. An empty field keeps them only in memory. Ports 378h and 278h have the same field. |
| <span class="circle">4</span> | **Save**. Store the settings of all plugins. **Cancel** discards the changes. |

### Edit the configuration file

The same settings are in the `settings` table of the `pc-parallel` device in `config/IBMPCXT5160.toml`. Close the computer
before you edit the file. This example leaves only LPT1 and appends its output to a file:

```toml
[DEVICE.settings]
enabled_3bc = true
enabled_378 = false
enabled_278 = false
output_file_3bc = "printer.txt"
```

| Setting | Default | Valid values | Description |
|:--------|:--------|:-------------|:------------|
| `enabled_3bc`, `enabled_378`, `enabled_278` | `true` | `true`, `false` | Installs the port at `3BCh`, `378h`, or `278h`. |
| `output_file_3bc`, `output_file_378`, `output_file_278` | None | Path to a file | File for bytes printed to the port. Bytes are appended. |

Relative paths start in the current directory. In automation, set the same names with `--set`, for example
`--set 'device:pc-parallel.output_file_3bc="printer.txt"'`.
