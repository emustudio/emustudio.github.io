---
layout: default
title: Automation
nav_order: 2
parent: BrainDuck
permalink: /brainduck/automation
---

{% include analytics.html category="BrainDuck" %}

# Automation

Run BrainDuck interactively to use the VT100 window, or run it headlessly with terminal files. The same compiler loads both runs.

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

    ./emuStudio -cn "BrainDuck" -i examples/brainc-brainduck/mandelbrot.b auto --no-gui

- computer configuration named "BrainDuck", file `config/BrainDuck.toml`, will be loaded
- input file for compiler is one of the examples
- (`auto`) automatic emulation will be executed

This command runs without terminal windows and closes emuStudio after the program finishes. The console will contain
additional information about the emulation progress:

{:.code-example}
```
[INFO] Starting emulation automation...
[INFO] Emulating computer: BrainDuck
[INFO] Compiling input file: examples/brainc-brainduck/mandelbrot.b
[INFO] Compiler started working.
[INFO] Compilation finished.
[INFO] Resetting CPU...
[INFO] Running emulation...
[INFO] Normal stop
[INFO] Emulation completed
```
