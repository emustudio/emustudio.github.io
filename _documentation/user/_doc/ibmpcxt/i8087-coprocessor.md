---
layout: default
title: Intel 8087 coprocessor
description: "Read the Intel 8087 status window, run floating-point assembly examples, and find period software and manuals."
nav_order: 5.5
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/i8087-coprocessor
---

{% include analytics.html category="IBMPCXT" %}

# Intel 8087 coprocessor

The Intel 8087 adds floating-point arithmetic to the 8088. It also converts between real numbers, signed integers,
and packed decimal integers. The PC/XT preset always includes the coprocessor. Instruction timing and transcendental
results, such as logarithms and tangents, approximate those of the original chip.

<span id="reference-manuals"></span>

![Intel C8087 math coprocessor]({{ site.baseurl }}/assets/ibmpcxt/intel-8087.jpg)

[Photo by Dirk Oppelt](https://commons.wikimedia.org/wiki/File:Intel_C8087.jpg), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/).

## Original manuals

- [Intel 8086 Family User's Manual, Numerics Supplement](https://ethw-images.s3.us-east-va.perf.cloud.ovh.us/ethw/2/2f/Intel_8086_family_users_numeric_supp.pdf)
- [Intel AP-113, Getting Started With the Numeric Data Processor](https://www.bitsavers.org/components/intel/appNotes/AP-113_Getting_Started_With_the_Numeric_Data_Processor_Feb81.pdf#page=5)
- [IBM Personal Computer XT and Portable Personal Computer Technical Reference](https://www.minuszerodegrees.net/manuals/IBM/IBM_5155_5160_Technical_Reference_6280089_MAR86.pdf#page=81)

<span id="read-the-8087-status-window"></span>

## Intel 8087 Window

In **Emulator → Peripheral devices**, select **Intel 8087** and click **Show device…**. The window updates while it is
open. Pause or step the CPU to inspect the state at a particular instruction. The screenshot shows the result of the
[square-root example](#calculate-a-square-root).

<figure class="guide-screenshot" style="--screenshot-width: 415px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/i8087-status.png" alt="Intel 8087 status window after calculating a square root, with 9 in ST(0) and zero in ST(1)">
  <span class="circle" style="left: 48%; top: 15%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 90%; top: 23%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 91%; top: 35%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Control and status words**. Check the coprocessor state, interrupt, rounding controls, and exceptions. |
| <span class="circle">2</span> | **TOP and tag word**. Read the stack top and register classification. |
| <span class="circle">3</span> | **ST(0) through ST(7)**. Inspect the logical stack as 80-bit values with tags. |

| Field | What it shows |
|:------|:--------------|
| **Coprocessor** | **Idle** means the 8087 is ready. **Busy** means it is still processing an instruction or has a pending unmasked exception. |
| **Interrupt** | **Asserted** means the 8087 is signaling an error to the motherboard, which can deliver it as a non-maskable interrupt (NMI). **Inactive** means the signal is clear. A masked exception can still appear under **Exceptions**. |
| **Control word** | The 16-bit settings for exception masks, the interrupt mask, precision, rounding, and infinity arithmetic. `03FFh` is the initialization value. It masks all six exceptions and selects 64-bit significand precision and rounding to nearest, with ties to even. |
| **Status word** | The 16-bit word holds the busy bit, stack top, condition codes, and exception information. In `3000h`, bits 13–11 encode a stack top of 6, and the six exception flags are clear. |
| **Tag word** | Eight two-bit tags, one per physical register. `00` means **Valid**, `01` means **Zero**, `10` means **Special**, and `11` means **Empty**. In `4FFFh`, physical register 6 holds a valid value, register 7 holds zero, and registers 0–5 are empty. |
| **TOP** | The physical register number (0–7) currently addressed by `ST(0)`. A push moves the top down one slot and a pop moves it up one, wrapping at either end. |
| **Exceptions** | Lists the set flags in the status word, or **None** when all are clear. The flags record invalid operation, denormal operand, divide by zero, overflow, underflow, and precision (an inexact result). They stay set until cleared or reset by the program or by a machine reset. |

The table below the status fields shows the eight registers in stack order. **Stack** names each row relative to
`TOP`, so `ST(0)` is the top and `ST(1)` is the next slot. **Value (80-bit hex)** shows four hex digits for the sign
and exponent, followed by sixteen for the significand. `4002 9000000000000000` represents 9, and
`0000 0000000000000000` represents positive zero. **Tag** describes the value in each row. **Special** includes values
such as infinity and NaN. An **Empty** slot shows a dash. Click **Close** to dismiss the window.

## Run 8087 assembly examples

Both examples run directly from the emuStudio editor without a BIOS or DOS. AS-8086 uses `ESC` to encode 8087
instructions with memory operands. For the register and implied-operand instructions in these examples, `DB` emits
the instruction bytes shown in Intel's manual. `WAIT` lets the 8087 finish before the next operation or before the
8088 reads a stored result. See the [AS-8086 guide]({{ site.baseurl }}/ibmpcxt/as-8086) for assembler syntax.

1. Copy either example into its own `.asm` file and open it in **Source code editor** on the PC/XT.
2. Click **Save & Compile source file**, switch to **Emulator**, then click **Run**. Each program stops at `HLT`.
3. Check **AX** under **CPU status / registers**, then open the **Intel 8087 status** window to inspect the stack.

### Calculate a square root

Push zero and then the integer 81. `FSQRT` replaces 81 with 9, and `FIST` stores 9 in memory while leaving it on the stack.

```asm
org 100h
number dw 81
result dw 0

start:
    xor ax, ax
    mov ds, ax
    db 0dbh, 0e3h       ; FNINIT: reset the 8087.
    wait
    db 0d9h, 0eeh       ; FLDZ: push 0.
    wait
    esc 56, [number]    ; FILD: push the signed 16-bit integer 81.
    wait
    db 0d9h, 0fah       ; FSQRT: replace ST(0) with its square root.
    wait
    esc 58, [result]    ; FIST: store ST(0) as a 16-bit integer.
    wait
    mov ax, [result]
    hlt
end start
```

**AX** shows `0009`. The 8087 window shows 9 in `ST(0)`, zero in `ST(1)`, and six empty slots.

### Round 2.5 up to an integer

`FLDCW` loads `0BFFh`, which selects rounding toward positive infinity while keeping exceptions masked.
`FISTP` converts 2.5 to a 16-bit signed integer, stores the result, and pops the stack.

```asm
org 100h
roundUp dw 0bffh
number  dw 0000h, 4020h ; 2.5 in 32-bit floating-point format.
result  dw 0

start:
    xor ax, ax
    mov ds, ax
    db 0dbh, 0e3h       ; FNINIT: reset the 8087.
    wait
    esc 13, [roundUp]   ; FLDCW: round toward positive infinity.
    wait
    esc 8, [number]     ; FLD: push the 32-bit real number 2.5.
    wait
    esc 59, [result]    ; FISTP: store a signed 16-bit integer and pop.
    wait
    mov ax, [result]
    hlt
end start
```

**AX** shows `0003`, the stack is empty, and **Exceptions** shows **Precision** because the conversion rounded the
value. **Interrupt** remains **Inactive**. Change `0bffh` to `03ffh` and run again to see `0002` with rounding to nearest even.

## Software that used the 8087

DOS software used the 8087 for spreadsheet calculations, CAD, and compiled numeric programs.

- **Lotus 1-2-3 Release 2** used the optional coprocessor to speed up spreadsheet calculations.
  [Lotus Release 2 announcement](https://vintageapple.org/pcworld/pdf/PC_World_8511_November_1985.pdf#page=69)
- **AutoCAD 2.1** was sold in DOS drafting systems configured with an 8087 or 80287.
  [1985 AutoCAD system configuration](https://usmodernist.org/AIAHI/HA-1985-12.pdf#page=4)
- **Borland Turbo Pascal 2.0, 8087 edition** generated coprocessor instructions for real-number calculations.
  [Turbo Pascal 2.0 and 8087 Supplement](https://bitsavers.org/pdf/borland/turbo_pascal/Turbo_Pascal_Version_2.0_and_8087_Supplement_Apr84.pdf)

## Configuration

<figure class="guide-screenshot" style="--screenshot-width: 440px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/8087-settings.png" alt="Intel 8087 settings dialog">
  <span class="circle" style="left: 9%; top: 36%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 88%; top: 79%;" aria-hidden="true">2</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Install Intel 8087**. Enable the coprocessor. |
| <span class="circle">2</span> | **Save**. Save the setting. Reopen the virtual computer to apply the change. |

| Setting | Default | Description |
| --- | --- | --- |
| `enabled` | `true` | Enabled. Type is boolean. |
