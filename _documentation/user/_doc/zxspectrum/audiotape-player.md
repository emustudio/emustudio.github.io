---
layout: default
title: Device "audiotape-player"
nav_order: 8
parent: ZX Spectrum
permalink: /zxspectrum/audiotape-player
---

{% include analytics.html category="ZXSpectrum" %}

# Tape Player

The Tape Player (`audiotape-player`) is the cassette deck of the virtual Spectrum. It plays TAP and TZX tape images
into the EAR input (bit 6 of port `0xFE`), and the Spectrum ROM loads them as it would from a real cassette. This
page shows how to load a tape, read the event log, and automate tape loading. The player provides:

- **TAP and TZX playback.** Standard and turbo loaders, and most TZX block types.
- **Loading sounds.** The tape signal is mixed into the beeper at a low volume.
- **Event log.** Every pulse, sync, and block header with its T-state.
- **Tape automation.** Saved sequences that load, play, and stop tapes without manual clicks.

The player only plays tapes. It doesn't record what a program saves through the MIC output.

![ZX Spectrum +2 with its built-in cassette deck]({{ site.baseurl }}/assets/zxspectrum/spectrum-plus2-hardware.jpg)

[Photo by StuartBrady](https://commons.wikimedia.org/wiki/File:ZX_Spectrum_Plus2.jpeg), released into the public domain.

## Original manuals

- [Sinclair ZX Spectrum BASIC Programming tape chapter](https://www.worldofspectrum.net/ZXBasicManual/zxmanchap20.html)
- [TZX file format specification](https://worldofspectrum.org/TZXformat.html)

<span id="open-and-use-the-device"></span>

## Audio Tape Player window

The **Audio Tape Player** window lists tape files on the left and the loaded tape on the right. To open it, select
**Tape Player** in **Emulator → Peripheral devices** and click **Show device…**.

![Audio Tape Player]({{ site.baseurl }}/assets/zxspectrum/audiotape-player.png){: style="max-width: 800px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Directory**. The folder the file list shows. |
| <span class="circle">2</span> | **Browse directory**. Choose a folder that contains tape files. |
| <span class="circle">3</span> | **Tape files**. Select a file to load. |
| <span class="circle">4</span> | **Refresh**. Reload the file list. |
| <span class="circle">5</span> | **Load**. Load the selected tape. |
| <span class="circle">6</span> | **Tape status**. The loaded file name and the tape state. |
| <span class="circle">7</span> | **Log**. Pulses and blocks as they play. |
| <span class="circle">8</span> | **Play**. Start or resume playback. |
| <span class="circle">9</span> | **Stop**. Pause playback. |
| <span class="circle">10</span> | **Eject**. Unload the tape. |
| <span class="circle">11</span> | **Copy**. Copy the selected log rows. |
| <span class="circle">12</span> | **Save logs**. Export the log to a file. |

The tape status shows the file name, or **N/A** without a tape, and one of these states:

|---
| State | Description
|-|-
| `UNLOADED` | No tape is loaded.
| `STOPPED` | A tape is loaded and ready to play, or playback has finished.
| `PLAYING` | The tape is playing.
| `CLOSED` | The plugin has shut down.
|---

## Load a tape

Loading takes two parts: the Spectrum ROM must wait for the tape, and the player must play it. To load a tape:

1. Start the CPU so the Spectrum shows its start-up screen or menu.
2. In **Audio Tape Player**, click the folder icon and browse to the folder with your tape files.
3. Select a TAP or TZX file and click **Load**. The state changes to `STOPPED`.
4. Start the ROM's loader. In 48K BASIC, type `LOAD ""` by pressing <kbd>J</kbd>, <kbd>Ctrl</kbd>+<kbd>P</kbd>
   twice, and <kbd>Enter</kbd>. On the 128K and +2, choose **Tape Loader**. On the +2A, +2B, and +3, choose
   **Loader**. If the software names its own loading command, use that instead.
5. Click **Play**.

The state changes to `PLAYING`, the border shows loading stripes, and the loading sounds play through the beeper.
The tape stops by itself after the last block.

{: .note }
Resetting the computer stops and ejects the tape. Load it again after a reset.

[Loading software from tape]({{ site.baseurl }}/zxspectrum/software#loading-software-from-tape) has
troubleshooting tips.

## Read the event log

The log on the right lists what the player sends to the Spectrum. Use it to see where a loader stalls or which TZX
blocks a tape contains. It has four columns:

|---
| Column | Description
|-|-
| T-state | The CPU T-state when the event occurred
| Length | Pulse length in T-states (0 for events that are not pulses)
| Event | Event type, from the table below
| Details | Extra information, such as a file name or a byte value
|---

|---
| Event | Description
|-|-
| `PAUSE` | Pause/silence between blocks or initial pause before tape data begins
| `PILOT` | Leader tone pulse — a series of identical pulses used for synchronization. Header blocks use 8063 pilot pulses, data blocks use 3223. Also used for turbo speed blocks with custom timing.
| `SYNC1` | First sync pulse (667 T-states for standard speed) marking the transition from leader tone to data
| `SYNC2` | Second sync pulse (735 T-states for standard speed)
| `SYNC3` | End-of-block sync pulse (954 T-states)
| `FLAG` | Block flag byte — `0x00` for header blocks, `0xFF` for data blocks
| `PROGRAM` | Header describes a BASIC program (with filename, auto-start line, and program length)
| `NUMBER ARRAY` | Header describes a number array variable
| `STRING ARRAY` | Header describes a string array variable
| `MEMORY BLOCK` | Header describes a code/memory block (with filename and start address)
| `DATA` | Raw data bytes being transmitted (standard speed)
| `CHECKSUM` | Block checksum byte
| `TURBO DATA` | Data bytes from a turbo speed data block (TZX block `0x11`)
| `PURE TONE` | Pure tone — a sequence of equal-length pulses (TZX block `0x12`)
| `PULSE SEQ` | Pulse sequence — a series of pulses with varying lengths (TZX block `0x13`)
| `PURE DATA` | Pure data block — data without pilot tone or sync pulses (TZX block `0x14`)
| `DIRECT REC` | Direct recording — raw sample data (TZX block `0x15`)
| `CSW REC` | CSW recording block (TZX block `0x18`, not yet fully supported)
| `GEN DATA` | Generalized data block (TZX block `0x19`, not yet fully supported)
| `STOP TAPE` | Stop the tape and wait for user to resume (pause duration = 0)
| `GROUP` | Group start marker with group name (TZX block `0x21`)
| `GROUP END` | Group end marker (TZX block `0x22`)
| `STOP 48K` | Stop the tape if in 48K mode (TZX block `0x2A`)
| `SIGNAL` | Set signal level (TZX block `0x2B`)
| `TEXT` | Text description embedded in the tape file (TZX block `0x30`)
| `MESSAGE` | Message block with display time (TZX block `0x31`)
| `ARCHIVE` | Archive information — title, author, publisher, etc. (TZX block `0x32`)
| `HARDWARE` | Hardware type information (TZX block `0x33`)
| `CUSTOM` | Custom info block (TZX block `0x35`)
| `GLUE` | Glue block — used to merge multiple TZX files (TZX block `0x5A`)
|---

## Automate tape loading

The **Events** tab stores a sequence of tape actions, for example: load a tape, wait 3 seconds, and play it. The
sequence is saved in the plugin settings, so it persists across sessions.

![Audio Tape Player Events tab and timeline controls]({{ site.baseurl }}/assets/zxspectrum/tape-events.png){: style="max-width: 800px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Timeline**. Select an event to inspect or move. |
| <span class="circle">2</span> | **Event type**. Choose the kind of event to add. |
| <span class="circle">3</span> | **Add event** (**+**). Add an event at the end of the timeline. |
| <span class="circle">4</span> | **Remove event** (**-**). Delete the selected event, or the last event if none is selected. |
| <span class="circle">5</span> | **Move up** (**↑**). Move the selected event earlier. |
| <span class="circle">6</span> | **Move down** (**↓**). Move the selected event later. |
| <span class="circle">7</span> | **Play**. Run the sequence. |
| <span class="circle">8</span> | **Stop**. Cancel the running sequence. |
| <span class="circle">9</span> | **Reset**. Stop the sequence and return to the first event. |

To build and run a sequence:

1. Select a tape in the file list.
2. Choose **Load tape** in the event type list and click **+**. The event stores the selected file.
3. Add the other events in order, for example **Delay** and **Play tape**.
4. Start the ROM's loader on the Spectrum, then click **Play** in the **Events** tab.

The sequence runs the events in order. Each event type has a text form, used in the `automationEvents`
setting:

|---
| Event | Text form | Effect
|-|-|-
| Load tape | `LOAD_TAPE:/path/to/file.tap` | Loads a tape file.
| Play tape | `PLAY:` | Starts playback and waits until the tape ends.
| Stop tape | `STOP:` | Stops playback. The tape stays loaded.
| Reset tape | `RESET:` | Stops playback and unloads the tape.
| Unload tape | `UNLOAD:` | Stops playback and unloads the tape.
| Delay | `DELAY:5` | Waits for the given number of seconds.
|---

The `automation` command runs the saved sequence in windowed and headless runs. See
[Play tapes from a script]({{ site.baseurl }}/zxspectrum/automation#play-tapes-from-a-script).

## Tape format reference

This section covers the file formats the player reads, the pulse timings of the standard Spectrum loader, and the
TZX blocks the player supports.

### Supported formats

|---
| Format | Description
|-|-
| `.tap` | A sequence of standard-speed blocks, each preceded by a 2-byte length. Most Spectrum software is available as TAP.
| `.tzx` | A format that describes any tape encoding, including turbo loaders, pure tones, and direct recordings. See [Supported TZX blocks](#supported-tzx-blocks).
|---

### Tape signal encoding

The player reproduces the standard ROM encoding. Each block is a series of square-wave pulses, measured in CPU
T-states:

|---
| Signal component | Pulse length (T-states) | Notes
|-|-|-
| Leader (pilot) tone | 2168 | 8063 pulses for a header, 3223 for a data block
| Sync pulse 1 | 667 | Marks the start of data
| Sync pulse 2 | 735 | Follows sync 1
| Data bit 0 | 855 | Two pulses per bit
| Data bit 1 | 1710 | Two pulses per bit
| End-of-block sync | 954 | Marks the end of the block
| Pause between blocks | About 2 seconds | Silence
|---

A standard block contains, in order:

1. **Leader tone.** Identical pulses that let the loader synchronise.
2. **Sync pulses.** Two short pulses that mark the start of data.
3. **Flag byte.** `0x00` for a header block, `0xFF` for a data block.
4. **Data.** The block content, sent most significant bit first.
5. **Checksum.** The XOR of the flag byte and all data bytes.

### Supported TZX blocks

|---
| Block ID | Name | Status
|-|-|-
| `0x10` | Standard Speed Data Block | ✅ Fully supported
| `0x11` | Turbo Speed Data Block | ✅ Fully supported
| `0x12` | Pure Tone | ✅ Fully supported
| `0x13` | Pulse Sequence | ✅ Fully supported
| `0x14` | Pure Data Block | ✅ Fully supported
| `0x15` | Direct Recording | ✅ Fully supported
| `0x18` | CSW Recording | ⚠️ Parsed but not yet fully decoded
| `0x19` | Generalized Data Block | ⚠️ Parsed but not yet fully decoded
| `0x20` | Pause / Stop the Tape | ✅ Fully supported
| `0x21` | Group Start | ✅ Fully supported
| `0x22` | Group End | ✅ Fully supported
| `0x23` | Jump to Block | ✅ Fully supported
| `0x24` | Loop Start | ✅ Fully supported
| `0x25` | Loop End | ✅ Fully supported
| `0x26` | Call Sequence | ✅ Fully supported
| `0x27` | Return from Sequence | ✅ Fully supported
| `0x28` | Select Block | ❌ Not supported (skipped with warning)
| `0x2A` | Stop the Tape if in 48K Mode | ✅ Fully supported
| `0x2B` | Set Signal Level | ✅ Fully supported
| `0x30` | Text Description | ✅ Fully supported
| `0x31` | Message Block | ✅ Fully supported
| `0x32` | Archive Info | ✅ Fully supported
| `0x33` | Hardware Type | ✅ Fully supported
| `0x35` | Custom Info Block | ✅ Fully supported
| `0x5A` | Glue Block | ✅ Fully supported
|---

{: .note }
Select Block (`0x28`) asks the user to choose a path through the tape, so the player skips it. The player reads CSW
Recording (`0x18`) and Generalized Data Block (`0x19`) and logs them, but doesn't play their audio yet.

## Configuration

The settings dialog chooses whether the player window opens with the computer. To open it, select **Tape Player** in
**Peripheral devices** and click **Show settings**.

![Audio Tape Player Settings with Show GUI at startup and Save]({{ site.baseurl }}/assets/zxspectrum/tape-settings.png){: style="max-width: 170px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Show GUI at startup**. Open Audio Tape Player when the virtual computer opens. |
| <span class="circle">2</span> | **Save**. Store the setting. |

<span id="configuration-file"></span>

The computer config file stores these keys in the `audiotape-player` settings:

|---
| Key | Type | Default | Description
|-|-|-|-
| `showGuiAtStartup` | Boolean | `false` | Open the player window when the virtual computer opens.
| `inputFileName` | String | (empty) | One TAP or TZX file to load and play when automation starts. Set either this key or `automationEvents`.
| `automationEvents` | Array of strings | (empty) | The saved **Events** sequence, one `TYPE:parameter` string per event.
|---
