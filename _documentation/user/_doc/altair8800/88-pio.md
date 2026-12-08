---
layout: default
title: Device "88-pio"
nav_order: 11
parent: MITS Altair8800
permalink: /altair8800/88-pio
---

{% include analytics.html category="Altair8800" %}

# MITS 88-PIO and 88-4PIO parallel interfaces

The MITS **88-PIO** and **88-4PIO** were S-100 expansion boards for connecting an Altair to parallel peripherals.
They transferred data over eight signal lines at a time, with handshake signals coordinating the computer and the
peripheral. The original 88-PIO had separate eight-bit input and output ports; the 88-4PIO used Motorola 6820
Peripheral Interface Adapters (PIAs), allowing each data line to be configured as an input or output.

![Original MITS 88-PIO S-100 board with two Intel 8212 chips and a parallel connector]({{ site.baseurl }}/assets/altair8800/88-pio-board.jpg){: style="max-width: 640px; width: 100%;" }

*Original 88-PIO board. Photo from the [deramp.com hardware archive][hardware-photos]{:target="_blank"}.*

![MITS 88-4PIO S-100 board populated with four Motorola 6820 PIAs and ribbon cables]({{ site.baseurl }}/assets/altair8800/88-4pio-board.jpg){: style="max-width: 640px; width: 100%;" }

*88-4PIO board populated with four PIAs. Photo from the [deramp.com hardware archive][hardware-photos]{:target="_blank"}.*

The `88-pio` plugin supports two boards: the original Intel 8212-based **88-PIO**, with separate input and output
latches, and the Motorola 6820-based **88-4PIO**, with two eight-bit channels per PIA. The default board is 88-4PIO.
Select the board expected by the guest software and avoid conflicts with other devices' CPU ports.

