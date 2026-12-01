---
layout: default
title: Download
description: "Download emuStudio — free, cross-platform vintage computer emulation platform. Available for Windows and Linux."
permalink: /download/
reading_page: true
---

{% include analytics.html category="root" %}

<div class="jumbotron">
  <h1>Download emuStudio</h1>
  <p>
    The latest stable release is {{ site.data.roadmap.current_version }}. The launchers support Linux and Windows.
    For the latest editor and debugger, ZX Spectrum 48K or Space Invaders, use the
    <a href="#build-the-development-version">development build</a>.
  </p>
  {% include download.html %}
</div>

## Installation & run

Unpack the TAR or ZIP archive into a directory you can write to. It contains the computers, plugins, and examples
for that release.

Install Java 11 or later, then run the launcher from the unpacked directory:

- On Linux, run <code class="download-launcher">./emuStudio</code>.

- On Windows, run <code class="download-launcher">emuStudio.bat</code>.

### Build the development version

The user and developer guides describe the **{{ site.data.roadmap.next_milestone }} development build**.
Follow [Build a development distribution]({{ site.baseurl }}/documentation/developer/getting_started/#build-a-development-distribution)
to build it from source, then launch it from the generated installation directory or unpack one of its archives.

## Software for emulated computers

Software is essential for emulators as it is for computers. For emulators, software is usually preserved in disk images,
ROM images, magnetic tapes in a digitalized form, and there are probably even more options. It then depends solely on
the specific emulator, how it loads the software in.

The computer guides explain how to obtain and load software, or provide examples for the abstract machines.

- [MITS Altair8800]({{ site.baseurl }}/documentation/user/altair8800/software)
- [ZX Spectrum 48K]({{ site.baseurl }}/documentation/user/zxspectrum48k/software) (development build)
- [Space Invaders]({{ site.baseurl }}/documentation/user/spaceinvaders/) (development build)
- [BrainDuck]({{ site.baseurl }}/documentation/user/brainduck/examples)
- [SSEM]({{ site.baseurl }}/documentation/user/ssem/software)
