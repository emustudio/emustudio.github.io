---
layout: default
title: Device "ibm-xt-board"
description: "IBM PC/XT motherboard: status window, 8255A registers, SW1 switches, files with keys, memory and I/O map, and settings."
nav_order: 6
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/ibm-xt-board
---

{% include analytics.html category="IBMPCXT" %}

# IBM PC/XT motherboard

The `ibm-xt-board` plugin is the IBM 5160 system board of the virtual computer. It holds the system BIOS ROM and up
to 640 KiB of conventional RAM, decodes every memory and I/O address that the 8088 drives, and contains the chips
that the BIOS programs during POST: the 8237A DMA controller, the 8259A interrupt controller, the 8253 timer, and
the 8255A peripheral interface with the XT keyboard and the SW1 switches.

![IBM 5160 motherboard with eight expansion slots on the left and the blue eight-position SW1 switch bank above them]({{ site.baseurl }}/assets/ibmpcxt/ibm-xt-board-photo.jpg){: style="max-width: 640px; width: 100%; height: auto;" }

*IBM 5160 64–256 KiB system board. The blue switch block just above and to the right of the expansion slots is
SW1. Photo by [Mister rf][board-photo]{:target="_blank"}, resized by Wikimedia Commons.
[CC BY-SA 4.0][board-photo-license]{:target="_blank"}.*

Compared with a real 5160 board, the plugin:

- **Sets SW1 for you.** The switch byte follows the display adapter, the 8087 setting, and the RAM size.
- **Puts all conventional RAM on the board.** Choose 64–640 KiB without a memory expansion card.
- **Types text after reset.** A file with keys sends scan codes to the BIOS for demos and headless runs.
- **Shows its internal state.** The device window lists the connected hardware, the switches, the port `61h` bits, and
  the 8255A registers.
- **Never reports hardware errors.** RAM parity and I/O channel check errors aren't emulated, so port `62h` bits 6–7
  always read 0.

<span id="inspect-motherboard-status"></span>

## Read the motherboard status window

The device window has two tabs. **Board** lists the hardware and shows how SW1 is set. **8255A** shows the registers of
the 8255A and the control bits of port `61h`. To open it:

1. On the **Emulator** tab, select **IBM PC/XT motherboard** under **Peripheral devices**.
2. Click **Show device...**. The **IBM PC/XT motherboard** window opens on the **Board** tab.

The window refreshes every 100 ms, so you can leave it open while a program runs. The screenshots below come from the
preset, paused after the BIOS started: 640 KiB of RAM, CGA, and the 8087.