The **CPU base port** is the first I/O address the CPU uses to access the board. The board uses consecutive addresses
starting there. To see or change it, open **Emulator → Peripheral devices**, select `88-pio`, click **Show settings...**,
and open the [**Connection with CPU**](#connection-with-cpu) tab. If you edit the computer config file, use
[`basePort`](#configuration-file).

<span id="original-manual"></span>

## Original manuals

- [MITS 88-PIO Parallel I/O Board Documentation (1975, PDF)][manual]{:target="_blank"}

<span id="open-and-use-the-device"></span>

## 88-PIO Window

In **Emulator → Peripheral devices**, select `88-pio` and choose **Show device…**. Use the 88-4PIO window to inspect
the connected peripheral and the selected channel’s status.

![88-4PIO status window with numbered attached device, channel and registers]({{ site.baseurl }}/assets/altair8800/88-pio-gui.png){: style="max-width: 507px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Attached device**. Identify the board’s connected peripheral. |
| <span class="circle">2</span> | **Channel**. Select the PIA channel to inspect. |
| <span class="circle">3</span> | **Registers**. Inspect data, direction, control, and handshake state for the selected channel. |

The original 88-PIO uses separate input and output latches instead of PIA channels:

![Original 88-PIO window with numbered latches and manual handshake controls]({{ site.baseurl }}/assets/altair8800/88-pio-8212-gui.png){: style="max-width: 503px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Attached device**. Identify the peripheral connected to the original 88-PIO board. |
| <span class="circle">2</span> | **Latches and status**. Inspect the input/output latches and handshake flags. |
| <span class="circle">3</span> | **Input byte**. Enter a byte to present at the input. |
| <span class="circle">4</span> | **Strobe input**. Latch the entered byte as a new peripheral input. |
| <span class="circle">5</span> | **Output device ready**. Set the peripheral’s output-ready handshake input. |

## Original 88-PIO

The original 88-PIO uses the base port for status and interrupt control, and the next port for data.
The base port must be an even address from `00h` through `FEh`. The default is `04h` (`0x04` in settings).

| Address | Read | Write |
|---|---|---|
| `04h` | Status: bit 1 = input ready, bit 0 = output ready | Interrupt enables: bit 1 = input, bit 0 = output |
| `05h` | Input latch; clears input-ready status | Output latch; clears output-ready status |

- **Peripheral to CPU.** The board sets **input ready** when the peripheral sends a byte and clears it when the CPU
  reads that byte. The board holds only one input byte, so a new byte replaces any unread byte.
- **CPU to peripheral.** The board clears **output ready** when the CPU writes a byte and sets it when the peripheral
  reads that byte.

Reset clears both stored bytes and both ready flags, and disables the board's interrupts.

## 88-4PIO

In [**Connection with CPU**](#connection-with-cpu), set **CPU base port** to the first I/O address for the board.
Choose a hexadecimal address ending in `0` (`0x00`, `0x10`, `0x20`, and so on through `0xF0`). The default is `0xA0`.

In [**General settings**](#general-settings), **Populated PIAs** sets how many adapters the board has. Each adapter
uses four consecutive ports. With the default two adapters, PIA 1 uses `A0h` through `A3h`, and PIA 2 uses
`A4h` through `A7h`.

| Channel | Control port | Pin settings / data port |
|---|---|---|
| PIA 1 A | `A0h` | `A1h` |
| PIA 1 B | `A2h` | `A3h` |
| PIA 2 A | `A4h` | `A5h` |
| PIA 2 B | `A6h` | `A7h` |

Each channel has two ports. Bit 2 of the control port selects what the second port does. Clear it to configure the
pins, or set it to transfer data.

Use the following steps to send `55h` from PIA 1 B at the default addresses.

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

The control port also configures handshake signals and interrupts. Reset clears the control settings and stored
output, switches all pins to input, and sets the input byte to `FFh`.

A connected peripheral can exchange data and handshake signals with the board. To use the
[MITS hard-disk controller]({{ site.baseurl }}/altair8800/88-hdsk#mits-hard-disk-mode), select **88-4PIO** with at least
two populated PIAs and connect `88-hdsk` to `88-pio` in the computer schema.

## Configuration

### Settings dialog

Select `88-pio` in the device list and click **Show settings...**. Its three tabs are shown below.

### General settings

![88-PIO general settings with numbered board model, PIA count and Save button]({{ site.baseurl }}/assets/altair8800/88-pio-settings-general-settings.png){: style="max-width: 534px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Board**. Select original 88-PIO or 88-4PIO emulation. |
| <span class="circle">2</span> | **Populated PIAs**. Set how many PIAs the 88-4PIO board contains. |
| <span class="circle">3</span> | **Save**. Save the plugin settings; reopen the virtual computer to initialize it. |

### Connection with CPU

![88-PIO CPU connection settings with numbered base port, defaults and channel mapping]({{ site.baseurl }}/assets/altair8800/88-pio-settings-connection-with-cpu.png){: style="max-width: 534px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **CPU base port**. Set the first port claimed by the selected board. |
| <span class="circle">2</span> | **Set default**. Restore the selected model’s standard base port. |
| <span class="circle">3</span> | **Port map**. Review the CPU ports and channel registers derived from the base port. |
| <span class="circle">4</span> | **Save**. Save the mapping; reopen the virtual computer to apply it. |

### Interrupts

![88-PIO interrupt settings with numbered RST vector and default button]({{ site.baseurl }}/assets/altair8800/88-pio-settings-interrupts.png){: style="max-width: 534px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Interrupt vector**. Choose the RST vector used for board interrupts. |
| <span class="circle">2</span> | **Set default**. Restore the standard interrupt vector. |
| <span class="circle">3</span> | **Save**. Save the vector; reopen the virtual computer to apply it. |

<span id="configuration-file"></span>

Set these keys in the existing `[DEVICE.settings]` table for `88-pio` in the computer config file.

| Key | Default | Values | Meaning |
|---|---|---|---|
| `boardType` | `"88-4PIO"` | `"88-PIO"`, `"88-4PIO"` | Board model |
| `basePort` | `0xA0` for 88-4PIO; `0x04` for 88-PIO | 88-4PIO: multiples of 16 from `0x00` to `0xF0`; 88-PIO: even addresses from `0x00` to `0xFE` | First CPU port; avoid overlaps with other devices |
| `piaCount` | `2` | `1`–`4` | Number of 6820 PIAs on 88-4PIO; ignored by 88-PIO |
| `interruptVector` | `7` | `0`–`7` | RST vector used when the board raises an interrupt |

For example, the default 88-4PIO plugin settings are:

```toml
[DEVICE.settings]
boardType = "88-4PIO"
basePort = 0xA0
piaCount = 2
interruptVector = 7
```

Use decimal or hexadecimal TOML integers. For the original 88-PIO, set `boardType = "88-PIO"` and
`basePort = 0x04`. Close and reopen the virtual computer to apply changes made directly to the file.
The settings dialog previews the port mapping; save its changes, then reopen the virtual computer to apply them.

[manual]: https://deramp.com/downloads/altair/hardware/MITS%2088-PIO.pdf
[hardware-photos]: https://deramp.com/downloads/mfe_archive/010-S100%20Computers%20and%20Boards/00-MITS/10-MITS%20S100%20Boards/88-PIO%20Parallel%20IO/
