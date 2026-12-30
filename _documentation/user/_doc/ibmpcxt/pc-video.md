---
layout: default
title: PC display
nav_order: 7
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/pc-video
---

{% include analytics.html category="IBMPCXT" %}

# PC display

PC display emulates the IBM Color/Graphics Monitor Adapter (CGA) or the IBM Monochrome Display and Printer Adapter
(MDA). Its window shows the picture of the adapter and works as the keyboard of the computer. The PC/XT preset starts
with CGA. The photo shows the IBM monitors of that time: the 5151 for MDA and the 5153 for CGA.

![IBM 5151, 5153, and 5154 monitors]({{ site.baseurl }}/assets/ibmpcxt/ibm-monitors.jpg)

[Photo by phreakindee](https://commons.wikimedia.org/wiki/File:IBM_5151,_5153,_5154_monitors.jpg){:target="_blank"}, [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/){:target="_blank"}.

- CGA shows 40×25 and 80×25 text, 320×200 graphics in 4 colors, and 640×200 graphics in 2 colors.
- MDA shows 80×25 text with 9×14 character cells and the underline, bright, reverse, and blink attributes.
- Characters come from dumps of the original IBM character ROMs.
- An on-screen 83-key IBM XT keyboard opens below the picture when you need it.
- The picture is rebuilt from video memory, the mode registers, and the cursor and start-address registers. The other
  6845 timing registers are stored but don't change the picture, which always has 25 text rows.
- The CGA border color is not drawn, and there is no light pen or composite output.

## Original manuals

- [IBM 5160 Guide to Operations and Technical Reference, including adapter documentation and BIOS listings](https://www.pcjs.org/documents/manuals/ibm/#pc-xt-model-5160){:target="_blank"}
- [IBM operating system and BASIC manuals](https://www.pcjs.org/documents/manuals/ibm/){:target="_blank"}
- [Intel 8086 family manuals and data sheets](https://www.bitsavers.org/components/intel/8086/){:target="_blank"}

<span id="open-the-monitor-and-use-the-keyboard"></span>

## Type in the PC display window

The window shows the screen and passes your keystrokes to the emulated XT keyboard.

1. Open the **IBM PC/XT (5160)** computer. On the **Emulator** tab, double-click **PC display** in
   **Peripheral devices**. The **PC display - CGA** window opens.
2. Click the picture. It receives your keys from now on.
3. Type. For example, at the PC DOS `A>` prompt type `ver` and press <kbd>Enter</kbd>. DOS prints its version.
4. Next, click **Keyboard** <span class="circle">2</span> at the bottom left. The picture of the IBM XT keyboard opens below the
   display. Enlarge the window if the keys are too small.
5. Click a key in the picture. The guest gets the key press and its release.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 1051px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-video-keyboard.png" alt="PC display window with the picture of the IBM color monitor. It shows the PC DOS 2.00 version and a listing of 20 COM files. On the right are the power button and the contrast and brightness knobs, below the picture of the IBM XT keyboard">
  <span class="circle" style="left: 59.95%; top: 46.56%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 7.47%; top: 68.23%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 10.51%; top: 68.27%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 92.07%; top: 37.33%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 92.26%; top: 45.13%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 92.07%; top: 52.2%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 10.48%; top: 73.19%;" aria-hidden="true">7</span>
  <span class="circle" style="left: 18.8%; top: 86.09%;" aria-hidden="true">8</span>
  <span class="circle" style="left: 88.5%; top: 73.19%;" aria-hidden="true">9</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Picture**. Click it to type. Here it shows the output of `ver` and `dir a:*.com /w`. The monitor grows with the window. |
| <span class="circle">2</span> | **Keyboard**. Show or hide the on-screen keyboard. |
| <span class="circle">3</span> | **No artwork**. Show only the picture and plain keys, without the monitor. The contrast and brightness are then buttons in the toolbar. |
| <span class="circle">4</span> | **Power**. Switch the monitor off or on. The computer keeps running. The monochrome monitor has no power button. |
| <span class="circle">5</span> | **Contrast**. Drag the knob, or scroll the mouse wheel over it. |
| <span class="circle">6</span> | **Brightness**. Drag the knob, or scroll the mouse wheel over it. |
| <span class="circle">7</span> | **On-screen keyboard**. The 83 keys of the IBM XT keyboard. Each click sends the XT scan codes of the key. |
| <span class="circle">8</span> | **Modifier keys**. <kbd>Alt</kbd>, <kbd>Ctrl</kbd>, and both <kbd>Shift</kbd> keys stay down. The first click holds the key, and the second click releases it. To send <kbd>Ctrl</kbd>+<kbd>C</kbd>, click <kbd>Ctrl</kbd>, <kbd>C</kbd>, and <kbd>Ctrl</kbd> again. |
| <span class="circle">9</span> | **Numeric keypad**. It also carries the cursor keys. The arrow keys of your keyboard and <kbd>Home</kbd>, <kbd>End</kbd>, <kbd>PgUp</kbd>, <kbd>PgDn</kbd>, <kbd>Ins</kbd>, and <kbd>Del</kbd> send these keypad keys. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **PC display** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>F12</kbd> returns to the main screen.

<figure class="guide-screenshot" style="--screenshot-width: 759px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-video-keyboard-terminal.png" alt="PC display in the terminal version after the commands ver and dir a:*.com /w">
  <span class="circle" style="left: 8.81%; top: 53.49%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 3.47%; top: 90.17%;" aria-hidden="true">2</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Picture**. The text of the display. In a graphics mode, the picture is made of characters. |
| <span class="circle">2</span> | **Keys of the window**. All other keys go to the computer. The window has no on-screen keyboard and no knobs. |

</div>
</div>

The knobs change only the picture in the window. They don't change video memory or the
[screen text file](#save-the-screen-text-to-a-file). The window repaints the picture about 30 times per second.

<kbd>Tab</kbd> and <kbd>Esc</kbd> go to the guest as well, so they don't move the focus or close the window. The XT
keyboard has <kbd>F1</kbd>–<kbd>F10</kbd> only, so the <kbd>F11</kbd> and <kbd>F12</kbd> keys send nothing.

{: .note }
> The guest receives keys only while the picture has the focus. After you use the debugger or another window, click the
> picture again before you type. When the picture loses the focus, emuStudio releases the keys you hold on your keyboard,
> but <kbd>Ctrl</kbd>, <kbd>Shift</kbd>, and <kbd>Alt</kbd> clicked on the on-screen keyboard stay down. Hide the on-screen
> keyboard or close the window to release them all.

## Switch the adapter to MDA

Use MDA for software written for the monochrome adapter. The computer installs the adapter when it opens, so you must
open the computer again after the change.

1. Choose **Emulation → Settings...** and select **PC display**. The dialog is shown in [Configuration](#configuration).
2. Set **Display adapter** to **MDA** and click **Save**.
3. Exit emuStudio and open **IBM PC/XT (5160)** again.
4. Open **PC display** again. The title of the window is **PC display - MDA**.
5. Click **Run emulation**. The GLaBIOS start-up screen appears in green and reports `Video [ Mono ]`.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 1239px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-video-mda-post.png" alt="GLaBIOS start-up screen in green on the IBM monochrome monitor. It reports Video Mono, FPU 8087, LPT 03BC 0378 0278, COM 03F8 02F8, and FDD 4. Below, PC DOS asks for a new date">
  <span class="circle" style="left: 54.19%; top: 24.86%;" aria-hidden="true">1</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Video**. The adapter that the BIOS found: `Mono` for MDA and `CGA` for CGA. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **PC display** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>F12</kbd> returns to the main screen.

<figure class="guide-screenshot" style="--screenshot-width: 759px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-video-mda-post-terminal.png" alt="GLaBIOS start-up screen on the MDA display in the terminal version. It reports Video Mono">
  <span class="circle" style="left: 59.49%; top: 22.06%;" aria-hidden="true">1</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Video**. The adapter that the BIOS found: `Mono` for MDA and `CGA` for CGA. |

</div>
</div>

The BIOS reads the installed adapter from the SW1 equipment switches. With CGA, SW1‑5 is ON and SW1‑6 is OFF (CGA
80×25). With MDA, both are OFF, so the switch byte of the preset changes from `EFh` to `FFh`. The board sets these switches from the plugin settings, so there is nothing else to
set. See [SW1 equipment switches]({{ site.baseurl }}/ibmpcxt/ibm-xt-board#sw1-equipment-switches).

{: .note }
> MDA has no graphics modes. Keep CGA for software that draws pictures.

## Save the screen text to a file

[Automation]({{ site.baseurl }}/ibmpcxt/automation) can write the final text screen to a file, so a run without windows
leaves a readable result.

1. Run the computer in automation with `--set 'device:pc-video.output_file="screen.txt"'`.
   [Boot PC DOS and capture the screen]({{ site.baseurl }}/ibmpcxt/automation#boot-and-capture-screen-text) has the whole
   command.
2. After the run ends, open `screen.txt` in the current directory. It holds the 25 visible text rows.

To save the screen in every automated run, set **Output file** in the [settings](#configuration) instead.

emuStudio writes the file only when automation ends, and it replaces any older file. Without automation, no file is
written. Trailing spaces are removed and the text is saved in UTF-8. Code page 437 characters become their Unicode
equivalents, so the GLaBIOS heart reads as `♥`. A file written during the GLaBIOS start-up contains these lines:

```text
GLaBIOS [♥] Reboot the Past
(C) 2022-26 640KB Released under GPLv3

Boot   [ COLD ]
RAM    [ 640 KB OK ]            Video  [ CGA ]
```

In a graphics mode, or while bit 3 of the mode register turns the video off, the file is empty.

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
| Original monitor | IBM 5153 Color Display | IBM 5151 Monochrome Display |
| Window title | **PC display - CGA** | **PC display - MDA** |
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
| 6–4 | Background color 0–7 | `111` shows reverse video. The character is hidden when bits 6–4 and 2–0 are all 0. |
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
| 2 | `04h` | Black-and-white select. In 320×200 it selects the cyan, red, and white palette. CGA only. |
| 3 | `08h` | Video on. 0 blanks the screen. |
| 4 | `10h` | 640×200 graphics, together with bit 1. CGA only. |
| 5 | `20h` | Attribute bit 7 blinks instead of selecting a bright background. |

Typical values on CGA are `09h` for 80×25 text, `0Ah` for 320×200 graphics, and `1Ah` for 640×200 graphics.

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

The settings choose the adapter and the file for the screen text. To change them, choose **Emulation → Settings...** and
select **PC display**. The changes take effect when you open the computer next time.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 724px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-video-settings.png" alt="Settings dialog with PC display selected. The display adapter is CGA and the output file is empty.">
  <span class="circle" style="left: 16.87%; top: 47.41%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 45.19%; top: 17.39%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 44.5%; top: 23.81%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 52.99%; top: 37.47%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 41.25%; top: 55.07%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 89.46%; top: 95.65%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **PC display** under **Devices**. |
| <span class="circle">2</span> | **Display adapter**. **CGA** or **MDA**. |
| <span class="circle">3</span> | **No artwork**. Show only the screen and the toolbar, without the pictures of the monitor and the keyboard. The [toolbar button](#type-in-the-pc-display-window) changes the same setting. |
| <span class="circle">4</span> | **CGA flicker and snow**. Copy the faults of the original CGA: the screen flickers when the BIOS scrolls text, and snow appears when a program writes to the memory during drawing. |
| <span class="circle">5</span> | **Output file**. The file for the [screen text](#save-the-screen-text-to-a-file), written when automation ends. An empty field means no file. |
| <span class="circle">6</span> | **Save**. Store the settings of all plugins. **Cancel** discards the changes. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#change-settings-in-a-terminal), choose
**Settings** on the main screen and select **PC display** in the list.

<figure class="guide-screenshot" style="--screenshot-width: 885px">
  <img src="{{ site.baseurl }}/assets/ibmpcxt/pc-video-settings-terminal.png" alt="Settings dialog in the terminal version with PC display selected and its settings on the right side">
  <span class="circle" style="left: 13.31%; top: 38.66%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 25.59%; top: 21.35%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 43.9%; top: 27.02%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 53.05%; top: 41.49%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 25.59%; top: 67.01%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 81.53%; top: 86.87%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **PC display** under **Devices**. |
| <span class="circle">2</span> | **Display adapter**. **CGA** or **MDA**. |
| <span class="circle">3</span> | **No artwork**. Show only the screen and the toolbar, without the pictures of the monitor and the keyboard. The [toolbar button](#type-in-the-pc-display-window) changes the same setting. |
| <span class="circle">4</span> | **CGA flicker and snow**. Copy the faults of the original CGA: the screen flickers when the BIOS scrolls text, and snow appears when a program writes to the memory during drawing. |
| <span class="circle">5</span> | **Output file**. The file for the [screen text](#save-the-screen-text-to-a-file), written when automation ends. An empty field means no file. |
| <span class="circle">6</span> | **Save**. Store the settings of all plugins. **Cancel** discards the changes. |

</div>
</div>

### Edit the configuration file

The same settings are in the `settings` table of the `pc-video` device in `config/IBMPCXT5160.toml`. Close the computer
before you edit the file. This example selects the monochrome adapter:

```toml
[DEVICE.settings]
display = "MDA"
```

| Setting | Type | Default | Valid values | Description |
|:--------|:-----|:--------|:-------------|:------------|
| `display` | `string` | `"CGA"` | `"CGA"`, `"MDA"` | Display adapter. |
| `no_artwork` | `boolean` | `false` | `true`, `false` | Show only the screen and the toolbar, without the pictures of the monitor and the keyboard. |
| `cga_flicker` | `boolean` | `false` | `true`, `false` | Copy the timing and picture of the original CGA, with its flicker and snow. |
| `output_file` | `string` | None | Path to a file | File for the screen text, written when automation ends. A relative path starts in the current directory. |

In automation, set the same names with `--set`, for example `--set 'device:pc-video.display="MDA"'`.
