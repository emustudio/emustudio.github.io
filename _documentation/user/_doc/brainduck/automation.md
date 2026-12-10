---
layout: default
title: Automation
nav_order: 2
parent: BrainDuck
permalink: /brainduck/automation
---

{% include analytics.html category="BrainDuck" %}

# Automation for BrainDuck

Run BrainDuck interactively to use the VT100 window, or run it headlessly with terminal files. The same compiler loads both runs.

![Headless emuStudio run for BrainDuck]({{ site.baseurl }}/assets/brainduck/headless-automation.png)

## Non-interactive mode

If a `--no-gui` flag is set, the input and output will be redirected to files, instead of terminal GUI.

Headless runs look for `vt100-terminal.in` in the working directory. Output-only programs can run with the default
input absent. Programs requesting more input than the file supplies need a timeout or a manual stop.

Default output file is called `vt100-terminal.out` and it will be created automatically or overwritten when it exists in
the location from which emuStudio was executed.

Set `device:VT100-terminal.inputFileName` and `device:VT100-terminal.outputFileName` with
[`--set`]({{ site.baseurl }}/application/automation#override-plugin-settings) to choose paths for one run.

## Be careful of EOLs

Check which end-of-line character the program expects. Many brainfuck programs expect LF (ASCII 10).
The `vt100-terminal` plugin sends LF for ENTER in interactive mode. In headless mode, it reads the input file's bytes
without converting line endings; a CRLF file supplies both CR (13) and LF (10).

## Example

Command line for starting non-interactive automatic emulation:

    ./emuStudio -cn "BrainDuck" -i examples/brainduck/mandelbrot.b auto --no-gui

- computer configuration named "BrainDuck", file `config/BrainDuck.toml`, will be loaded
- input file for compiler is one of the examples
- (`auto`) automatic emulation will be executed

This command runs without terminal windows and closes emuStudio after the program finishes. The console will contain
additional information about the emulation progress:

{:.code-example}
```
[INFO] Starting emulation automation...
[INFO] Emulating computer: BrainDuck
[INFO] Compiling input file: examples/brainduck/mandelbrot.b
[INFO] Compiler started working.
[INFO] Compilation finished.
[INFO] Resetting CPU...
[INFO] Running emulation...
[INFO] Normal stop
[INFO] Emulation completed
```

## Headless settings by plugin

Use the keys in the corresponding compiler, CPU, memory, or device settings table. To override a value for one run, use [per-run settings]({{ site.baseurl }}/application/automation#override-plugin-settings). When the same device occurs more than once, use its zero-based position in the device list.

### `brainc-brainduck`

There are no plugin-specific configuration keys for headless operation.

### `brainduck-cpu`

There are no plugin-specific configuration keys for headless operation.

### `byte-mem`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `banksCount` | `1` | Number of banks. Type is integer. |
| `commonBoundary` | `0` | Common memory boundary. Type is integer. |
| `imageAddress0` | — | Image address 0. Type is integer. |
| `imageAddress1` | — | Image address 1. Type is integer. |
| `imageAddress2` | — | Image address 2. Type is integer. |
| `imageAddress3` | — | Image address 3. Type is integer. |
| `imageBank0` | `0` | Image bank 0. Type is integer. |
| `imageBank1` | `0` | Image bank 1. Type is integer. |
| `imageBank2` | `0` | Image bank 2. Type is integer. |
| `imageBank3` | `0` | Image bank 3. Type is integer. |
| `imageName0` | — | Image file 0. Type is string. |
| `imageName1` | — | Image file 1. Type is string. |
| `imageName2` | — | Image file 2. Type is string. |
| `imageName3` | — | Image file 3. Type is string. |
| `memorySize` | `65536` | Memory size (bytes). Type is integer. |
| `ROMfrom0` | — | ROM start address 0. Type is integer. |
| `ROMfrom1` | — | ROM start address 1. Type is integer. |
| `ROMfrom2` | — | ROM start address 2. Type is integer. |
| `ROMfrom3` | — | ROM start address 3. Type is integer. |
| `ROMto0` | — | ROM end address 0. Type is integer. |
| `ROMto1` | — | ROM end address 1. Type is integer. |
| `ROMto2` | — | ROM end address 2. Type is integer. |
| `ROMto3` | — | ROM end address 3. Type is integer. |
| `size` | `"64K"` | Memory size. Type is string. |

### `vt100-terminal`

The bundled BrainDuck computer configuration sets the terminal to 130 columns and 50 rows.

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `columns` | `80` | Columns. Type is integer. |
| `inputFileName` | `"vt100-terminal.in"` | Input file. Type is string. |
| `inputReadDelayMillis` | `0` | Input delay (ms). Type is integer. |
| `outputFileName` | `"vt100-terminal.out"` | Output file. Type is string. |
| `rows` | `24` | Rows. Type is integer. |
