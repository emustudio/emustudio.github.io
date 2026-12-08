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

![ZX Spectrum +3 with built-in disk drive]({{ site.baseurl }}/assets/zxspectrum48k/spectrum-plus3-hardware.jpg)

[Photo by Nerika](https://commons.wikimedia.org/wiki/File:Zxspectrumplus3.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Original manuals

- [Amstrad ZX Spectrum +3 user and service manuals](https://worldofspectrum.org/faq/resources/documents.htm)

<span id="mount-and-load-a-disk"></span>

## ZX Spectrum +3 Disk Window

1. In **Emulator → Peripheral devices**, select **ZX Spectrum +3 Disk** and click **Show device…**.
2. Click **Mount…** and choose a DSK image. The drive shows the image filename, its format, and **Write-protected**.
   The drive status shows whether the motor is running and the current cylinder.
3. Open **ZX Spectrum ULA**, click **Run**, and select **Loader** in the +3 boot menu. Press <kbd>Enter</kbd>.
   Use this option for disks prepared for the +3 Loader. For other disks, enter **+3 BASIC**, then use
   `CAT` to see the directory and follow the program's loading instructions.
4. After the drive stops, click **Eject** to remove the image.

<figure class="guide-screenshot" style="--screenshot-width: 500px">
  <img src="{{ site.baseurl }}/assets/zxspectrum48k/plus3-disk-drive.png" alt="ZX Spectrum +3 drive A with a standard write-protected DSK mounted">
  <span class="circle" style="left: 31%; top: 39%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 35%; top: 58%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 33%; top: 71%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 62%; top: 71%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Mounted disk image**. Read the filename in drive A. |
| <span class="circle">2</span> | **Drive status**. Check the format, write protection, motor, and cylinder. |
| <span class="circle">3</span> | **Mount**. Select a standard or extended DSK image. |
| <span class="circle">4</span> | **Eject**. Remove the image. |

## Configuration

<span id="mount-an-image-at-startup"></span>

In the computer editor, select **ZX Spectrum +3 Disk** and set **Startup disk image**. You can also set it in
**Emulator → Peripheral devices → Show settings…**. Click **Browse…** to select the file, then save.
The image mounts the next time you open the virtual computer.

<figure class="guide-screenshot" style="--screenshot-width: 500px">
  <img src="{{ site.baseurl }}/assets/zxspectrum48k/plus3-disk-settings.png" alt="ZX Spectrum +3 settings with the startup image field and Browse button">
  <span class="circle" style="left: 21%; top: 56%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 84%; top: 55%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 70%; top: 76%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Startup disk image**. Enter the path to the DSK image. |
| <span class="circle">2</span> | **Browse**. Choose the image from the file picker. |
| <span class="circle">3</span> | **Save**. Apply the setting for the next time the computer opens. |

In `config/ZxSpectrumPlus3.toml`, find the device named `zxspectrum-plus3-disk` and set `imageFileName`.
Use an empty string to leave drive A empty at startup.

{:.code-example}
```toml
settings = { imageFileName = "disks/game.dsk" }
```

Relative paths start from the directory where you launch emuStudio. **Mount…** and **Eject** change the current
disk. The startup path is set separately.

| Setting | Default | Description |
| --- | --- | --- |
| `imageFileName` | `""` | Startup disk image. Type is string. |
