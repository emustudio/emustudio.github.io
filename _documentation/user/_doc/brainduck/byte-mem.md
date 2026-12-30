---
layout: default
title: Memory "byte-mem"
nav_order: 5
parent: BrainDuck
permalink: /brainduck/byte-mem
---

{% include analytics.html category="BrainDuck" %}

# Memory `byte-mem`

Open the memory window to inspect the compiled program and the tape. Both share one memory of 65,536 bytes.

This page first describes the window. It then shows how to find the tape, and lists the settings. BrainDuck needs only the
default settings: one bank and no ROM.

## Original manuals

- [Urban Müller’s original brainfuck distribution and examples](https://aminet.net/package/dev/lang/brainfuck-2)
- [DEC VT100 user and technical documentation](https://vt100.net/)

## Byte memory Window

To open the window, click **Show operating memory** in the toolbar of the **Emulator** tab.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 798px">
  <img src="{{ site.baseurl }}/assets/brainduck/byte-mem.png" alt="Byte memory window with a compiled brainfuck program in the first two rows, the next instruction highlighted at address 000D, and the tape cell 001A selected">
  <span class="circle" style="left: 41.2%; top: 3.95%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 60%; top: 57%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 87.13%; top: 12.64%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 50.35%; top: 77.41%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 14.91%; top: 82.78%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Toolbar**. Load or save an image, go to an address, find data, show characters, erase the memory, or protect addresses as ROM. |
| <span class="circle">2</span> | **Byte table**. One page of 256 bytes. The row and the column together give the address. |
| <span class="circle">3</span> | **Next instruction**. The red cell is at the address in **IP**. |
| <span class="circle">4</span> | **Memory control**. Choose the page and the bank. **Memory bank** is disabled because BrainDuck has one bank. |
| <span class="circle">5</span> | **Selected value**. The address of the selected cell and its value in decimal, octal, hexadecimal, and binary. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **Byte memory** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window.

<figure class="guide-screenshot" style="--screenshot-width: 849px">
  <img src="{{ site.baseurl }}/assets/brainduck/byte-mem-terminal.png" alt="Byte memory window in the terminal version with a compiled brainfuck program in the first two rows, the next instruction at address 000D, and the tape cell 001A selected">
  <span class="circle" style="left: 28.8%; top: 10.3%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 53%; top: 16.9%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 45.5%; top: 22.8%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 46.8%; top: 66.9%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 85%; top: 80%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Buttons**. Load and save images, go to an address, find data, show characters, erase the memory, and set up ROM. A line at the bottom describes the button and its key. |
| <span class="circle">2</span> | **Table**. One page of 256 bytes. The first row holds the low digits of the addresses. The rows have no labels: each one starts 16 bytes after the previous one. Scroll with the arrow keys and press <kbd>Enter</kbd> to change a value. |
| <span class="circle">3</span> | **Next instruction**. The red cell is at the address in **IP**. |
| <span class="circle">4</span> | **Memory control**. Choose the page. BrainDuck has one bank. |
| <span class="circle">5</span> | **Selected value**. The address of the selected cell and its value in decimal, octal, hexadecimal, and binary. |

</div>
</div>

The following table lists the toolbar buttons from left to right:

| Button | Shortcut | Action |
| --- | --- | --- |
| **Load image** | <kbd>Ctrl</kbd>+<kbd>O</kbd> | Loads a file into memory, for example a compiled `.hex` file. |
| **Dump** | <kbd>Ctrl</kbd>+<kbd>S</kbd> | Saves the memory as Intel HEX, binary, or text. |
| **Go to** | <kbd>Ctrl</kbd>+<kbd>G</kbd> | Selects the cell at an address. |
| **Find** | <kbd>Ctrl</kbd>+<kbd>F</kbd> | Finds bytes or text. |
| **Find next**, **Find previous** | <kbd>F3</kbd>, <kbd>Shift</kbd>+<kbd>F3</kbd> | Moves between the matches. |
| **ASCII** | — | Switches between byte values and characters. |
| **Erase** | — | Clears the memory, including the program. |
| **ROM** | — | Protects addresses until you close emuStudio. |

### Edit a cell

1. Click a cell, or move to it with the arrow keys. <kbd>Page Up</kbd> and <kbd>Page Down</kbd> turn pages.
2. Type the new value as one or two hexadecimal digits, for example `3E`. For a decimal value, add `d`: `62d`.
3. Press <kbd>Enter</kbd> to apply the change or <kbd>Esc</kbd> to cancel it.

## Find the program and the tape

The memory has two regions:

- **Program**. It starts at address 0 and ends with the byte `00`, the halt instruction. Each byte is one instruction.
- **Tape**. It starts at the next address and continues to the end of memory. **Reset** clears it.

In the image above, the program occupies addresses `0000`–`0018`, and the tape starts at `0019`. To find the tape of your
program:

1. Reset the CPU and read the value of **P** in the [status panel]({{ site.baseurl }}/brainduck/cpu#status-panel).
2. In the memory window, click **Go to** and enter the address with the prefix `0x`, for example `0x0019`. The selected cell is the first cell of the tape.

To read the program region, use this table:

| Byte | Instruction | Byte | Instruction |
|:--:|:--:|:--:|:--:|
| `00` | `;` (halt) | `05` | `.` |
| `01` | `>` | `06` | `,` |
| `02` | `<` | `07` | `[` |
| `03` | `+` | `08` | `]` |
| `04` | `-` | | |

{: .warning}
Nothing protects the program from its own writes. If a program moves `P` to the left of the tape, it can overwrite its
instructions. [Load the program again]({{ site.baseurl }}/brainduck/cpu#run-a-program) after such a run.

## Configuration

To change the memory size, banks, ROM, or the images loaded at start, choose **Emulation → Settings...** and select **Byte
memory**. The changes take effect when you open the computer next time.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 645px">
  <img src="{{ site.baseurl }}/assets/brainduck/byte-mem-settings.png" alt="Settings dialog with Byte memory selected, showing the size, the number of banks, the common boundary, and the list of images loaded at start">
  <span class="circle" style="left: 21.11%; top: 5.31%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 32.66%; top: 6.98%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 46.23%; top: 14.77%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 47.39%; top: 17.09%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 40.65%; top: 27.05%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 55.76%; top: 36.84%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 45.61%; top: 48.07%;" aria-hidden="true">7</span>
  <span class="circle" style="left: 52.12%; top: 64.37%;" aria-hidden="true">8</span>
  <span class="circle" style="left: 88.17%; top: 98.31%;" aria-hidden="true">9</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **Byte memory** under **Memory**. |
| <span class="circle">2</span> | **Size**. The number of cells, for example `64K` or `1M`. The largest size is `16M`. |
| <span class="circle">3</span> | **Number of banks**. Keep 1. The BrainDuck CPU does not switch banks. |
| <span class="circle">4</span> | **Common boundary**. The first address shared by all banks. It has no effect with one bank. |
| <span class="circle">5</span> | **Image files**. Files to load when the computer opens. |
| <span class="circle">6</span> | **Addresses of binary images**. The address of each image, in the same order. |
| <span class="circle">7</span> | **Banks of images**. The bank of each image, in the same order. |
| <span class="circle">8</span> | **First addresses of ROM** and **Last addresses of ROM**. Ranges that the program cannot change. |
| <span class="circle">9</span> | **Save**. Save the settings to the computer configuration file. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#change-settings-in-a-terminal), choose
**Settings** on the main screen and select **Byte memory** in the list. Two pictures show the settings, because they
need scrolling.

<figure class="guide-screenshot" style="--screenshot-width: 903px">
  <img src="{{ site.baseurl }}/assets/brainduck/byte-mem-settings-terminal.png" alt="Settings dialog in the terminal version with Byte memory selected and its settings on the right side">
  <span class="circle" style="left: 14.06%; top: 12.24%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 26.08%; top: 12.24%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 26.08%; top: 28.19%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 26.08%; top: 47.58%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 26.08%; top: 81.51%;" aria-hidden="true">5</span>
</figure>

<figure class="guide-screenshot" style="--screenshot-width: 903px">
  <img src="{{ site.baseurl }}/assets/brainduck/byte-mem-settings-terminal-2.png" alt="Settings dialog in the terminal version with Byte memory selected, scrolled down to the next settings">
  <span class="circle" style="left: 25.08%; top: 12.24%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 26.08%; top: 33.04%;" aria-hidden="true">7</span>
  <span class="circle" style="left: 26.08%; top: 40.31%;" aria-hidden="true">8</span>
  <span class="circle" style="left: 81.89%; top: 88.78%;" aria-hidden="true">9</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **Byte memory** under **Memory**. |
| <span class="circle">2</span> | **Image files**. Files to load when the computer opens. |
| <span class="circle">3</span> | **Addresses of binary images**. The address of each image, in the same order. |
| <span class="circle">4</span> | **Banks of images**. The bank of each image, in the same order. |
| <span class="circle">5</span> | **First addresses of ROM** and **Last addresses of ROM**. Ranges that the program cannot change. |
| <span class="circle">6</span> | **Size**. The number of cells, for example `64K` or `1M`. The largest size is `16M`. |
| <span class="circle">7</span> | **Number of banks**. Keep 1. The BrainDuck CPU does not switch banks. |
| <span class="circle">8</span> | **Common boundary**. The first address shared by all banks. It has no effect with one bank. |
| <span class="circle">9</span> | **Save**. Save the settings to the computer configuration file. |

</div>
</div>

### Configuration file

You can also edit the `[MEMORY.settings]` table of the computer configuration file:

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `size` | `string` | `"64K"` | Size of the memory in bytes: a number from 1 to 16M with an optional suffix `K` or `M`, for example `"48K"`, `"1M"`, or `"0x4000"`. |
| `banks` | `integer` | `1` | Number of banks, 1–256. |
| `common_boundary` | `integer` | `0` | First address shared by all banks. |
| `images` | list of `string` | empty | List of files to load at start: Intel HEX, binary, TAP, or TZX. Relative paths start in `media/`. |
| `image_addresses` | list of `integer` | empty | List of load addresses for binary images, in the order of `images`. |
| `image_banks` | list of `integer` | empty | List of banks for the images, in the same order. |
| `rom_starts` | list of `integer` | empty | List of the first addresses of ROM ranges. |
| `rom_ends` | list of `integer` | empty | List of the last addresses of ROM ranges, in the order of `rom_starts`. |

For example, the following settings give programs a tape of 1 MB:

```toml
[MEMORY.settings]
size = "1M"
```

Other computers use banks and ROM. See the [Altair 8800 memory guide]({{ site.baseurl }}/altair8800/byte-mem) for these
topics.
