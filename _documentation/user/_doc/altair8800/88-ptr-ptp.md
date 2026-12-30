---
layout: default
title: Device "88-ptr-ptp"
nav_order: 12
parent: MITS Altair8800
permalink: /altair8800/88-ptr-ptp
---

{% include analytics.html category="Altair8800" %}

# Paper tape reader and punch

Real Altair 8800 computers used punched paper tape to load software such as Altair BASIC and to save programs.
A device such as the Teletype ASR-33 made a tape by punching a row of holes for each byte sent to it.
Each row had eight positions for data holes and a smaller feed hole used to advance the tape. A reader turned
the pattern of holes back into bytes. See the [MITS BASIC manual][mits-basic]{:target="_blank"} and the
[ASR-33 tape diagram][asr33-tape]{:target="_blank"}.

<figure style="max-width: 13rem; margin: 1rem 0;">
  <img src="{{ site.baseurl }}/assets/altair8800/88-ptr-ptp-teletype-asr33.jpg" width="500" height="667"
       style="width: 100%; height: auto;" alt="Teletype ASR-33 with pink paper tape threaded through the reader and punch">
  <figcaption class="fs-2">Teletype ASR-33. Photo by
    <a href="https://commons.wikimedia.org/wiki/File:Teletype_33_ASR.jpg">TedColes</a>,
    <a href="https://creativecommons.org/licenses/by-sa/4.0/" rel="license">CC BY-SA 4.0</a>.
  </figcaption>
</figure>

The `88-ptr-ptp` plugin uses files in place of paper. The **reader** gives the bytes of a file to the Altair program one
by one, and the **punch** saves the bytes that the program sends. This page shows how to load and make tapes, how to
program the device, and how to configure it.

## Original manuals

