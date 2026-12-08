---
layout: default
title: Original software
nav_order: 1
parent: IBM PC/XT (5160)
permalink: /ibmpcxt/software
---

{% include analytics.html category="IBMPCXT" %}

# Original software for IBM PC/XT (5160)

Boot DOS with a system BIOS and diskette, or compile an 8086 assembly example directly into memory. Most early DOS programs can run from a bootable or data disk image.

- [PCjs IBM PC and XT software archive](https://www.pcjs.org/software/pcx86/)
- [GLaBIOS releases](https://github.com/640-KB/GLaBIOS/releases/latest)
- [Embarcadero’s Turbo Pascal 3.02 archive](https://altd.embarcadero.com/download/museum/tp302.zip)

<div data-software-guide markdown="1">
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

## How to run PC DOS 2.00 in IBM PC/XT (5160)

IBM PC DOS 2.00 provides a command prompt and file utilities.

![PC DOS 2.00 in emuStudio]({{ site.baseurl }}/assets/ibmpcxt/pc-dos-cga.png)

The IBM or GLaBIOS system ROM boots a raw DOS diskette through drive A:, as on a physical PC/XT.

- Copy a legally obtained PC DOS 2.00 diskette image to your working directory. Use a raw image.
- Open **IBM PC/XT (5160)**. In **IBM PC/XT motherboard** settings, select an IBM XT BIOS or compatible GLaBIOS ROM and click **Save**.
- In **PC Floppy Disk** settings, select **A:**, choose the correct capacity, mount the image, and keep it write-protected.
- Open **PC Display**. Click **Reset**, then **Run**.
- Press **Enter** at both startup prompts, then type `VER` at `A>`.

</article>

<article id="run-calculator" data-category="Non-gaming software" data-software="Calculator" markdown="1">

## How to run Calculator in IBM PC/XT (5160)

The bundled 8086 example calculates with two integers from 0 to 255 and one of the four basic arithmetic operators.

![emuStudio captures the PC/XT calculator result, minus two]({{ site.baseurl }}/assets/ibmpcxt/headless-automation.png)

The assembler loads the program directly into RAM. The system BIOS provides keyboard and display services, so no DOS diskette is needed.

- Open **IBM PC/XT (5160)**. In **IBM PC/XT motherboard** settings, select a compatible system BIOS ROM and click **Save**.
- Open `examples/ibm-pc-xt/calculator.asm` in the source editor.
- Click **Save & Compile source file**.
- Open **PC Display** and click **Run**.
- Focus the display, type `5-7`, then press **Enter**. Check for `Result: -2`.

</article>

</div>

<script src="{{ site.baseurl }}/assets/software-picker.js" defer></script>

<details markdown="1">
<summary>Detailed setup, more programs, and troubleshooting</summary>

## Boot PC DOS from floppy

Gather the BIOS and system diskette, then mount the diskette in drive **A:** and start the PC/XT.

### Get the BIOS and system diskette

Supply a raw system BIOS ROM of 8, 16, 32, 40, or 64 KiB and a bootable PC DOS diskette image.

#### Choose a BIOS

Choose GLaBIOS or a ROM dump from an original IBM PC/XT.

- **GLaBIOS.** Download the ROM for an 8088-based IBM PC/XT. The open-source BIOS uses GPLv3 and finishes its
  self-test in a few seconds. [Latest GLaBIOS release](https://github.com/640-KB/GLaBIOS/releases/latest){:target="_blank"}
- **IBM BIOS dated November 8, 1982.** Use a dump from hardware you own. The original 5160 BIOS takes about a minute
  to check memory.

{: .tip }
> The preset looks for `xt-bios.bin` in the directory where you start emuStudio. Save the BIOS under that name there,
> and the motherboard loads it without further settings.

#### Check the diskette image

Use a legally obtained raw image. Extract compressed downloads before mounting. A 360 KiB image has exactly
368,640 bytes. For other capacities, see [supported floppy sizes]({{ site.baseurl }}/ibmpcxt/pc-floppy#supported-disk-sizes).

### Start the virtual computer {#start-the-computer}

1. Choose **IBM PC/XT (5160)** in the [computer chooser]({{ site.baseurl }}/application/opening-computer) and open the
   **Emulator** tab.
2. Select **IBM PC/XT motherboard** in the device list and click **Show settings...**. Enter the BIOS path under
   **System BIOS ROM** or click **Browse…** to choose it, then click **Save**. Skip this step if you saved the BIOS as
   `xt-bios.bin`.
3. Open **PC Floppy Disk** settings and choose **A:**. Match **Disk size** to your image and leave
   **Write-protect image** selected. Browse to the image and click **Save**.
4. Double-click **PC Display** to open the monitor. Click **Reset**, then **Run** on the
   [execution toolbar]({{ site.baseurl }}/application/main-window#use-the-execution-toolbar).
5. Click inside the monitor so it receives your keystrokes. DOS asks for the date and then the time. Press
   <kbd>Enter</kbd> at each prompt to keep the value shown.
6. At the `A>` prompt, type `VER` to check the DOS version. For the PC DOS 2.00 diskette, it reports
   `IBM Personal Computer DOS Version  2.00`. Use `DIR` to list the diskette's files.

{: .note }
> The PC/XT has no battery-backed clock. Each boot starts at `1-01-1980`, so enter the real date if your files need
> correct timestamps.

## Install PC DOS on a fixed disk

To boot DOS without the system diskette, prepare a fixed disk image using that diskette and an 8 KiB option ROM
dump from your IBM Xebec adapter.

PC DOS 2.00 assigns the first fixed disk **E:** in this preset because the
[four floppy drives]({{ site.baseurl }}/ibmpcxt/pc-floppy) occupy **A:** through **D:**. If your DOS assigns the
fixed disk another letter, use that letter in the commands below.

### Create an empty fixed disk image

A 10 MB image holds 20,808 sectors of 512 bytes, or 10,653,696 bytes. Both commands below require a new filename.

On Linux or macOS, use `dd`:

```bash
dd if=/dev/zero of=xt-fixed.img bs=512 count=20808 conv=excl
```

On any system with Python 3, including Windows:

```bash
python3 -c "open('xt-fixed.img', 'xb').truncate(10653696)"
```

For other capacities, see [supported fixed-disk sizes]({{ site.baseurl }}/ibmpcxt/pc-disk#supported-disk-sizes).

{: .warning }
> Use a new image or a disposable copy. `FDISK` and `FORMAT` erase data on the selected fixed disk.

### Attach the image to the Xebec adapter

1. Select **PC Hard Disk** and click **Show settings...**. On the **Connection with CPU** tab, enter the ROM path in
   **Option ROM**.
2. On the **Drive settings** tab, set **Disk size** to **10 MB** and clear **Write-protect image**. Click **Browse…**
   beside **Image** to select `xt-fixed.img`, then click **Save**.
3. Close and reopen the virtual computer. The adapter loads its option ROM only when the virtual computer opens.

### Partition and format the disk

1. Boot PC DOS from the diskette as described in [Boot PC DOS from floppy](#boot-pc-dos-from-floppy).
2. Run `FDISK`. Create a DOS partition and make it active. PC DOS 2.00 offers to use the whole disk and activate the
   partition in one step.
3. After `FDISK` finishes, click **Reset** and **Run** with the diskette still mounted. DOS boots from **A:** again.
4. Run `FORMAT E: /S` and answer its prompts. `FORMAT` prepares the partition and copies the system files to it.

### Boot from the fixed disk

1. In **PC Floppy Disk** settings, choose **A:** and click **Unmount**, then **Save**.
2. Click **Reset**, then **Run**. After the date and time prompts, DOS shows `E>`.

#### Confirm that files persist

1. At the `E>` prompt, enter `ECHO PERSISTED > E:\PERSIST.TXT`.
2. Close and reopen the virtual computer with the same fixed disk image, then boot it again.
3. Enter `TYPE E:\PERSIST.TXT`.

DOS prints `PERSISTED`, which shows that the image kept your changes.

## Find and run 8086 and 8088 DOS software

The preset's 8088 runs the same instructions as the 8086. Check a program's CPU, DOS version, memory, and display
requirements before transferring it. For CGA software, select **CGA** in
[PC Display settings]({{ site.baseurl }}/ibmpcxt/pc-video).

| Software | What it does | Where to start |
|:---------|:-------------|:---------------|
| **EDLIN and DEBUG** | Line editor and debugger | Included on the PC DOS 2.00 system diskette. Run `EDLIN` or `DEBUG`. |
| **Turbo Pascal 3.02** | Pascal compiler and editor | Extract the archive and run `TURBO.COM`. [Turbo Pascal 3.02 archive][turbo-pascal]{:target="_blank"} |
| **GW-BASIC** | BASIC interpreter | Use `GWBASIC.EXE` from a compatible DOS distribution. [Microsoft source archive][gw-basic]{:target="_blank"} |
| **Lotus 1-2-3 Release 1A** | Spreadsheet | Follow the setup instructions on the original release's media. [Release 1A disk guide][lotus-123]{:target="_blank"} |
| **Digits** | CGA sliding-number puzzle | Download `DIGITS.EXE`. The author recommends DOS 3.0 or later. [Digits project][digits]{:target="_blank"} |

Choose how to transfer the software based on what you have.

- **A diskette image.** [Mount it in emuStudio](#mount-a-software-diskette).
- **Loose DOS files or a ZIP archive.** [Make a transfer diskette](#put-loose-files-on-a-transfer-diskette) so you
  can run the program from **B:** or copy it to the fixed disk in DOS.
- **Loose files and a formatted fixed disk image.** [Copy the files straight into the image](#put-loose-files-on-a-fixed-disk-image)
  from the host.

### Mount a software diskette

Extract compressed downloads and check the raw image against the
[supported floppy sizes]({{ site.baseurl }}/ibmpcxt/pc-floppy#supported-disk-sizes).

1. Boot DOS from **A:** or from your fixed disk.
2. Pause emulation. In **PC Floppy Disk** settings, choose **B:**, match **Disk size** to the image, and browse
   to it. Keep **Write-protect image** selected unless the program needs to write to the diskette. Click **Save**,
   then resume emulation.
3. In DOS, enter `B:`, then `DIR`. Run the program or installer listed in the software's instructions.

If the software has its own bootable diskette, mount it in **A:** instead and click **Reset**, then **Run**.

### Put loose files on a transfer diskette

Use Python 3 and [GNU Mtools][mtools]{:target="_blank"} on the host to create a 360 KiB FAT12 diskette for `DIGITS.EXE`.

1. Extract the program files. Run these commands from the directory containing `DIGITS.EXE`, using a new name for
   the image.

   ```bash
   python3 -c "open('transfer.img', 'xb').truncate(368640)"
   mformat -i transfer.img -f 360 ::
   mcopy -i transfer.img DIGITS.EXE ::/
   mdir -i transfer.img ::/
   ```

   `mdir` should list `DIGITS.EXE`. When transferring other programs, copy their data and configuration files and
   keep the archive's directory layout. DOS filenames use up to eight characters plus a three-character extension.
2. [Mount the transfer diskette in B:](#mount-a-software-diskette). To play from the diskette, enter `B:`, then `DIGITS`.
3. To keep Digits on a [formatted, writable fixed disk](#install-pc-dos-on-a-fixed-disk), enter these commands in DOS.

   ```dos
   MD E:\DIGITS
   COPY B:\DIGITS.EXE E:\DIGITS\DIGITS.EXE
   E:
   CD \DIGITS
   DIGITS
   ```

{: .tip }
> [Unmount the image]({{ site.baseurl }}/ibmpcxt/pc-floppy#mount-or-eject-an-image) before editing it again on the host.

### Put loose files on a fixed disk image

Use Mtools on the host to copy loose files into a [prepared DOS partition](#install-pc-dos-on-a-fixed-disk).
If the software has an installer, run it [from its diskette](#mount-a-software-diskette) and choose the fixed disk.

1. Close the virtual computer to release `xt-fixed.img`.
2. Find the DOS partition's start sector. On Linux, run `fdisk -l xt-fixed.img` and read the **Start** column.
   Multiply it by 512 to get the byte offset. The commands below use `@@512` for start sector 1. Substitute your
   image's offset after `@@`.
3. Use Mtools to create a program directory and copy the files into it.

   ```bash
   mmd -i xt-fixed.img@@512 ::/DIGITS
   mcopy -i xt-fixed.img@@512 DIGITS.EXE ::/DIGITS/
   mdir -i xt-fixed.img@@512 ::/DIGITS/
   ```

4. Reopen the virtual computer and boot from the fixed disk. At `E>`, enter `CD \DIGITS`, then `DIGITS`. Use a writable
   image to save settings and scores.

## Run and write 8086 programs

Use the bundled `as-8086` assembler to run an example or write your own program. The editor loads the assembled code
into memory and starts it at its entry point, so these examples can run without BIOS or DOS files. Set **PC Display**
to **CGA** for the examples below.

### Run a program in the editor {#run-it-from-the-editor}

1. Open **IBM PC/XT (5160)**. In **Source code editor**, open or save your `.asm` file in a writable directory.
2. Choose **Save & Compile source file**. The output pane shows the program's start address. The assembler writes a
   `.hex` file beside the source.
3. Switch to **Emulator** and double-click **PC Display**. Click **Run**, then click inside the monitor to give it
   keyboard focus.

{: .warning }
> After compiling, **Reset** returns to the program's entry point. Close and reopen the virtual computer to start the BIOS
> again.

[Editor commands]({{ site.baseurl }}/application/main-window#write-and-compile-a-program) ·
[Assembler reference]({{ site.baseurl }}/ibmpcxt/as-8086)

### Run a bundled assembly example

Choose a program from `examples/ibm-pc-xt/` in the emuStudio installation and
[run it in the editor](#run-it-from-the-editor).

| Example | What to do |
|:--|:--|
| Snake (`snake.asm`) | Press <kbd>Space</kbd> to start. Steer with **WASD** or the arrow keys. Eat the stars to grow, avoid the walls and your body, and reach a length of 32 to win. Press <kbd>Esc</kbd> to quit. |
| Calculator (`calculator.asm`) | Type two integers from 0 to 255 with one of `+`, `-`, `*`, or `/` between them. Press <kbd>Enter</kbd> to calculate. For example, `12 * 34` gives `408`, and `17 / 5` gives the integer quotient `3`. |
| Reverse text (`reverse_text.asm`) | Type up to 60 characters and press <kbd>Enter</kbd>. For example, `Hello` becomes `olleH`. |
| Max character count (`max_char_count.asm`) | Type up to 60 characters and press <kbd>Enter</kbd>. For example, `banana` reports `a` with a count of 3. Uppercase and lowercase count separately. Spaces and punctuation count too. Ties favor the character that appeared first. |

Use <kbd>Backspace</kbd> to edit the line or <kbd>Esc</kbd> to cancel in the calculator and text examples.
Each finishes after one result. Compile again to start a new round or submit another line.

[Run an example with scripted keystrokes]({{ site.baseurl }}/ibmpcxt/automation#run-a-bundled-assembly-example)

### Assemble and run your own program

Write a program that prints directly to CGA text memory. Run it from the editor to see the result immediately, or
make a boot diskette to see the BIOS load and start the same program.

#### Write the program

Save the program as `hello.asm`.

```asm
; Print a message directly to CGA text memory.
        ORG 7C00h

start:  cli
        xor ax, ax
        mov ds, ax              ; labels are physical addresses below 64 KiB
        mov ss, ax
        mov sp, 7C00h
        mov dx, 3D8h            ; CGA mode control register
        mov al, 09h             ; 80x25 text, video on
        out dx, al
        mov ax, 0B800h
        mov es, ax              ; ES:DI points to CGA text memory
        xor di, di
        mov cx, 80*25
        mov ax, 0720h           ; space, light gray on black
        cld
        rep stosw               ; clear the screen
        mov di, (12*80 + 29) * 2
        mov si, offset msg
        mov ah, 1Eh             ; yellow on blue
print:  lodsb
        cmp al, 0
        je done
        stosw
        jmp print
done:   hlt
        jmp done

msg     db 'Hello from emuStudio!', 0

        db 510 - ($ - start) dup (0)
        dw 0AA55h
```

`ORG 7C00h` places the code where the BIOS loads a boot sector. `as-8086` assigns labels offsets from address zero, so
the program sets `DS` to zero. The last two lines pad the code to 510 bytes and add the boot signature `55h AAh`.

[Run `hello.asm` in the editor](#run-it-from-the-editor). The assembler reports `Program starts at 0x7C00`.
The monitor shows the message in yellow on blue, and the CPU stops at `HLT`.

![Assembled program printing "Hello from emuStudio!" on the CGA monitor]({{ site.baseurl }}/assets/ibmpcxt/software-hello-cga.png){: style="max-width: 640px; width: 100%; height: auto;" }

#### Boot it from a diskette

Set up the [system BIOS](#choose-a-bios). Use `objcopy` from GNU binutils to convert the Intel HEX file to a raw binary.

1. If you did not compile in the editor, assemble the program from the emuStudio installation directory. On Windows,
   run `bin\as-8086.bat` instead.

   ```bash
   bin/as-8086 hello.asm
   ```

   This writes `hello.hex` beside the source file.
2. Convert the output to a 512-byte binary:

   ```bash
   objcopy -I ihex -O binary hello.hex hello.bin
   ```

3. Create an empty 360 KiB diskette image and write the binary to its first sector:

   ```bash
   dd if=/dev/zero of=hello.img bs=512 count=720 conv=excl
   dd if=hello.bin of=hello.img conv=notrunc
   ```

4. If you compiled in the editor during this session, close and reopen the virtual computer so that **Reset** starts the
   BIOS. Mount `hello.img` in drive **A:** with **Disk size** set to **360 KiB**.
5. Open the monitor, then click **Reset** and **Run**.

After the BIOS self-test, the screen clears and shows the same message as the editor run.

[Assemble and run without the GUI]({{ site.baseurl }}/ibmpcxt/as-8086#assemble-and-run-without-the-gui) ·
[PC/XT automation]({{ site.baseurl }}/ibmpcxt/automation)
{: #go-further }

## Troubleshoot common problems

Use the symptom to check the BIOS, disk image, or emulator state.

| Symptom | Likely cause and fix |
|:--------|:---------------------|
| The monitor stays blank after **Run**. | The BIOS path is wrong, or the IBM BIOS is still checking memory. Wait a minute, then check **System BIOS ROM** and click **Reset** and **Run** again. |
| **Save** reports that the BIOS must be an 8, 16, 32, 40 or 64 KiB system ROM. | The file is not a raw system ROM. Use an unmodified ROM image of a supported size. |
| An error says the image must contain exactly a given number of bytes. | **Disk size** does not match the image. Pick the matching [floppy size]({{ site.baseurl }}/ibmpcxt/pc-floppy#supported-disk-sizes) or [fixed-disk size]({{ site.baseurl }}/ibmpcxt/pc-disk#supported-disk-sizes). |
| The BIOS runs, but DOS does not start. | Check that drive **A:** has an image mounted and that the image is a bootable system diskette. |
| Typing does nothing. | The monitor lost keyboard focus. [Click inside the monitor]({{ site.baseurl }}/ibmpcxt/pc-video#open-the-monitor-and-use-the-keyboard). |
| `FDISK` does not find a fixed disk. | Check the **Option ROM** path, then close and reopen the virtual computer. Confirm that the image size matches **Disk size**. |
| Accessing `C:` gives a sector error on PC DOS 2.00. | Use `E:` for the first fixed disk. The preset reserves **A:** through **D:** for diskettes. |
| **Reset** runs your program instead of the BIOS. | You compiled a program in this session. Close and reopen the virtual computer. |

[turbo-pascal]: https://altd.embarcadero.com/download/museum/tp302.zip
[gw-basic]: https://github.com/microsoft/GW-BASIC
[lotus-123]: https://www.pcjs.org/software/pcx86/app/lotus/123/1a/
[digits]: https://github.com/ccharon/digits
[mtools]: https://www.gnu.org/software/mtools/

</details>
