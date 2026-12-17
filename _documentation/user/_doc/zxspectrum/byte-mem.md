---
layout: default
title: Memory "byte-mem"
nav_order: 5
parent: ZX Spectrum
permalink: /zxspectrum/byte-mem
---

{% include analytics.html category="ZXSpectrum" %}

# Operating memory "byte-mem"

Every Spectrum virtual computer stores its RAM in the shared `byte-mem` plugin. The ROM isn't stored here; the
[Spectrum Bus]({{ site.baseurl }}/zxspectrum/zxspectrum-bus) loads it from the ROM files and maps it together with the
RAM. On the Spectrum, `byte-mem`:

- **Holds the RAM banks.** Each 16 KiB bank sits at a fixed offset, one after another.
- **Lets you inspect and edit RAM.** The memory window shows every bank, including banks paged out of the CPU's view.
- **Loads memory images.** Binary or Intel HEX files, by hand or at startup.

The bus does the paging, so the `byte-mem` ROM areas and bank switching aren't used. The
[Altair 8800 byte-mem page]({{ site.baseurl }}/altair8800/byte-mem) describes those features and the full window.

## Original manuals

These references describe the Spectrum memory maps that the bus builds on top of `byte-mem`:

- [Sinclair ZX Spectrum BASIC Programming manual](https://www.worldofspectrum.net/ZXBasicManual/index.html)
- [Sinclair and Amstrad user guides and service manuals](https://worldofspectrum.org/faq/resources/documents.htm)
- [ZX Spectrum model, bus, timing, and peripheral reference](https://sinclair.wiki.zxnet.co.uk/wiki/ZX_Spectrum)

## Byte memory window

The **Byte Operating Memory** window shows the raw RAM. To open it, click **Show operating memory** in the
**Emulator** toolbar.

![Byte memory window with the toolbar, byte table, page and bank controls, and selected value]({{ site.baseurl }}/assets/altair8800/byte-mem.png)

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Toolbar**. Load an image, go to an address, find data, switch to ASCII, erase memory, or open settings. |
| <span class="circle">2</span> | **Byte table**. Select an address or edit a byte. |
| <span class="circle">3</span> | **Page controls**. Move through memory page by page. |
| <span class="circle">4</span> | **Selected byte**. Read the address, numeric values, symbol, and label of the selected cell. |

To change a byte:

1. Select a cell, or move to it with the arrow keys.
2. Type the new value.
3. Press <kbd>Enter</kbd> to apply it, or <kbd>Esc</kbd> to cancel.

The cell shows the new value, and the CPU sees it the next time it reads that address.

{: .warning }
The window shows `byte-mem` offsets, not CPU addresses. On the 48K, the screen at CPU address `0x4000` is at offset
`0x0000`. [Find a CPU address in RAM](#find-a-cpu-address-in-ram) explains the conversion.

## Find a CPU address in RAM

The bus places RAM bank *N* at offset *N* × `0x4000` in `byte-mem`. The bank behind a CPU address depends on the model
and, on paged models, on the current paging state. To find the offset of a CPU address:

1. Find the model's bank for the address in the table below.
2. Multiply the bank number by `0x4000`.
3. Add the low 14 bits of the CPU address (`address & 0x3FFF`).

| Model family | `0x4000`–`0x7FFF` | `0x8000`–`0xBFFF` | `0xC000`–`0xFFFF` |
|---|---|---|---|
| 16K | Bank 0 | — | — |
| 48K, Spectrum+, Timex TC2048 | Bank 0 | Bank 1 | Bank 2 |
| 128K, +2, Pentagon | Bank 5 | Bank 2 | Paged bank 0–7 |
| +2A, +2B, +3 (normal paging) | Bank 5 | Bank 2 | Paged bank 0–7 |
| Didaktik Gama ’89 | Bank 0 | Bank 1 or 3 | Bank 2 or 4 |

For example, on the 128K the screen at CPU `0x4000` is in bank 5, at offset `0x14000`. On the 48K, CPU `0x8000` is
at offset `0x4000`. [Map memory on each model]({{ site.baseurl }}/zxspectrum/models#map-memory-on-each-model)
describes the paging ports and the +2A/+3 special paging modes.

{: .note }
Compiled programs and `--program-location` use CPU addresses. A program assembled at `ORG 8000h` runs at CPU
`0x8000`, whatever offset it occupies in `byte-mem`.

## Load a memory image

Use a memory image to put data or code into RAM without the assembler or a tape. The two ways differ in when the
image loads.

**By hand.** Click **Load image file…** in the window toolbar and choose a binary or Intel HEX file. For a binary
file, enter the `byte-mem` offset to load it at. The data appears in the window at once.

**At startup.** Add the image in **Settings** (marks 7–10 below) or with the `imageName`, `imageAddress`, and
`imageBank` settings. The image loads each time the computer opens. Leave `imageBank` at `0` and give the
`byte-mem` offset in `imageAddress`.

To load a program at a CPU address instead, compile it with the [Z80 assembler]({{ site.baseurl }}/zxspectrum/as-z80)
and click **Load to memory**, or use [`--program-location`]({{ site.baseurl }}/zxspectrum/automation).

## Configuration

On the Spectrum, the only setting that matters is `memorySize`. The bus checks it when the computer opens and
reports an error if the model needs more RAM.

![Memory settings]({{ site.baseurl }}/assets/altair8800/byte-mem-settings.png){: style="max-width: 854px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Banks count**. Keep at 1; the Spectrum Bus does the paging. |
| <span class="circle">2</span> | **Common boundary**. Not used on the Spectrum. |
| <span class="circle">3</span> | **ROM ranges**. Leave empty; the ROM comes from the Spectrum Bus. |
| <span class="circle">4</span> | **Remove ROM range**. Remove the selected read-only range. |
| <span class="circle">5</span> | **Add ROM range**. Enter the first and last protected offsets. |
| <span class="circle">6</span> | **Apply at startup**. Save ROM ranges in the plugin settings for the next start. |
| <span class="circle">7</span> | **Startup images**. Review each image’s path, load offset, and bank. |
| <span class="circle">8</span> | **Add image**. Add an image to the startup list. |
| <span class="circle">9</span> | **Remove image**. Remove the selected startup image. |
| <span class="circle">10</span> | **Load now**. Load the selected image immediately. |
| <span class="circle">11</span> | **Save**. Save the memory settings. Size and bank changes take effect after reopening the computer. |

### Set the RAM size

Each bundled computer sets `memorySize` to the RAM of its model:

| `memorySize` | RAM banks | Computers |
|---|---|---|
| `16384` | 1 | Sinclair ZX Spectrum 16K |
| `49152` | 3 | 48K Issue 2 and 3, 48K NTSC, Spectrum+, ZX Spectrum 48K + AY, Timex TC2048 |
| `81920` | 5 | Didaktik Gama ’89 |
| `131072` | 8 | 128K, +2, +2A, +2B, +3, Pentagon 128K |

A larger value works but leaves the extra RAM unused. A smaller value stops the computer from opening; see
[Fix ROM errors]({{ site.baseurl }}/zxspectrum/models#fix-rom-errors).

### Computer config file settings

The settings live in the `[MEMORY]` section of the computer config file:

```toml
[MEMORY]
settings = { memorySize = 49152 }
```

| Setting | Default | Description |
| --- | --- | --- |
| `memorySize` | `65536` | Memory size (bytes). Type is integer. |
| `size` | `"64K"` | Older name for the memory size. Type is string. |
| `banksCount` | `1` | Number of banks. Keep at `1` on the Spectrum. Type is integer. |
| `commonBoundary` | `0` | Common memory boundary. Not used on the Spectrum. Type is integer. |
| `imageName0`–`imageName3` | — | Startup image files. Type is string. |
| `imageAddress0`–`imageAddress3` | — | Load offsets of the startup images. Type is integer. |
| `imageBank0`–`imageBank3` | `0` | Banks of the startup images. Keep at `0` on the Spectrum. Type is integer. |
| `ROMfrom0`–`ROMfrom3` | — | First offsets of read-only ranges. Type is integer. |
| `ROMto0`–`ROMto3` | — | Last offsets of read-only ranges. Type is integer. |
