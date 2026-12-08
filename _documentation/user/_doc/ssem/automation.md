---
layout: default
title: Automation
nav_order: 2
parent: SSEM
permalink: /ssem/automation
---

{% include analytics.html category="SSEM" %}

# Automation for Small Scale Experimental Machine (SSEM)

Run SSEM from the launcher when you want to automate a program or save its final state. Headless runs write the memory dump and registers to `ssem.out` in the working directory.

Set `cpu.outputFileName` to choose a different output path. Use `memory.imageName0` to boot a `.bssem` image or
`memory.dataFileName` and `memory.dataAddress` to supply initial data after compilation. See
[per-run settings]({{ site.baseurl }}/application/automation#override-plugin-settings).

![Headless emuStudio run for Small Scale Experimental Machine (SSEM)]({{ site.baseurl }}/assets/ssem/headless-automation.png)

## Example

Run the bundled addition example from the emuStudio installation directory. This command works without a display.

    ./emuStudio -cf config/SSEMBaby.toml --input-file examples/ssem/addition.ssem auto --no-gui

- computer configuration `config/SSEMBaby.toml` will be loaded
- input file for compiler is one of the standard examples
- (`auto`) automatic emulation will be executed
- (`--no-gui`) non-interactive mode will be set

The console reports compilation and execution progress:

{:.code-example}

```
[INFO] Starting emulation automation...
[INFO] Emulating computer: SSEM (Baby)
[INFO] Compiling input file: examples/ssem/addition.ssem
[INFO] Compiler started working.
[INFO] Compilation finished.
[INFO] Resetting CPU...
[INFO] Running emulation...
[INFO] Normal stop
[INFO] Emulation completed
```

The addition example computes `5 + 3`. The file `ssem.out` starts with the final accumulator and byte control address,
followed by a 32-line memory dump:

{:.code-example}
```
ACC=0x8
CI=0x18
```

The result is also stored in memory line 31. `CI=0x18` corresponds to line 6, containing the stop instruction.

## Headless settings by plugin

Use the keys in the corresponding compiler, CPU, memory, or device settings table. To override a value for one run, use [per-run settings]({{ site.baseurl }}/application/automation#override-plugin-settings). When the same device occurs more than once, use its zero-based position in the device list.

### `as-ssem`

There are no plugin-specific configuration keys for headless operation.

### `ssem-cpu`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `outputFileName` | `"ssem.out"` | Snapshot output file. Type is string. |

### `ssem-mem`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `imageName0` | — | Compiled SSEM image to load initially. Type is string. |
| `dataFileName` | — | File of initial data words. Type is string. |
| `dataAddress` | `0` | First address for initial data words. Type is integer. |

### `ssem-display`

There are no plugin-specific configuration keys for headless operation.
