---
layout: default
title: PC Display
nav_order: 7
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/pc-video
---

{% include analytics.html category="IBMPCXT" %}

# PC Display

PC Display emulates the IBM Color/Graphics Monitor Adapter (CGA) or the IBM Monochrome Display and Printer Adapter
(MDA), together with an IBM monitor in a window. The PC/XT preset starts with CGA and the IBM 5153 Color Display.
Switch to MDA to get the IBM 5151 Monochrome Display.

![IBM 5151, 5153, and 5154 monitors]({{ site.baseurl }}/assets/ibmpcxt/ibm-monitors.jpg)

[Photo by phreakindee](https://commons.wikimedia.org/wiki/File:IBM_5151,_5153,_5154_monitors.jpg){:target="_blank"}, [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/){:target="_blank"}.

- CGA shows 40×25 and 80×25 text, 320×200 graphics in 4 colors, and 640×200 graphics in 2 colors.
- MDA shows 80×25 text with 9×14 character cells and the underline, bright, reverse, and blink attributes.
- Characters come from dumps of the original IBM character ROMs.
- An on-screen 83-key IBM XT keyboard sits below the monitor when you need it.
- The picture is rebuilt from video memory, the mode registers, and the cursor and start-address registers. The other
  6845 timing registers are stored but don't change the picture, which always has 25 text rows.
- The CGA border color is not drawn, and there is no light pen or composite output.

## Original manuals

- [IBM 5160 Guide to Operations and Technical Reference, including adapter documentation and BIOS listings](https://www.pcjs.org/documents/manuals/ibm/#pc-xt-model-5160){:target="_blank"}
- [IBM operating system and BASIC manuals](https://www.pcjs.org/documents/manuals/ibm/){:target="_blank"}
- [Intel 8086 family manuals and data sheets](https://www.bitsavers.org/components/intel/8086/){:target="_blank"}

## Open the monitor and use the keyboard

The monitor window shows the screen and passes your keystrokes to the emulated XT keyboard.

1. Open the **IBM PC/XT (5160)** computer. On the **Emulator** tab, double-click **PC Display** in
   **Peripheral devices**. The **IBM CGA display** window opens with the 5153 monitor.
2. Click the screen. The window takes the keyboard focus.
3. Type. For example, at the PC DOS `A>` prompt type `ver` and press <kbd>Enter</kbd>. DOS prints its version.
4. Next, click **Show keyboard** at the bottom left. The on-screen IBM XT keyboard opens below the monitor.
   Click a key to press it. The key is released when you release the mouse button.

<figure class="guide-screenshot" style="--screenshot-width: 680px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-video-keyboard.png" alt="PC DOS 2.00 version and directory listing on the emulated IBM 5153 monitor, with the on-screen IBM XT keyboard shown below">
  <span class="circle" style="left: 66.2%; top: 14.7%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 5%; top: 70.9%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 15.8%; top: 75.7%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 22.9%; top: 87.7%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 89.1%; top: 93%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Screen**. Click it to give the window the keyboard focus. Here it shows the output of `ver` and `dir /w`. |
| <span class="circle">2</span> | **Show keyboard**. Show or hide the on-screen keyboard. While the keyboard is shown, the tooltip reads **Hide keyboard**. |
| <span class="circle">3</span> | **On-screen keyboard**. The 83 keys of the IBM XT keyboard. Each click sends the key's XT scan code. |
| <span class="circle">4</span> | <kbd>Ctrl</kbd>. <kbd>Ctrl</kbd>, both <kbd>Shift</kbd> keys, and <kbd>Alt</kbd> latch. The first click holds the key down, and the second click releases it. Latch <kbd>Ctrl</kbd>, then click <kbd>C</kbd> to send <kbd>Ctrl</kbd>+<kbd>C</kbd>. |
| <span class="circle">5</span> | **Numeric keypad**. It also carries the cursor keys. The host arrow keys and <kbd>Home</kbd>, <kbd>End</kbd>, <kbd>PgUp</kbd>, <kbd>PgDn</kbd>, <kbd>Ins</kbd>, and <kbd>Del</kbd> send these keypad keys. |

<kbd>Tab</kbd> and <kbd>Esc</kbd> go to the guest as well, so they don't move the focus or close the window. The XT
keyboard has <kbd>F1</kbd>–<kbd>F10</kbd> only, so the host <kbd>F11</kbd> and <kbd>F12</kbd> keys send nothing.

{: .note }
> The guest receives keys only while the window has the focus. When the window loses the focus, emuStudio releases
> every held key and clears the latched <kbd>Ctrl</kbd>, <kbd>Shift</kbd>, and <kbd>Alt</kbd> keys. Hiding the keyboard or closing the window does the
> same. After you use the debugger or another window, click the screen again before you type.

## Switch the adapter to MDA

Use MDA for software written for the monochrome adapter. The adapter is chosen when the computer opens, so the
change needs a reopened computer.

1. On the **Emulator** tab, select **PC Display** and click **Show settings...**. The **PC Display settings** dialog
   opens. Its controls are described in [Configuration](#configuration).
2. Set **Display adapter** to **MDA** and click **Save**.
3. Reopen the virtual computer.
4. Open **PC Display** again. The **IBM MDA display** window shows the 5151 monitor, and the GLaBIOS start-up
   screen reports `Video [ Mono ]`.

<figure class="guide-screenshot" style="--screenshot-width: 680px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-video-mda-post.png" alt="GLaBIOS start-up screen in green on the emulated IBM 5151 monochrome monitor, reporting Video Mono">
  <span class="circle" style="left: 50.9%; top: 30.2%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 85.3%; top: 16.9%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 81.3%; top: 65.6%;" aria-hidden="true">3</span>
</figure>

Monitor artwork based on ["5151 monochrome monitor" by steverenouk](https://commons.wikimedia.org/wiki/File:5151_monochrome_monitor.jpg){:target="_blank"}, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/){:target="_blank"}.

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Video**. GLaBIOS reads the equipment switches and reports `Mono` for MDA. With CGA it reports `CGA`. |
| <span class="circle">2</span> | **Monitor badge**. The IBM 5151 **Personal Computer Display** replaces the 5153 **Personal Computer Color Display**. |
| <span class="circle">3</span> | **Contrast and Brightness**. The 5151 bezel has these two knobs only. It has no **Power** knob. |

The board reports the adapter to the BIOS through the SW1 equipment switches. With CGA, SW1‑5 is ON and SW1‑6 is
OFF (CGA 80×25). With MDA, both are OFF, and the switch byte changes from `EFh` to `FFh`. The board derives these
switches from the preset, so there is nothing else to set. See
[SW1 equipment switches]({{ site.baseurl }}/ibmpcxt/ibm-xt-board#sw1-equipment-switches).

{: .note }
> MDA has no graphics modes. Keep CGA for software that draws pictures.

## Save the screen text to a file

PC Display can write the final text screen to a file, so a headless run leaves a readable result.

1. On the **Emulator** tab, select **PC Display** and click **Show settings...**.
2. Under **Redirect output**, type a path in **Output file** or click **Browse…**. Click **Save**.
3. Run the computer with [automation]({{ site.baseurl }}/ibmpcxt/automation#boot-and-capture-screen-text). In a
   headless run, set the key instead: `--set 'device:pc-video.outputFileName="screen.txt"'`.
4. After the automation run stops, open the file. It holds the 25 visible text rows.

The file is written only when automation stops, and it replaces any older file. A GUI session without automation
doesn't write it. Trailing spaces are removed and the text is saved in UTF-8. Code page 437 characters become their
Unicode equivalents, so the GLaBIOS heart reads as `♥`. A file written during the GLaBIOS start-up contains these lines:

```text
GLaBIOS [♥] Reboot the Past
(C) 2022-26 640KB Released under GPLv3

Boot   [ COLD ]
RAM    [ 640 KB OK ]            Video  [ CGA ]
```

In a graphics mode, or while bit 3 of the mode register turns the video off, the file is empty.

## PC Display Window

The window draws the IBM monitor around the emulated screen and repaints it about 30 times per second. The figure
shows the CGA window during the GLaBIOS start-up.

<figure class="guide-screenshot" style="--screenshot-width: 680px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/ibm-xt-post-cga.png" alt="GLaBIOS start-up screen in color on the emulated IBM 5153 monitor, listing LPT, COM, video, and disk equipment">
  <span class="circle" style="left: 51.5%; top: 27.9%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 87.9%; top: 12.7%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 84.6%; top: 46.7%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 84.2%; top: 54.4%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 84.2%; top: 64.5%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 84.2%; top: 74.9%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 4.6%; top: 97.9%;" aria-hidden="true">7</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Screen**. The 80×25 text screen, here with GLaBIOS reporting `Video [ CGA ]`. Click it to type. |
| <span class="circle">2</span> | **Monitor badge**. **Personal Computer Color Display** marks the IBM 5153 used with CGA. |
| <span class="circle">3</span> | **Power light**. Green while the monitor is on. It goes dark when you turn the monitor off. |
| <span class="circle">4</span> | **Power**. Click it to turn the picture off or on. The computer keeps running. |
| <span class="circle">5</span> | **Contrast**. Drag up or scroll up to raise the contrast. Drag down or scroll down to lower it. |
| <span class="circle">6</span> | **Brightness**. Drag or scroll the same way to change the brightness. |
| <span class="circle">7</span> | **Show keyboard**. Show the on-screen XT keyboard, as described in [Open the monitor and use the keyboard](#open-the-monitor-and-use-the-keyboard). |

The knobs change only the displayed picture. They don't change video memory or the screen text file.

## Compare CGA and MDA

The two adapters differ in ports, memory, character cells, and modes. The table compares them side by side.

| Feature | CGA | MDA |
|:--------|:----|:----|
| I/O ports | `3D0h`–`3DFh` | `3B0h`–`3BFh`, except `3BCh`–`3BEh`, which belong to the [printer port]({{ site.baseurl }}/ibmpcxt/pc-parallel) |
| Video memory | 16 KiB at `B8000h` (`B800:0000`) | 4 KiB at `B0000h` (`B000:0000`) |
| Text modes | 40×25 and 80×25 in 16 colors | 80×25 monochrome |
| Graphics modes | 320×200 in 4 colors, 640×200 in 2 colors | None |
| Character cell | 8×8 dots on a 640×200 screen | 9×14 dots on a 720×350 screen |
| Character ROM | `CGA.F08` | `MDA9.F14` |
| Monitor | IBM 5153 Color Display | IBM 5151 Monochrome Display |
| BIOS video report | `Video [ CGA ]` | `Video [ Mono ]` |

VileR made both fonts as unmodified code page 437 dumps of the IBM character ROMs and publishes them in
[The Ultimate Oldschool PC Font Pack](https://int10h.org/oldschool-pc-fonts/){:target="_blank"}.
[`CGA.F08`](https://github.com/viler-int10h/vga-text-mode-fonts/blob/master/FONTS/PC-IBM/CGA.F08){:target="_blank"}
stores 8 scan lines per character and
[`MDA9.F14`](https://github.com/viler-int10h/vga-text-mode-fonts/blob/master/FONTS/PC-IBM/MDA9.F14){:target="_blank"}
stores 14. The MDA adds the ninth dot column itself. For box-drawing characters `C0h`–`DFh` it repeats the eighth
dot, so horizontal lines join.

## Programming reference

This section covers the memory layout, an example program, and the adapter registers. The port numbers use the CGA
base; for MDA, replace `3Dxh` with `3Bxh`.

### Video memory

Each text cell takes two bytes: the character code, then the attribute. The cell at row *r* and column *c* starts at
offset (*r* × 80 + *c*) × 2 in 80-column modes. For example, `B800:00A0h` is the first cell of the second row.
Writes appear on the next repaint, because the window reads video memory directly. Addresses wrap inside the 16 KiB
or 4 KiB window.

The attribute byte works differently on the two adapters.

| Attribute bits | CGA | MDA |
|:---------------|:----|:----|
| 3–0 | Foreground color 0–15 | Bit 3 makes the character bright. Bits 2–0 set to `001` underline it. |
| 6–4 | Background color 0–7 | `70h` shows reverse video. `00h` and `08h` hide the character. |
| 7 | Blink when mode bit 5 is 1, else background intensity | Blink when mode bit 5 is 1 |

The 16 CGA colors are 0 black, 1 blue, 2 green, 3 cyan, 4 red, 5 magenta, 6 brown, 7 light gray, and 8–15 their
bright versions. Attribute `1Eh` is yellow (`Eh`) on blue (`1h`).

In 320×200 and 640×200 modes, even pixel rows start at offset `0000h` and odd rows at `2000h`, 80 bytes per row.
A 320×200 byte holds 4 pixels of 2 bits each. A 640×200 byte holds 8 pixels of 1 bit each.

### Write a character to the screen

This program turns on 80×25 text, writes a yellow `A` on blue into the top-left cell, and shows the cursor under it.
Run it as described in [Assemble and run a program]({{ site.baseurl }}/ibmpcxt/as-8086#assemble-and-run-a-program).

```asm
.8086
org 100h

    mov dx, 3D8h
    mov al, 09h              ; mode: 80x25 text, video on
    out dx, al

    mov ax, 0B800h
    mov es, ax
    xor di, di
    mov word ptr es:[di], 1E41h  ; "A" (41h), attribute 1Eh

    mov dx, 3D4h
    mov al, 0Ah              ; R10 cursor start
    out dx, al
    inc dx
    mov al, 06h              ; scan line 6, cursor visible
    out dx, al
    dec dx
    mov al, 0Bh              ; R11 cursor end
    out dx, al
    inc dx
    mov al, 07h              ; scan line 7
    out dx, al
    dec dx
    mov al, 0Eh              ; R14 cursor location, high byte
    out dx, al
    inc dx
    xor al, al
    out dx, al
    dec dx
    mov al, 0Fh              ; R15 cursor location, low byte
    out dx, al
    inc dx
    xor al, al               ; cell 0, under the "A"
    out dx, al

    cli
    hlt
```

The top-left cell shows the yellow `A` with a blinking cursor on its two bottom scan lines. After a reset, R10 is
`20h`. Bit 5 hides the cursor, so a program without BIOS set-up must write R10 to make it visible.

### I/O registers

The adapter decodes 16 ports. The 6845 index and data registers repeat on every even and odd port up to `3D7h`.

| CGA port | MDA port | Register | Read | Write |
|:---------|:---------|:---------|:-----|:------|
| `3D4h` | `3B4h` | 6845 index | `FFh` | Select register 0–17 |
| `3D5h` | `3B5h` | 6845 data | Selected register | Selected register |
| `3D8h` | `3B8h` | Mode control | `FFh` | Mode bits, below |
| `3D9h` | — | Color select | `FFh` | Color bits, below |
| `3DAh` | `3BAh` | Status | Retrace bits, below | Ignored |

The mode control register selects the mode. After a reset it is `00h`, so the screen stays black until a program
or the BIOS writes it.

| Bit | Value | Meaning |
|:----|:------|:--------|
| 0 | `01h` | 80 columns. 0 selects 40 columns. CGA only; MDA always has 80. |
| 1 | `02h` | Graphics mode. CGA only. |
| 2 | `04h` | Black-and-white select. In 320×200 it changes the palette. CGA only. |
| 3 | `08h` | Video on. 0 blanks the screen. |
| 4 | `10h` | 640×200 graphics. CGA only. |
| 5 | `20h` | Attribute bit 7 blinks instead of selecting a bright background. |

Typical values are `09h` for 80×25 text and `0Ah` for 320×200 graphics on CGA.

The CGA color select register sets graphics colors.

| Bits | Meaning |
|:-----|:--------|
| 3–0 | 320×200: color of pixel value 0. 640×200: color of the lit pixels on black. |
| 4 | Bright versions of the 320×200 palette colors |
| 5 | 320×200 palette. 0 is green, red, and brown. 1 is cyan, magenta, and light gray. |

Only five 6845 registers change the picture.

| Register | Meaning |
|:---------|:--------|
| R10 | Cursor start scan line in bits 4–0. Bit 5 = 1 hides the cursor. |
| R11 | Cursor end scan line |
| R12, R13 | Start address in words, high byte first. The screen starts at this cell. |
| R14, R15 | Cursor location in words, high byte first |

The cursor blinks every 16 frames. R0–R9 and R16–R17 are stored and can be read back, but they have no visible
effect.

The status register reports display timing. Bit 0 is 1 during horizontal or vertical retrace on CGA, and during
horizontal retrace on MDA. Bit 3 is 1 during vertical retrace. MDA also returns 1 in bits 7–4. A CGA frame takes
262 lines of 64 µs; an MDA frame takes 370 lines of 54 µs. Poll bit 3 to update video memory during vertical retrace.

## Configuration

PC Display has one adapter setting and one output setting. Open them with **Show settings...** on the **Emulator** tab.

<figure class="guide-screenshot" style="--screenshot-width: 559px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-video-settings.png" alt="PC Display settings with Display adapter set to CGA, an empty Output file field with a Browse button, and Cancel and Save buttons">
  <span class="circle" style="left: 33.5%; top: 13.9%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 76.9%; top: 53.5%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 68.4%; top: 86.1%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Display adapter**. **CGA** or **MDA**. The preset uses **CGA**. Reopen the computer after a change. |
| <span class="circle">2</span> | **Output file**. Under **Redirect output**, the file that receives the screen text when automation stops. **Browse…** opens a file chooser. Empty means no file. |
| <span class="circle">3</span> | **Cancel** and **Save**. **Save** stores the settings in the computer configuration. |

| Setting | Default | Description |
|:--------|:--------|:------------|
| `display` | `"CGA"` | `"CGA"` or `"MDA"`. Any other value stops the computer from opening with the error `display must be CGA or MDA`. |
| `outputFileName` | `""` | Screen text file written when automation stops. Empty writes no file. |
