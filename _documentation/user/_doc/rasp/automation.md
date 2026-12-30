---
layout: default
title: Automation
nav_order: 1
parent: RASP
permalink: /rasp/automation
---

{% include analytics.html category="RASP" %}

# Automation for Random-Access Stored Program (RASP)

Compile and run a RASP program with one command, and read its results in the console. This page shows a complete run,
then the ways to supply input and keep the output, and the settings of each plugin.

![Headless run of the division example, which prints 2 on the output tape]({{ site.baseurl }}/assets/rasp/headless-automation.png?capture=2)

## Example

Run the bundled division example from the emuStudio installation directory:

    ./emuStudio -cf config/RandomAccessStoredProgramRASP.toml -i examples/rasp/division.rasp auto --no-gui

- `-cf` selects the computer configuration file.
- `-i` selects the source file. emuStudio compiles it, loads it into memory, and resets the computer.
- `auto` runs the program without waiting for you.
- `--no-gui` keeps the run in the console.

The console first lists the plugins and the compiler messages. The run then ends as follows:

{:.code-example}
```
[INFO] Running emulation...
Input tape: 5 2
Output tape: 2
[INFO] Normal stop
[INFO] Instruction location = 0x007E
[INFO] Emulation completed
```

Each tape prints its numbers from cell 0, separated by spaces. Here, the program read `5` and `2` and wrote the integer
quotient `5 / 2 = 2`.

{: .tip}
A program with an endless loop never stops. Add `--waitmax 5000` after `auto` to stop it after 5 seconds.

The command returns `0` after a normal stop. It returns `1` if the source does not compile or the program fails, for
example by dividing by zero. See [exit status and log]({{ site.baseurl }}/application/automation#exit-status-and-log).

## Supply the input

You can supply the input numbers in the source or in a file:

- **In the source**. Write them in an [`<input>` line]({{ site.baseurl }}/rasp/raspc-rasp#input-section). The division
  example does this.
- **In a file**. Write one number on each line and set `input_file` of the input tape. The file takes precedence over
  the `<input>` line, so you can run one program with different data.

If you supply no input, `READ` stores `0`.

## Run with input and output files

The bundled factorial example has no `<input>` line, so it needs a file. The following steps compute the factorial of 5:

1. Create the file `in.txt` with one line:

   ```
   5
   ```

2. Set the input file on device 0, the input tape, and the output file on device 1, the output tape:

   ```sh
   ./emuStudio -cf config/RandomAccessStoredProgramRASP.toml -i examples/rasp/factorial.rasp auto --no-gui \
     --set 'device:0.input_file="in.txt"' \
     --set 'device:1.output_file="out.txt"'
   ```

3. Open `out.txt`. It contains the result, `120`.

Relative paths start in the directory where you run emuStudio. To keep the files for all runs, set them in the
[tape settings]({{ site.baseurl }}/ram/abstract-tape#configuration).

## Headless settings by plugin

The memory and the tapes have settings. To change one for a single run, use
[`--set`]({{ site.baseurl }}/application/automation#override-plugin-settings).

### `raspc-rasp`

There are no plugin-specific configuration keys for headless operation.

### `rasp-cpu`

There are no plugin-specific configuration keys for headless operation.

### `rasp-mem`

The target of `--set` is `memory`.

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `image` | — | Path to a compiled `.brasp` program, loaded when the computer opens, so it runs without its source. A relative path starts in `media/`. |
| `input_file` | — | Path to a text file with one number on each line, written over the program at each reset. A relative path starts in the current directory. |
| `input_address` | `0` | Address of the first number of `input_file`, from `0` to `65535`. |

### `abstract-tape`

Device 0 is the input tape and device 1 is the output tape.

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `input_file` | — | Path to a text file with one number on each line. The tape reads it at each reset. |
| `output_file` | — | Path to a text file. The tape saves its numbers there when the emulation stops. |
