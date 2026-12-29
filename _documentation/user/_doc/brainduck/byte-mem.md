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

<figure class="guide-screenshot" style="--screenshot-width: 700px">
  <img src="{{ site.baseurl }}/assets/brainduck/byte-mem.png" alt="Byte memory window with a compiled brainfuck program in the first two rows, the next instruction highlighted at address 000D, and the tape cell 001A selected">
  <span class="circle" style="left: 45%; top: 3.9%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 50%; top: 64%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 88.5%; top: 12.9%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 58%; top: 76.5%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 46%; top: 90.5%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Toolbar**. Load or save an image, go to an address, find data, show characters, erase the memory, or protect addresses as ROM. |
| <span class="circle">2</span> | **Byte table**. One page of 256 bytes. The row and the column together give the address. |
| <span class="circle">3</span> | **Next instruction**. The red cell is at the address in **IP**. |
| <span class="circle">4</span> | **Memory control**. Choose the page and the bank. **Memory bank** is disabled because BrainDuck has one bank. |
| <span class="circle">5</span> | **Selected value**. The address of the selected cell and its value in decimal, octal, hexadecimal, and binary. |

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

<figure class="guide-screenshot" style="--screenshot-width: 688px">
  <img src="{{ site.baseurl }}/assets/brainduck/byte-mem-settings.png" alt="Settings dialog with Byte memory selected, showing the size, the number of banks, the common boundary, and the list of images loaded at start">
  <span class="circle" style="left: 22.5%; top: 13.2%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 60.5%; top: 20%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 70%; top: 26.6%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 70%; top: 36.8%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 61.5%; top: 56%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 74%; top: 95.6%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **Byte memory** under **Memory**. |
| <span class="circle">2</span> | **Size (kB)**. Choose 64 or 1024. |
| <span class="circle">3</span> | **Number of banks**. Keep 1. The BrainDuck CPU does not switch banks. |
| <span class="circle">4</span> | **Common boundary**. The first address shared by all banks. It has no effect with one bank. |
| <span class="circle">5</span> | **Images loaded at start**. Files to load when the computer opens. Scroll down for their addresses and banks, and for ROM ranges. |
| <span class="circle">6</span> | **Save**. Save the settings to the computer configuration file. |

### Configuration file

You can also edit the `[MEMORY.settings]` table of the computer configuration file:

| Setting | Default | Description |
| --- | --- | --- |
| `size_kb` | `64` | Size of each bank in kilobytes, `64` or `1024`. |
| `banks` | `1` | Number of banks, 1–256. |
| `common_boundary` | `0` | First address shared by all banks. |
| `images` | empty | List of files to load at start: Intel HEX, binary, TAP, or TZX. Relative paths start in `media/`. |
| `image_addresses` | empty | List of load addresses for binary images, in the order of `images`. |
| `image_banks` | empty | List of banks for the images, in the same order. |
| `rom_starts` | empty | List of the first addresses of ROM ranges. |
| `rom_ends` | empty | List of the last addresses of ROM ranges, in the order of `rom_starts`. |

For example, the following settings give programs a tape of almost 1 MB:

```toml
[MEMORY.settings]
size_kb = 1024
```

Other computers use banks and ROM. See the [Altair 8800 memory guide]({{ site.baseurl }}/altair8800/byte-mem) for these
topics.
