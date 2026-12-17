---
layout: default
title: Original software
nav_order: 1
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/software
---

{% include analytics.html category="IBMPCXT" %}

# Original software for IBM PC/XT (5160)

Boot DOS, run programs from diskette images, or assemble an 8086 example in the editor. Select a category and a
program to see it running in emuStudio, then follow its setup from a freshly opened IBM PC/XT (5160) preset. The
recipes use files from these sources:

- [PCjs IBM PC and XT software archive](https://www.pcjs.org/software/pcx86/){:target="_blank"}: DOS, Lotus 1-2-3, and other diskettes
- [GLaBIOS releases](https://github.com/640-KB/GLaBIOS/releases){:target="_blank"}: an open-source system BIOS
- [Borland Turbo Pascal 3.02 archive](https://altd.embarcadero.com/download/museum/tp302.zip){:target="_blank"}
- [Digits repository](https://github.com/ccharon/digits){:target="_blank"}: a small DOS game

<div data-software-guide data-software-permalinks markdown="1">
  <div class="software-picker">
    <label for="software-category">Select category</label>
    <select id="software-category">
      <option value="">Select category</option>
    </select>
    <label for="software-entry">Select software</label>
    <select id="software-entry">
      <option value="">Select software</option>
    </select>
  </div>

<article id="run-pc-dos" data-category="Operating systems" data-software="PC DOS 2.00" markdown="1">

<span id="boot-pc-dos-from-floppy"></span>
<span id="start-the-computer"></span>

## How to run PC DOS 2.00 in IBM PC/XT (5160)

IBM released PC DOS 2.00 with the PC/XT in March 1983. Its directories let you keep programs and documents in separate folders on the 10 MB fixed disk, and `CONFIG.SYS` loads device drivers at startup. The system diskette includes EDLIN for editing text and FDISK and FORMAT for preparing disks. [IBM’s March 1983 product notes](https://bitsavers.computerhistory.org/pdf/ibm/serviceForConsultants/Service_For_Consultants_198303.pdf#page=190){:target="_blank"}

![PC DOS 2.00 reports its version and lists COMMAND.COM]({{ site.baseurl }}/assets/ibmpcxt/software/pc-dos.png){: width="640" loading="lazy" }

The system BIOS starts DOS from the diskette in drive A, just as on a physical PC/XT. emuStudio reads the diskette contents from an image file.

1. Download [GLaBIOS 0.4.2 for the XT 5160 (8088)](https://github.com/640-KB/GLaBIOS/releases/download/v0.4.2/GLABIOS_0.4.2_8X.ROM){:target="_blank"}.
1. Obtain the [PC DOS 2.00 system diskette](https://diskettes.pcjs.org/pcx86/sys/dos/ibm/2.00/PCDOS200-DISK1.json){:target="_blank"} as a 180 KiB [raw image](#get-the-bios-and-system-diskette).
1. Open **IBM PC/XT (5160)** and select **Emulator**.
1. Under **Peripheral devices**, select **PC/XT Board** and click **Show settings...**. In **IBM PC/XT motherboard settings**, click **Browse…** next to **BIOS ROM**, select the BIOS file, and click **Save**.
1. Select **PC Floppy** and click **Show settings...**. In **PC Floppy settings**, select **A:**, set **Disk size** to **180 KiB**, and click **Browse…** next to **Image** to select the system diskette. Leave **Write-protect image** selected and click **Save**.
1. Double-click **PC Display** to open the monitor. Click **Reset**, then **Run**, and click inside the monitor to give it keyboard focus.
1. At the date and time prompts, press **Enter** to accept the values shown.
1. At `A>`, enter `VER`. DOS reports version 2.00. Enter `DIR COMMAND.COM` to list the command interpreter.

</article>

{% for category in site.data.ibmpcxt-software.categories %}
{% for program in category.programs %}
{% include ibmpcxt-software/recipe.html program=program category=category.name %}
{% endfor %}
{% endfor %}

</div>

<script src="{{ site.baseurl }}/assets/software-picker.js" defer></script>

<details markdown="1">
<summary>Prepare BIOS and disk images</summary>

<span id="choose-a-bios"></span>

## Get the BIOS and system diskette

1. Download the [GLaBIOS ROM for an 8088-based XT 5160](#run-glabios) or use a [ROM dump from an original IBM PC/XT](#run-ibm-xt-bios). The motherboard accepts raw BIOS files of 8, 16, 32, 40, or 64 KiB.
1. To skip the **BIOS ROM** setting, name the file `xt-bios.bin` and place it in the directory where you start emuStudio. The preset loads that file by default.
1. Use legally obtained diskette images. Extract compressed downloads and convert any PCjs JSON disk to a raw IMG file with [PCjs DiskImage](https://www.pcjs.org/tools/diskimage/){:target="_blank"}. In a PCjs checkout, for example, run `node tools/diskimage/diskimage.js /path/to/PCDOS200-DISK1.json pcdos200.img`.
1. Match the file length to a [supported floppy size]({{ site.baseurl }}/ibmpcxt/pc-floppy#supported-disk-sizes). A 180 KiB diskette is 184,320 bytes and a 360 KiB diskette is 368,640 bytes.

### Mount a software diskette

1. Boot DOS from **A:** or from your fixed disk.
1. Select **PC Floppy** and click **Show settings...**. Select **B:**, set **Disk size**, and click **Browse…** to select the image. Keep **Write-protect image** selected unless the program needs to write to the diskette.
1. Click **Save** and click inside the monitor. Enter `B:` and `DIR` to check the diskette, then start the program.
1. To boot from a software diskette, mount it in **A:** and click **Reset**, then **Run**.

### Put loose files on a transfer diskette

1. Use Python 3 and [GNU Mtools](https://www.gnu.org/software/mtools/){:target="_blank"} on the host. Create a 360 KiB FAT12 diskette using a new filename.

   ```bash
   python3 -c "open('transfer.img', 'xb').truncate(368640)"
   mformat -i transfer.img -f 360 ::
   ```

1. Copy the program and its data files onto the image with `mcopy`. Retain the archive’s directory structure and use DOS filenames of up to eight characters plus a three-character extension.
1. Run `mdir -i transfer.img ::/` to check the files, then [mount the diskette in B:](#mount-a-software-diskette). Unmount it before editing it again on the host.

### Put loose files on a fixed disk image

1. [Prepare a fixed disk](#run-pc-dos-fixed), then exit emuStudio to release the image.
1. On Linux, run `fdisk -l xt-fixed.img`. Multiply the partition’s **Start** sector by 512 to get the byte offset. Replace `512` in the commands below with your offset.
1. Use [GNU Mtools](https://www.gnu.org/software/mtools/){:target="_blank"} to make a DOS directory and copy the program into it. These commands use Digits as an example.

   ```bash
   mmd -i xt-fixed.img@@512 ::/DIGITS
   mcopy -i xt-fixed.img@@512 DIGITS.EXE ::/DIGITS/
   mdir -i xt-fixed.img@@512 ::/DIGITS/
   ```

1. Boot from the fixed disk. At `E>`, enter `CD \DIGITS` and then `DIGITS`.
1. To copy from a transfer diskette in DOS, mount it in **B:** and use `MD E:\DIGITS` and `COPY B:\DIGITS.EXE E:\DIGITS\DIGITS.EXE`.

</details>

<details markdown="1">
<summary>Find the bundled examples</summary>

## Run a bundled assembly example

- [Snake](#run-snake)
- [Calculator](#run-calculator)
- [Reverse Text](#run-reverse-text)
- [Max Character Count](#run-max-char-count)

[PC/XT automation and scripted keystrokes]({{ site.baseurl }}/ibmpcxt/automation#run-a-bundled-assembly-example) ·
[8086 assembler reference]({{ site.baseurl }}/ibmpcxt/as-8086)

</details>

<details markdown="1">
<summary>Troubleshooting</summary>

## Troubleshoot common problems

| Symptom | What to check |
|:--------|:--------------|
| The monitor stays blank after **Run**. | Check **BIOS ROM** in the **PC/XT Board** settings, then click **Reset** and **Run**. Give the original IBM BIOS about a minute for a cold-start memory check. |
| **Save** rejects the system ROM. | Use a raw BIOS file of 8, 16, 32, 40, or 64 KiB. |
| **Save** reports the expected image length. | Choose the matching [floppy size]({{ site.baseurl }}/ibmpcxt/pc-floppy#supported-disk-sizes) or [fixed-disk size]({{ site.baseurl }}/ibmpcxt/pc-disk#supported-disk-sizes). |
| The BIOS runs but DOS does not start. | Mount a bootable system diskette in **A:**. |
| Typing does nothing. | [Click inside the monitor]({{ site.baseurl }}/ibmpcxt/pc-video#open-the-monitor-and-use-the-keyboard). |
| The date returns to 1 January 1980. | The XT has no battery-backed clock. Enter the date and time at startup if you need accurate timestamps. |
| Fixed-disk utilities cannot see the disk. | Check **Option ROM** and **Disk size** in the **PC Hard Disk** settings, then exit emuStudio and open the computer again. |
| Accessing `C:` gives a sector error on PC DOS 2.00. | Use `E:` for the first fixed disk. The preset reserves **A:** through **D:** for diskettes. |
| **Reset** starts the program you loaded with **Load to memory**. | Exit emuStudio and open the computer again to return to BIOS startup. |

</details>
