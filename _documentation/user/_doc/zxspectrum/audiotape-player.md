---
layout: default
title: Device "audiotape-player"
nav_order: 8
parent: ZX Spectrum
permalink: /zxspectrum/audiotape-player
---

{% include analytics.html category="ZXSpectrum" %}

# Audio tape player

The audio tape player (`audiotape-player`) is the cassette deck of the virtual Spectrum. It plays TAP and TZX tape images
to the EAR input (bit 6 of port `0xFE`), and the ROM of the Spectrum loads them like a real cassette. This page shows how to
load a tape, read its content, and play tapes automatically. Then it describes the tape formats and the settings. The
player provides:

- **TAP and TZX images**. Tapes for the loader of the ROM and for turbo loaders.
- **Loading sounds**. You hear the tape quietly from the speaker.
- **Content of the tape**. A table of pulses, blocks, and headers with their times.
- **Automation**. Saved steps, which load and play tapes for you.

The player only plays tapes. It does not record what a program saves.

![ZX Spectrum +2 with its built-in cassette deck]({{ site.baseurl }}/assets/zxspectrum/spectrum-plus2-hardware.jpg)

[Photo by StuartBrady](https://commons.wikimedia.org/wiki/File:ZX_Spectrum_Plus2.jpeg), released into the public domain.

## Original manuals

- [Sinclair ZX Spectrum BASIC Programming tape chapter](https://www.worldofspectrum.net/ZXBasicManual/zxmanchap20.html)
- [TZX file format specification](https://worldofspectrum.org/TZXformat.html)

<span id="open-and-use-the-device"></span>

## Audio tape player Window

The window has tape images on the left side and the inserted tape on the right side. To open it:

1. Select the **Emulator** tab.
2. In **Peripheral devices**, select **Audio tape player**.
3. Click **Show device...**. The window shows the tapes from the last directory.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 750px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/audiotape-player.png" alt="Window of the audio tape player with the list of tapes, the player toolbar, the state of the tape, and the table with its content">
  <span class="circle" style="left: 10.71%; top: 55.11%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 54.57%; top: 13.69%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 50.5%; top: 24.68%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 85.5%; top: 70.74%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Available tapes**. The directory with its TAP and TZX files. **Browse...** opens another directory, and the list keeps the last ten. **Refresh** reads the directory again. **Load**, or a double-click, inserts the selected tape. |
| <span class="circle">2</span> | **Player toolbar**. **Play** plays the tape from the beginning, **Stop** stops it, and **Eject** takes it out. **Save content...** saves the table to a text file. |
| <span class="circle">3</span> | **Tape**, **Status**, and **Played**. The name of the file, the state (**No tape**, **Stopped**, or **Playing**), and how much of the tape has passed. |
| <span class="circle">4</span> | **Content of the tape**. What the tape contains and when. The row in play is selected. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **Audio tape player**
in **Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window.

<figure class="guide-screenshot" style="--screenshot-width: 831px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/audiotape-player-terminal.png" alt="Audio tape player in the terminal version with Manic Miner in the player and the table with the content of the tape">
  <span class="circle" style="left: 22.76%; top: 28.19%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 82.49%; top: 12.03%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 77.08%; top: 19.3%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 73.83%; top: 40.31%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Available tapes**. The directory with its TAP and TZX files. Select a tape and press <kbd>Enter</kbd> to insert it. **Browse...** opens another directory, and **Refresh** reads the directory again. |
| <span class="circle">2</span> | **Player toolbar**. **Play** plays the tape from the beginning, **Stop** stops it, and **Eject** takes it out. **Save content...** saves the table to a text file. |
| <span class="circle">3</span> | **Tape**, **Status**, and **Played**. The name of the file, the state (**No tape**, **Stopped**, or **Playing**), and how much of the tape has passed. |
| <span class="circle">4</span> | **Content of the tape**. What the tape contains and when. The row in play is selected. |

</div>
</div>

## Load a tape

Loading has two parts: the Spectrum must wait for a tape, and the player must play it. To load a tape:

1. Click **Run emulation** in the **Emulator** tab. The ULA window shows the start-up screen or the menu.
2. In the window of the tape player, click **Browse...** and choose the directory with your tapes.
3. Select a TAP or TZX file and click **Load**. The status changes to **Stopped**.
4. Start the loader of the Spectrum in the ULA window:
   - In 48K BASIC, enter `LOAD ""`: press <kbd>J</kbd>, two times <kbd>"</kbd>, and <kbd>Enter</kbd>.
   - On the 128K, +2, and Pentagon, choose **Tape Loader**.
   - On the +2A, +2B, and +3, choose **Loader**.
   - On the Timex and Didaktik with the bundled ROM, type `load ""` letter by letter.
5. Click **Play**. The status changes to **Playing**.

The border shows stripes and you hear the tape. The tape stops at its end. Then the program starts, or the Spectrum shows
its next instructions.

{: .note }
The tape moves only when the CPU runs, and it takes as long as a real one. To load faster,
[speed up the computer]({{ site.baseurl }}/zxspectrum/z80-cpu#speed-up-the-computer).

{: .warning }
A reset of the computer ejects the tape. Load the tape after the reset. **Play** always starts from the beginning, so you
cannot continue a stopped tape.

If the program does not start, see [When a program does not start]({{ site.baseurl }}/zxspectrum/software#when-a-program-does-not-start).

## Read the content of the tape

The table shows the content as soon as you load the tape. Use it to see what is on the tape, or where a loader fails. It has
four columns:

|---
| Column | Description
|-|-
| **T-state** | Time from the beginning of the tape, in T-states of a 3.5 MHz CPU
| **Length** | Length of one pulse in T-states; 0 for information without a signal
| **Event** | Type of the event, from the table below
| **Details** | More information, such as a file name or a number of bytes
|---

The table follows the tape during play. To stay at one place, select another row. To copy rows, select them and press
<kbd>Ctrl</kbd>+<kbd>C</kbd>. **Save content...** saves the whole table to a `.tsv` file, which a spreadsheet can open.

Some events are parts of the signal, and the others only inform about the tape:

|---
| Event | Description
|-|-
| `PAUSE` | Silence, in milliseconds
| `PILOT` | Leader tone of a standard block
| `SYNC1`, `SYNC2` | Two short pulses before the data
| `FLAG` | First byte of a standard block: `0x00` for a header, `0xFF` for data
| `DATA` | Bytes of a standard block
| `CHECKSUM` | Last byte of a standard block
| `SYNC3` | Short pulse at the end of a standard block
| `PULSES` | Pulses of a turbo block, a pure tone, or a pulse sequence (TZX `0x11`–`0x13`)
| `PURE DATA` | Bytes without a leader tone (TZX `0x11`, `0x14`)
| `DIRECT REC` | Samples of a recording (TZX `0x15`)
| `SIGNAL` | Level of the signal (TZX `0x2B`)
|---

|---
| Information | Description
|-|-
| `PROGRAM` | Header of a BASIC program: name, line to start, and length
| `MEMORY BLOCK` | Header of machine code or data: name and address
| `NUMBER ARRAY`, `STRING ARRAY` | Header of an array: name and variable
| `STOP TAPE`, `STOP 48K` | The tape should stop here. The player goes on; see [Supported TZX blocks](#supported-tzx-blocks).
| `GROUP`, `GROUP END` | Start and end of a group of blocks
| `TEXT`, `MESSAGE`, `ARCHIVE`, `HARDWARE`, `CUSTOM`, `GLUE` | Notes in the TZX file, for example the author and the publisher
| `CSW REC`, `GEN DATA`, `SELECT` | Blocks which the player does not support and skips
| `ERROR` | A wrong checksum or an unknown header
|---

## Play tapes automatically

The **Automation** tab has a list of steps, which the player performs one after another. For example, it loads a tape, waits
3 seconds, and plays it. The steps are saved in the settings, so they are ready when you open the computer next time.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 750px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/tape-events.png" alt="Automation tab of the audio tape player with its toolbar, the list of steps, and the choice of a new step">
  <span class="circle" style="left: 58.3%; top: 13.69%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 80.17%; top: 55.11%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 71.63%; top: 87.45%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Toolbar**. **Play** performs the steps from the first one and **Stop** stops them. **Remove**, **Up**, and **Down** change the selected step. |
| <span class="circle">2</span> | **List of steps**. A step which the player does not understand is red and is skipped. |
| <span class="circle">3</span> | **New step**. Choose the type and click **Add**. The step goes to the end of the list. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **Audio tape player**
in **Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window. Select the **Automation** tab with
the arrow keys.

<figure class="guide-screenshot" style="--screenshot-width: 651px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/tape-events-terminal.png" alt="Automation tab of the audio tape player in the terminal version with three steps and the choice of a new step">
  <span class="circle" style="left: 88.71%; top: 22.83%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 52.76%; top: 44%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 80.41%; top: 78.22%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Toolbar**. **Play** performs the steps from the first one and **Stop** stops them. **Remove**, **Up**, and **Down** change the selected step. |
| <span class="circle">2</span> | **List of steps**. A step which the player does not understand is red and is skipped. |
| <span class="circle">3</span> | **New step**. Choose the type and click **Add**. The step goes to the end of the list. |

</div>
</div>

To prepare and play the steps:

1. Select a tape in **Available tapes**.
2. In **New step**, choose **Load tape** and click **Add**. The step remembers the selected file.
3. Add other steps, for example **Delay** and **Play tape**. For a delay, enter the number of seconds.
4. Start the loader of the Spectrum, as in [Load a tape](#load-a-tape).
5. Click **Play** in the **Automation** tab. The steps are performed from the first one.

Each step has a text form for the setting `automation_events`:

|---
| Step | Text form | Effect
|-|-|-
| **Load tape** | `LOAD_TAPE:/path/to/file.tap` | Insert a tape
| **Delay** | `DELAY:5` | Wait for the number of seconds
| **Play tape** | `PLAY` | Play the tape and wait until it ends
| **Stop tape** | `STOP` | Stop the tape; it stays in the player
| **Reset player** | `RESET` | Stop the tape and take it out
| **Unload tape** | `UNLOAD` | Stop the tape and take it out
|---

The delay counts the time of the Spectrum, so it is shorter if the computer runs faster than the original. A reset of the
computer stops the steps.

The same steps work without windows; see
[Play tapes from a script]({{ site.baseurl }}/zxspectrum/automation#play-tapes-from-a-script).

## Tape format reference

This section describes the two formats, the signal of a standard block, and the supported TZX blocks. You need it when a tape
does not load, or when you write your own loader.

### Supported formats

|---
| Format | Description
|-|-
| `.tap` | Blocks for the loader of the ROM, without timing. Most Spectrum software is available as TAP.
| `.tzx` | A description of any signal, including turbo loaders, pauses, and direct recordings. See [Supported TZX blocks](#supported-tzx-blocks).
|---

{: .tip }
A TAP image does not store pauses, so the player adds its own: 5 seconds before a header and 1 second before a data block. A
program that works longer between blocks misses the next one. If a TAP image stops loading in the middle, try the TZX image
of the same program.

### Tape signal encoding

A standard block has the signal that the ROM expects. It is a series of pulses, measured in T-states of a 3.5 MHz CPU:

|---
| Signal component | Pulse length (T-states) | Notes
|-|-|-
| Leader (pilot) tone | 2168 | 8063 pulses for a header, 3223 for a data block
| Sync pulse 1 | 667 | Marks the start of data
| Sync pulse 2 | 735 | Follows sync 1
| Data bit 0 | 855 | Two pulses per bit
| Data bit 1 | 1710 | Two pulses per bit
| End-of-block sync | 954 | Marks the end of the block
|---

The tape starts with 2 seconds of silence. A TZX image sets the pause after each block. In a TAP image, the player pauses 5
seconds before a header and 1 second before a data block.

A standard block contains, in order:

1. **Leader tone**. Identical pulses that let the loader synchronise.
2. **Sync pulses**. Two short pulses that mark the start of data.
3. **Flag byte**. `0x00` for a header block, `0xFF` for a data block.
4. **Data**. The block content, sent most significant bit first.
5. **Checksum**. The XOR of the flag byte and all data bytes.

### Supported TZX blocks

The player plays blocks with a signal and follows jumps and loops. It lists the other blocks in the table and goes on:

|---
| Block ID | Name | Support
|-|-|-
| `0x10` | Standard speed data | Played
| `0x11` | Turbo speed data | Played
| `0x12` | Pure tone | Played
| `0x13` | Pulse sequence | Played
| `0x14` | Pure data | Played
| `0x15` | Direct recording | Played
| `0x18` | CSW recording | Not supported, skipped
| `0x19` | Generalized data | Not supported, skipped
| `0x20` | Pause, or stop the tape | The pause is played. The tape does not stop.
| `0x21`, `0x22` | Group start and end | Listed
| `0x23` | Jump to a block | Followed
| `0x24`, `0x25` | Loop start and end | Followed
| `0x26`, `0x27` | Call sequence and return | Followed
| `0x28` | Select block | Not supported, skipped
| `0x2A` | Stop the tape in 48K mode | Listed. The tape does not stop.
| `0x2B` | Set signal level | Played
| `0x30`–`0x33`, `0x35` | Text, message, archive info, hardware, custom info | Listed
| `0x5A` | Glue block | Listed
|---

{: .note }
Some games with more levels stop the tape between them. The player does not stop there, so the next level can pass before the
game asks for it. If a game waits for the tape, click **Play** again. Some games find the right block by themselves.

## Configuration

The settings remember the directories and the steps from the window, and choose a tape for automation. To change them,
choose **Emulation → Settings...** and select **Audio tape player**. The changes take effect when you open the computer next
time.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 676px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/tape-settings.png" alt="Settings of the audio tape player with the tape image, automation steps, and directories">
  <span class="circle" style="left: 23.84%; top: 33.6%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 42.55%; top: 15.92%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 47.29%; top: 23.73%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 56.53%; top: 47.45%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 47.95%; top: 54.94%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 48.69%; top: 82.01%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 88.71%; top: 96.66%;" aria-hidden="true">7</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **Audio tape player** under **Devices**. |
| <span class="circle">2</span> | **Tape image**. A tape which is played in [automation]({{ site.baseurl }}/zxspectrum/automation#play-tapes-from-a-script). |
| <span class="circle">3</span> | **Automation steps**. The steps from the [Automation tab](#play-tapes-automatically), in their text form. |
| <span class="circle">4</span> | **Directory with tape images**. The directory which the window shows. |
| <span class="circle">5</span> | **Recent directories**. The directories which the window offers. The newest one is the first. |
| <span class="circle">6</span> | **Window**. Keep the window above others, and open it with the computer. |
| <span class="circle">7</span> | **Save**. Save the settings to the computer configuration file. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#change-settings-in-a-terminal), choose
**Settings** on the main screen and select **Audio tape player** in the list.

<figure class="guide-screenshot" style="--screenshot-width: 876px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/tape-settings-terminal.png" alt="Settings dialog in the terminal version with Audio tape player selected and its settings on the right side">
  <span class="circle" style="left: 20.62%; top: 37.27%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 24.83%; top: 24.24%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 24.83%; top: 34.72%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 24.83%; top: 55.09%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 24.83%; top: 65.28%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 81.34%; top: 88.2%;" aria-hidden="true">6</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **Audio tape player** under **Devices**. |
| <span class="circle">2</span> | **Tape image**. A tape which is played in [automation]({{ site.baseurl }}/zxspectrum/automation#play-tapes-from-a-script). |
| <span class="circle">3</span> | **Automation steps**. The steps from the [Automation tab](#play-tapes-automatically), in their text form. |
| <span class="circle">4</span> | **Directory with tape images**. The directory which the window shows. |
| <span class="circle">5</span> | **Recent directories**. The directories which the window offers. The newest one is the first. |
| <span class="circle">6</span> | **Save**. Save the settings to the computer configuration file. |

</div>
</div>

<span id="configuration-file"></span>

### Configuration file

The same settings are in the `settings` of the device `audiotape-player` in the computer configuration file. Relative paths
start in `media/` of the emuStudio installation:

|---
|Name | Type | Default value | Valid values | Description
|-|:-----|-|-|-
|`input_file` | `string` | — | File path (`.tap`, `.tzx`) | Tape played when automation starts
|`automation_events` | list of `string` | `[]` | List of steps | Steps performed in automation. They cannot be combined with `input_file`.
|`tape_directory` | `string` | `media/` | Directory path | Directory which the window shows
|`recent_directories` | list of `string` | `[]` | List of directory paths | Directories which the window offers
|---

For example, these settings load and play a tape from your directory:

```toml
settings = { tape_directory = "/home/me/tapes", automation_events = ["LOAD_TAPE:/home/me/tapes/game.tzx", "DELAY:3", "PLAY"] }
```
