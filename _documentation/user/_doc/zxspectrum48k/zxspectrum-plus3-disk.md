---
layout: default
title: ZX Spectrum +3 Disk
nav_order: 11
parent: ZX Spectrum 48K
permalink: /zxspectrum48k/zxspectrum-plus3-disk
---

{% include analytics.html category="ZXSpectrum48K" %}

# ZX Spectrum +3 Disk

The **Amstrad ZX Spectrum +3** virtual computer provides drive A for standard and extended DSK images. Mounted
images are write-protected. Prepare the [four +3 ROM files]({{ site.baseurl }}/zxspectrum48k/models#bundled-virtual-computers)
before opening the virtual computer.

## Mount and load a disk

1. In **Emulator → Peripheral devices**, select **ZX Spectrum +3 Disk** and click **Show device…**.
2. Click **Mount…** and choose a DSK image. The drive shows the image filename, its format, and **Write-protected**.
   The drive status shows whether the motor is running and the current cylinder.
3. Open **ZX Spectrum ULA**, click **Run**, and select **Loader** in the +3 boot menu. Press <kbd>Enter</kbd>.
   Use this option for disks prepared for the +3 Loader. For other disks, enter **+3 BASIC**, then use
   `CAT` to see the directory and follow the program's loading instructions.
4. After the drive stops, click **Eject** to remove the image.

![ZX Spectrum +3 drive A with a standard write-protected DSK mounted]({{ site.baseurl }}/assets/zxspectrum48k/plus3-disk-drive.png){: style="max-width: 100%; height: auto;" }

## Mount an image at startup

In the computer editor, select **ZX Spectrum +3 Disk** and set **Startup disk image**. You can also set it in
**Emulator → Peripheral devices → Show settings…**. Click **Browse…** to select the file, then save.
The image mounts the next time you open the virtual computer.

![ZX Spectrum +3 settings with the startup image field and Browse button]({{ site.baseurl }}/assets/zxspectrum48k/plus3-disk-settings.png){: style="max-width: 100%; height: auto;" }

In `config/ZxSpectrumPlus3.toml`, find the device named `zxspectrum-plus3-disk` and set `imageFileName`.
Use an empty string to leave drive A empty at startup.

{:.code-example}
```toml
settings = { imageFileName = "disks/game.dsk" }
```

Relative paths start from the directory where you launch emuStudio. **Mount…** and **Eject** change the current
disk. The startup path is set separately.
