---
layout: default
title: Space Invaders
description: "Set up Space Invaders in emuStudio — load arcade ROMs, use keyboard controls, and configure the display."
nav_order: 4
has_children: true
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

## Computer schema

The computer schema below shows the setup stored in the bundled computer config file `SpaceInvaders.toml`:

![Space Invaders computer schema with numbered plugins]({{ site.baseurl }}/assets/spaceinvaders/spaceinvaders-schema.png?capture=2){: style="width: 100%; max-width: 520px; height: auto;" }

{: .list}
| <span class="circle">1</span> | `as-8080` assembler. Compiles your own 8080 programs into memory; it is not needed to run the arcade ROMs. |
| <span class="circle">2</span> | `8080-cpu` processor. Executes the game code, handles the display interrupts, and communicates with the device through I/O ports. |
| <span class="circle">3</span> | `byte-mem` operating memory. Holds the ROM images, game state, and framebuffer. |
| <span class="circle">4</span> | `spaceinvaders-display` device. Reads the framebuffer from memory and provides the display, keyboard inputs, shift register, and raster interrupts to the CPU. |

The arrows show bidirectional connections: assembler–memory, CPU–memory, display–CPU, and display–memory.
