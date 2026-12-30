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

- On Linux, run `./emuStudio`.

- On Windows, run `emuStudio.bat`.

### Packages with bundled Java

Check the assets for your version on [GitHub Releases](https://github.com/emustudio/emuStudio/releases).
Use these steps when a package is available for your platform.

- **Linux portable archive.** Extract the archive and run `emuStudio/bin/emuStudio`. The same launcher accepts
  terminal commands such as `automation --help`.
- **Linux Flatpak.** When emuStudio is available on Flathub, install it from your software center or run:
  ```text
  flatpak install flathub net.emustudio.emuStudio
  ```
  To install a downloaded bundle, replace `FILE.flatpak` with its filename and run:
  ```text
  flatpak install --user FILE.flatpak
  ```
  Launch emuStudio from the app menu.
- **Windows.** Run the EXE installer. It installs emuStudio for your user account without administrator rights.
  Open emuStudio from the Start menu.
- **macOS.** Open the PKG that matches your Mac (Apple Silicon or Intel) and follow the installer. Open emuStudio
  from Applications. For an unnotarized build, follow
  [Apple's guidance for apps from unknown developers](https://support.apple.com/en-us/102445).

On macOS, you can also [build the native app from source](https://github.com/emustudio/emuStudio/blob/develop/README.md#building-and-contributing).

See [Examples and media]({{ site.baseurl }}/documentation/user/application/#examples-and-media) for where each package
keeps your working copies.

## Software for virtual computers {#software-for-emulated-computers}

Each virtual computer has a page with software to try, where to get it, and the steps to start it. The historical
computers run original software and the abstract machines run example programs.

### Historical computers

Most of this software comes from public archives as disk, tape, or ROM images.

- **[MITS Altair 8800]({{ site.baseurl }}/documentation/user/altair8800/software)**: CP/M, Altair DOS, programming languages, office
  applications, and games. A CP/M 2.2 disk is included.
- **[ZX Spectrum]({{ site.baseurl }}/documentation/user/zxspectrum/software)**: games, music demos, and diagnostics on tape and disk.
- **[IBM PC/XT (5160)]({{ site.baseurl }}/documentation/user/ibmpcxt/software)**: PC DOS and programs on diskette images.
- **[Space Invaders]({{ site.baseurl }}/documentation/user/spaceinvaders/software)**: the arcade game. You need to supply its ROM images.
- **[SSEM (Baby)]({{ site.baseurl }}/documentation/user/ssem/software)**: reconstructions of the first programs for the Manchester Baby.

### Abstract machines

The example programs are included as source code, ready to compile and run.

- **[BrainDuck]({{ site.baseurl }}/documentation/user/brainduck/software)**: brainfuck programs, starting with "Hello, World!".
- **[RAM]({{ site.baseurl }}/documentation/user/ram/software)**: assembly programs for the Random Access Machine, such as a factorial.
- **[RASP]({{ site.baseurl }}/documentation/user/rasp/software)**: assembly programs for a machine that keeps instructions and data in the
  same memory.
