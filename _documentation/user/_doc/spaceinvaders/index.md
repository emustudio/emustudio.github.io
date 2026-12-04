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

Open **Space Invaders** to run the 8080 arcade computer with its display peripheral. [Configure the arcade ROMs]({{ site.baseurl }}/spaceinvaders/software#configure-the-roms), then open the display and start the CPU.

The `Space Invaders` virtual computer emulates the arcade machine using the
[Intel 8080 CPU]({{ site.baseurl }}/altair8800/8080-cpu),
[byte memory]({{ site.baseurl }}/altair8800/byte-mem), and the [`spaceinvaders-display` device]({{ site.baseurl }}/spaceinvaders/spaceinvaders-display).
The device provides a 224 by 256 pixel display, keyboard controls, a hardware shift register, and the interrupts
needed by the game. The bundled `as-8080` assembler also lets you experiment with your own programs.

## Computer schema

The bundled `SpaceInvaders.toml` configuration uses the following schema:

![Space Invaders computer schema with numbered plugins]({{ site.baseurl }}/assets/spaceinvaders/spaceinvaders-schema.png){: style="width: 100%; max-width: 350px; height: auto;" }

{: .list}
| <span class="circle">1</span> | `as-8080` assembler. Compiles your own 8080 programs into memory; it is not needed to run the arcade ROMs. |
| <span class="circle">2</span> | `8080-cpu` processor. Executes the game code, handles the display interrupts, and communicates with the device through I/O ports. |
| <span class="circle">3</span> | `byte-mem` operating memory. Holds the ROM images, game state, and framebuffer. |
| <span class="circle">4</span> | `spaceinvaders-display` device. Reads the framebuffer from memory and provides the display, keyboard inputs, shift register, and raster interrupts to the CPU. |

The arrows show bidirectional connections: assembler–memory, CPU–memory, display–CPU, and display–memory.
