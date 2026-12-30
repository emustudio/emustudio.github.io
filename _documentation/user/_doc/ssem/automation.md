---
layout: default
title: Automation
nav_order: 2
parent: SSEM
permalink: /ssem/automation
---

{% include analytics.html category="SSEM" %}

# Automation for Small Scale Experimental Machine (SSEM)

Compile and run an SSEM program with one command, and read the final store in the console. This page shows a complete run,
then how to read the result, limit the run, and change the settings.

![Headless run of the addition example, which prints the 32 store lines with the result in line 31]({{ site.baseurl }}/assets/ssem/headless-automation.png){: style="max-width: 900px; width: 100%; height: auto;" }

## Example

Run the bundled addition example from the emuStudio installation directory. This command works without a display.

    ./emuStudio -cf config/SSEMBaby.toml -i examples/ssem/addition.ssem auto --no-gui

- `-cf` selects the computer configuration file.
- `-i` selects the source file. emuStudio compiles it, loads it into the store, and resets the computer.
- `auto` runs the program without waiting for you.
- `--no-gui` keeps the run in the console.

The console first lists the plugins and the compiler messages. When the CPU stops, the
[display]({{ site.baseurl }}/ssem/ssem-display#read-the-store-in-the-console) prints all 32 store lines. The run ends as follows:

{:.code-example}
```
[INFO] Running emulation...
00 ................................
01 #.###.........#.................
...
29 #.#.............................
30 ##..............................
31 ...#............................
[INFO] Normal stop
[INFO] Instruction location = 0x001C
[INFO] Emulation completed
```

## Read the result

Each row starts with the number of the store line. A `#` is a set bit, and the least significant bit is on the **left**.
The example computes `5 + 3`: line 29 holds `#.#`, or 5, line 30 holds `##`, or 3, and line 31 holds `...#`, or 8.

**Instruction location** is the byte address of the line after the last executed instruction. Here, `0x001C` is line 7,
because the program stopped on line 6.

To keep the output, redirect it to a file:

    ./emuStudio -cf config/SSEMBaby.toml -i examples/ssem/addition.ssem auto --no-gui > result.txt

The command returns `0` after a normal stop, and `1` if the source does not compile or the CPU reads an unknown
instruction. See [exit status and log]({{ site.baseurl }}/application/automation#exit-status-and-log).

## Limit or speed up the run

A program at the default frequency executes about 700 instructions per second, and an animation never stops. Use one of
two options:

- **`--waitmax`** stops the CPU after the given number of milliseconds. The display then prints the store as it is. For
  example, `auto --no-gui --waitmax 5000` stops the program after 5 seconds.
- **`--set cpu.frequency_khz`** changes the CPU frequency for this run. For example,
  `auto --no-gui --set cpu.frequency_khz=1000` runs a long calculation at 1 MHz.

## Headless settings by plugin

The CPU and the memory have settings. To change one for a single run, use
[`--set`]({{ site.baseurl }}/application/automation#override-plugin-settings).

### `as-ssem`

There are no plugin-specific configuration keys for headless operation.

### `ssem-cpu`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `frequency_khz` | `2.8` | CPU frequency in kHz. Use a positive number, or `inf` for an unlimited frequency. |
| `output_file` | `"ssem.out"` | Path to the file with the [result](#read-the-result). `""` means no file. |

### `ssem-mem`

The target of `--set` is `memory`.

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `image` | — | Path to a compiled `.bssem` program, loaded when the computer opens, so it runs without its source. A relative path starts in `media/`. |
| `input_file` | — | Path to a binary file with 32-bit words, written over the program at each reset. A relative path starts in the current directory. |
| `input_address` | `0` | Address of the first word of `input_file`: the store line multiplied by 4, from `0` to `124`. |

### `ssem-display`

There are no plugin-specific configuration keys for headless operation.
