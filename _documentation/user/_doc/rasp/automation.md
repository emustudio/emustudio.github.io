---
layout: default
title: Automation
nav_order: 1
parent: RASP
permalink: /rasp/automation
---

{% include analytics.html category="RASP" %}

# Automation for Random-Access Stored Program (RASP)

Run a RASP program from source or boot a compiler-generated `.brasp` image. Set `device:0.inputFileName` to read
one integer per line and `device:1.outputFileName` to choose the tape log. To initialize guest data words, use
`memory.dataFileName` and `memory.dataAddress`. See [per-run settings]({{ site.baseurl }}/application/automation#override-plugin-settings).

![Headless emuStudio run for Random-Access Stored Program (RASP)]({{ site.baseurl }}/assets/rasp/headless-automation.png)

## Example

The bundled factorial source expects an input value, but does not define an input tape. Copy
`examples/rasp/factorial.rasp` to `factorial-input.rasp` in the installation directory, then add this line before
`org 5`:

```
<input> 5
```

Run the prepared file from the installation directory:

    ./emuStudio -cf config/RandomAccessStoredProgramRASP.toml --input-file factorial-input.rasp auto --no-gui

- emuStudio loads the computer config file `config/RandomAccessStoredProgramRASP.toml`
- the input file is the factorial example with its input tape defined
- (`auto`) automatic emulation will be executed
- (`--no-gui`) non-interactive mode will be set

The console reports progress similar to the following (plugin details and paths depend on the installation):

{:.code-example}
```
[INFO] Starting emulation automation...
[INFO] Emulating computer: Random-Access Stored Program (RASP)
[INFO] Compiling input file: factorial-input.rasp
[INFO] Compiler started working.
[INFO] Compilation finished.
[INFO] Resetting CPU...
[INFO] Running emulation...
[INFO] Starting logging symbols changes to a file: input_tape.out
[INFO] Starting logging symbols changes to a file: output_tape.out
[INFO] Normal stop
[INFO] Emulation completed
```

The run creates two files in the current working directory:

- `input_tape.out`: starts with the input symbols loaded during reset
- `output_tape.out`: records output symbols written by the program

With input `5`, `output_tape.out` contains `5! = 120` at position 0:

```
0 120
```

Each file is a text log. Every row has the format:

    position symbol

`position` is the zero-based symbol position on the tape, and `symbol` is the value written there. A position can occur
more than once in a log. RASP tapes are left-bounded, so positions start at 0.

## Headless settings by plugin

Use the keys in the corresponding compiler, CPU, memory, or device settings table. To override a value for one run, use [per-run settings]({{ site.baseurl }}/application/automation#override-plugin-settings). When the same device occurs more than once, use its zero-based position in the device list.

### `raspc-rasp`

There are no plugin-specific configuration keys for headless operation.

### `rasp-cpu`

There are no plugin-specific configuration keys for headless operation.

### `rasp-mem`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `imageName0` | — | Compiled RASP image to load initially. Type is string. |
| `dataFileName` | — | File of initial data words. Type is string. |
| `dataAddress` | `0` | First address for initial data words. Type is integer. |

### `abstract-tape`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `inputFileName` | — | Path to input symbols, one symbol per line. Type is string. |
| `outputFileName` | — | Path to the symbol output log. Type is string. |
