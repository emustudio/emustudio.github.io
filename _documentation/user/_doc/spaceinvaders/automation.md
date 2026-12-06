---
layout: default
title: Automation
nav_order: 2
parent: Space Invaders
permalink: /spaceinvaders/automation
---

{% include analytics.html category="SpaceInvaders" %}

# Automation

[Configure the ROM images]({{ site.baseurl }}/spaceinvaders/software#configure-the-roms) in byte memory before running
Space Invaders in [headless mode]({{ site.baseurl }}/application/automation). Set
`device:spaceinvaders-display.inputFileName` to read held cabinet controls from a file. Set `screenOutputFileName`
on the same device to save the final screen as PNG or `audioOutputFileName` to capture PCM audio from user-supplied WAV
samples. See [device files]({{ site.baseurl }}/application/automation#device-output) for settings and formats.
