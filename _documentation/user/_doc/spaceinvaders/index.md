---
layout: default
title: Space Invaders
description: "Set up Space Invaders in emuStudio — load arcade ROMs, use keyboard controls, and configure the display."
nav_order: 4
has_children: true
has_toc: false
permalink: /spaceinvaders/
---

{% include analytics.html category="SpaceInvaders" %}

# Space Invaders

The **Space Invaders** virtual computer emulates the arcade machine from 1978. It combines an Intel 8080 CPU at about
2 MHz with a device that stands for the rest of the cabinet: a 224 × 256 pixel monitor, controls, a hardware shift
register, and sounds.

The following pages cover three tasks:

- **Play the game.** [Set up the ROMs and start a game]({{ site.baseurl }}/spaceinvaders/software). emuStudio does not
  include the ROMs or the sound samples.
- **Write your own program.** Start with the [example that needs no
  ROMs]({{ site.baseurl }}/spaceinvaders/software#example-draw-and-read-fire), then read how to
  [program the display]({{ site.baseurl }}/spaceinvaders/spaceinvaders-display#programming-the-display).
- **Run without windows.** [Automate a program]({{ site.baseurl }}/spaceinvaders/automation) and save its picture and
  sound to files.

<figure style="max-width: 11rem; margin: 1rem 0;">
  <img src="{{ site.baseurl }}/assets/spaceinvaders/space-invaders-arcade-cabinet.jpg" width="480" height="640"
       style="width: 100%; height: auto;" alt="Midway Space Invaders arcade cabinet with gameplay on the screen">
  <figcaption class="fs-2">Photo by
    <a href="https://commons.wikimedia.org/wiki/File:Space_Invaders_-_Midway%27s.JPG">Jordiferrer</a>,
    <a href="https://creativecommons.org/licenses/by-sa/3.0/" rel="license">CC BY-SA 3.0</a> (resized).
  </figcaption>
</figure>

## Supported in emuStudio

![Computer schema for Space Invaders]({{ site.baseurl }}/assets/computer-schemas/SpaceInvaders.png){: style="max-width: 387px; width: 100%; height: auto;" }

The schema shows the compiler, processor, memory, and devices connected in the bundled preset.

| Item | Notes |
| --- | --- |
| [`as-8080`]({{ site.baseurl }}/altair8800/as-8080) | Assembles Intel 8080 source code. Load the compiled program to memory from the compiler output. |
| [`8080-cpu`]({{ site.baseurl }}/altair8800/8080-cpu) | Emulates the Intel 8080, the 8-bit processor of the arcade board. Inspect registers and flags, step through code, or adjust the clock speed. This computer runs it at 1996.8 kHz. |
| [`byte-mem`]({{ site.baseurl }}/altair8800/byte-mem) | Holds the game ROMs, the RAM, and the picture. The bundled configuration protects the ROM addresses from writes. |
| [`spaceinvaders-display`]({{ site.baseurl }}/spaceinvaders/spaceinvaders-display) | Emulates the cabinet. It draws the picture from byte memory, interrupts the CPU twice in each frame, maps the keyboard to the cabinet controls, and plays the sounds. |

## Original manuals

- [Midway Space Invaders upright parts catalog, including board and cabinet diagrams](https://www.arcade-museum.com/manuals-videogames/S/Space-Invaders-Upright--Midway.pdf)
- [Intel 8080 programming and hardware manuals](https://www.bitsavers.org/components/intel/8080/)
