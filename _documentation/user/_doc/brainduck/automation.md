---
layout: default
title: Automation
nav_order: 2
parent: BrainDuck
permalink: /brainduck/automation
---

{% include analytics.html category="BrainDuck" %}

# Automation for BrainDuck

Compile and run a brainfuck program with one command, and read its output in the console. This page shows a complete run,
then the ways to supply input and keep the output, and the settings of each plugin.

![Headless run of the hello1 example, which prints Hello, World! in the console]({{ site.baseurl }}/assets/brainduck/headless-automation.png)

## Example

Run the bundled greeting from the emuStudio installation directory:

    ./emuStudio -cf config/BrainDuck.toml -i examples/brainduck/hello1.b auto --no-gui

- `-cf` selects the computer configuration file.
- `-i` selects the source file. emuStudio compiles it, loads it into memory, and resets the computer.
- `auto` runs the program without waiting for you.
- `--no-gui` keeps the run in the console. Without it, the terminal window opens and you can type the input there.

On Windows, use `.\emuStudio.bat` in place of `./emuStudio`.

The console first lists the plugins and the compiler messages. The run then ends as follows:

{:.code-example}
```
[INFO] Running emulation...
Hello, World![INFO] Normal stop
[INFO] Instruction location = 0x016F
[INFO] Emulation completed
```

The log follows the greeting on the same line because this program does not print a line end.

{: .tip}
A program with an endless loop never stops. Add `--waitmax 5000` after `auto` to stop it after 5 seconds.

The command returns `0` after a normal stop or an expired time limit, and `1` if the program fails, for example because of
an unmatched bracket. See
[exit status and log]({{ site.baseurl }}/application/automation#exit-status-and-log).

<span id="non-interactive-mode"></span>

## Supply the input

The terminal reads the console by default. You can type the input, send it through a pipe, or read it from a file:

- **Console**. Type a line and press <kbd>Enter</kbd>. To end the input, press <kbd>Ctrl</kbd>+<kbd>D</kbd> on Linux and
  macOS, or <kbd>Ctrl</kbd>+<kbd>Z</kbd> and <kbd>Enter</kbd> on Windows.
- **Pipe**. Send the output of another command to emuStudio. The input ends with the last byte.
- **File**. Set `input_file` of the terminal. The input ends with the last byte of the file.

For example, the following command factors the number 12:

```sh
echo 12 | ./emuStudio -cf config/BrainDuck.toml -i examples/brainduck/factor.b auto --no-gui
```

The program prints `12: 2 2 3`.

After the input ends, each `,` stores 0. See
[end-of-file behavior]({{ site.baseurl }}/brainduck/compiler#end-of-file-behavior).

{: .warning}
Many brainfuck programs expect a line feed (ASCII 10) at the end of a line. The terminal does not convert files, so save
them with Unix line ends.

## Keep the output

The output of the program goes to the standard output and the log goes to the standard error, so you can separate them:

```sh
./emuStudio -cf config/BrainDuck.toml -i examples/brainduck/mandelbrot.b auto --no-gui > mandelbrot.txt
```

The file `mandelbrot.txt` contains only the picture. To write the output to a file without redirection, set `output_file`.

## Run with input and output files

The following steps factor a number with files instead of the console:

1. Create the file `in.txt` with one line:

   ```
   12
   ```

2. Set both files of the terminal for this run:

   ```sh
   ./emuStudio -cf config/BrainDuck.toml -i examples/brainduck/factor.b auto --no-gui \
     --set 'device:VT100-terminal.input_file="in.txt"' \
     --set 'device:VT100-terminal.output_file="out.txt"'
   ```

3. Open `out.txt`. It contains `12: 2 2 3`.

Relative paths start in the directory where you run emuStudio. To keep the files for all runs, set them in the
[terminal settings]({{ site.baseurl }}/brainduck/terminal#configuration).

## Headless settings by plugin

Only the memory and the terminal have settings. To change one for a single run, use
[`--set`]({{ site.baseurl }}/application/automation#override-plugin-settings).

### `brainc-brainduck`

There are no plugin-specific configuration keys for headless operation.

### `brainduck-cpu`

There are no plugin-specific configuration keys for headless operation.

### `byte-mem`

BrainDuck programs normally use the default values. The target of `--set` is `memory`.

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `size` | `"64K"` | Memory size in bytes: a number from 1 to 16M with an optional suffix `K` or `M`, for example `"48K"`, `"1M"`, or `"0x4000"`. |
| `banks` | `1` | Number of banks, 1–256. |
| `common_boundary` | `0` | First address shared by all banks. |
| `images` | empty | List of files to load at start. Relative paths start in `media/`. |
| `image_addresses` | empty | List of load addresses for binary images. |
| `image_banks` | empty | List of banks for the images. |
| `rom_starts` | empty | List of the first addresses of ROM ranges. |
| `rom_ends` | empty | List of the last addresses of ROM ranges. |

### `vt100-terminal`

The target of `--set` is `device:VT100-terminal`.

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `input_file` | `"-"` | Path to a file with the input, or `"-"` for the console. |
| `output_file` | `"-"` | Path to a file for the output, or `"-"` for the console. |
| `columns` | `80` | Number of columns. The bundled computer sets `130`. |
| `rows` | `24` | Number of rows. The bundled computer sets `50`. |
| `enter_key` | `"LF"` | Character that the <kbd>Enter</kbd> key sends: `"LF"` or `"CR"`. It does not change bytes from a file or the console. |
| `window_title` | (empty) | Title of the window. It has no effect without windows. |

The columns and rows do not change the console output, which contains the bytes exactly as the program writes them.
