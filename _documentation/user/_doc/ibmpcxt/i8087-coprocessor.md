---
layout: default
title: Intel 8087 coprocessor
description: "Add or remove the Intel 8087, check it at boot, run an 8087 program, decode the 8087 status window, and look up supported instructions and manuals."
nav_order: 5.5
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/i8087-coprocessor
---

{% include analytics.html category="IBMPCXT" %}

# Intel 8087 coprocessor

The `i8087-coprocessor` plugin adds the Intel 8087 numeric data processor to the 8088. The 8087 computes with 80-bit
floating-point values and converts between real numbers, binary integers, and packed decimal integers. The IBM PC/XT
preset contains the 8087, so you can run 8087 software without any setup.

![Intel C8087 math coprocessor]({{ site.baseurl }}/assets/ibmpcxt/intel-8087.jpg)

[Photo by Dirk Oppelt](https://commons.wikimedia.org/wiki/File:Intel_C8087.jpg){:target="_blank"}, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/){:target="_blank"}.

The plugin:

- **Runs every documented 8087 instruction.** Loads, stores, arithmetic, comparisons, constants, and transcendental
  functions, written in `as-8086` with `esc` and `wait`.
- **Rounds like the chip.** Results follow the precision, rounding, and infinity controls of the control word.
- **Takes time like the chip.** Each instruction keeps the 8087 busy for an approximate number of clocks.
- **Reports errors through NMI.** An unmasked exception requests an interrupt, which the motherboard delivers to the
  8088 as a non-maskable interrupt (NMI).
- **Shows its state.** The **Intel 8087** window shows the control, status, and tag words and the register stack.

## Add or remove the 8087

The 8087 is an optional chip, just as on a physical PC/XT. It is installed when its plugin is in the computer, and there
is no setting to turn it off. To get a PC/XT without the 8087, remove the plugin:

1. Open the [Schema Editor]({{ site.baseurl }}/application/computer-schema#open-the-schema-editor) with
   **IBM PC/XT (5160)**.
2. Select the box **i8087-coprocessor** and press <kbd>Delete</kbd>. Its connection disappears too.
3. Click **Save & Close** and open the computer. **Intel 8087** is no longer under **Peripheral devices**, and the BIOS
   lists **FPU [ None ]**.

To install the 8087 again, place **i8087-coprocessor** on the canvas, then draw a connection from the motherboard,
**ibm-xt-board**, to it.

{: .warning }
> Without the 8087, a program with 8087 instructions runs without an error message. `esc` does nothing and `wait`
> continues at once, so the results are wrong, usually zero.

## Check the 8087 at boot

The bundled BIOS, GLaBIOS, looks for the 8087 during the power-on self-test (POST). Select **PC display** under **Peripheral devices**, and click **Show device...**. Then click **Reset emulation** and
**Run emulation**. The POST screen lists **FPU [ 8087 ]**. Without the 8087, it lists **FPU [ None ]**.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 1239px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-video-mda-post.png" alt="GLaBIOS POST screen on the MDA display listing CPU 8088, Video Mono, and FPU 8087">
</figure>

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **PC display** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>F12</kbd> returns to the main screen.

<figure class="guide-screenshot" style="--screenshot-width: 759px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-video-mda-post-terminal.png" alt="GLaBIOS start-up screen on the MDA display in the terminal version with FPU 8087">
</figure>

</div>
</div>

The motherboard also reports the 8087 to software through switch 2 of SW1. With 640 KiB of memory and the default CGA
display, SW1 reads `EFh` with the 8087 and `EDh` without it. With MDA, as in the screenshot, it reads `FFh` or `FDh`. See
[SW1 equipment switches]({{ site.baseurl }}/ibmpcxt/ibm-xt-board#sw1-equipment-switches).

## Run an 8087 program

The demo program from the `as-8086` guide resets the 8087 and pushes three constants. It calls neither the BIOS nor
DOS:

```asm
; Push three 8087 constants onto the stack
org 100h
wait
esc 1ch, bx   ; FINIT
wait
esc 0dh, ax   ; FLD1
wait
esc 0dh, cx   ; FLDL2T
wait
esc 0dh, bx   ; FLDPI
wait          ; let FLDPI finish
cli
hlt
```

Run the program with these steps. For a longer explanation, see
[Assemble and run your own program]({{ site.baseurl }}/ibmpcxt/as-8086#assemble-and-run-your-own-program):

1. In **Source code editor**, open a new file, paste the program, and click **Save & Compile source file**. Save it as
   `fpu-demo.asm`. The output reads **Compiled to fpu-demo.hex**.
2. Click **Load to memory**. The output reports that the next reset starts the program at `0x0100`.
3. Select **Emulator**, click **Reset emulation**, then **Run emulation**. The emulation stops at `hlt`.
4. Select **Intel 8087** under **Peripheral devices** and click **Show device...**. The
   [8087 window](#read-the-8087-status-window) shows π, log<sub>2</sub>10, and 1.0 on the stack.

### Read the ESC encoding

`as-8086` has no 8087 mnemonics. `esc n, operand` emits the opcode `D8h + n / 8` and a ModRM byte whose `reg` field is
`n mod 8`. A register operand sets `mod` to `11b` and `r/m` to the register number (`AX` 0, `CX` 1, `DX` 2, `BX` 3).
The four `esc` lines of the demo decode as follows:

| Source line | `n` | Bytes | 8087 instruction | Effect |
|:------------|:----|:------|:-----------------|:-------|
| `esc 1ch, bx` | `1Ch` = `011 100b` | `DB E3` | `FNINIT` | Resets the 8087: control word `03FFh`, `TOP` 0, all registers empty. With the `wait` before it, the pair is `FINIT`. |
| `esc 0dh, ax` | `0Dh` = `001 101b` | `D9 E8` | `FLD1` | Pushes +1.0. |
| `esc 0dh, cx` | `0Dh` | `D9 E9` | `FLDL2T` | Pushes log<sub>2</sub>10. |
| `esc 0dh, bx` | `0Dh` | `D9 EB` | `FLDPI` | Pushes π. |

For example, `esc 1ch, bx` gives opcode `D8h + 3` = `DBh` and ModRM `11 100 011b` = `E3h`. The **Debugger** listing
shows the bytes `DB E3` as `ESC 1Ch, BX`. [Write 8087 instructions with ESC]({{ site.baseurl }}/ibmpcxt/as-8086#write-8087-instructions-with-esc)
lists the formula for memory operands.

### Keep the wait instructions

Each `wait` holds the 8088 until the 8087 is idle. The demo needs them for two reasons:

- **Before each 8087 instruction.** The 8087 runs one instruction at a time. An arithmetic, load, or store
  instruction that arrives while the 8087 is still busy is lost. `FLDPI`, for example, takes about 20 clocks.
- **Before `hlt`.** `hlt` with interrupts disabled stops the emulation, and the 8087 stops with it. Without the last
  `wait`, `FLDPI` never finishes: the window shows a lit **Busy** lamp, **Top** 6, and only two values.

`FNSTSW`, `FNSTCW`, `FNCLEX`, `FNENI`, and `FNDISI` work while the 8087 is busy. Other control instructions, such as
`FNINIT` and `FLDCW`, wait inside the 8087 until the current instruction finishes.

<span id="read-the-8087-status-window"></span>

## Read the 8087 status window

The **Intel 8087** window shows the coprocessor registers and refreshes every 150 ms. To open it, select
**Intel 8087** under **Peripheral devices** and click **Show device...**. The screenshot shows the result of the demo
program:

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 624px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/i8087-status.png" alt="Intel 8087 window. The stack holds pi in ST(0), log2 10 in ST(1), and 1 in ST(2), each in decimal and hexadecimal. ST(3) to ST(7) are empty. Below, all six exceptions are masked and their lamps are off. Control 0x03FF: precision 64 bits, rounding to nearest, projective infinity, interrupts masked. Status 0x2800: condition codes 0, Top 5, Tags 0x03FF, Busy and Interrupt lamps off.">
  <span class="circle" style="left: 20.38%; top: 4.59%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 73.99%; top: 9.55%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 82.24%; top: 9.14%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 14.45%; top: 62.94%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 60.6%; top: 62.53%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 93.3%; top: 62.53%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 86.89%; top: 71.64%;" aria-hidden="true">7</span>
  <span class="circle" style="left: 93.3%; top: 76.19%;" aria-hidden="true">8</span>
  <span class="circle" style="left: 81.2%; top: 85.61%;" aria-hidden="true">9</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Value**. The register in decimal, here π in `ST(0)`. An empty register has no value. |
| <span class="circle">2</span> | **Hexadecimal**. The same value as the 8087 stores it: four digits of sign and exponent, then 16 digits of mantissa. See [the value](#decode-st0-as-pi). |
| <span class="circle">3</span> | **Tag**. **Valid**, **Zero**, **Empty**, or **Special** for NaN, infinity, and denormal values. |
| <span class="circle">4</span> | **Exceptions**. A lamp turns red when the status word holds the flag of that exception. The text beside it tells whether the control word has the exception **Masked** or **Unmasked**. See [exceptions](#handle-8087-exceptions). |
| <span class="circle">5</span> | **Control** word `03FFh`, and below it the precision, rounding, infinity, and interrupt settings it holds. See [the control word](#decode-control-word-03ffh). |
| <span class="circle">6</span> | **Status** word `2800h`, and below it the condition codes C3–C0. See [the status word](#decode-status-word-2800h). |
| <span class="circle">7</span> | **Top**. The physical register that holds `ST(0)`, here 5. |
| <span class="circle">8</span> | **Tags**. The tag word `03FFh` with two bits per physical register. See [the tag word](#match-the-tag-word-to-the-stack). |
| <span class="circle">9</span> | **Busy** and **Interrupt**. **Busy** is lit while the 8087 runs an instruction or holds an unmasked exception. **Interrupt** is lit while the 8087 requests an interrupt. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **Intel 8087** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window. Select a register to see the number
of its physical register at the bottom.

<figure class="guide-screenshot" style="--screenshot-width: 777px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/i8087-status-terminal.png" alt="Intel 8087 window in the terminal version with the same registers, exceptions, control word, and status word">
  <span class="circle" style="left: 19.64%; top: 8.67%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 70.85%; top: 12.49%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 80.12%; top: 12.49%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 15%; top: 52.55%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 58.11%; top: 52.55%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 87.07%; top: 52.55%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 81.27%; top: 65.28%;" aria-hidden="true">7</span>
  <span class="circle" style="left: 87.07%; top: 67.83%;" aria-hidden="true">8</span>
  <span class="circle" style="left: 77.8%; top: 78.02%;" aria-hidden="true">9</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Value**. The register in decimal, here π in `ST(0)`. An empty register has no value. |
| <span class="circle">2</span> | **Hexadecimal**. The same value as the 8087 stores it: four digits of sign and exponent, then 16 digits of mantissa. See [the value](#decode-st0-as-pi). |
| <span class="circle">3</span> | **Tag**. **Valid**, **Zero**, **Empty**, or **Special** for NaN, infinity, and denormal values. |
| <span class="circle">4</span> | **Exceptions**. A lamp turns red when the status word holds the flag of that exception. The text beside it tells whether the control word has the exception **Masked** or **Unmasked**. See [exceptions](#handle-8087-exceptions). |
| <span class="circle">5</span> | **Control** word `03FFh`, and below it the precision, rounding, infinity, and interrupt settings it holds. See [the control word](#decode-control-word-03ffh). |
| <span class="circle">6</span> | **Status** word `2800h`, and below it the condition codes C3–C0. See [the status word](#decode-status-word-2800h). |
| <span class="circle">7</span> | **Top**. The physical register that holds `ST(0)`, here 5. |
| <span class="circle">8</span> | **Tags**. The tag word `03FFh` with two bits per physical register. See [the tag word](#match-the-tag-word-to-the-stack). |
| <span class="circle">9</span> | **Busy** and **Interrupt**. **Busy** is lit while the 8087 runs an instruction or holds an unmasked exception. **Interrupt** is lit while the 8087 requests an interrupt. |

</div>
</div>

### Decode control word 03FFh

`03FFh` is `0000 0011 1111 1111b`, the value that `FINIT` loads:

| Bits | Field | Value | Meaning |
|:-----|:------|:------|:--------|
| 5–0 | Exception masks | `111111` | All six exceptions are masked. The 8087 handles them with a default result. |
| 7 | IEM | 1 | Interrupt requests are masked. |
| 9–8 | Precision | `11` | 64-bit mantissa. |
| 11–10 | Rounding | `00` | Round to nearest, ties to even. |
| 12 | Infinity | 0 | Projective: one infinity without a sign. |

Bit 6 is reserved and reads 1. Bits 15–13 are 0.

### Decode status word 2800h

`2800h` is `0010 1000 0000 0000b`:

| Bits | Field | Value | Meaning |
|:-----|:------|:------|:--------|
| 15 | B | 0 | The 8087 is idle. |
| 14, 10–8 | C3, C2–C0 | `0`, `000` | No comparison result. |
| 13–11 | TOP | `101` | `TOP` = 5. |
| 7 | IR | 0 | No interrupt request. |
| 5–0 | Exception flags | `000000` | No exceptions. |

### Match the tag word to the stack

The tag word holds two bits per physical register, `00` for **Valid** up to `11` for **Empty**. The stack rows count
from `TOP`, so `ST(i)` is physical register `(TOP + i) mod 8`. To see that number in the window, point to the name in the
**Register** column. With `TOP` = 5, tag word `03FFh` reads as follows:

| Physical register | Tag bits | Tag | Stack row | Value |
|:------------------|:---------|:----|:----------|:------|
| 7 | 15–14 = `00` | Valid | `ST(2)` | 1.0, pushed first |
| 6 | 13–12 = `00` | Valid | `ST(1)` | log<sub>2</sub>10 |
| 5 | 11–10 = `00` | Valid | `ST(0)` | π, pushed last |
| 4–0 | 9–0 = `11` each | Empty | `ST(7)`–`ST(3)` | — |

Each push decrements `TOP` before it writes the value. `FINIT` left `TOP` at 0, so the three pushes filled registers 7,
6, and 5.

### Decode ST(0) as pi

The **Value** column shows `ST(0)` as 3.141592653589793239. The **Hexadecimal** column holds the same number as
`4000 C90FDAA22168C235`, which splits into three fields:

1. **Sign** is bit 15 of `4000h`, here 0, so the value is positive.
2. **Exponent** is the remaining 15 bits, `4000h`. The 8087 subtracts the bias `3FFFh`, which leaves 1.
3. **Mantissa** is `C90FDAA22168C235h`. Bit 63 is the integer bit, so the mantissa is
   `C90FDAA22168C235h / 2⁶³` ≈ 1.5707963.

The value is 1.5707963 × 2¹ ≈ 3.1415927, which is π. The same steps decode `ST(1)` `4000 D49A784BCD1B8AFE` as
log<sub>2</sub>10 ≈ 3.3219 and `ST(2)` `3FFF 8000000000000000` as 1.0.

## Handle 8087 exceptions

The 8087 records six exceptions: invalid operation, denormal operand, division by zero, overflow, underflow, and
precision. The mask bits in the control word decide what happens next:

- **Masked exception.** The 8087 sets the flag in the status word, stores a default result, and continues. The
  flag stays set until the program clears it, for example with `FCLEX` or `FINIT`.
- **Unmasked exception.** The 8087 sets the flag and bit 7 (IR) of the status word and stays **Busy**. It requests an
  interrupt at once when `IEM` = 0. With `IEM` = 1, the request starts when a `WAIT` finds the exception pending.

The motherboard turns the interrupt request into an NMI only while bit 7 of port `A0h` is 1. The NMI handler reads the
status with `FNSTSW` and clears the exception with `FNCLEX`.

{: .warning }
> While an unmasked exception is pending, `WAIT` never finishes. If port `A0h` bit 7 is 0, no NMI arrives and the
> 8088 hangs at that `WAIT`.

## Check instruction coverage

The 8087 instruction set runs completely. The exceptions are later encodings and argument ranges that the original
chip didn't define.

### Ignored encodings

The 8087 ignores these encodings and leaves its state unchanged:

| Group | Encodings |
|:------|:----------|
| 80287 and 80387 additions | `FSETPM` (`DB E4`), `FSTSW AX` (`DF E0`), `FUCOM` and `FUCOMP` (`DD E0`–`EF`), `FUCOMPP` (`DA E9`), `FPREM1` (`D9 F5`), `FSINCOS` (`D9 FB`), `FSIN` (`D9 FE`), `FCOS` (`D9 FF`) |
| Undocumented register aliases | Every register form that the 8087 manual doesn't list, such as `D9 D8`–`DF`, `DC D0`–`DF`, `DD C8`–`CF`, `DE D0`–`D7`, and `DF C0`–`C7` |
| Reserved memory forms | `D9 /1`, `DB /1`, `DB /4`, `DB /6`, `DD /1`, `DD /5` |

The original 8087 runs some undocumented aliases, for example `DD C8`–`CF` as `FXCH`. Software that relies on them
gets no result here.

### Transcendental argument ranges

The 8087 defines its transcendental instructions only for a reduced argument range. Outside the range, the plugin
leaves the stack unchanged:

| Instruction | Valid arguments |
|:------------|:----------------|
| `F2XM1` | 0 ≤ `ST(0)` ≤ 0.5 |
| `FPTAN` | 0 ≤ `ST(0)` < π/4 |
| `FPATAN` | 0 ≤ `ST(1)` < `ST(0)` |
| `FYL2X` | `ST(0)` > 0 |
| `FYL2XP1` | \|`ST(0)`\| < 1 − √2/2 |

Programs reduce the argument first, as the Intel manuals describe.

### Instruction timing

Each instruction keeps the 8087 busy for an approximate number of clocks. Memory operands add 4 clocks per
byte on the bus, or per aligned word on the 8086:

| Instructions | Clocks |
|:-------------|-------:|
| `FLD`, constants such as `FLDPI` | 20 |
| `FADD`, `FSUB` | 75 |
| `FMUL` | 130 |
| `FDIV` | 195 |
| `FSQRT` | 200 |
| `FPTAN` | 250 |
| `F2XM1` | 310 |
| `FPATAN` | 400 |
| `FYL2XP1` | 450 |
| `FYL2X` | 500 |

## Try more examples

The next two programs store a result in memory and copy it to `AX`. Run them
[like the demo](#run-an-8087-program). Afterwards, read **AX** in the CPU status panel and the stack in the
**Intel 8087** window.

{: .tip }
> If **AX** shows `0000`, check that **Intel 8087** is under **Peripheral devices**. If it is not,
> [add the 8087](#add-or-remove-the-8087).

<span id="calculate-a-square-root"></span>

### Calculate a square root

The program pushes zero and then the integer 81. `FSQRT` replaces 81 with 9, and `FIST` stores 9 in memory while
leaving it on the stack.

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
    cli
    hlt
end start
```

**AX** shows `0009`. The 8087 window shows 9 in `ST(0)`, zero in `ST(1)`, and six empty registers.

### Round 2.5 up to an integer

`FLDCW` loads `0BFFh`. Its bits 11–10 are `10`, which selects rounding toward positive infinity, and all exceptions
stay masked. `FISTP` converts 2.5 to a 16-bit signed integer, stores the result, and pops the stack.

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
    cli
    hlt
end start
```

**AX** shows `0003`, and the stack is empty. The **Precision** lamp under **Exceptions** is lit because the conversion
rounded the value, and **Busy** stays off because the exception is masked. Change `0bffh` to `03ffh`, compile and load the
program, then reset and run it again: rounding to nearest, ties to even, gives `0002`.

## Software that used the 8087

DOS software used the 8087 for spreadsheet calculations, CAD, and compiled numeric programs.

- **Lotus 1-2-3 Release 2** used the optional coprocessor to speed up spreadsheet calculations.
  [Lotus Release 2 announcement](https://vintageapple.org/pcworld/pdf/PC_World_8511_November_1985.pdf#page=69){:target="_blank"}
- **AutoCAD 2.1** was sold in DOS drafting systems configured with an 8087 or 80287.
  [1985 AutoCAD system configuration](https://usmodernist.org/AIAHI/HA-1985-12.pdf#page=4){:target="_blank"}
- **Borland Turbo Pascal 2.0, 8087 edition** generated coprocessor instructions for real-number calculations.
  [Turbo Pascal 2.0 and 8087 Supplement](https://bitsavers.org/pdf/borland/turbo_pascal/Turbo_Pascal_Version_2.0_and_8087_Supplement_Apr84.pdf){:target="_blank"}

## Configuration

The 8087 has no settings of its own. To choose how its window opens, choose **Emulation → Settings...** and select
**Intel 8087**.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 724px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/i8087-settings.png" alt="Settings of Intel 8087 with the options of its window">
  <span class="circle" style="left: 16.05%; top: 58.18%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 48.37%; top: 21.33%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 49.54%; top: 26.71%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 89.46%; top: 95.65%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **Intel 8087** under **Devices**. |
| <span class="circle">2</span> | **Always on top**. Keep the window above the other windows. |
| <span class="circle">3</span> | **Show at startup**. Open the window with the computer. |
| <span class="circle">4</span> | **Save**. Store the settings of all plugins. **Cancel** discards the changes. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

The 8087 has nothing to set in the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal).
The settings above change only the window of the graphical version.

</div>
</div>

### Configuration file

The two window options are `alwaysOnTop` and `showAtStartup` in the table of the device in `config/IBMPCXT5160.toml`. See
[Window options]({{ site.baseurl }}/application/configuration-file#window-options). The 8087 has no keys in its `settings`
table, so [automation]({{ site.baseurl }}/ibmpcxt/automation) cannot change it with `--set`.

<span id="reference-manuals"></span>

## Original manuals

- [Intel 8086 Family User's Manual, Numerics Supplement](https://ethw-images.s3.us-east-va.perf.cloud.ovh.us/ethw/2/2f/Intel_8086_family_users_numeric_supp.pdf){:target="_blank"}
- [Intel AP-113, Getting Started With the Numeric Data Processor](https://www.bitsavers.org/components/intel/appNotes/AP-113_Getting_Started_With_the_Numeric_Data_Processor_Feb81.pdf#page=5){:target="_blank"}
- [IBM Personal Computer XT and Portable Personal Computer Technical Reference](https://www.minuszerodegrees.net/manuals/IBM/IBM_5155_5160_Technical_Reference_6280089_MAR86.pdf#page=81){:target="_blank"}
