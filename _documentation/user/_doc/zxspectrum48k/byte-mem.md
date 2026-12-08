---
layout: default
title: Memory "byte-mem"
nav_order: 5
parent: ZX Spectrum 48K
permalink: /zxspectrum48k/byte-mem
---

{% include analytics.html category="ZXSpectrum48K" %}

# Operating memory "byte-mem"

The bundled Spectrum virtual computers use byte memory for screen and program RAM. Check the memory map before
setting an assembly origin or loading a program image.

The ZX Spectrum 48K uses the same operating memory plugin as the [MITS Altair8800]({{ site.baseurl }}/altair8800/byte-mem).
Please refer to the [byte-mem documentation]({{ site.baseurl }}/altair8800/byte-mem) for the complete memory reference,
including Open and use the device, memory settings, ROM areas, bank switching, and the computer config file format.

## Original manuals

- [Sinclair ZX Spectrum BASIC Programming manual](https://www.worldofspectrum.net/ZXBasicManual/index.html)
- [Sinclair and Amstrad user guides and service manuals](https://worldofspectrum.org/faq/resources/documents.htm)
- [ZX Spectrum model, bus, timing, and peripheral reference](https://sinclair.wiki.zxnet.co.uk/wiki/ZX_Spectrum)

## Byte memory Window

Open **Emulator → Show memory…** to browse bytes, inspect banks, and load images.

![Byte memory window with the toolbar, byte table, page and bank controls, and selected value]({{ site.baseurl }}/assets/altair8800/byte-mem.png)

{: .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Toolbar**. Load an image, go to an address, find data, switch to ASCII, erase memory, or open settings. |
| <span class="circle">2</span> | **Byte table**. Select an address or edit a writable byte. |
| <span class="circle">3</span> | **Page and bank controls**. Browse memory or inspect a different physical bank. |
| <span class="circle">4</span> | **Selected byte**. Read the address, numeric values, symbol, and label for the selected cell. |

Use **Load image file...** to load binary or Intel HEX data, **Go to address** to select a cell, and **Find sequence**
to search for text or bytes. **Find next** and **Find previous** move between matches. **ASCII mode** switches between
characters and byte values. **Erase memory** clears the content, and **Settings** opens bank, ROM and startup-image
settings.

The memory table supports page navigation and shows the selected cell's address, byte value and character.
The **Bank** selector changes the inspection bank without switching the CPU's active bank.

1. Select a cell or move to it with the arrow keys.
2. Type the new value to begin editing.
3. Press <kbd>Enter</kbd> to apply the change or <kbd>Esc</kbd> to cancel.

## ZX Spectrum memory map

The ZX Spectrum 48K has a 64 KiB address space with the following layout.

|---
| Address range | Size | Description
|-|-|-
| `0x0000` – `0x3FFF` | 16 KB | ROM (Sinclair BASIC interpreter), supplied in the ZX Spectrum Bus settings.
| `0x4000` – `0x57FF` | 6 KB | Screen bitmap memory (256×192 pixels)
| `0x5800` – `0x5AFF` | 768 bytes | Screen attribute memory (32×24 colour cells)
| `0x5B00` – `0xFFFF` | ~41 KB | Free RAM (used by BASIC, user programs, stack, etc.)
|---

### Choose the ROM

Select **ZX Spectrum Bus** in the computer editor and choose the 48K ROM in **ROM 0 (16 KiB)**. The selected ROM
appears at `0x0000`–`0x3FFF` when the computer starts. Other Spectrum models have their own ROM requirements.
[Models and ROM setup]({{ site.baseurl }}/zxspectrum48k/models)

### Contended memory

Memory addresses `0x4000` – `0x7FFF` are subject to contention by the ULA. This is handled automatically by the
[zxspectrum-bus]({{ site.baseurl }}/zxspectrum48k/zxspectrum-bus) plugin and is transparent to the user.

## Configuration

Settings window can be opened by clicking on "settings" icon in the main GUI window:

![Memory settings]({{ site.baseurl }}/assets/altair8800/byte-mem-settings.png){: style="max-width: 854px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Banks count**. Set the number of memory banks. |
| <span class="circle">2</span> | **Common boundary**. Set the first address shared through bank 0. |
| <span class="circle">3</span> | **ROM ranges**. Review read-only address ranges. |
| <span class="circle">4</span> | **Remove ROM range**. Remove the selected read-only range. |
| <span class="circle">5</span> | **Add ROM range**. Enter the first and last protected addresses. |
| <span class="circle">6</span> | **Apply at startup**. Save ROM ranges in the plugin settings for the next start. |
| <span class="circle">7</span> | **Startup images**. Review each image’s path, load address, and bank. |
| <span class="circle">8</span> | **Add image**. Add an image to the startup list. |
| <span class="circle">9</span> | **Remove image**. Remove the selected startup image. |
| <span class="circle">10</span> | **Load now**. Load the selected image immediately. |
| <span class="circle">11</span> | **Save**. Save the memory settings. Bank changes take effect after reopening the virtual computer. |

### ROM areas

Some computers map firmware or game cartridges into read-only memory (ROM) at fixed addresses. Programs then access
ROM like ordinary memory.

ROM areas emulate this mapping. You can define multiple ROM areas, and they can overlap. Software running in the
emulator cannot change ROM cells; writes to them are ignored. You also cannot edit ROM cells in the memory table;
change them by loading a new memory image.

Removing part of a ROM area splits it. For example, removing `0x32 - 0x46` from `0x0A - 0x64` leaves two areas:
`0x0A - 0x31` and `0x47 - 0x64`.

### Memory bank-switching

Bank switching lets a CPU use more memory than its address space can reach. Memory is split into banks, each the size
of the address space, and only the selected bank is visible at a time. Banks can be parts of one memory or separate
storage, such as cartridges. Programs usually select a bank by writing to an I/O port, but some systems use special
memory addresses instead.

For example, the Intel 8080 and Z80 use 16-bit addresses, so they see 64 KiB (`0000h`–`FFFFh`) at a time. Exposing
2 MiB requires `2 MiB / 64 KiB = 32` banks, all mapped to the same addresses.

Many systems also keep a common region that is never switched out. In `byte-mem`:

- `size` is the size of **each bank**.
- Addresses below `commonBoundary` (**Common boundary** in the settings) use the selected bank.
- Addresses at or above `commonBoundary` always use bank 0.

With the default boundary of 0, the whole address space is common. Set the boundary to `size` for fully separate banks.

| Setting | Default | Description |
| --- | --- | --- |
| `banksCount` | `1` | Number of banks. Type is integer. |
| `commonBoundary` | `0` | Common memory boundary. Type is integer. |
| `imageAddress0` | — | Image address 0. Type is integer. |
| `imageAddress1` | — | Image address 1. Type is integer. |
| `imageAddress2` | — | Image address 2. Type is integer. |
| `imageAddress3` | — | Image address 3. Type is integer. |
| `imageBank0` | `0` | Image bank 0. Type is integer. |
| `imageBank1` | `0` | Image bank 1. Type is integer. |
| `imageBank2` | `0` | Image bank 2. Type is integer. |
| `imageBank3` | `0` | Image bank 3. Type is integer. |
| `imageName0` | — | Image file 0. Type is string. |
| `imageName1` | — | Image file 1. Type is string. |
| `imageName2` | — | Image file 2. Type is string. |
| `imageName3` | — | Image file 3. Type is string. |
| `memorySize` | `65536` | Memory size (bytes). Type is integer. |
| `ROMfrom0` | — | ROM start address 0. Type is integer. |
| `ROMfrom1` | — | ROM start address 1. Type is integer. |
| `ROMfrom2` | — | ROM start address 2. Type is integer. |
| `ROMfrom3` | — | ROM start address 3. Type is integer. |
| `ROMto0` | — | ROM end address 0. Type is integer. |
| `ROMto1` | — | ROM end address 1. Type is integer. |
| `ROMto2` | — | ROM end address 2. Type is integer. |
| `ROMto3` | — | ROM end address 3. Type is integer. |
| `size` | `"64K"` | Memory size. Type is string. |
