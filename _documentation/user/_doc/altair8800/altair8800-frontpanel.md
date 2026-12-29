---
layout: default
title: 'Altair front panel'
nav_order: 19
parent: MITS Altair8800
permalink: /altair8800/altair8800-frontpanel
---

# Device Altair front panel

The `altair8800-frontpanel` plugin emulates the switches and lamps of the original Altair. This page describes the window
and shows how to enter and run a program with switches only.

The first Altair had no keyboard and no screen. Its owner set each byte of a program with switches and read the result
from the lamps. Later, the panel was used mainly to start a boot loader and to set options of programs.

{: .note}
The panel works only with the Intel 8080 CPU. The bundled **MITS Altair8800** computer has it, **MITS Altair8800 (Z80)**
does not.

![MITS Altair 8800 front panel]({{ site.baseurl }}/assets/altair8800/frontpanel-hardware.jpg)

[Photo by Cromemco](https://commons.wikimedia.org/wiki/File:MITS_Altair_8800_Front_Panel.jpg){:target="_blank"}, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/){:target="_blank"}.

## Original manuals

- [MITS Altair 8800 Operator’s Manual](https://vtda.org/docs/computing/MITS/MITS_Altari8800OperatorsManual_1975.pdf){:target="_blank"}
- [Altair 8800 theory of operation and schematics](https://archive.retro.co.za/mirrors/ccc/www.classiccmp.org/dunfield/altair/altair6.htm){:target="_blank"}

## Altair front panel Window

In **Emulator → Peripheral devices**, select **Altair front panel** and choose **Show device...**.

<figure class="guide-screenshot" style="--screenshot-width: 996px">
  <img src="{{ site.baseurl }}/assets/altair8800/frontpanel-window.png" alt="Altair front panel with status, data and address lamps, 16 switches, and buttons">
  <span class="circle" style="left: 32%; top: 8.7%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 78%; top: 8.7%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 60%; top: 22.3%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 44%; top: 35.6%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 89%; top: 35.6%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 24%; top: 66.2%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 45%; top: 66.2%;" aria-hidden="true">7</span>
  <span class="circle" style="left: 66%; top: 66.2%;" aria-hidden="true">8</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Status lamps**. See [Read the lamps](#read-the-lamps). |
| <span class="circle">2</span> | **Data lamps**. The byte on the data bus. |
| <span class="circle">3</span> | **Address lamps**. The address on the bus. |
| <span class="circle">4</span> | **Sense switches**. The upper half of an address. A program can read them, see [Use the sense switches](#use-the-sense-switches). |
| <span class="circle">5</span> | **Address and data switches**. The lower half of an address, or a data byte. |
| <span class="circle">6</span> | **Execution**. Stop and run the CPU, or run one instruction. **Power** stops the CPU and turns off the lamps. |
| <span class="circle">7</span> | **Memory**. **Examine** shows the byte at the address on the switches. **Deposit** writes the data switches to the shown address. The **next** buttons move to the next address first. |
| <span class="circle">8</span> | **Reset and protection**. **Reset** starts the CPU at address 0. **Clear I/O** resets the devices. **Protect** makes the whole memory read-only until you click **Unprotect**. |

A switch that is up means 1. The memory, **Clear I/O**, and protection buttons work only when the CPU is stopped. The
auxiliary switches do nothing.

## Enter and run a program

The following program adds 5 and 3 and stores the result at address `0080h`. The table shows the position of switches 7–0
for each byte:

| Address | Byte | Switches 7–0 | Instruction |
|---|---|---|---|
| `0000h` | `3Eh` | `0011 1110` | `mvi a, 5` |
| `0001h` | `05h` | `0000 0101` | |
| `0002h` | `C6h` | `1100 0110` | `adi 3` |
| `0003h` | `03h` | `0000 0011` | |
| `0004h` | `32h` | `0011 0010` | `sta 0080h` |
| `0005h` | `80h` | `1000 0000` | |
| `0006h` | `00h` | `0000 0000` | |
| `0007h` | `76h` | `0111 0110` | `hlt` |

To enter the program:

1. Click **Reset**. The lamp **WAIT** is on and all address lamps are off.
2. Set switches 7–0 to the first byte, `0011 1110`, and click **Deposit**. The data lamps show the byte.
3. Set switches 7–0 to the next byte and click **Deposit next**. The address lamps move to the next address.
4. Repeat the previous step for all remaining bytes.

To run it and read the result:

1. Click **Reset** to return to address 0, then **Run**. The CPU halts at once, and the lamp **HLTA** is on.
2. Set switches 15–8 to 0 and switches 7–0 to `1000 0000`, and click **Examine**.

The data lamps show `0000 1000`, which is 8:

![Altair front panel after the program ran, with switch 7 up, address lamp A7 on, and data lamp D3 on]({{ site.baseurl }}/assets/altair8800/frontpanel-result.png){: style="max-width: 996px; width: 100%; height: auto;" }

## Read the lamps

The lamps show the last operation on the bus. They follow the CPU only when the window is open.

| Lamp | The lamp is on when |
|---|---|
| `INTE` | Interrupts are enabled. |
| `PROT` | The memory is protected. |
| `MEMR` | The CPU reads memory. |
| `INP` | The CPU reads a port. |
| `M1` | The CPU reads the first byte of an instruction. |
| `OUT` | The CPU writes to a port. |
| `HLTA` | The CPU is halted. |
| `STACK` | The address is from the stack pointer. |
| `WO` | The CPU does **not** write. This lamp is inverted. |
| `INT` | The CPU accepts an interrupt. |
| `WAIT` | The CPU is stopped. |
| `HLDA` | Never. No emulated device takes the bus from the CPU. |

## Use the sense switches

A program reads switches 15–8 from port `FFh`. For example, MITS BASIC and the MITS boot loaders read there which device
to load from.

This program sends the switches to the terminal again and again. With switches 14 and 8 up (`41h`), it prints the letter
`A`:

```asm
loop:
in 0FFh
out 11h
jmp loop
```

You can change the switches while the program runs. **Reset** does not move them.

## Configuration

The front panel has no settings and no configuration keys. In the
[computer schema]({{ site.baseurl }}/application/computer-schema), connect it to the Intel 8080 CPU. No other device can
use port `FFh`.