The left side of the **Board** tab lists each chip and card with its I/O ports and state. The ports match the
[I/O map](#io-ports-irqs-and-dma). The right side shows the switches SW1.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 837px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/ibm-xt-board-status.png" alt="Board tab of the motherboard window: conventional memory 640 KiB, DMA controller, interrupt controller, and peripheral interface connected, timer output 2 high, keyboard on IRQ 1, speaker muted, CGA at 3D0h to 3DFh, 4 floppy drives, and no fixed disk adapter. Switches SW1: only switch 5 is on">
  <span class="circle" style="left: 15.84%; top: 6.53%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 55.87%; top: 21.99%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 61.36%; top: 39.39%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 54.73%; top: 55.75%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 53.96%; top: 72.76%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 59.03%; top: 83.89%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 77.61%; top: 16.25%;" aria-hidden="true">7</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Tabs**. Switch between **Board** and **8255A**. |
| <span class="circle">2</span> | **Conventional memory**. The RAM size from the [settings](#configuration), here **640 KiB**. |
| <span class="circle">3</span> | **8253 timer**. **Output 2 is high** or **Output 2 is low** shows the level of timer 2 OUT. A program reads the same level at port `62h` bit 5. |
| <span class="circle">4</span> | **Speaker**. **Muted** until a program sets port `61h` bit 1, then **Enabled**. |
| <span class="circle">5</span> | **Display adapter**. **CGA** at `3D0h - 3DFh` here. With the monochrome adapter, the row shows **MDA** at `3B0h - 3BFh`. |
| <span class="circle">6</span> | **Fixed disk adapter**. **Not installed** here. With a valid Xebec option ROM, the row shows **Installed** at `320h - 323h`. |
| <span class="circle">7</span> | **Switches SW1**. A lamp for each switch, and below it the meaning of the switches. See [the switch positions](#see-the-switch-positions). |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **IBM PC/XT
motherboard** in **Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window. <kbd>Tab</kbd> and
the arrow keys switch between the tabs.

<figure class="guide-screenshot" style="--screenshot-width: 1110px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/ibm-xt-board-status-terminal.png" alt="Board tab of the motherboard window in the terminal version with the same hardware and switches">
  <span class="circle" style="left: 14.08%; top: 12.89%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 53.24%; top: 20.41%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 44.32%; top: 37.97%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 51.62%; top: 56.01%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 50%; top: 74.05%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 58.11%; top: 86.08%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 71.89%; top: 14.4%;" aria-hidden="true">7</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Tabs**. Switch between **Board** and **8255A**. |
| <span class="circle">2</span> | **Conventional memory**. The RAM size from the [settings](#configuration), here **640 KiB**. |
| <span class="circle">3</span> | **8253 timer**. **Output 2 is high** or **Output 2 is low** shows the level of timer 2 OUT. A program reads the same level at port `62h` bit 5. |
| <span class="circle">4</span> | **Speaker**. **Muted** until a program sets port `61h` bit 1, then **Enabled**. |
| <span class="circle">5</span> | **Display adapter**. **CGA** at `3D0h - 3DFh` here. With the monochrome adapter, the row shows **MDA** at `3B0h - 3BFh`. |
| <span class="circle">6</span> | **Fixed disk adapter**. **Not installed** here. With a valid Xebec option ROM, the row shows **Installed** at `320h - 323h`. |
| <span class="circle">7</span> | **Switches SW1**. A lamp for each switch, and below it the meaning of the switches. See [the switch positions](#see-the-switch-positions). |

</div>
</div>

### See the switch positions

The right side of the **Board** tab shows the eight DIP switches that tell the BIOS what is installed. A lit lamp is a
switch in position **On**. **Off** reads as 1 and **On** reads as 0.

- **Switch 1**. **Off** selects a normal boot. The board always sets it this way.
- **Switch 2**. **Off** means **8087 is installed**, and **On** means **No 8087**.
- **Switches 3 and 4**. The RAM size that the board reports.
- **Switches 5 and 6**. The display adapter and its text width, here **CGA, 80 columns**.
- **Switches 7 and 8**. The number of floppy drives, always 4.

Switch 1 is bit 0 and switch 8 is bit 7, so these positions form the byte `EFh`.
[Read the SW1 equipment switches](#sw1-equipment-switches) decodes every field.

### Decode port B 4Ch

The **Port B** list at the bottom of the **8255A** tab splits the last byte written to port `61h` into its bits.
The picture of the tab is in [the next section](#inspect-the-8255a-registers).

Read from bit 7 down to bit 0, the values form `0100 1100b`, or `4Ch`:

| Bit | Value | Text in the window | Effect |
|----:|:-----:|:------------------|:-------|
| 0 | 0 | **Gate of timer channel 2**: **Low** | Timer 2 is gated off. |
| 1 | 0 | **Speaker**: **Disabled** | Timer 2 OUT doesn't reach the speaker. |
| 2 | 1 | **Unused** | Stored and read back only. |
| 3 | 1 | **Switches at port C**: **5 - 8** | Port `62h` returns switches 5–8. |
| 4 | 0 | **RAM parity check**: **Enabled** | 0 enables the check. No parity errors occur. |
| 5 | 0 | **I/O channel check**: **Enabled** | 0 enables the check. No channel errors occur. |
| 6 | 1 | **Keyboard clock**: **Released** | The keyboard may send. |
| 7 | 0 | **Keyboard latch**: **Enabled** | Scan codes may enter the latch. |

In short, the BIOS left the keyboard enabled, the speaker silent, and the upper SW1 half selected after its last
switch read.

### Inspect the 8255A registers

The 8255A peripheral interface owns ports `60h`–`63h`. The **8255A** tab shows the value and the bits of each register
next to the last byte that a program wrote to it. A lit lamp is a bit with the value 1.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 837px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/ibm-xt-board-ppi.png" alt="8255A tab: port A 0x00 direct input, port B 0x4C direct output, port C 0x3E upper and lower input, control 0x99 with group A and group B in mode 0. Below, the bits of port B: keyboard latch enabled, keyboard clock released, I/O channel check and RAM parity check enabled, switches 5 to 8 at port C, speaker disabled, gate of timer channel 2 low">
  <span class="circle" style="left: 66.44%; top: 22.51%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 67.87%; top: 28.13%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 75.04%; top: 33.76%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 81.67%; top: 39.39%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 30.48%; top: 58.82%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 62.44%; top: 53.32%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 62.26%; top: 70.2%;" aria-hidden="true">7</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Port A** (`60h`), **Direct input**. The keyboard scan-code latch. `0x00` means that no scan code is waiting. Port A is an input, so writes to `60h` change nothing. |
| <span class="circle">2</span> | **Port B** (`61h`), **Direct output**. `0x4C` is the last byte written. Reading `61h` returns it. |
| <span class="circle">3</span> | **Port C** (`62h`), **Upper input, lower input**. `0x3E` is `0011 1110b`: the low nibble `Eh` is SW1 switches 5–8, bit 4 = 1 means that the speaker line is high, bit 5 = 1 is timer 2 OUT, and bits 6–7 are 0. The output latch stays `0x00` because no port C bit is an output. |
| <span class="circle">4</span> | **Control** (`63h`), `0x99`. The mode word that the board sets at reset. A program cannot read it back: `63h` returns `FFh`. |
| <span class="circle">5</span> | **Keyboard**, bits 7 and 6 of port B. With the latch **Enabled** and the clock **Released**, the keyboard can send scan codes. |
| <span class="circle">6</span> | **Switches at port C**, bit 3 of port B. The SW1 half that port `62h` returns: **5 - 8** here, **1 - 4** when the bit is 0. |
| <span class="circle">7</span> | **Speaker** and **Gate of timer channel 2**, bits 1 and 0 of port B. Both must be 1 to play a tone. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **IBM PC/XT
motherboard** in **Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window. Select the **8255A**
tab with the arrow keys.

<figure class="guide-screenshot" style="--screenshot-width: 840px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/ibm-xt-board-ppi-terminal.png" alt="8255A tab of the motherboard window in the terminal version with the same register values">
  <span class="circle" style="left: 76.25%; top: 27.42%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 60.18%; top: 32.92%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 89.11%; top: 39%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 95.54%; top: 46.33%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 28.04%; top: 68.34%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 81.61%; top: 61%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 79.46%; top: 86.68%;" aria-hidden="true">7</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Port A** (`60h`), **Direct input**. The keyboard scan-code latch. `0x00` means that no scan code is waiting. Port A is an input, so writes to `60h` change nothing. |
| <span class="circle">2</span> | **Port B** (`61h`), **Direct output**. `0x4C` is the last byte written. Reading `61h` returns it. |
| <span class="circle">3</span> | **Port C** (`62h`), **Upper input, lower input**. `0x3E` is `0011 1110b`: the low nibble `Eh` is SW1 switches 5–8, bit 4 = 1 means that the speaker line is high, bit 5 = 1 is timer 2 OUT, and bits 6–7 are 0. The output latch stays `0x00` because no port C bit is an output. |
| <span class="circle">4</span> | **Control** (`63h`), `0x99`. The mode word that the board sets at reset. A program cannot read it back: `63h` returns `FFh`. |
| <span class="circle">5</span> | **Keyboard**, bits 7 and 6 of port B. With the latch **Enabled** and the clock **Released**, the keyboard can send scan codes. |
| <span class="circle">6</span> | **Switches at port C**, bit 3 of port B. The SW1 half that port `62h` returns: **5 - 8** here, **1 - 4** when the bit is 0. |
| <span class="circle">7</span> | **Speaker** and **Gate of timer channel 2**, bits 1 and 0 of port B. Both must be 1 to play a tone. |

</div>
</div>

### Decode control word 99h

`99h` is `1001 1001b`. It sets both groups to mode 0, simple I/O, with port B as the only output:

| Bit | Value | Meaning |
|----:|:-----:|:--------|
| 7 | 1 | Mode set, not a port C bit set/reset command |
| 6–5 | `00` | Group A (port A and port C upper) in mode 0 |
| 4 | 1 | Port A input: keyboard scan codes |
| 3 | 1 | Port C upper input: timer 2 OUT, speaker line, error flags |
| 2 | 0 | Group B (port B and port C lower) in mode 0 |
| 1 | 0 | Port B output: keyboard, speaker, and switch-bank control |
| 0 | 1 | Port C lower input: one SW1 nibble |

<span id="send-keystrokes"></span>

## Send keystrokes from a file

A file with keys types text after reset, as if someone pressed the keys. The following steps boot PC DOS 2.00,
answer its date and time prompts, and list the diskette:

1. Create a text file named `dir.txt` with one line:

   ```text
   \r\rdir\r
   ```

   Each `\r` presses Enter. The first two answer **Enter new date:** and **Enter new time:**. The rest types the
   `dir` command.
2. Choose **Emulation → Settings...** and select **IBM PC/XT motherboard**.
3. Next to **File with keys typed after start**, click **Browse...** and choose `dir.txt`. Keep
   **Delay before the first typed key [ms]** at **2500**.
4. Click **Save**, close emuStudio, and open the computer again. The board reads the file when the computer opens.
5. [Mount the PC DOS 2.00 system diskette]({{ site.baseurl }}/ibmpcxt/software#get-the-bios-and-system-diskette)
   in **Drive A:**, then click **Run emulation**.

The BIOS lists the hardware it found, and DOS asks for the date. Without a file with keys, the boot stops here and
waits, as the **PC display** window shows:

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 1051px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/ibm-xt-post-cga.png" alt="GLaBIOS start-up screen: RAM 640 KB OK, CPU 8088, LPT 03BC 0378 0278, FDD 4, Video CGA, FPU 8087, and COM 03F8 02F8. Below, PC DOS asks for a new date">
</figure>

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **PC display** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>F12</kbd> returns to the main screen.

<figure class="guide-screenshot" style="--screenshot-width: 759px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/ibm-xt-post-cga-terminal.png" alt="GLaBIOS start-up screen: RAM 640 KB OK, CPU 8088, LPT 03BC 0378 0278, FDD 4, Video CGA, FPU 8087, and COM 03F8 02F8. Below, PC DOS asks for a new date">
</figure>

</div>
</div>

With the file, the keys appear at the prompts. The board sends the scan codes
`1C 9C 1C 9C 20 A0 17 97 13 93 1C 9C`, and the listing ends with `23 File(s)` and the `A>` prompt. If your editor
ends the line with a line break, the board also sends one more Enter, `1C 9C`, and DOS repeats the `A>` prompt.

### Write the file with keys

The file is ASCII text. Each character becomes a key press followed by its release:

| Write | Types | Scan codes sent |
|:------|:------|:----------------|
| A printable character from space to `~` | The key. Uppercase letters and shifted symbols add Shift. | `a` → `1E 9E`, `A` → `2A 1E 9E AA` |
| A line break (CR, LF, or CR LF) | Enter | `1C 9C` |
| `\r` or `\n` | Enter | `1C 9C` |
| `\t` | Tab | `0F 8F` |
| `\b` | Backspace | `0E 8E` |
| `\e` | Esc | `01 81` |
| `\\` | Backslash | `2B AB` |
| `\xHH` | One raw scan code byte, without a release | `\x3B` → `3B`, the F1 press |

A final line break also counts as Enter. The settings dialog doesn't check the file. If it holds any other character
or escape, an error such as `Cannot read keys from dir.txt at character 4 - unknown escape \q` appears when the computer
opens, and the board types nothing. Automation stops with the error instead.

### Time the input

Three rules decide when each byte arrives:

- **Delay before the first typed key [ms]** counts emulated milliseconds from reset, measured in CPU clocks. A fast or
  slow host doesn't change when typing starts.
- Bytes from the file are at least 20 emulated ms apart. Each byte also waits until the BIOS has taken the previous
  one: the latch must be empty, the keyboard clock released, and port `61h` bit 7 clear.
- Keys typed in the **PC display** window go first. Bytes from the file follow when no typed key is waiting.

Each reset starts again from the first byte of the file. To load a changed file, open the computer again.

{: .warning }
> Keep the delay longer than the keyboard part of POST. When the BIOS resets the keyboard, it clears a byte that is
> waiting in the latch, and that keystroke is lost.

{: .tip }
> For headless runs, pass the same file with `--set`. See
> [send keystrokes in automation]({{ site.baseurl }}/ibmpcxt/automation#send-keystrokes).

<span id="sw1-equipment-switches"></span>

## Read the SW1 equipment switches

SW1 is a bank of eight DIP switches that tells the BIOS what is installed. The board derives the switches from the
configuration, so the byte changes when you swap the display adapter or install the 8087. This section compares two
configurations, decodes each field, and shows how a program reads the byte.

### Compare CGA with MDA and the 8087

Two machines with 640 KiB of RAM show how the switches follow the hardware: one with CGA and no 8087, and one with MDA
and an 8087.

The first machine reads `EDh`. To set it up,
[remove the 8087]({{ site.baseurl }}/ibmpcxt/i8087-coprocessor#add-or-remove-the-8087) from the preset. The [Board tab](#see-the-switch-positions) shows switches 2
and 5 **On**.

The second machine reads `FFh`. To set it up,
[switch the adapter to MDA]({{ site.baseurl }}/ibmpcxt/pc-video#switch-the-adapter-to-mda) in the preset, which contains
the 8087, and open the computer again. The tab then shows all eight switches **Off**:

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 837px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/ibm-xt-board-switches-mda.png" alt="Board tab with MDA and the 8087: all switches Off; switch 2 reads 8087 is installed; switches 5 and 6 read Display: MDA, 80 columns">
  <span class="circle" style="left: 89.8%; top: 48.08%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 96.79%; top: 59.85%;" aria-hidden="true">2</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Switch 2**. **Off** means **8087 is installed**, bit 1 = 1. |
| <span class="circle">2</span> | **Switches 5 and 6**. **Off, Off** means **MDA, 80 columns**. MDA turns switch 5 off, bit 4 = 1. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **IBM PC/XT
motherboard** in **Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window.

<figure class="guide-screenshot" style="--screenshot-width: 1110px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/ibm-xt-board-switches-mda-terminal.png" alt="Board tab in the terminal version with MDA and the 8087: all switches are Off">
  <span class="circle" style="left: 89.73%; top: 37.97%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 95.41%; top: 54.51%;" aria-hidden="true">2</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Switch 2**. **Off** means **8087 is installed**, bit 1 = 1. |
| <span class="circle">2</span> | **Switches 5 and 6**. **Off, Off** means **MDA, 80 columns**. MDA turns switch 5 off, bit 4 = 1. |

</div>
</div>

The two bytes differ in bits 1 and 4:

| Bit | Switch | Field | `EDh`: CGA, no 8087 | `FFh`: MDA and 8087 |
|----:|-------:|:------|:----------:|:-------------------:|
| 0 | 1 | Boot | 1 | 1 |
| 1 | 2 | 8087 | **0** | **1** |
| 2 | 3 | Planar RAM, low bit | 1 | 1 |
| 3 | 4 | Planar RAM, high bit | 1 | 1 |
| 4 | 5 | Display, low bit | **0** | **1** |
| 5 | 6 | Display, high bit | 1 | 1 |
| 6 | 7 | Floppy drives, low bit | 1 | 1 |
| 7 | 8 | Floppy drives, high bit | 1 | 1 |

The other two combinations change one bit each: the preset, CGA with the 8087, reads `EFh`, and MDA without the 8087
reads `FDh`.

### Decode each switch field

On a physical 5160 board, a closed switch (**On**) reads as 0 and an open switch (**Off**) reads as 1. The fields
mean:

| Bits | Switches | IBM meaning | emuStudio value |
|:-----|:---------|:------------|:----------------|
| 0 | 1 | 0 = loop on POST, 1 = normal boot | Always 1. |
| 1 | 2 | 0 = no 8087, 1 = 8087 installed | 1 only when the Intel 8087 is installed. |
| 3–2 | 4, 3 | Planar RAM for `00`, `01`, `10`, `11`. Early board: 64, 128, 192, 256 KiB. Later board: 256, 512, 576, 640 KiB. | From **Conventional RAM [KiB]**. 64–192 KiB use the early codes. 256–448 KiB report 256 KiB on the board, and the rest counts as expansion memory. 512–640 KiB use the later codes. |
| 5–4 | 6, 5 | `00` = no adapter or EGA, `01` = CGA 40×25, `10` = CGA 80×25, `11` = MDA 80×25 | `10` with CGA, `11` with MDA. |
| 7–6 | 8, 7 | `00` = 1, `01` = 2, `10` = 3, `11` = 4 diskette drives | Always `11`. Drives A: through D: are reported even when empty. |

### Read SW1 from a program

Port `62h` returns one half of SW1 at a time. Bit 3 of port `61h` selects the half. This routine reads both halves,
combines them, and restores port `61h`:

```asm
; Run with exclusive access to port 61h. Returns SW1 in AL.
; Uses BL, BH and CL.
in  al, 61h
mov bl, al
and al, 0F7h        ; bit 3 = 0: switches 1-4
out 61h, al
in  al, 62h
and al, 0Fh
mov bh, al
mov al, bl
or  al, 08h         ; bit 3 = 1: switches 5-8
out 61h, al
in  al, 62h
and al, 0Fh
mov cl, 4
shl al, cl
or  bh, al
mov al, bl
out 61h, al         ; restore port B
mov al, bh
```

With the preset, the routine returns `AL` = `EFh`. Port `60h` always returns the keyboard latch, never SW1.

## Programming reference

This section lists what a program sees on the bus: the memory map, the I/O ports with their IRQ and DMA lines, the
8255A port bits, and the keyboard protocol. The diagram shows all of them at once.

[![IBM PC/XT bus map: the 8088 and 8087 with the board chips on the left, the system bus in the center, and the expansion cards with their I/O ports, IRQs, and DMA channels on the right, above a memory map from 00000h to FFFFFh]({{ site.baseurl }}/assets/ibmpcxt/ibm-xt-board-bus.svg)]({{ site.baseurl }}/assets/ibmpcxt/ibm-xt-board-bus.svg)

### Memory map

The board stores writable memory in a 1 MiB `byte-mem` backing store. The bundled CPU starts at `FFFF:0000`,
physical `FFFF0h`, where the BIOS begins POST. Before it boots a disk, the BIOS scans for option ROMs such as the
Xebec fixed-disk ROM.

| Physical range | Access | Use |
|:---------------|:-------|:----|
| `00000h` to the configured RAM limit | Read/write | Conventional RAM. With 640 KiB, the last byte is at `9FFFFh`. The interrupt vector table starts at `00000h`, and the BIOS data area starts at `00400h`. |
| `B0000h`–`B0FFFh` | Read/write with MDA | 4 KiB of monochrome display RAM. |
| `B8000h`–`BBFFFh` | Read/write with CGA | 16 KiB of color/graphics display RAM. |
| `C8000h`–`C8000h` + ROM size − 1 | Read-only when installed | Xebec fixed-disk option ROM, usually 8 KiB, ending at `C9FFFh`. |
| System ROM start–`FFFFFh` | Read-only | System firmware, aligned to the top of memory. An 8 KiB ROM such as GLaBIOS fills `FE000h`–`FFFFFh`. |
| All other addresses | Read `FFh`, writes ignored | Unmapped space, including the inactive video window. |

The system ROM can have one of five sizes. Each size starts at a different address and needs reset code at a
different file offset:

| System ROM size | First physical address | Offset of the reset instruction in the file |
|----------------:|:-----------------------|:--------------------------------------------|
| 8 KiB | `FE000h` | `1FF0h` |
| 16 KiB | `FC000h` | `3FF0h` |
| 32 KiB | `F8000h` | `7FF0h` |
| 40 KiB | `F6000h` | `9FF0h` |
| 64 KiB | `F0000h` | `FFF0h` |

For split dumps, form one raw image in ascending address order. For example, place 32 KiB of BASIC before the
8 KiB BIOS to map BASIC at `F6000h` and BIOS at `FE000h`. The loader checks only the size, so check that your image
contains valid reset code at the listed offset.

The Xebec ROM accepts 512-byte multiples from 512 bytes through 32 KiB. It starts with `55h AAh`. Byte 2 declares
its size in 512-byte units, and the sum of the declared bytes modulo 256 must be zero. An installed ROM enables the
adapter's ports. If the settings name a fixed-disk image but no option ROM, an error dialog appears and the computer opens
without the adapter.

### I/O ports, IRQs, and DMA

The board decodes the ports below. Unmapped reads return `FFh`, and writes to them are ignored. The 8088 has an
8-bit external data bus, so use byte I/O for registers. Word I/O accesses the low byte at the given port and the
high byte at the next port.

| Ports | Device | Connection |
|:------|:-------|:-----------|
| `00h`–`0Fh` | [8237A DMA]({{ site.baseurl }}/ibmpcxt/pc-dma) | DMA registers. Channel 0 services memory-refresh requests. |
| `20h`–`21h` | [8259A PIC]({{ site.baseurl }}/ibmpcxt/pc-pic) | Command and data. The PIC supplies the vector when the CPU acknowledges an interrupt. |
| `40h`–`43h` | [8253 PIT]({{ site.baseurl }}/ibmpcxt/pc-pit) | Channels 0, 1, 2 and control. Channel 0 raises IRQ 0, channel 1 requests DMA refresh, and channel 2 drives the speaker. |
| `60h`–`63h` | 8255A PPI | Keyboard, SW1, speaker control, and mode. See [8255 PPI registers](#8255-ppi-registers). |
| `81h`, `82h`, `83h`, `87h` | DMA page registers | Write-only. They hold the high address nibble for channels 2, 3, 1, and 0. Reads in `80h`–`87h` return `FFh`. |
| `A0h`–`AFh` | NMI mask | Write bit 7 = 1 to enable NMI. Reset masks NMI. |
| `278h`–`27Ah`, `378h`–`37Ah`, `3BCh`–`3BEh` | [Parallel printer]({{ site.baseurl }}/ibmpcxt/pc-parallel) | Three printer ports, each enabled by default. IRQ 7 when a port's control bit 4 is set. |
| `2F8h`–`2FFh` | [COM2]({{ site.baseurl }}/ibmpcxt/pc-serial) | IRQ 3. |
| `320h`–`323h` | [Xebec fixed disk]({{ site.baseurl }}/ibmpcxt/pc-disk) | Active with a valid option ROM. Default IRQ 5, DMA 3. |
| `3B0h`–`3BFh` | [MDA]({{ site.baseurl }}/ibmpcxt/pc-video) | Decoded when MDA is selected, except `3BCh`–`3BEh`, which belong to the printer port. |
| `3D0h`–`3DFh` | [CGA]({{ site.baseurl }}/ibmpcxt/pc-video) | Decoded when CGA is selected. |
| `3F0h`–`3F7h` | [uPD765 floppy]({{ site.baseurl }}/ibmpcxt/pc-floppy) | Default IRQ 6, DMA 2. |
| `3F8h`–`3FFh` | [COM1]({{ site.baseurl }}/ibmpcxt/pc-serial) | IRQ 4. |

The 8259A has eight interrupt lines. The BIOS maps them to vectors `08h`–`0Fh`:

| IRQ | Vector | Device |
|----:|:------:|:-------|
| 0 | `08h` | PIT channel 0, the system timer |
| 1 | `09h` | XT keyboard |
| 2 | `0Ah` | Free |
| 3 | `0Bh` | COM2 |
| 4 | `0Ch` | COM1 |
| 5 | `0Dh` | Xebec fixed disk |
| 6 | `0Eh` | Floppy controller |
| 7 | `0Fh` | Parallel printer |

The 8237A has four channels. Each one has its own page register:

| Channel | Page register | Device |
|--------:|:-------------:|:-------|
| 0 | `87h` | Memory refresh, requested by PIT channel 1 |
| 1 | `83h` | Free |
| 2 | `81h` | Floppy controller |
| 3 | `82h` | Xebec fixed disk |

The timing follows the 5160:

- The PIT counts once per four CPU clocks, or 1.19325 MHz at the preset frequency.
- Each I/O bus cycle takes 5 CPU clocks, one wait state more than a memory cycle.
- DMA can take a bus cycle when the bus is unlocked, and devices advance during DMA cycles too. Form a DMA address
  as `(page & 0Fh) << 16 | offset` and keep each transfer inside its 64 KiB page. The 16-bit offset wraps within
  that page.

The disk plugins hold their IRQ and DMA settings. An installed 8087 raises NMI when its interrupt request rises while
port `A0h` bit 7 is 1, or when a program sets that bit while the request is pending.

### 8255 PPI registers

The board sets the 8255A to control word `99h` at reset: port A and port C are inputs, and port B is an output. A
later mode-set write to `63h` clears the port latches.

| Port | Read | Write |
|:-----|:-----|:------|
| `60h` · A | The keyboard latch. `00h` when it is empty. | Ignored while port A is an input. |
| `61h` · B | The last byte written. | Sets all bits and updates the keyboard, the speaker, and the timer 2 gate. |
| `62h` · C | SW1 half, speaker line, and timer 2 OUT. See below. | Changes only bits programmed as outputs. With `99h`, none. |
| `63h` · Control | `FFh` | Mode set when bit 7 is 1. Port C bit set/reset when bit 7 is 0. |

#### Port 61h bits

| Bit | Mask | Function |
|----:|:-----|:---------|
| 0 | `01h` | PIT channel 2 gate. 0 closes the gate, 1 opens it. The timer mode decides how the gate affects counting. |
| 1 | `02h` | Speaker data. 1 passes timer 2 OUT to the speaker, 0 mutes it. |
| 2 | `04h` | Unused. Stored and read back. |
| 3 | `08h` | SW1 half at `62h`. 0 selects switches 1–4, 1 selects switches 5–8. |
| 4 | `10h` | RAM parity check. 0 enables it on IBM hardware. Stored and read back. |
| 5 | `20h` | I/O channel check. 0 enables it on IBM hardware. Stored and read back. |
| 6 | `40h` | Keyboard clock. 0 holds it low, 1 releases it. Holding it low for at least 6 ms and then releasing it resets the keyboard. |
| 7 | `80h` | 1 clears the keyboard latch and blocks new bytes. 0 lets the keyboard deliver data while its clock is released. |

#### Port 62h bits

| Bits | Value |
|:-----|:------|
| 3–0 | SW1 switches 1–4 or 5–8, selected by port `61h` bit 3. |
| 4 | Speaker line after the board's inverting driver. Reads 0 only while port `61h` bit 1 is 1 and timer 2 OUT is high. |
| 5 | Timer 2 OUT, whatever port `61h` bit 1 holds. |
| 6 | 0. I/O channel check on IBM hardware. |
| 7 | 0. RAM parity check on IBM hardware. |

#### Port 63h control word

| Bits | Mode set (bit 7 = 1) | Port C bit set/reset (bit 7 = 0) |
|:-----|:---------------------|:---------------------------------|
| 6–5 | Group A mode: `00` = 0, `01` = 1, `1x` = 2 | Ignored |
| 4 | Port A: 0 = output, 1 = input | Ignored |
| 3 | Port C upper: 0 = output, 1 = input | Bit number, high bit |
| 2 | Group B mode: 0 = 0, 1 = 1 | Bit number |
| 1 | Port B: 0 = output, 1 = input | Bit number, low bit |
| 0 | Port C lower: 0 = output, 1 = input | 1 sets the bit, 0 clears it |

The plugin models all three 8255A modes, but XT software uses mode 0. A bit set/reset command changes only port C bits
that are outputs, so it has no visible effect with `99h`.

### XT keyboard

The physical 5160 uses a 5-pin DIN connector for its XT keyboard. The keyboard sends one scan code per key event:
a make code on press and the same code with bit 7 set on release. The diagram follows the **A** key from the
keyboard to the BIOS keyboard buffer:

![XT keyboard path: pressing A sends make code 1Eh into the port 60h latch, IRQ 1 makes the BIOS INT 9 handler read 60h, pulse port 61h bit 7, send EOI, and store ASCII 61h with scan code 1Eh in the keyboard buffer; releasing A sends 9Eh]({{ site.baseurl }}/assets/ibmpcxt/ibm-xt-board-keyboard.svg){: style="max-width: 556px; width: 100%; height: auto;" }

The emulated keyboard reacts to these events:

| Event | Emulator behavior |
|:------|:------------------|
| Focused host key | Queues a set 1 make code. Release queues the same code with bit 7 set. Host key repeat may send several make codes. Losing focus releases held keys. |
| Queue full | The host queue holds 64 pending bytes, plus the latch. New host bytes are dropped when the queue is full. |
| Clock released and latch empty | Delivers the next byte and raises IRQ 1. Reading `60h` leaves the latch intact. |
| Port `61h` bit 7 set | Clears the latch. No new byte arrives until bit 7 is 0 again. |
| Clock held low for at least 6 emulated ms, then released | Clears the latch. About 2 emulated ms later, the self-test byte `AAh` goes ahead of pending keys. |
| Delay before the first typed key expires | Bytes from the [file with keys](#send-keystrokes) can enter the empty latch after pending host bytes. |

The **PC display** window maps the following host keys. Ranges list consecutive make codes in the order shown.

| Host keys | Make codes (hex) |
|:----------|:-----------------|
| Esc, Backspace, Tab, Enter (main or keypad), Space | `01`, `0E`, `0F`, `1C`, `39` |
| `1234567890`, minus, equals | `02`–`0D` |
| `QWERTYUIOP`, left bracket, right bracket | `10`–`1B` |
| `ASDFGHJKL`, semicolon, apostrophe | `1E`–`28` |
| Backtick, backslash | `29`, `2B` |
| `ZXCVBNM`, comma, period, slash | `2C`–`35` |
| Shift (left or right), Control, Alt or `AltGr`, Caps Lock | `2A`, `1D`, `38`, `3A` |
| F1–F10, `Num Lock`, Scroll Lock | `3B`–`44`, `45`, `46` |
| Keypad 0–9, in digit order | `52 4F 50 51 4B 4C 4D 47 48 49` |
| Home, ↑, Page Up, ←, →, End, ↓, Page Down, Insert, Delete | `47 48 49 4B 4D 4F 50 51 52 53` |
| Keypad multiply or Print Screen, subtract, add, decimal | `37`, `4A`, `4E`, `53` |

Unmapped host keys stay with the host.

### Programming considerations

| When writing… | Do this |
|:--------------|:--------|
| A DOS or BIOS application | Use `INT 11h` for the BIOS equipment word, `INT 16h` for keyboard input, and `INT 13h` for disks. The equipment word has its own layout. |
| A bare-metal IRQ 1 handler | Keep port A an input and release the keyboard clock. Read `60h`, pulse port `61h` bit 7 high then low, and send the PIC a nonspecific EOI by writing `20h` to port `20h`. With PIC base `08h`, IRQ 1 uses vector `09h`. Install the handler before enabling interrupts. |
| An update to port `61h` | Read, change only the required bits, and write back. Coordinate with any IRQ handler that also writes the port. Setting bit 7 clears the current scan code. |
| A speaker tone | Program PIT channel 2 through `43h` and `42h`, then set bits 0 and 1 of `61h`. Clear them to silence it. Preserve the other bits. |
| A ROM or boot sector | Put valid reset code at physical `FFFF0h` for a ROM. Boot sectors use the BIOS bootstrap path. [Assemble and run your own program]({{ site.baseurl }}/ibmpcxt/as-8086#assemble-and-run-your-own-program). |

## Configuration

<span id="set-the-system-bios"></span>

To select the system BIOS, the RAM size, or a file with keys, choose **Emulation → Settings...** and select
**IBM PC/XT motherboard**. The changes take effect when you open the computer next time. If you have no BIOS,
[get a compatible one]({{ site.baseurl }}/ibmpcxt/software#get-the-bios-and-system-diskette) first.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 724px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/ibm-xt-board-settings.png" alt="Settings dialog with IBM PC/XT motherboard selected: ROM with BIOS ibm-pc-xt/xt-bios.bin, Conventional RAM 640 KiB, an empty file with keys typed after start, and a delay of 2500 ms">
  <span class="circle" style="left: 27.65%; top: 54.45%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 45.74%; top: 20.29%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 52.3%; top: 31.47%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 56.79%; top: 42.24%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 37.18%; top: 55.49%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 89.46%; top: 95.65%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Plugin**. Select **IBM PC/XT motherboard** under **Devices**. |
| <span class="circle">2</span> | **ROM with BIOS**. The system ROM, a raw image of 8, 16, 32, 40, or 64 KiB. **Browse...** offers `.bin` and `.rom` files. |
| <span class="circle">3</span> | **Conventional RAM [KiB]**. Choose 64–640 KiB in steps of 16 KiB. SW1 switches 3 and 4 follow this value. |
| <span class="circle">4</span> | **File with keys typed after start**. The optional [file with keys](#send-keystrokes). Leave it empty to type nothing. |
| <span class="circle">5</span> | **Delay before the first typed key [ms]**. Emulated time from reset until typing starts. |
| <span class="circle">6</span> | **Save**. Save the settings to the computer configuration file. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#change-settings-in-a-terminal), choose
**Settings** on the main screen and select **IBM PC/XT motherboard** in the list.

<figure class="guide-screenshot" style="--screenshot-width: 849px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/ibm-xt-board-settings-terminal.png" alt="Settings dialog in the terminal version with IBM PC/XT motherboard selected and its settings on the right side">
  <span class="circle" style="left: 25.48%; top: 50%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 25.62%; top: 26.9%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 25.62%; top: 38.66%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 47.88%; top: 44.33%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 62.72%; top: 58.51%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 80.74%; top: 86.87%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **IBM PC/XT motherboard** under **Devices**. |
| <span class="circle">2</span> | **ROM with BIOS**. The system ROM, a raw image of 8, 16, 32, 40, or 64 KiB. **Browse…** offers `.bin` and `.rom` files. |
| <span class="circle">3</span> | **Conventional RAM [KiB]**. Choose 64–640 KiB in steps of 16 KiB. SW1 switches 3 and 4 follow this value. |
| <span class="circle">4</span> | **File with keys typed after start**. The optional [file with keys](#send-keystrokes). Leave it empty to type nothing. |
| <span class="circle">5</span> | **Delay before the first typed key [ms]**. Emulated time from reset until typing starts. |
| <span class="circle">6</span> | **Save**. Save the settings to the computer configuration file. |

</div>
</div>

{: .note }
> A missing BIOS file or a wrong ROM size doesn't stop the computer from opening. An error appears, and the ROM area
> reads `FFh`, so no BIOS starts. Set a valid file, then open the computer again. Automation stops with the error
> instead.

Other plugins hold the rest of the hardware settings:

- The option ROM of the fixed disk is in the
  [PC fixed disks settings]({{ site.baseurl }}/ibmpcxt/pc-disk#configure-the-option-rom-and-cpu-connection).
- The display adapter is in the
  [PC display settings]({{ site.baseurl }}/ibmpcxt/pc-video#switch-the-adapter-to-mda).
- The 8087 has no settings. It is installed when its plugin is in the computer. See
  [Add or remove the 8087]({{ site.baseurl }}/ibmpcxt/i8087-coprocessor#add-or-remove-the-8087).

### Configuration file

The same settings are in the `settings` table of the device in the computer configuration file.

|---
|Name | Type | Default value | Valid values | Description
|-|:-----|-|-|-
|`firmware`       | `string` | `"ibm-pc-xt/xt-bios.bin"` | Path to a file of 8, 16, 32, 40, or 64 KiB | System ROM. A relative path starts in the `media/` directory of emuStudio. An empty path means the default file.
|`ram_kb`         | `integer` | 640 | 64–640 in steps of 16 | Conventional RAM in KiB, used after a reset. Any other value is ignored, and the board has 640 KiB.
|`input_file`     | `string` | empty | Path to an ASCII file | Keys typed after reset. A relative path starts in the current directory.
|`input_delay_ms` | `integer` | 2500 | 0–2147483647 | Emulated milliseconds from reset to the first key. With a negative value, the computer doesn't open.
|---

For example, the following settings select a 256 KiB machine that types the keys from `dir.txt` after 4 seconds:

```toml
[DEVICE.settings]
firmware = "ibm-pc-xt/xt-bios.bin"
ram_kb = 256
input_file = "dir.txt"
input_delay_ms = 4000
```

## Original manuals

- [IBM Personal Computer XT Technical Reference (April 1983, PDF)][ibm-manual]{:target="_blank"}
- [System-board block diagram (PDF)][ibm-block]{:target="_blank"}
- [Board layout and SW1 location (PDF)][ibm-layout]{:target="_blank"}
- [XT keyboard interface (PDF)][ibm-keyboard]{:target="_blank"}
- [IBM 5155 and 5160 Technical Reference (March 1986, PDF)][ibm-ppi]{:target="_blank"}

[ibm-manual]: https://minuszerodegrees.net/manuals/IBM_5160_Technical_Reference_APR83.pdf
[ibm-block]: https://old.vgamuseum.info/images/stories/doc/ibm/ibm5160techref.pdf#page=17
[ibm-layout]: https://old.vgamuseum.info/images/stories/doc/ibm/ibm5160techref.pdf#page=23
[ibm-ppi]: https://www.minuszerodegrees.net/manuals/IBM/IBM_5155_5160_Technical_Reference_6280089_MAR86.pdf#page=50
[ibm-keyboard]: https://minuszerodegrees.net/manuals/IBM_5160_Technical_Reference_APR83.pdf#page=79
[board-photo]: https://commons.wikimedia.org/wiki/File:IBM_XT_5160_motherboard.jpg
[board-photo-license]: https://creativecommons.org/licenses/by-sa/4.0/
