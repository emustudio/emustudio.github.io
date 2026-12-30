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

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 996px">
  <img src="{{ site.baseurl }}/assets/altair8800/frontpanel-window.png" alt="Altair front panel with status, data and address lamps, 16 switches, and buttons">
  <span class="circle" style="left: 29.65%; top: 7.7%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 76.53%; top: 7.7%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 57.86%; top: 21.46%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 53.64%; top: 33.79%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 96.72%; top: 33.79%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 25.28%; top: 59.36%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 56.91%; top: 59.13%;" aria-hidden="true">7</span>
  <span class="circle" style="left: 77.89%; top: 59.13%;" aria-hidden="true">8</span>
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

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **Altair front panel**
in **Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window. <kbd>Tab</kbd> moves between the
controls. <kbd>Space</kbd> flips a switch and <kbd>Enter</kbd> presses a button. The window is 121 columns wide.

<figure class="guide-screenshot" style="--screenshot-width: 1119px">
  <img src="{{ site.baseurl }}/assets/altair8800/frontpanel-window-terminal.png" alt="Altair front panel in the terminal version with status, data, and address lamps, 16 switches, and buttons">
  <span class="circle" style="left: 25.5%; top: 13.8%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 82.2%; top: 10.6%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 59.2%; top: 28.1%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 44%; top: 46.8%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 60%; top: 49%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 17.2%; top: 77.2%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 59.6%; top: 80.4%;" aria-hidden="true">7</span>
  <span class="circle" style="left: 82.6%; top: 75.6%;" aria-hidden="true">8</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Status and control lamps**. A lit lamp is `●`. See [Read the lamps](#read-the-lamps). |
| <span class="circle">2</span> | **Data lamps**. The byte on the data bus. |
| <span class="circle">3</span> | **Address lamps**. The address on the bus. |
| <span class="circle">4</span> | **Sense switches**. The upper half of an address. A program can read them, see [Use the sense switches](#use-the-sense-switches). |
| <span class="circle">5</span> | **Address and data switches**. The lower half of an address, or a data byte. |
| <span class="circle">6</span> | **Execution**. Stop and run the CPU, or run one instruction. **Power** stops the CPU and turns off the lamps. |
| <span class="circle">7</span> | **Memory**. **Examine** shows the byte at the address on the switches. **Deposit** writes the data switches to the shown address. The **next** buttons move to the next address first. |
| <span class="circle">8</span> | **Reset and protection**. **Reset** starts the CPU at address 0. **Clear I/O** resets the devices. **Protect** makes the whole memory read-only until you press **Unprotect**. |

</div>
</div>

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

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 996px">
  <img src="{{ site.baseurl }}/assets/altair8800/frontpanel-result.png" alt="Altair front panel after the program ran, with switch 7 up, address lamp A7 on, and data lamp D3 on">
  <span class="circle" style="left: 78.74%; top: 14.55%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 58.86%; top: 27.97%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 60.72%; top: 43.38%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **D3**. The only lit data lamp, with the value 8. |
| <span class="circle">2</span> | **A7**. The address on the bus is `0x80`. |
| <span class="circle">3</span> | **Switch 7**. It is up, which selects the address `0x80`. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

The [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal) shows the same result. A lit lamp
is `●` and a switch that is up is `[x]`.

<figure class="guide-screenshot" style="--screenshot-width: 1119px">
  <img src="{{ site.baseurl }}/assets/altair8800/frontpanel-result-terminal.png" alt="Altair front panel in the terminal version after the program ran, with switch 7 up, address lamp A7 on, and data lamp D3 on">
  <span class="circle" style="left: 84.2%; top: 15.3%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 64.9%; top: 34%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 60.9%; top: 53.2%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **D3**. The only lit data lamp, with the value 8. |
| <span class="circle">2</span> | **A7**. The address on the bus is `0x80`. |
| <span class="circle">3</span> | **Switch 7**. It is up, which selects the address `0x80`. |

</div>
</div>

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
