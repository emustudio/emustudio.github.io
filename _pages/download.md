---
layout: default
title: Download
description: "Download emuStudio — free, cross-platform vintage computer emulation platform. Available for Windows and Linux."
permalink: /download/
reading_page: true
---

{% include analytics.html category="root" %}
{% assign release = site.data.downloads.downloads | first %}

<div class="jumbotron">
  <h1>Download emuStudio</h1>
  <p>
    emuStudio {{ release.version }} is the latest release. The launchers support Linux and Windows.
  </p>
  {% include download.html %}
</div>

## Installation & run

Unpack the TAR or ZIP archive into a directory you can write to. It contains the computer config files, plugin JARs, and examples
for that release.

Install Java 11 or later, then run the launcher from the unpacked directory:

- On Linux, run <code class="download-launcher">./emuStudio</code>.

- On Windows, run <code class="download-launcher">emuStudio.bat</code>.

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
