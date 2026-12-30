---
layout: default
title: Automation
nav_order: 1
parent: RAM
permalink: /ram/automation
---

{% include analytics.html category="RAM" %}

# Automation for Random Access Machine (RAM)

Compile and run a RAM program with one command, and read its results in the console. This page shows a complete run, then
the ways to supply input and keep the output, and the settings of each plugin.

![Headless run of the factorial example, which prints 40320 on the output tape]({{ site.baseurl }}/assets/ram/headless-automation.png)

## Example

Run the bundled factorial example from the emuStudio installation directory:

    ./emuStudio -cf config/RandomAccessMachineRAM.toml -i examples/ram/factorial.ram auto --no-gui

- `-cf` selects the computer configuration file.
- `-i` selects the source file. emuStudio compiles it, loads it into program memory, and resets the computer.
- `auto` runs the program without waiting for you.
- `--no-gui` keeps the run in the console.

The console first lists the plugins and the compiler messages. The run then ends as follows:

{:.code-example}
```
[INFO] Running emulation...
Registers: 0 1 40320
Input tape: 8
Output tape: 40320
[INFO] Normal stop
[INFO] Instruction location = 0x0011
[INFO] Emulation completed
```

Each tape prints its symbols from cell 0, separated by spaces. An underscore (`_`) stands for an empty cell. Here, the
program read `8` and wrote `8! = 40320`.

{: .tip}
A program with an endless loop never stops. Add `--waitmax 5000` after `auto` to stop it after 5 seconds.

The command returns `0` after a normal stop. It returns `1` if the source does not compile or the program fails, for
example by dividing by zero. See [exit status and log]({{ site.baseurl }}/application/automation#exit-status-and-log).

## Supply the input

You can supply the input symbols in the source or in a file:

- **In the source**. Write them in an [`<input>` line]({{ site.baseurl }}/ram/ramc-ram#input-section). The factorial
  example does this.
- **In a file**. Write one symbol on each line and set `input_file` of the input tape. The file takes precedence over
  the `<input>` line, so you can run one program with different data.

## Run with input and output files

The following steps compute the factorial of 7 without changing the example:

1. Create the file `in.txt` with one line:

   ```
   7
   ```

2. Set the input file on device 1, the input tape, and the output file on device 2, the output tape:

   ```sh
   ./emuStudio -cf config/RandomAccessMachineRAM.toml -i examples/ram/factorial.ram auto --no-gui \
     --set 'device:1.input_file="in.txt"' \
     --set 'device:2.output_file="out.txt"'
   ```

3. Open `out.txt`. It contains the result, `5040`.

Relative paths start in the directory where you run emuStudio. To keep the files for all runs, set them in the
[tape settings]({{ site.baseurl }}/ram/abstract-tape#configuration).

## Headless settings by plugin

The memory and the tapes have settings. To change one for a single run, use
[`--set`]({{ site.baseurl }}/application/automation#override-plugin-settings).

### `ramc-ram`

There are no plugin-specific configuration keys for headless operation.

### `ram-cpu`

There are no plugin-specific configuration keys for headless operation.

### `ram-mem`

The target of `--set` is `memory`.

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `image` | — | Path to a compiled `.bram` program, loaded when the computer opens, so it runs without its source. A relative path starts in `media/`. |

### `abstract-tape`

Device 0 is the registers tape, 1 is the input tape, and 2 is the output tape.

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `input_file` | — | Path to a text file with one symbol on each line. The tape reads it at each reset. |
| `output_file` | — | Path to a text file. The tape saves its symbols there when the emulation stops. |
