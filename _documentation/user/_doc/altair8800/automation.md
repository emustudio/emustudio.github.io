---
layout: default
title: Automation
nav_order: 2
parent: MITS Altair8800
permalink: /altair8800/automation
---

{% include analytics.html category="Altair8800" %}

# Automation

Automate the Altair to compile and run a program from the launcher. Choose interactive mode for a terminal window or headless mode to supply input and collect output through files.

In case of the non-interactive mode (`--no-gui` flag set in the command line), the input and output of the terminal
ADM-3A will be redirected to files, instead of terminal GUI. The input/output file names are configurable, please refer
to [ADM-3A terminal documentation]({{ site.baseurl }}/altair8800/adm3a-terminal#configuration-file).

## Example

In this example we will run a non-interactive automatic emulation. Input for the terminal will be stored in a default
file name `adm3A-terminal.in`. The content of the file must be prepared in the advance, e.g.:

{:.code-example}
```
Hello, world!

```

{: .note}
> Do not forget to keep the last EOL character!

The following command will start the virtual computer and run "reverse text" program on it:

    ./emuStudio -cf config/MITSAltair8800.toml --input-file examples/altair8800/8080/reverse.asm auto --no-gui

- emuStudio opens the MITS Altair8800 virtual computer from the computer config file `config/MITSAltair8800.toml`
- input file for compiler is one of the examples
- (`auto`) automatic emulation will be executed
- (`--no-gui`) non-interactive mode will be set

After the program finishes, emuStudio is closed. The program output will be in the file `adm3A-terminal.out`:

{:.code-example}
```
Reversed text ...

Enter text: Hello, world!

!dlrow ,olleH
```

The console reports emulation progress. Logging prefixes and plugin details depend on the logging configuration:

{:.code-example}
```
[INFO] [88-SIO, device=LSI ADM-3A terminal] Device was attached
[INFO] Starting emulation automation...
[INFO] Emulating computer: MITS Altair8800
[INFO] Compiling input file: examples/altair8800/8080/reverse.asm
[INFO] Compiler started working.
[INFO] Compilation finished.
[INFO] Resetting CPU...
[INFO] Running emulation...
[INFO] Normal stop
[INFO] Emulation completed
```
