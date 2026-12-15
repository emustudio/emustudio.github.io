---
layout: default
title: Download
description: "Download emuStudio and find launch instructions for Linux, Windows, and macOS."
permalink: /download/
reading_page: true
---

{% include analytics.html category="root" %}
{% assign release = site.data.downloads.downloads | first %}

<div class="jumbotron">
  <h1>Download emuStudio</h1>
  <p>
    emuStudio {{ release.version }} is the latest stable release.
  </p>
  {% include download.html %}
</div>

## Install and launch

### ZIP and TAR archives

Install Java 11 or later, then unpack the archive into a directory you can write to. Use the TAR archive on Linux
to preserve executable permissions. Run the launcher from the unpacked directory.

- On Linux, run <code class="download-launcher">./emuStudio</code>.

- On Windows, run <code class="download-launcher">emuStudio.bat</code>.

### Packages with bundled Java

Check the assets for your version on [GitHub Releases](https://github.com/emustudio/emuStudio/releases).
Use these steps when a package is available for your platform.

- **Linux portable archive.** Extract the archive and run `emuStudio/bin/emuStudio`. The same launcher accepts
  terminal commands such as `automation --help`.
- **Linux Flatpak.** When emuStudio is available on Flathub, install it from your software center or run
  `flatpak install flathub net.emustudio.emuStudio`. To install a downloaded bundle, run
  `flatpak install --user FILE.flatpak`, replacing `FILE.flatpak` with its filename. Launch emuStudio from the app menu.
- **Windows.** Run the EXE installer and open emuStudio from the Start menu. To open a computer config file from
  File Explorer, choose emuStudio from **Open with**.
- **macOS.** Open the DMG that matches your Mac (Apple Silicon or Intel), then drag emuStudio into Applications
  and open it from Finder. For an unnotarized build, follow
  [Apple's first-launch guidance](https://support.apple.com/en-us/102445).

On macOS, you can also [build the native app from source](https://github.com/emustudio/emuStudio/blob/develop/README.md#building-and-contributing).

See [Examples and media]({{ site.baseurl }}/documentation/user/application/#examples-and-media) for where each package
keeps your working copies.

## Software for virtual computers {#software-for-emulated-computers}

Software is essential for emulators as it is for computers. For emulators, software is usually preserved in disk images,
ROM images, magnetic tapes in a digitalized form, and there are probably even more options. It then depends solely on
the specific emulator, how it loads the software in.

The virtual computer guides explain how to obtain and load software, or provide examples for the abstract machines.

- [MITS Altair8800]({{ site.baseurl }}/documentation/user/altair8800/)
- [ZX Spectrum 48K]({{ site.baseurl }}/documentation/user/zxspectrum48k/)
- [Space Invaders]({{ site.baseurl }}/documentation/user/spaceinvaders/)
- [BrainDuck]({{ site.baseurl }}/documentation/user/brainduck/)
- [SSEM]({{ site.baseurl }}/documentation/user/ssem/)
