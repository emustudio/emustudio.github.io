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

The `88-ptr-ptp` plugin uses files in place of paper. The **Reader** gives the Altair program the file’s bytes
in order. The **Punch** saves the bytes the program sends to it.

To open the window, go to **Emulator → Peripheral devices**, select **Altair PTR/PTP**, and choose **Show device…**.

## Original manuals

- [MITS Altair 8800 Operator’s Manual](https://vtda.org/docs/computing/MITS/MITS_Altari8800OperatorsManual_1975.pdf)
- [Altair 8800 assembly, theory of operation, and schematics](https://archive.retro.co.za/mirrors/ccc/www.classiccmp.org/dunfield/altair/altair6.htm)
- [MITS hardware, disk, BASIC, DOS, and CP/M manuals](https://altairclone.com/altair_manuals.htm)
- [SIMH simulator source and hardware references](https://github.com/simh/simh)

<span id="feed-a-file-to-the-reader"></span>

## Paper tape reader and punch Window

Load the tape before starting the guest program that reads it. The reader tracks how many bytes the guest has consumed.

![Reader tab with numbered file selection, status, and tape controls]({{ site.baseurl }}/assets/altair8800/88-ptr-ptp-gui-reader.png?v=9a7c07db)

{: .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Directory**. Shows the folder currently listed. |
| <span class="circle">2</span> | **Select directory**. Browse to the folder containing the tape file. |
| <span class="circle">3</span> | **Available tapes**. Lists readable `.pt`, `.bin`, and `.hex` files in that folder. |
| <span class="circle">4</span> | **Refresh**. Reread the folder after adding or renaming a file. |
| <span class="circle">5</span> | **Load**. Attach the selected file and start at its first byte. |
| <span class="circle">6</span> | **Reader status**. Shows the attached file and its state. The progress bar below counts bytes read. |
| <span class="circle">7</span> | **Rewind**. Return to the start of the attached tape. |
| <span class="circle">8</span> | **Eject**. Detach the tape. |

1. On **Reader**, choose **Select directory** and open the folder that contains your file.
2. Select the file and choose **Load**. For a nonempty tape, the reader shows **Ready** and starts at zero bytes read.
3. Run the guest program. The byte count advances as it reads. The reader shows **Read complete** when the program has
   consumed the last file byte.

To read the same tape again, choose **Rewind** or reset the virtual computer. Choose **Load** again to pick up changes
to the host file, since rewinding reuses the bytes already loaded. To remove a tape, choose **Eject**.

## Make a tape file

The reader lists `.pt`, `.bin`, and `.hex` files and passes their contents through byte for byte. Choose the file
contents based on what the Altair program or loader expects.

| What the program expects | How to make the tape file |
|---|---|
| Plain text | Save the text as `.pt` using the character encoding and line endings the program expects. |
| Binary bytes | Use a hex editor to write the bytes to a `.bin` or `.pt` file, or use the [Punch tab](#capture-a-file-with-the-punch) to capture output from an Altair program. |
| Intel HEX records | Assemble your source with [as-8080]({{ site.baseurl }}/altair8800/as-8080) or [as-z80]({{ site.baseurl }}/altair8800/as-z80) and load the resulting `.hex` file. The loader inside the Altair reads the text records and uses their addresses and checksums. |

For a quick plain-text tape on Linux or macOS, run `printf 'HELLO\r\n' > hello.pt`.
This writes `HELLO` followed by a carriage return and line feed. Load `hello.pt` in the **Reader** tab and run
an Altair program that reads text from the tape device.

If you have a raw dump of an original tape with a different filename extension, give a copy the `.pt` extension
so it appears in the reader. Some original tapes include leader bytes or a program-specific record format.
Use the loader specified for that tape. See [software requiring other hardware]({{ site.baseurl }}/altair8800/software#software-requiring-other-hardware)
for the requirements of archived Altair BASIC tapes.

## Capture a file with the punch

Choose the output file before running the guest program. The punch writes each byte to that file as it arrives.

{: .warning}
Choosing an existing file in **Save tape** erases its contents immediately. Use a new filename for each capture.

![Punch tab with numbered output status and file controls]({{ site.baseurl }}/assets/altair8800/88-ptr-ptp-gui-punch.png?v=4dfadfe6)

{: .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Punch status**. Shows the output path and whether the punch is ready. |
| <span class="circle">2</span> | **Save tape**. Create the output file or replace its existing contents. |
| <span class="circle">3</span> | **Close output**. Close the file and stop capturing bytes. |

1. Switch to **Punch**, choose **Save tape**, and select the output path. Check that the punch shows **Ready**.
2. Run the guest program that writes to the punch.
3. When the program finishes, choose **Close output**. The punch shows **No output tape**, and the captured file is
   available at the path you chose.

Resetting the virtual computer rewinds the reader and leaves the punch file open. Close the output before starting a
new capture if you want each run in its own file.

## Program the CPU ports

The reader and punch share the configured status and data ports. On a custom Altair, connect `88-ptr-ptp` to the CPU.

| Port (default address) | Read with `IN` | Write with `OUT` |
|:--|:--|:--|
| Status (`12h`) | Bit 0 indicates an attached reader whose end-of-tape state is clear. Bit 1 is always set. | Write `03h` to clear the reader's end-of-tape state while keeping its current position. |
| Data (`13h`) | Read the next reader byte. | Write one byte to the attached punch file. With no output file attached, the byte is discarded. |

After the guest consumes the last file byte, status bit 0 stays set until the next read from the data port. That read returns
`1Ah` and clears bit 0. Later reads return `00h`. A reader with no tape attached also returns `00h`.
If the reader is already at the end, writing `03h` to the status port makes the next data read return `1Ah` again.
Rewind or reset the virtual computer to return to the first byte.

To override the configured tape paths for one automation run, use
[`--set`]({{ site.baseurl }}/application/automation#override-plugin-settings) with
`device:88-ptr-ptp.inputFileName` and `device:88-ptr-ptp.outputFileName`.
For guest-controlled attachment, connect `simh-pseudo` to the reader and punch, CPU, and memory.
See [SIMH paper tape commands]({{ site.baseurl }}/altair8800/simh-pseudo#paper-tape-commands-3-5-16-17)
for the attach, detach, and rewind operations. The [Original software guide]({{ site.baseurl }}/altair8800/software)
explains how CP/M programs use them to transfer files.

## Configuration

<span id="settings"></span>

In **Emulator → Peripheral devices**, select **Altair PTR/PTP**. Choose **Show settings…** to set the CPU
port addresses and decide whether the device window opens at startup.

![Paper tape settings with numbered startup preference, status and data port fields, and Save button]({{ site.baseurl }}/assets/altair8800/88-ptr-ptp-settings.png?v=887438c7){: style="width: 100%; max-width: 265px; height: auto;" }

{: .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Show GUI at startup**. Open the reader and punch window when the virtual computer starts with a GUI. |
| <span class="circle">2</span> | **Status port**. Defaults to `0x12`. |
| <span class="circle">3</span> | **Data port**. Defaults to `0x13`. |
| <span class="circle">4</span> | **Save**. Save the settings for the next time you open the virtual computer. |

Use two different addresses between `0x00` and `0xFF` that are free on the CPU. Reopen the virtual computer
after saving. Use the default addresses for software that expects the SIMH port layout.

To configure the device in the computer config file, set these keys in its `[DEVICE.settings]` table.

```toml
[DEVICE.settings]
showGuiAtStartup = false
statusPort = 0x12
dataPort = 0x13
inputFileName = "input.pt"
outputFileName = "output.pt"
```

Each key is optional. The example shows the default startup preference and ports. During automation,
`inputFileName` opens an existing tape for input, and `outputFileName` creates or replaces the output file.
Use different paths for the two files. Relative paths start from the working directory where you run emuStudio.

| Setting | Default | Description |
| --- | --- | --- |
| `inputFileName` | — | Reader tape image. Type is string. |
| `outputFileName` | — | Punch tape image. Type is string. |
| `dataPort` | — | Data I/O port. Type is integer. |
| `statusPort` | — | Status I/O port. Type is integer. |
| `showGuiAtStartup` | `false` | Open the reader and punch window at startup. Type is boolean. |

[mits-basic]: https://deramp.com/downloads/altair/software/manuals/BASIC%20Manual%2077%20%284.0%29.pdf#page=106
[asr33-tape]: https://www.bitsavers.org/pdf/dec/pdp12/DEC-12-SRZC-D_PDP-12_System_Reference_Manual_Dec72.pdf#page=161
