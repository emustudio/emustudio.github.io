---
layout: default
title: Memory "byte-mem"
nav_order: 7
parent: MITS Altair8800
permalink: /altair8800/byte-mem
---

{% include analytics.html category="Altair8800" %}

# Operating memory "byte-mem"

The `byte-mem` plugin is the operating memory of the Altair and of most other computers in emuStudio. One cell holds one
byte. This page describes the memory window, ROM and bank switching, the settings, and the API for plugin developers.

- The memory has 64 KiB or 1 MiB, and up to 256 banks.
- Ranges of addresses can be read-only (ROM).
- Images in Intel HEX, binary, and ZX Spectrum tape formats can be loaded by hand or when the computer opens.

## Original manuals

- [MITS Altair 8800 Operator’s Manual](https://vtda.org/docs/computing/MITS/MITS_Altari8800OperatorsManual_1975.pdf){:target="_blank"}
- [Altair 8800 assembly, theory of operation, and schematics](https://archive.retro.co.za/mirrors/ccc/www.classiccmp.org/dunfield/altair/altair6.htm){:target="_blank"}
- [MITS hardware, disk, BASIC, DOS, and CP/M manuals](https://altairclone.com/altair_manuals.htm){:target="_blank"}
- [SIMH simulator source and hardware references](https://github.com/simh/simh){:target="_blank"}

<span id="open-and-use-the-device"></span>

## Byte memory Window

To open the window, click **Show operating memory** in the toolbar of the **Emulator** tab.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 798px">
  <img src="{{ site.baseurl }}/assets/altair8800/byte-mem.png" alt="Memory window with a small program at address 0, the toolbar, the Find row, the table, the page and bank, and the selected value">
  <span class="circle" style="left: 41.2%; top: 3.95%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 76.41%; top: 9.01%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 85%; top: 57%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 63.57%; top: 77.09%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 8.4%; top: 94.79%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 98.47%; top: 3.95%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Toolbar**. Load and save images, find data, erase the memory, and set up ROM. See the table of buttons below. |
| <span class="circle">2</span> | **Find**. Search for bytes, a text, or a number. See [Find data](#find-data). |
| <span class="circle">3</span> | **Table**. One page of 256 bytes. The row and the column together give the address. |
| <span class="circle">4</span> | **Memory control**. Choose the page and the bank to show. **CPU uses bank** tells which bank the CPU sees. |
| <span class="circle">5</span> | **Selected value**. The address, value, and character of the selected cell, and its label from the compiled program. |
| <span class="circle">6</span> | **Always on top**. Keep the window above the other windows. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **Byte memory** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window.

<figure class="guide-screenshot" style="--screenshot-width: 849px">
  <img src="{{ site.baseurl }}/assets/altair8800/byte-mem-terminal.png" alt="Memory window in the terminal version with a small program at address 0, the buttons, the table, the page and bank, and the selected value">
  <span class="circle" style="left: 28.8%; top: 10.3%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 53.2%; top: 16.9%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 73.3%; top: 66.9%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 85%; top: 80%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Buttons**. Load and save images, go to an address, find data, show characters, erase the memory, and set up ROM. A line at the bottom describes the button and its key. See the table of buttons below. |
| <span class="circle">2</span> | **Table**. One page of 256 bytes. The first row holds the low digits of the addresses. The rows have no labels: each one starts 16 bytes after the previous one. Scroll with the arrow keys and press <kbd>Enter</kbd> to change a value. |
| <span class="circle">3</span> | **Memory control**. Choose the page and the bank to show. **CPU uses bank** tells which bank the CPU sees. |
| <span class="circle">4</span> | **Selected value**. The address, value, and character of the selected cell, and its label from the compiled program. |

</div>
</div>

The background of a cell has a meaning:

| Color | Meaning |
|---|---|
| Yellow | Found bytes |
| Pink | Next instruction |
| Gray | Address with a label in the compiled program |
| Red | ROM |
| Light orange | [Banked address](#memory-bank-switching): each bank has its own byte there |

The following table lists the toolbar buttons from left to right:

| Button | Shortcut | Action |
| --- | --- | --- |
| **Load image** | <kbd>Ctrl</kbd>+<kbd>O</kbd> | Load a file into the memory. For a binary file, enter the address and the bank. |
| **Dump** | <kbd>Ctrl</kbd>+<kbd>S</kbd> | Save the memory as Intel HEX, binary, or text. |
| **Go to** | <kbd>Ctrl</kbd>+<kbd>G</kbd> | Select the cell at an address. |
| **Find** | <kbd>Ctrl</kbd>+<kbd>F</kbd> | Go to the **Find** field. |
| **Find next**, **Find previous** | <kbd>F3</kbd>, <kbd>Shift</kbd>+<kbd>F3</kbd> | Move between the matches. |
| **ASCII** | — | Switch between byte values and characters. |
| **Erase** | — | Clear all banks. ROM keeps its content. |
| **ROM** | — | [Protect addresses](#rom-areas) from writes. |

### Edit a cell

1. Click a cell, or move to it with the arrow keys. <kbd>Page Up</kbd> and <kbd>Page Down</kbd> turn pages.
2. Type the new value as one or two hexadecimal digits, for example `3E`. For a decimal value, add `d`: `62d`.
3. Press <kbd>Enter</kbd> to apply the change or <kbd>Esc</kbd> to cancel it.

The CPU sees the new value the next time it reads the address. You cannot edit cells in ROM.

### Find data

The search starts from the selected cell and continues from the start of the memory when it reaches the end.

1. Press <kbd>Ctrl</kbd>+<kbd>F</kbd> and type what to find.
2. Choose its type in the **as** list:
   - **Bytes**: one or more bytes separated by spaces. They are hexadecimal, for example `3E 0A`. For decimal bytes, add
     `d`: `62d 10d`.
   - **Text**: characters in ASCII.
   - **Integer** or **Float**: one number, for example `1000`, `0x3E8`, or `3.14`. Choose **Little endian** for the Intel
     8080 and Z80, which store the lowest byte first.
3. Press <kbd>Enter</kbd>. The table shows the first match, and a text such as `Match 1 of 5 at 0021` appears.
4. Press <kbd>F3</kbd> to go to the next match, or <kbd>Shift</kbd>+<kbd>F3</kbd> to the previous one.

## ROM {#rom-areas}

A computer keeps its firmware in ROM. The CPU reads ROM like any other memory, but writes to it do nothing.

You can protect more ranges of addresses. They apply to all banks. Loading an image or a compiled program works also in
ROM.

To protect a range:

1. Click **ROM** in the toolbar of the memory window. The dialog lists the protected ranges.
2. Click **Add ROM...** and enter the first and the last address. **Remove ROM...** makes a range writable again.
3. To keep the ranges after you close emuStudio, check **Save to the settings of the computer**. Otherwise they last until
   emuStudio closes.
4. Click **Close**. The protected cells are red.

You can also enter the ranges in the [settings](#configuration).

## Memory bank-switching

Bank switching lets a CPU use more memory than it can address. The Intel 8080 and Z80 have 16-bit addresses, so they see
only 64 KiB at a time. The memory has more banks with the same addresses, and the CPU sees one of them. A program selects
the bank through a device: on the Altair with a Z80, through [SIMH pseudo]({{ site.baseurl }}/altair8800/simh-pseudo).

A part of the memory is usually common to all banks. An operating system keeps there the code that switches banks,
because this code must not disappear during the switch. The **common boundary** is the first common address:

- Addresses below the common boundary are banked. The CPU sees the bytes of the selected bank.
- Addresses from the common boundary up are the same in all banks.

For example, the bundled Altair with a Z80 has 8 banks and the common boundary at `C000h`. CP/M 3 needs both. Each bank
has 48 KiB of its own, and the last 16 KiB are common:

| Addresses | Bank 0 | Bank 1 | ... | Bank 7 |
|---|---|---|---|---|
| `0000h`–`BFFFh` | Own bytes | Own bytes | Own bytes | Own bytes |
| `C000h`–`FFFFh` | Common | Common | Common | Common |

{: .note}
With the default common boundary, 0, all addresses are common, so the banks have no effect.

## Configuration

<span id="configuration-file"></span>

### Memory settings

To change the banks, ROM, or the images loaded at start, choose **Emulation → Settings...** and select **Byte memory**. The
changes take effect when you open the computer next time.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 680px">
  <img src="{{ site.baseurl }}/assets/altair8800/byte-mem-settings.png" alt="Settings dialog with Byte memory selected, showing the size, banks, common boundary, images and ROM ranges">
  <span class="circle" style="left: 20.02%; top: 12.07%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 36.13%; top: 7.53%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 49%; top: 15.92%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 50.1%; top: 18.43%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 43.7%; top: 29.15%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 58.04%; top: 37.11%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 48.41%; top: 46.63%;" aria-hidden="true">7</span>
  <span class="circle" style="left: 54.58%; top: 61.59%;" aria-hidden="true">8</span>
  <span class="circle" style="left: 54.29%; top: 72.15%;" aria-hidden="true">9</span>
  <span class="circle" style="left: 88.78%; top: 98.18%;" aria-hidden="true">10</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **Byte memory** under **Memory**. |
| <span class="circle">2</span> | **Size**. Enter `64K` for the Altair. The Intel 8080 and Z80 cannot use more. |
| <span class="circle">3</span> | **Number of banks**. Set 1 if you do not need bank switching. |
| <span class="circle">4</span> | **Common boundary**. Set the first address shared by all banks. |
| <span class="circle">5</span> | **Image files**. Add files that the memory loads when the computer opens. |
| <span class="circle">6</span> | **Addresses of binary images**. Set the load address of each image, in the same order. |
| <span class="circle">7</span> | **Banks of images**. Set the bank of each image, in the same order. |
| <span class="circle">8</span> | **First addresses of ROM**. Set where each ROM range starts. |
| <span class="circle">9</span> | **Last addresses of ROM**. Set where each ROM range ends, in the same order. The last address is in ROM, too. |
| <span class="circle">10</span> | **Save**. Save the settings to the computer configuration file. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#change-settings-in-a-terminal), choose
**Settings** on the main screen and select **Byte memory** in the list. Two pictures show the settings, because they
need scrolling.

<figure class="guide-screenshot" style="--screenshot-width: 903px">
  <img src="{{ site.baseurl }}/assets/altair8800/byte-mem-settings-terminal.png" alt="Settings dialog in the terminal version with Byte memory selected and its settings on the right side">
  <span class="circle" style="left: 15.56%; top: 24.35%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 26.08%; top: 28.19%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 26.08%; top: 62.12%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 26.08%; top: 76.66%;" aria-hidden="true">4</span>
</figure>

<figure class="guide-screenshot" style="--screenshot-width: 903px">
  <img src="{{ site.baseurl }}/assets/altair8800/byte-mem-settings-terminal-2.png" alt="Settings dialog in the terminal version with Byte memory selected, scrolled down to the next settings">
  <span class="circle" style="left: 25.08%; top: 12.24%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 26.08%; top: 33.04%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 26.08%; top: 40.31%;" aria-hidden="true">7</span>
  <span class="circle" style="left: 26.08%; top: 66.96%;" aria-hidden="true">8</span>
  <span class="circle" style="left: 26.08%; top: 81.51%;" aria-hidden="true">9</span>
  <span class="circle" style="left: 81.89%; top: 88.78%;" aria-hidden="true">10</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **Byte memory** under **Memory**. |
| <span class="circle">2</span> | **Banks of images**. Set the bank of each image, in the same order. |
| <span class="circle">3</span> | **First addresses of ROM**. Set where each ROM range starts. |
| <span class="circle">4</span> | **Last addresses of ROM**. Set where each ROM range ends, in the same order. The last address is in ROM, too. |
| <span class="circle">5</span> | **Size**. Enter `64K` for the Altair. The Intel 8080 and Z80 cannot use more. |
| <span class="circle">6</span> | **Number of banks**. Set 1 if you do not need bank switching. |
| <span class="circle">7</span> | **Common boundary**. Set the first address shared by all banks. |
| <span class="circle">8</span> | **Image files**. Add files that the memory loads when the computer opens. |
| <span class="circle">9</span> | **Addresses of binary images**. Set the load address of each image, in the same order. |
| <span class="circle">10</span> | **Save**. Save the settings to the computer configuration file. |

</div>
</div>

### Image formats

The extension of a file selects its format:

| Extension | Format | Load address |
|---|---|---|
| `.hex` | Intel HEX | In the file |
| `.bin`, `.com`, `.rom`, `.out` | Binary | From the settings |
| `.tap`, `.tzx` | ZX Spectrum tape. The memory loads only `CODE` files. | In the tape header |

If the address or the bank of an image is missing, the memory uses 0. If a file is missing, emuStudio shows an error and
opens the computer without it. In automation, the emulation does not start.

### Configuration file

The same settings are in the `settings` table of the memory in the computer configuration file.

|---
|Name | Type | Default value | Valid values | Description
|-|:-----|-|-|-
|`size`            | `string` | `"64K"` | 1 to 16M bytes, for example `"48K"`, `"1M"`, or `"0x4000"` | Size of the memory. A program that uses an address above it stops.
|`banks`           | `integer` | `1`  | 1–256 | Number of banks
|`common_boundary` | `integer` | `0`  | 0 to the memory size | First address shared by all banks
|`images`          | list of `string` | `[]` | List of file paths | Images loaded at start. Relative paths start in `media/`.
|`image_addresses` | list of `integer` | `[]` | List of addresses | Load addresses of binary images, in the order of `images`
|`image_banks`     | list of `integer` | `[]` | List of bank numbers | Banks of the images, in the order of `images`
|`rom_starts`      | list of `integer` | `[]` | List of addresses | First addresses of ROM ranges
|`rom_ends`        | list of `integer` | `[]` | List of addresses | Last addresses of ROM ranges, in the order of `rom_starts`
|---

For example, the following settings create 8 banks, load the disk boot loader to `FF00h`, and protect it from writes:

```toml
[MEMORY.settings]
size = "64K"
banks = 8
common_boundary = 0xC000
images = ["altair8800/boot/mdbl.bin"]
image_addresses = [0xFF00]
rom_starts = [0xFF00]
rom_ends = [0xFFFF]
```

## Use the memory in a plugin {#using-memory-in-custom-computers}

{: .note }
This section is for developers of plugins. You do not need it to use the Altair.

The memory registers two contexts. Use `MemoryContext`, which all memory plugins have, to read and write cells. Use
`ByteMemoryContext` for banks and ROM. A plugin gets a context in its `initialize()` method:

{:.code-example}
```java
@Override
public void initialize() throws PluginInitializationException {
    ByteMemoryContext memory = applicationApi.getContextPool().getOrThrow(ByteMemoryContext.class);
    ...
}
```

`ByteMemoryContext` has these methods:

{:.code-example}
```java
package net.emustudio.plugins.memory.bytemem.api;

import net.emustudio.emulib.plugin.memory.MemoryContext;

import java.util.List;

/**
 * Memory of 64 kB or 1 MB of bytes, with banks and read-only ranges (ROM).
 * <p>
 * Banks: addresses below the common boundary are banked, so the CPU sees there the cells of the selected bank. Addresses
 * from the common boundary up are common to all banks, and they are stored in bank 0. The memory has one bank, or the
 * common boundary is 0, if it is not banked.
 * <p>
 * ROM: read-only ranges are addresses, the same in all banks. A write to ROM through {@link MemoryContext} does nothing
 * and is not reported to listeners.
 * <p>
 * The selected bank is changed by {@link #selectBank(int)}, usually by a device on request of the CPU. Methods which only
 * read, such as {@link #peekBank(int, int)}, have no side effects.
 */
public interface ByteMemoryContext extends MemoryContext<Byte> {

    /**
     * Returns the number of addresses.
     *
     * @return 65536 or 1048576
     */
    int getSize();

    /**
     * Returns the number of banks.
     *
     * @return number of banks, at least 1
     */
    int getBanksCount();

    /**
     * Returns the first address which is common to all banks.
     *
     * @return common boundary (0 - size); addresses below it are banked
     */
    int getCommonBoundary();

    /**
     * Returns the bank which the CPU sees.
     *
     * @return selected bank (0 - banks count - 1)
     */
    int getSelectedBank();

    /**
     * Selects the bank which the CPU sees. If the bank changes, listeners are notified about all banked addresses.
     *
     * @param bank bank (0 - banks count - 1)
     * @throws IndexOutOfBoundsException if the bank does not exist
     */
    void selectBank(int bank);

    /**
     * Reads a cell as the CPU would see it if the bank was selected, without side effects.
     *
     * @param bank    bank (0 - banks count - 1)
     * @param address address
     * @return value of the cell
     * @throws IndexOutOfBoundsException if the bank or the address does not exist
     */
    byte peekBank(int bank, int address);

    /**
     * Tells whether an address is read-only.
     *
     * @param address address
     * @return true if the address is in ROM
     * @throws IndexOutOfBoundsException if the address does not exist
     */
    boolean isReadOnly(int address);

    /**
     * Returns the read-only ranges.
     *
     * @return disjoint ranges, sorted by address; adjacent ranges are joined
     */
    List<AddressRange> getReadOnlyRanges();

    /**
     * Returns the cells of a bank, for CPUs which need the fastest access, such as BrainDuck.
     * <p>
     * The array is the memory itself, not a copy. Bank 0 has {@link #getSize()} cells and holds also the common addresses. Other banks
     * have only the banked addresses, so their length is the common boundary. A raw write ignores ROM and listeners are not
     * notified; call {@link #notifyRawChange(int, int)} afterwards.
     *
     * @param bank bank (0 - banks count - 1)
     * @return cells of the bank
     * @throws IndexOutOfBoundsException if the bank does not exist
     */
    byte[] getRawBank(int bank);

    /**
     * Notifies listeners about raw writes into the memory.
     *
     * @param from first changed address
     * @param to   last changed address (inclusive)
     * @throws IndexOutOfBoundsException if the range is out of the memory or empty
     */
    void notifyRawChange(int from, int to);
}
```

An `AddressRange` has the methods `getFrom()` and `getTo()`. Both addresses belong to the range. For general information
about plugins, read the [developer documentation][developerDoc]{:target="_blank"}.

[developerDoc]: /documentation/developer/getting_started/
