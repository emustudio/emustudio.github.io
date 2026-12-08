---
layout: default
title: Automation
nav_order: 1
parent: RAM
permalink: /ram/automation
---

{% include analytics.html category="RAM" %}

# Automation for Random Access Machine (RAM)

Run a RAM program from source or boot a compiler-generated `.bram` image. Supply input in a source `<input>` line or
set `device:1.inputFileName` to a file with one symbol per line. Set `device:2.outputFileName` to choose where to
record output symbols. See [per-run settings]({{ site.baseurl }}/application/automation#override-plugin-settings).

![Headless emuStudio run for Random Access Machine (RAM)]({{ site.baseurl }}/assets/ram/headless-automation.png)

## Example

Run the bundled factorial example from the emuStudio installation directory:

    ./emuStudio -cf config/RandomAccessMachineRAM.toml --input-file examples/ram/factorial.ram auto --no-gui

- emuStudio loads the computer config file `config/RandomAccessMachineRAM.toml`
- input file for compiler is one of the standard examples
- (`auto`) automatic emulation will be executed
- (`--no-gui`) non-interactive mode will be set

The console reports progress similar to the following (plugin details and paths depend on the installation):

{:.code-example}

```
[INFO] Starting emulation automation...
[INFO] Emulating computer: Random Access Machine (RAM)
[INFO] Compiling input file: examples/ram/factorial.ram
[INFO] Compiler started working.
[INFO] Compilation finished.
[INFO] Resetting CPU...
[INFO] Running emulation...
[INFO] Starting logging symbols changes to a file: storage.out
[INFO] Starting logging symbols changes to a file: input_tape.out
[INFO] Starting logging symbols changes to a file: output_tape.out
[INFO] Normal stop
[INFO] Emulation completed
```

The run creates three files in the current working directory:

- `input_tape.out`: starts with the input symbols loaded during reset
- `storage.out`: contains log of register tape changes during emulation
- `output_tape.out`: records output symbols written by the program

The bundled example supplies input `8`. Its `output_tape.out` contains `8! = 40320` at position 0:

```
0 40320
```

Each file is a text log. Every row has the format:

    position symbol

`position` is the zero-based symbol position on the tape, and `symbol` is the value written there. A position can occur
more than once in the log, especially in `storage.out`. RAM tapes are left-bounded, so positions start at 0.

## Headless settings by plugin

Use the keys in the corresponding compiler, CPU, memory, or device settings table. To override a value for one run, use [per-run settings]({{ site.baseurl }}/application/automation#override-plugin-settings). When the same device occurs more than once, use its zero-based position in the device list.

### `ramc-ram`

There are no plugin-specific configuration keys for headless operation.

### `ram-cpu`

There are no plugin-specific configuration keys for headless operation.

### `ram-mem`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `imageName0` | — | Compiled RAM image to load initially. Type is string. |

### `abstract-tape`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `inputFileName` | — | Path to input symbols, one symbol per line. Type is string. |
| `outputFileName` | — | Path to the symbol output log. Type is string. |
