---
layout: default
title: Memory "byte-mem"
nav_order: 5
parent: ZX Spectrum
permalink: /zxspectrum/byte-mem
---

{% include analytics.html category="ZXSpectrum" %}

# Operating memory "byte-mem"

The `byte-mem` plugin holds the RAM of every Spectrum computer. The [ZX Spectrum bus]({{ site.baseurl }}/zxspectrum/zxspectrum-bus)
connects it with the CPU: it adds the ROM and pages the RAM banks of the 128K models. This page describes the memory window,
the place of each RAM bank, memory images, and the settings. On the Spectrum, `byte-mem`:

- Stores the RAM banks, including the banks that the CPU does not see at the moment.
- Shows and changes RAM in the memory window.
- Loads compiled programs, binary images, Intel HEX files, and `CODE` files from tapes.

The ROM is not in this memory. The bus reads it from the [ROM files]({{ site.baseurl }}/zxspectrum/models#choose-rom-files-in-the-computer-editor).

## Original manuals

These references describe the memory maps of the Spectrum models:

- [Sinclair ZX Spectrum BASIC Programming manual](https://www.worldofspectrum.net/ZXBasicManual/index.html)
- [Sinclair and Amstrad user guides and service manuals](https://worldofspectrum.org/faq/resources/documents.htm)
- [ZX Spectrum model, bus, timing, and peripheral reference](https://sinclair.wiki.zxnet.co.uk/wiki/ZX_Spectrum)

## Byte memory Window

To open the window, click **Show operating memory** in the toolbar of the **Emulator** tab. The screenshot shows a Spectrum
128K with the system variables of BASIC at `5C00h` in bank 1.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 798px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/byte-mem.png" alt="Memory window with bank 1 of the Spectrum 128K, the toolbar, the Find row, the table, the page and bank, and the selected value">
  <span class="circle" style="left: 41.2%; top: 3.95%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 24.66%; top: 9.01%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 60%; top: 72.3%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 63.57%; top: 77.09%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 88.63%; top: 90.84%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Toolbar**. Load and save images, go to an address, find data, show characters, erase the memory, and set up ROM. |
| <span class="circle">2</span> | **Find**. Type bytes in hexadecimal, for example `3E 02`. The lists on the right side change the search to a text or a number. |
| <span class="circle">3</span> | **Table**. One page of 256 bytes. The row and the column together give the address. |
| <span class="circle">4</span> | **Memory control**. Choose the page and the bank to show. This does not change the paging of the Spectrum. |
| <span class="circle">5</span> | **Selected value**. The address, value, and character of the selected cell, and its label from the compiled program. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **Byte memory** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window.

<figure class="guide-screenshot" style="--screenshot-width: 849px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/byte-mem-terminal.png" alt="Memory window in the terminal version with bank 1 of the Spectrum 128K, the buttons, the table, the page and bank, and the selected value">
  <span class="circle" style="left: 28.8%; top: 10.3%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 53%; top: 16.9%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 73.3%; top: 66.9%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 85%; top: 80%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Buttons**. Load and save images, go to an address, find data, show characters, erase the memory, and set up ROM. A line at the bottom describes the button and its key. |
| <span class="circle">2</span> | **Table**. One page of 256 bytes. The first row holds the low digits of the addresses. The rows have no labels: each one starts 16 bytes after the previous one. Scroll with the arrow keys and press <kbd>Enter</kbd> to change a value. |
| <span class="circle">3</span> | **Memory control**. Choose the page and the bank to show. This does not change the paging of the Spectrum. |
| <span class="circle">4</span> | **Selected value**. The address, value, and character of the selected cell, and its label from the compiled program. |

</div>
</div>

The [Altair page]({{ site.baseurl }}/altair8800/byte-mem#byte-memory-window) describes each toolbar button and the colors of the cells. On
the Spectrum, note two differences:

- The addresses `0000h`–`3FFFh` do not show the ROM. On the 48K models they are unused, and on the 128K models they hold a
  RAM bank.
- **CPU uses bank** always shows bank 0, because the bus does the paging.

To change a byte:

1. Click a cell, or move to it with the arrow keys.
2. Type one or two hexadecimal digits, for example `3E`.
3. Press <kbd>Enter</kbd> to apply the value or <kbd>Esc</kbd> to cancel it.

The CPU sees the new value the next time it reads that address.

{: .tip }
On a 48K model, go to `5800h` and change a few bytes when BASIC runs. Each byte is the color of one character of the screen,
so you see the change at once.

## Find a CPU address in RAM

The place of a CPU address in the memory window depends on the model. The 48K models use the CPU address directly. The other
models have more RAM than the CPU can address, so they use two banks of 64 KiB.

### 16K, 48K, Spectrum+, and Timex TC2048

The address in the window is the CPU address. For example, the screen is at `4000h`, and a program with `ORG 8000h` is at
`8000h`.

### 128K, +2, +2A, +2B, +3, and Pentagon 128K

The memory stores the eight RAM banks of the Spectrum one after another, four in each bank of the window:

| Address in the window | **Memory bank** 0 | **Memory bank** 1 |
|---|---|---|
| `0000h`–`3FFFh` | RAM bank 0 | RAM bank 4 |
| `4000h`–`7FFFh` | RAM bank 1 | RAM bank 5 |
| `8000h`–`BFFFh` | RAM bank 2 | RAM bank 6 |
| `C000h`–`FFFFh` | RAM bank 3 | RAM bank 7 |

To find a CPU address:

1. Find which RAM bank the CPU sees at the address. In the normal paging, it is bank 5 at `4000h`, bank 2 at `8000h`, and
   the bank selected in port `7FFDh` at `C000h`.
2. Find the RAM bank in the table. Set its column in **Memory bank**.
3. Add the low 14 bits of the CPU address (`address & 3FFFh`) to the first address in the row.

For example, the screen is at CPU address `4000h`, in RAM bank 5. In the window, it is in memory bank 1 at `4000h`. The
CPU address `C000h` with RAM bank 0 is in memory bank 0 at `0000h`.
[Map memory on each model]({{ site.baseurl }}/zxspectrum/models#map-memory-on-each-model) describes the paging ports.

{: .warning }
**Load to memory** writes a compiled program to memory bank 0 at the address from `ORG`. On the 128K models, only
`8000h`–`BFFFh` is at the same place for the CPU. Keep programs for direct loading in this range, or
[load them from tape]({{ site.baseurl }}/zxspectrum/as-z80#load-an-assembled-program-from-tape).

### Didaktik Gama ’89

The address in the window is the CPU address. Memory bank 0 has the RAM at `4000h`–`7FFFh` and the first upper 32 KiB at
`8000h`–`FFFFh`. Memory bank 1 has the second upper 32 KiB, at the same addresses.

## Load a memory image

A memory image puts data or code into RAM without the assembler or the tape player. There are two ways. They differ in when
the image loads:

- **By hand**. Click **Load image** in the toolbar of the memory window and choose a file. For a binary file, enter the
  address and the bank. The data appears in the window at once.
- **At start**. Add the file to **Image files** in the [settings](#configuration). The memory loads it each time you open the
  computer.

Both ways use addresses of the memory window, so convert the address first on the 128K models. The extension of the file
selects the format; see [Image formats]({{ site.baseurl }}/altair8800/byte-mem#image-formats).

{: .note }
The ROM of the Spectrum tests and clears RAM when BASIC starts. Load an image after BASIC starts, or start the CPU directly
at the address of your program.

## Configuration

To change the settings, choose **Emulation → Settings...** and select **Byte memory**. The changes take effect when you open
the computer next time. The bundled computers have the right size and banks, so usually you add only images.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 676px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/byte-mem-settings.png" alt="Settings of the byte memory of the Spectrum 128K, with the size, two banks, the common boundary, and lists of images">
  <span class="circle" style="left: 20.14%; top: 17.22%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 35.75%; top: 10.74%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 48.69%; top: 22.72%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 49.8%; top: 26.3%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 43.37%; top: 41.6%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 57.79%; top: 56.67%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 48.1%; top: 73.95%;" aria-hidden="true">7</span>
  <span class="circle" style="left: 88.71%; top: 97.41%;" aria-hidden="true">8</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **Byte memory** under **Memory**. |
| <span class="circle">2</span> | **Size**. Keep `64K`. |
| <span class="circle">3</span> | **Number of banks**. See the table below. |
| <span class="circle">4</span> | **Common boundary**. The first address shared by all banks. The value `0x10000` is the end of the memory, so the banks share nothing. |
| <span class="circle">5</span> | **Image files**. Files loaded when the computer opens. |
| <span class="circle">6</span> | **Addresses of binary images**. The address of each image, in the same order. |
| <span class="circle">7</span> | **Banks of images**. The memory bank of each image, in the same order. |
| <span class="circle">8</span> | **Save**. Save the settings to the computer configuration file. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#change-settings-in-a-terminal), choose
**Settings** on the main screen and select **Byte memory** in the list. Two pictures show the settings, because they
need scrolling.

<figure class="guide-screenshot" style="--screenshot-width: 903px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/byte-mem-settings-terminal.png" alt="Settings dialog in the terminal version with Byte memory selected and its settings on the right side">
  <span class="circle" style="left: 15.06%; top: 23.14%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 26.08%; top: 12.24%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 26.08%; top: 42.73%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 26.08%; top: 57.27%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 26.08%; top: 76.66%;" aria-hidden="true">5</span>
</figure>

<figure class="guide-screenshot" style="--screenshot-width: 903px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/byte-mem-settings-terminal-2.png" alt="Settings dialog in the terminal version with Byte memory selected, scrolled down to the next settings">
  <span class="circle" style="left: 25.08%; top: 12.24%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 26.08%; top: 33.04%;" aria-hidden="true">7</span>
  <span class="circle" style="left: 81.89%; top: 88.78%;" aria-hidden="true">8</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **Byte memory** under **Memory**. |
| <span class="circle">2</span> | **Common boundary**. The first address shared by all banks. The value `0x10000` is the end of the memory, so the banks share nothing. |
| <span class="circle">3</span> | **Image files**. Files loaded when the computer opens. |
| <span class="circle">4</span> | **Addresses of binary images**. The address of each image, in the same order. |
| <span class="circle">5</span> | **Banks of images**. The memory bank of each image, in the same order. |
| <span class="circle">6</span> | **Size**. Keep `64K`. |
| <span class="circle">7</span> | **Number of banks**. See the table below. |
| <span class="circle">8</span> | **Save**. Save the settings to the computer configuration file. |

</div>
</div>

The section **ROM** is below the images. Leave it empty, because the bus provides the ROM.

### Set the memory for a model {#set-the-ram-size}

The models with more than 48 KiB of RAM need two banks without common addresses. Without them, the computer does not open
and emuStudio shows the required values.

| Computers | Size | Number of banks | Common boundary |
|---|---|---:|---:|
| 16K, 48K, Spectrum+, 48K + AY, Timex TC2048 | `64K` | 1 | 0 |
| 128K, +2, +2A, +2B, +3, Pentagon 128K, Didaktik Gama ’89 | `64K` | 2 | 65536 |

The size is always 64 KiB, also for the 16K. The bus knows how much RAM the model has.

### Configuration file

The same settings are in the `settings` table of the memory in the computer configuration file:

|---
|Name | Type | Default value | Valid values | Description
|-|:-----|-|-|-
|`size` | `string` | `"64K"` | `"1"` to `"16M"` | Size of the memory in bytes, for example `"64K"`
|`banks` | `integer` | `1` | 1–256 | Number of banks
|`common_boundary` | `integer` | `0` | 0 to the memory size | First address shared by all banks
|`images` | list of `string` | `[]` | List of file paths | Images loaded at start. Relative paths start in `media/`.
|`image_addresses` | list of `integer` | `[]` | List of addresses | Addresses of binary images, in the order of `images`
|`image_banks` | list of `integer` | `[]` | List of bank numbers | Banks of the images, in the order of `images`
|`rom_starts` | list of `integer` | `[]` | List of addresses | First addresses of ROM. Leave empty on the Spectrum.
|`rom_ends` | list of `integer` | `[]` | List of addresses | Last addresses of ROM. Leave empty on the Spectrum.
|---

For example, the following settings are for a 128K model. They load an image to the RAM bank 7:

```toml
[MEMORY.settings]
banks = 2
common_boundary = 0x10000
images = ["my-images/shadow-screen.bin"]
image_addresses = [0xC000]
image_banks = [1]
```
