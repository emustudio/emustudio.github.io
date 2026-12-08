---
layout: default
title: Beta 128 Disk
nav_order: 12
parent: ZX Spectrum 48K
permalink: /zxspectrum48k/zxspectrum-beta128
---

{% include analytics.html category="ZXSpectrum48K" %}

# Beta 128 Disk

The **Pentagon 128K (1991)** virtual computer uses Beta 128 drive A for writable TRD images. Supply a
16 KiB TR-DOS ROM in addition to the [two Pentagon ROMs]({{ site.baseurl }}/zxspectrum48k/models#bundled-virtual-computers).

![Beta Disk interface clone without ROM chips]({{ site.baseurl }}/assets/zxspectrum48k/beta-disk-interface.jpg)

[Photo by Batareikin](https://commons.wikimedia.org/wiki/File:Beta-Disk_Interface_card.jpg), released into the public domain.

## Original manuals

- [ZX Spectrum software, disk interface, and hardware documentation](https://worldofspectrum.org/faq/resources/documents.htm)

<span id="mount-a-trd-image-and-start-tr-dos"></span>

## Beta 128 Disk Window

1. In **Emulator → Peripheral devices**, select **Beta 128 Disk** and click **Show device…**.
2. Click **Mount…** and select a TRD image. The window shows the mounted filename and access status.
3. Open **ZX Spectrum ULA** and click **Run**. In the Pentagon boot menu, press <kbd>Shift</kbd>+<kbd>6</kbd>
   until **TR-DOS** is highlighted, then press <kbd>Enter</kbd>.
4. Enter `CAT` at the `A>` prompt to list the disk contents. When you finish working with the disk, click **Eject**.

To try the [bundled Int Skip test]({{ site.baseurl }}/zxspectrum48k/software#tapes-and-disk-images),
mount `media/zx-spectrum/int-skip/int_skip.trd` from the emuStudio installation.
Enter `RUN` at the TR-DOS prompt. The test leaves its results on screen.

<figure class="guide-screenshot" style="--screenshot-width: 540px">
  <img src="{{ site.baseurl }}/assets/zxspectrum48k/beta128-disk-drive.png" alt="Beta 128 drive A with a writable TRD image mounted">
  <span class="circle" style="left: 23%; top: 43%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 23%; top: 58%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 67%; top: 74%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 90%; top: 74%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Disk image**. Check the mounted file. |
| <span class="circle">2</span> | **Status**. Check whether the image is writable. |
| <span class="circle">3</span> | **Mount**. Select a raw TRD disk image. |
| <span class="circle">4</span> | **Eject**. Remove the mounted image. |

## Manage a TRD image from the command line

Run `bin/zxspectrum-beta128` from the emuStudio installation directory and pass the image with `-i` or `--image`.
Eject the image from the virtual computer before using the file tool on it.

| Command | What it does |
|---|---|
| `create` | Creates an empty TRD. Defaults to 80 cylinders and two sides. Choose 40 or 80 with `--cylinders`, and one or two with `--sides`. Set a label of up to eight characters with `--label`. |
| `info` | Shows the disk label, geometry, file count, and free sectors. |
| `list` | Lists guest filenames, types, start values, lengths, and sector counts. |
| `copy-in SOURCE` | Imports a Hobeta file with its original metadata. Add `--name NAME --load-address ADDRESS` to import raw bytes as a CODE file. |
| `copy-out NAME DESTINATION` | Exports the named file as Hobeta, preserving its guest metadata and data. Add `--type C` to select a CODE file. |
| `remove NAME` | Marks the named file deleted. Add `--type C` to select a CODE file. |

Use Hobeta to move TR-DOS files between images while keeping their name, type, and data. To put a previously
exported file back on a TRD, run `copy-in` with the Hobeta path. The file's guest metadata comes from its Hobeta header.

### Transfer a CODE file through TR-DOS

The example imports a 259-byte file named `probe.bin` at address 32768, then saves those bytes from the guest
under a new name. Substitute the address and byte count for your file if needed.

1. Create a disk and import the file on the host. Check the listing for the file length and load address.

   {:.code-example}
   ```sh
   bin/zxspectrum-beta128 -i work.trd create --label EXAMPLE
   bin/zxspectrum-beta128 -i work.trd copy-in probe.bin --name probe --load-address 0x8000
   bin/zxspectrum-beta128 -i work.trd list
   ```

2. Mount `work.trd`, boot TR-DOS, and enter the following commands at the `A>` prompt.

   {:.code-example}
   ```basic
   LOAD "probe" CODE
   SAVE "saved" CODE 32768,259
   ```

   With **Keyboard** selected in the Spectrum display, press <kbd>J</kbd> for `LOAD` or <kbd>S</kbd> for
   `SAVE` and use <kbd>Ctrl</kbd>+<kbd>P</kbd> for quotes. To enter `CODE`, press <kbd>Shift</kbd>+<kbd>Ctrl</kbd>,
   release both keys, and press <kbd>I</kbd>. For `CAT`, enter the same extended mode and press
   <kbd>Ctrl</kbd>+<kbd>9</kbd>. Press <kbd>Enter</kbd> to submit each command.

3. Eject `work.trd`, then export the guest file on the host. Quote the filename to keep the dollar sign.

   {:.code-example}
   ```sh
   bin/zxspectrum-beta128 -i work.trd copy-out saved 'guest-save.$C' --type C
   ```

## Configuration

<span id="set-the-rom-and-startup-image"></span>

In the computer editor, select **Beta 128 Disk**. Select the **TR-DOS ROM** row and click **Browse…**. Choose
the ROM and repeat for **Startup disk image** if you want to mount an image at startup. Click **Save & Close**.
You can also access both fields through **Emulator → Peripheral devices → Show settings…**. Saved settings take
effect the next time you open the virtual computer.

<figure class="guide-screenshot" style="--screenshot-width: 540px">
  <img src="{{ site.baseurl }}/assets/zxspectrum48k/beta128-disk-settings.png" alt="Beta 128 settings showing the TR-DOS ROM and startup disk image fields">
  <span class="circle" style="left: 22%; top: 23%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 23%; top: 49%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 91%; top: 82%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **TR-DOS ROM**. Choose the disk-interface firmware. |
| <span class="circle">2</span> | **Startup disk image**. Select a TRD image to mount at startup. |
| <span class="circle">3</span> | **Save**. Save the ROM and disk paths. |

To edit TOML, find the device named `zxspectrum-beta128` in `config/Pentagon128K.toml`. Set `romFileName` to
your TR-DOS ROM and `imageFileName` to the image to mount. Leave `imageFileName` empty to start with an empty drive.
Relative paths start from the directory where you launch emuStudio.

{:.code-example}
```toml
settings = { romFileName = "roms/trdos.rom", imageFileName = "disks/work.trd" }
```

| Setting | Default | Description |
| --- | --- | --- |
| `romFileName` | `"trdos.rom"` | TR-DOS ROM. Type is string. |
| `imageFileName` | `""` | Startup disk image. Type is string. |
