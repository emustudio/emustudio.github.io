---
layout: default
title: Device "88-pio"
nav_order: 11
parent: MITS Altair8800
permalink: /altair8800/88-pio
---

{% include analytics.html category="Altair8800" %}

# MITS 88-PIO and 88-4PIO parallel interfaces

The `88-pio` plugin emulates two boards that connect parallel peripherals to the CPU. A parallel board transfers eight
bits at a time and coordinates each transfer with handshake signals. This page describes both boards, their windows,
programming, and settings.

The boards differ in how flexible they are:

- **88-PIO** has one 8-bit input and one 8-bit output, each with its own latch (Intel 8212).
- **88-4PIO** has up to four Motorola 6820 Peripheral Interface Adapters (PIAs). Each PIA has two 8-bit channels, and
  each line can be an input or an output.

The default board is 88-4PIO, which the bundled computers use for the
[MITS hard disk]({{ site.baseurl }}/altair8800/88-hdsk#mits-hard-disk-mode). Select 88-PIO for software written for the
older board.

![Original MITS 88-PIO S-100 board with two Intel 8212 chips and a parallel connector]({{ site.baseurl }}/assets/altair8800/88-pio-board.jpg){: style="max-width: 640px; width: 100%;" }

*Original 88-PIO board. Photo from the [deramp.com hardware archive][hardware-photos]{:target="_blank"}.*

![MITS 88-4PIO S-100 board populated with four Motorola 6820 PIAs and ribbon cables]({{ site.baseurl }}/assets/altair8800/88-4pio-board.jpg){: style="max-width: 640px; width: 100%;" }

*88-4PIO board populated with four PIAs. Photo from the [deramp.com hardware archive][hardware-photos]{:target="_blank"}.*

<span id="original-manual"></span>

## Original manuals

- [MITS 88-PIO Parallel I/O Board Documentation (1975, PDF)][manual]{:target="_blank"}

<span id="open-and-use-the-device"></span>

## 88-PIO Window

In **Emulator → Peripheral devices**, select **MITS 88-PIO** and choose **Show device...**. The content of the window
depends on the selected board.

With the 88-4PIO, the window lists all channels at the top. Click a channel to see its details below.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 511px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-pio-gui.png" alt="88-4PIO window with the list of channels and the details of PIA 1, side A">
  <span class="circle" style="left: 63.24%; top: 4.36%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 16.86%; top: 9.17%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 52.68%; top: 53.85%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 25.86%; top: 56.37%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 91.23%; top: 64.9%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 52.68%; top: 75%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 16.08%; top: 85.58%;" aria-hidden="true">7</span>
  <span class="circle" style="left: 97.98%; top: 96.75%;" aria-hidden="true">8</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Connection**. Read the name of the connected peripheral, the CPU ports of the board, and the interrupt. |
| <span class="circle">2</span> | **Channels**. Compare the registers of all channels, and click a channel to see its details. The lamp is lit when the channel requests an interrupt. |
| <span class="circle">3</span> | **Control register**. Read the value that a program gets from the control port. |
| <span class="circle">4</span> | **Data port accesses**. See whether the second port of the channel leads to the direction register or to the data. |
| <span class="circle">5</span> | **Lines C1 and C2**. See the flags of the handshake lines, whether they can interrupt, and which edge sets the flag. |
| <span class="circle">6</span> | **Input pins and output pins**. Read the current level of the eight lines. |
| <span class="circle">7</span> | **Direction**. See which lines are outputs (1) and which are inputs (0). |
| <span class="circle">8</span> | **Always on top**. Keep the window above the other windows. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **MITS 88-PIO** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window.

<figure class="guide-screenshot" style="--screenshot-width: 732px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-pio-terminal.png" alt="88-4PIO window in the terminal version with the list of channels and the details of PIA 1, side A">
  <span class="circle" style="left: 61.4%; top: 8.1%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 25.7%; top: 25.8%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 24.5%; top: 52.4%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 61.7%; top: 54.9%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 88.7%; top: 59.7%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 46.9%; top: 71.8%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 74%; top: 79.1%;" aria-hidden="true">7</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Connection**. Read the name of the connected peripheral, the CPU ports of the board, and the interrupt. |
| <span class="circle">2</span> | **Channels**. Compare the registers of all channels. Press <kbd>Space</kbd> on a channel to see its details. The lamp `●` is lit when the channel requests an interrupt. |
| <span class="circle">3</span> | **Control register**. Read the value that a program gets from the control port. |
| <span class="circle">4</span> | **Data port accesses**. See whether the second port of the channel leads to the direction register or to the data. |
| <span class="circle">5</span> | **Lines C1 and C2**. See the flags of the handshake lines, whether they can interrupt, and which edge sets the flag. |
| <span class="circle">6</span> | **Input pins and output pins**. Read the current level of the eight lines. |
| <span class="circle">7</span> | **Direction**. See which lines are outputs (1) and which are inputs (0). |

</div>
</div>

### Operate the 88-PIO by hand

The 88-PIO window shows the latches and lets you act as the connected device. Use it to test a program without any
peripheral.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 365px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-pio-8212-gui.png" alt="88-PIO window with status lamps, latches and controls of the connected device">
  <span class="circle" style="left: 27.44%; top: 4.32%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 18.67%; top: 27.41%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 20.86%; top: 47.33%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 72.24%; top: 76.74%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 45.94%; top: 83.96%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 97.17%; top: 96.39%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Connection**. Read the CPU ports of the board and the interrupt. |
| <span class="circle">2</span> | **Status**. See the ready flags that the program reads and the interrupts it enabled. |
| <span class="circle">3</span> | **Latches**. Read the last byte received from the device and the last byte written by the program. |
| <span class="circle">4</span> | **Input byte and Strobe input**. Enter a byte and send it to the board, as the device would do. |
| <span class="circle">5</span> | **Output device ready**. Turn it on to tell the program that the device took the output byte. |
| <span class="circle">6</span> | **Always on top**. Keep the window above the other windows. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **MITS 88-PIO** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window.

<figure class="guide-screenshot" style="--screenshot-width: 552px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-pio-8212-terminal.png" alt="88-PIO window in the terminal version with status lamps, latches, and controls of the connected device">
  <span class="circle" style="left: 40.6%; top: 14.4%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 3.1%; top: 31.2%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 42.2%; top: 58%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 59%; top: 79.5%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 43.9%; top: 84.9%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Connection**. Read the CPU ports of the board and the interrupt. |
| <span class="circle">2</span> | **Status**. See the ready flags that the program reads and the interrupts it enabled. |
| <span class="circle">3</span> | **Latches**. Read the last byte received from the device and the last byte written by the program. |
| <span class="circle">4</span> | **Input byte and Strobe input**. Enter a byte and send it to the board, as the device would do. |
| <span class="circle">5</span> | **Output device ready**. Press <kbd>Space</kbd> to turn it on, which tells the program that the device took the output byte. |

</div>
</div>

## Original 88-PIO

The 88-PIO uses two CPU ports: the first one for the status and interrupts, the second one for data. The first port must
be an even number from `00h` to `FEh`. The default is `04h`.

| Address | Read | Write |
|---|---|---|
| `04h` | Status: bit 1 = input ready, bit 0 = output ready | Interrupt enables: bit 1 = input, bit 0 = output |
| `05h` | Input latch; clears input-ready status | Output latch; clears output-ready status |

- **Peripheral to CPU.** The board sets **input ready** when the peripheral sends a byte and clears it when the CPU
  reads that byte. The board holds only one input byte, so a new byte replaces any unread byte.
- **CPU to peripheral.** The board clears **output ready** when the CPU writes a byte and sets it when the peripheral
  reads that byte.

Reset clears both stored bytes and both ready flags, and disables the board's interrupts.

This program waits for a byte from the device and sends it back:

```asm
wait:
in 4           ; read the status
ani 2          ; input ready?
jz wait
in 5           ; read the byte, clear the flag
out 5          ; send it back
hlt
```

To try it, run the program, enter `0x41` in **Input byte**, and click **Strobe input**. The program halts and the output
latch changes to `0x41`.

## 88-4PIO

The 88-4PIO uses four CPU ports for each PIA. The first port of the board must be a multiple of 16, from `00h` to `F0h`.
The default is `A0h`. With two PIAs, which is also the default, the board uses these ports:

| Channel | Control port | Pin settings / data port |
|---|---|---|
| PIA 1 A | `A0h` | `A1h` |
| PIA 1 B | `A2h` | `A3h` |
| PIA 2 A | `A4h` | `A5h` |
| PIA 2 B | `A6h` | `A7h` |

The first port of a channel is the control register. The second port has two meanings, which bit 2 of the control
register selects: 0 selects the direction of the lines, 1 selects the data.

### Send a byte

To send `55h` from PIA 1 B, first set the direction of the lines, then write the data.

1. **Select pin settings.** Write `00h` to `A2h` to clear bit 2.
2. **Set all eight pins to output.** Write `FFh` to `A3h`. Each `1` makes the corresponding pin an output.
   A `0` makes it an input.
3. **Send the byte.** Write `04h` to `A2h` to set bit 2, then write `55h` to `A3h`.

```asm
xra a
out 0A2h       ; select pin settings
mvi a, 0FFh
out 0A3h       ; all eight bits are outputs
mvi a, 04h
out 0A2h       ; select data
mvi a, 55h
out 0A3h
hlt
```

After the program halts, click **PIA 1, side B** in the [device window](#88-pio-window). The output pins
show `0x55`.

### Use the control register {#control-register}

Besides selecting the second port, the control register sets the handshake lines C1 and C2 of the channel and reports
their flags.

| Bit | Meaning |
|---|---|
| `D7` | Flag of C1, read only. Set by an active edge, cleared when the program reads data. |
| `D6` | Flag of C2, read only. Used only when C2 is an input. |
| `D5` | Direction of C2: 0 = input, 1 = output |
| `D4 D3` | C2 as an input: `D4` selects the edge (0 = falling, 1 = rising) and `D3` enables the interrupt.<br>C2 as an output: `00` = handshake, `01` = short pulse, `10` = low, `11` = high |
| `D2` | Second port: 0 = direction, 1 = data |
| `D1` | Active edge of C1: 0 = falling, 1 = rising |
| `D0` | Interrupt of C1: 1 = enabled |

An output C2 in the handshake or pulse mode reacts to reading data on side A, and to writing data on side B. In the
handshake mode it stays low until an active edge of C1.

Reset clears the control settings and stored output, switches all lines to inputs, and sets the input to `FFh`.

### Connect a peripheral

One device can use the lines of the board. The bundled computers connect the
[MITS hard-disk controller]({{ site.baseurl }}/altair8800/88-hdsk#mits-hard-disk-mode), which needs at least two PIAs.
In a custom computer, connect `88-hdsk` to `88-pio` in the computer schema.

## Configuration

To select the board and its CPU ports, choose **Emulation → Settings...** and select **MITS 88-PIO**. The changes take
effect when you open the computer next time.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 680px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-pio-settings.png" alt="Settings dialog with MITS 88-PIO selected, showing the board, CPU port, number of chips and interrupt">
  <span class="circle" style="left: 19.73%; top: 37.36%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 39.58%; top: 19.38%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 46.64%; top: 29.72%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 56.35%; top: 45.16%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 50.47%; top: 63.14%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 88.78%; top: 96.55%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **MITS 88-PIO** under **Devices**. |
| <span class="circle">2</span> | **Board**. Choose 88-4PIO or 88-PIO. The dialog fills in the usual first port of the board. |
| <span class="circle">3</span> | **First CPU port**. Enter the first port of the board. |
| <span class="circle">4</span> | **Number of 6820 chips**. Choose how many PIAs the 88-4PIO has. |
| <span class="circle">5</span> | **Interrupt vector**. Choose the `RST` instruction sent to the CPU. |
| <span class="circle">6</span> | **Save**. Save the settings to the computer configuration file. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#change-settings-in-a-terminal), choose
**Settings** on the main screen and select **MITS 88-PIO** in the list.

<figure class="guide-screenshot" style="--screenshot-width: 921px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-pio-settings-terminal.png" alt="Settings dialog in the terminal version with MITS 88-PIO selected and its settings on the right side">
  <span class="circle" style="left: 13.81%; top: 42.73%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 26.55%; top: 12.29%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 26.55%; top: 28.19%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 26.55%; top: 52.42%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 26.55%; top: 76.66%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 82.25%; top: 88.78%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **MITS 88-PIO** under **Devices**. |
| <span class="circle">2</span> | **Board**. Choose 88-4PIO or 88-PIO. The dialog fills in the usual first port of the board. |
| <span class="circle">3</span> | **First CPU port**. Enter the first port of the board. |
| <span class="circle">4</span> | **Number of 6820 chips**. Choose how many PIAs the 88-4PIO has. |
| <span class="circle">5</span> | **Interrupt vector**. Choose the `RST` instruction sent to the CPU. |
| <span class="circle">6</span> | **Save**. Save the settings to the computer configuration file. |

</div>
</div>

{: .warning}
Two devices cannot use the same CPU port. If they do, the computer does not open.

### Configuration file

The same settings are in the `settings` table of the device in the computer configuration file.

|---
|Name | Type | Default value | Valid values | Description
|-|:-----|-|-|-
|`board_type` | `string` | `"88-4PIO"` | `"88-4PIO"`, `"88-PIO"` | Emulated board
|`base_port` | `integer` | `0xA0` for 88-4PIO, `0x04` for 88-PIO | 88-4PIO: multiples of 16 from `0x00` to `0xF0`; 88-PIO: even numbers from `0x00` to `0xFE` | First CPU port
|`pia_count` | `integer` | 2 | 1–4 | Number of PIAs of the 88-4PIO
|`interrupt_vector` | `integer` | 7 | 0–7 | Number of the `RST` instruction sent when the board requests an interrupt
|---

For example, these settings select the 88-PIO at its default ports:

```toml
[DEVICE.settings]
board_type = "88-PIO"
base_port = 0x04
```

[manual]: https://deramp.com/downloads/altair/hardware/MITS%2088-PIO.pdf
[hardware-photos]: https://deramp.com/downloads/mfe_archive/010-S100%20Computers%20and%20Boards/00-MITS/10-MITS%20S100%20Boards/88-PIO%20Parallel%20IO/
