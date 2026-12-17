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

The `Space Invaders` virtual computer emulates the arcade machine using the [Intel 8080 CPU]({{ site.baseurl }}/altair8800/8080-cpu),
[byte memory]({{ site.baseurl }}/altair8800/byte-mem), and the [`spaceinvaders-display` device]({{ site.baseurl }}/spaceinvaders/spaceinvaders-display).
The device provides a 224 by 256 pixel display, keyboard controls, a hardware shift register, and the interrupts
needed by the game. The bundled `as-8080` assembler also lets you experiment with your own programs.

<figure style="max-width: 11rem; margin: 1rem 0;">
  <img src="{{ site.baseurl }}/assets/spaceinvaders/space-invaders-arcade-cabinet.jpg" width="480" height="640"
       style="width: 100%; height: auto;" alt="Midway Space Invaders arcade cabinet with gameplay on the screen">
  <figcaption class="fs-2">Photo by
    <a href="https://commons.wikimedia.org/wiki/File:Space_Invaders_-_Midway%27s.JPG">Jordiferrer</a>,
    <a href="https://creativecommons.org/licenses/by-sa/3.0/" rel="license">CC BY-SA 3.0</a> (resized).
  </figcaption>
</figure>

## Supported in emuStudio

![Computer schema for Space Invaders]({{ site.baseurl }}/assets/computer-schemas/SpaceInvaders.png)

The schema shows the compiler, processor, memory, and devices connected in the bundled preset.

| Item | Notes |
| --- | --- |
| [`as-8080`]({{ site.baseurl }}/altair8800/as-8080) | Assembles Intel 8080 source into memory. |
| [`8080-cpu`]({{ site.baseurl }}/altair8800/8080-cpu) | Emulates the Intel 8080, the 8-bit processor used in the Altair 8800. It executes 8080 instructions, handles interrupts and port I/O, and lets you inspect registers and flags, step through code, or adjust the clock speed. |
| [`byte-mem`]({{ site.baseurl }}/altair8800/byte-mem) | Holds the machine’s byte-addressable RAM and any configured image data. |
| [`spaceinvaders-display`]({{ site.baseurl }}/spaceinvaders/spaceinvaders-display) | Emulates the Space Invaders arcade computer's video, controls, hardware shift register, and sound. It draws the framebuffer from byte memory, sends raster interrupts to the 8080 CPU, and maps keyboard input to the cabinet controls. |

## Original manuals

- [Midway Space Invaders upright parts catalog, including board and cabinet diagrams](https://www.arcade-museum.com/manuals-videogames/S/Space-Invaders-Upright--Midway.pdf)
- [Intel 8080 programming and hardware manuals](https://www.bitsavers.org/components/intel/8080/)