- [MITS Altair 8800 Operator’s Manual](https://vtda.org/docs/computing/MITS/MITS_Altari8800OperatorsManual_1975.pdf){:target="_blank"}
- [Altair 8800 assembly, theory of operation, and schematics](https://archive.retro.co.za/mirrors/ccc/www.classiccmp.org/dunfield/altair/altair6.htm){:target="_blank"}
- [MITS hardware, disk, BASIC, DOS, and CP/M manuals](https://altairclone.com/altair_manuals.htm){:target="_blank"}
- [SIMH simulator source and hardware references](https://github.com/simh/simh){:target="_blank"}

<span id="feed-a-file-to-the-reader"></span>

## Paper tape reader and punch Window

In **Emulator → Peripheral devices**, select **Altair PTR/PTP** and choose **Show device...**. The left side lists the
tapes in a directory. The right side controls the reader and the punch.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 700px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-ptr-ptp-gui.png" alt="Paper tape window with a list of tapes, the reader with a loaded tape and the punch with an empty tape">
  <span class="circle" style="left: 21.74%; top: 13.38%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 17.74%; top: 32.73%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 39.45%; top: 89.55%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 65.17%; top: 14.59%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 64.88%; top: 22.73%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 60.88%; top: 48.18%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 66.1%; top: 56.06%;" aria-hidden="true">7</span>
  <span class="circle" style="left: 96.95%; top: 13.98%;" aria-hidden="true">8</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Tape directory**. Choose **Browse...** to list another directory. emuStudio remembers it. |
| <span class="circle">2</span> | **Available tapes**. Select a tape, or double-click it to put it in the reader. |
| <span class="circle">3</span> | **Load to reader and Refresh**. Put the selected tape in the reader, or read the directory again. |
| <span class="circle">4</span> | **Reader toolbar**. Load a tape from any directory, rewind the tape, or eject it. |
| <span class="circle">5</span> | **Tape in the reader**. Read the file name and how many bytes the program has read. |
| <span class="circle">6</span> | **Punch toolbar**. Put a new tape in the punch, or eject it. |
| <span class="circle">7</span> | **Tape in the punch**. Read the file name and how many bytes the program has punched. |
| <span class="circle">8</span> | **Always on top**. Keep the window above the other windows. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **Altair PTR/PTP** in
**Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window.

<figure class="guide-screenshot" style="--screenshot-width: 723px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-ptr-ptp-terminal.png" alt="Paper tape window in the terminal version with a list of tapes, the reader with a loaded tape, and the punch with an empty tape">
  <span class="circle" style="left: 31%; top: 19.6%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 18.6%; top: 39%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 37.5%; top: 68.3%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 92.3%; top: 19.6%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 71.2%; top: 27%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 79.9%; top: 57.3%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 82.4%; top: 62.8%;" aria-hidden="true">7</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Tape directory**. Choose **Browse...** to list another directory. emuStudio remembers it. |
| <span class="circle">2</span> | **Available tapes**. Select a tape with the arrow keys, or press <kbd>Enter</kbd> to put it in the reader. |
| <span class="circle">3</span> | **Load to reader and Refresh**. Put the selected tape in the reader, or read the directory again. |
| <span class="circle">4</span> | **Reader buttons**. Load a tape from any directory, rewind the tape, or eject it. |
| <span class="circle">5</span> | **Tape in the reader**. Read the file name and how many bytes the program has read. |
| <span class="circle">6</span> | **Punch buttons**. Put a new tape in the punch, or eject it. |
| <span class="circle">7</span> | **Tape in the punch**. Read the file name and how many bytes the program has punched. |

</div>
</div>

### Load a tape

Load the tape before you start the program that reads it.

1. Choose **Browse...** and open the directory with your tapes.
2. Select the tape and choose **Load to reader**. The reader shows the file name and `0` bytes read.
3. Run the Altair program. The progress bar advances as the program reads, and it is full at the end of the tape.

To read the tape again, choose **Rewind** in the reader toolbar. A reset of the computer rewinds the tape too. If you
change the file, load it again, because the reader keeps the content from the time when you loaded it.

### Punch a tape {#capture-a-file-with-the-punch}

Put an empty tape in the punch before you run the program that writes to it. Without a tape, the bytes are lost.

{: .warning}
If you select an existing file, the punch erases its content immediately. Use a new file name for each tape.

1. Choose **New tape...** (the plus icon) in the punch toolbar and enter a file name.
2. Run the Altair program. **Size** grows as the program punches bytes.
3. When the program finishes, choose **Eject** in the punch toolbar. The file is complete and appears in the list of
   available tapes.

A reset of the computer does not affect the punch. The program continues on the same tape.

{: .note}
A tape cannot be in the reader and in the punch at the same time. Eject it from the punch before you read it.

## Make a tape file

A tape is a plain file. The reader passes its content to the program byte for byte, so the right content depends on the
program that reads it. The window lists files with the extensions `.pt`, `.ptp`, `.tap`, `.hex`, `.bin`, `.bas`, and
`.txt`.

| What the program expects | How to make the tape file |
|---|---|
| Plain text | Save the text as `.pt` using the character encoding and line endings the program expects. |
| Binary bytes | Use a hex editor to write the bytes to a `.bin` or `.pt` file, or [punch a tape](#capture-a-file-with-the-punch) from an Altair program. |
| Intel HEX records | Assemble your source with [as-8080]({{ site.baseurl }}/altair8800/as-8080) or [as-z80]({{ site.baseurl }}/altair8800/as-z80) and load the resulting `.hex` file. The Altair needs a loader that understands the text records. |

For a quick plain-text tape on Linux or macOS, run `printf 'HELLO\r\n' > hello.pt`.
The file contains `HELLO` followed by a carriage return and a line feed. Try it with the
[program below](#program-the-cpu-ports).

If a dump of an original tape has another extension, rename it to `.pt` so that the window lists it. Some original tapes
start with leader bytes or have a special record format. Use the loader made for that tape. See [MITS BASIC tape requirements]({{ site.baseurl }}/altair8800/software#run-mits-basic-tape).

## Program the CPU ports

The reader and the punch share two CPU ports, one for the status and one for data. The layout is the same as in the SIMH
AltairZ80 emulator, so its software works without changes.

| Port (default address) | Read with `IN` | Write with `OUT` |
|:--|:--|:--|
| Status (`12h`) | Bit 0 is 1 when a tape is in the reader and its end was not reached. Bit 1 is always 1. | Write `03h` to clear the end-of-tape state. The tape does not move. |
| Data (`13h`) | Read the next byte from the reader. | Punch one byte. If the punch is empty, the byte is lost. |

The reader reports the end of the tape in the CP/M way:

1. After the program reads the last byte, status bit 0 is still 1.
2. The next read returns `1Ah`, the CP/M end-of-file character, and clears bit 0.
3. All following reads return `00h`, the same as an empty reader.

This program prints the tape to the terminal and stops at the end:

```asm
next:
in 13h         ; read a byte from the tape
cpi 1Ah        ; end of the tape?
jz done
out 11h        ; print it
jmp next
done: hlt
```

A CP/M program can also change the tapes by itself, through the [`simh-pseudo`]({{ site.baseurl }}/altair8800/simh-pseudo)
device. The bundled Z80 computer contains it. In a custom computer, connect `simh-pseudo` to the reader and punch, the CPU,
and the memory.
See [SIMH paper tape commands]({{ site.baseurl }}/altair8800/simh-pseudo#paper-tape-commands-3-5-16-17)
for the attach, detach, and rewind operations. The [Original software guide]({{ site.baseurl }}/altair8800/software)
explains how CP/M programs use them to transfer files.

## Configuration

<span id="settings"></span>

To change the CPU ports, choose **Emulation → Settings...** and select **Altair PTR/PTP**. The changes take effect when
you open the computer next time.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 680px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-ptr-ptp-settings.png" alt="Settings dialog with Altair PTR/PTP selected, showing the tapes, the tape directory and CPU ports">
  <span class="circle" style="left: 21.64%; top: 48.32%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 48.19%; top: 19.72%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 47.89%; top: 29.98%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 49.44%; top: 40.24%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 52.45%; top: 54.24%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 51.57%; top: 59.57%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 88.78%; top: 95.86%;" aria-hidden="true">7</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **Altair PTR/PTP** under **Devices**. |
| <span class="circle">2</span> | **Tape in the reader**. Choose the tape for [automation](#use-tapes-in-automation). |
| <span class="circle">3</span> | **Tape in the punch**. Choose the file that automation creates. |
| <span class="circle">4</span> | **Directory with tapes**. Choose the directory that the device window lists. |
| <span class="circle">5</span> | **CPU port of the status**. Enter the port number, for example `0x12`. |
| <span class="circle">6</span> | **CPU port of the data**. Enter the port number. |
| <span class="circle">7</span> | **Save**. Save the settings to the computer configuration file. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#change-settings-in-a-terminal), choose
**Settings** on the main screen and select **Altair PTR/PTP** in the list.

<figure class="guide-screenshot" style="--screenshot-width: 831px">
  <img src="{{ site.baseurl }}/assets/altair8800/88-ptr-ptp-settings-terminal.png" alt="Settings dialog in the terminal version with Altair PTR/PTP selected and its settings on the right side">
  <span class="circle" style="left: 18.43%; top: 50%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 25.09%; top: 25.4%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 25.09%; top: 36.58%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 25.09%; top: 47.32%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 26.17%; top: 63.42%;" aria-hidden="true">5</span>
  <span class="circle" style="left: 29.42%; top: 74.15%;" aria-hidden="true">6</span>
  <span class="circle" style="left: 80.32%; top: 87.57%;" aria-hidden="true">7</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **Altair PTR/PTP** under **Devices**. |
| <span class="circle">2</span> | **Tape in the reader**. Choose the tape for [automation](#use-tapes-in-automation). |
| <span class="circle">3</span> | **Tape in the punch**. Choose the file that automation creates. |
| <span class="circle">4</span> | **Directory with tapes**. Choose the directory that the device window lists. |
| <span class="circle">5</span> | **CPU port of the status**. Enter the port number, for example `0x12`. |
| <span class="circle">6</span> | **CPU port of the data**. Enter the port number. |
| <span class="circle">7</span> | **Save**. Save the settings to the computer configuration file. |

</div>
</div>

Keep the default ports for software that uses the SIMH layout.

### Configuration file

The same settings are in the `settings` table of the device in the computer configuration file.

|---
|Name | Type | Default value | Valid values | Description
|-|:-----|-|-|-
|`status_port` | `integer` | `0x12` | 0–255 | CPU port of the status
|`data_port` | `integer` | `0x13` | 0–255, other than the status port | CPU port of the data
|`input_file` | `string` | (empty) | Path to a file | Tape in the reader. Automation only.
|`output_file` | `string` | (empty) | Path to a file | Tape in the punch. Automation only. An existing file is overwritten.
|`tape_directory` | `string` | (empty) | Path to a directory | Directory that the device window lists. A relative path starts in the `media` directory of emuStudio.
|---

### Use tapes in automation

In automation there is no window, so set the tapes in the `input_file` and `output_file` settings. A relative path starts
in the directory where you run emuStudio. To set them for one run only, use
[`--set`]({{ site.baseurl }}/application/automation#override-plugin-settings):

```
./emuStudio -cf config/MITSAltair8800.toml -i tape.asm automation --no-gui \
  --set 'device:88-ptr-ptp.input_file="hello.pt"' --set 'device:88-ptr-ptp.output_file="output.pt"'
```

[mits-basic]: https://deramp.com/downloads/altair/software/manuals/BASIC%20Manual%2077%20%284.0%29.pdf#page=106
[asr33-tape]: https://www.bitsavers.org/pdf/dec/pdp12/DEC-12-SRZC-D_PDP-12_System_Reference_Manual_Dec72.pdf#page=161
