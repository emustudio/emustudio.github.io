---
layout: default
title: emuStudio Application
description: "emuStudio application guide — how to use the emulation platform, source code editor, debugger, and virtual computer designer."
nav_order: 2
has_children: true
has_toc: false
permalink: /application/
---

{% include analytics.html category="Application" %}

# emuStudio Application

Install emuStudio, open a virtual computer, and use its source editor and emulator. Each virtual computer supplies its own compiler, CPU, memory, and peripheral devices.

Use [Automation]({{ '/application/automation' | relative_url }}) to load, compile, and run from the command line.
See [Logging]({{ '/application/logging' | relative_url }}) for startup and plugin diagnostics.

## Install and launch emuStudio

Follow the [installation steps for your package](/download/#install-and-launch). Select a virtual computer when the
chooser opens.

## Examples and media

The Windows and macOS installers copy `examples/` and `media/` into the `emuStudio` folder under Documents. The
Flatpak copies them after each install or update. Open and edit the copies there. Updates add new files and keep the
files you changed. On Windows, the installer uses your current Documents location, including a redirected folder.
If you use Flatpak, put your own source and media files in the same folder so emuStudio can open them.

The original files stay with the package. Look in `%LOCALAPPDATA%\emuStudio` on Windows or in `Contents/Resources/`
inside the macOS app. The Flatpak keeps its originals in `/app/share/emustudio/` inside the sandbox. The portable
Linux archive keeps examples and media in `emuStudio/lib/app/`; edit them there. The ZIP and TAR releases without
bundled Java keep them in the unpacked archive.

## Command-line arguments

emuStudio has two sets of command-line arguments. The first set selects the virtual computer, source file, and user
interface. The second one belongs to the `automation` command and controls an automatic run.

### Select the computer and user interface

`--help` lists the arguments of emuStudio:

    $ ./emuStudio --help
    Usage: emuStudio [-hV] [-cl] [--no-gui] [--config-dir=DIR] [-i=FILE]
                     [--plugins-dir=DIR] [-cn=NAME | -cf=FILE | -ci=INDEX] [COMMAND]
    Universal emulation platform and framework
          -cl, --computers-list
                              list all existing virtual computers
          --config-dir=DIR    directory with emuStudio.toml and config/ (default:
                                EMUSTUDIO_CONFIG_DIR, or the installation)
      -h, --help              Show this help message and exit.
      -i, --input-file=FILE   input file name (source code)
          --no-gui            no windows: a text UI in the terminal, or console
                                input/output with automation
          --plugins-dir=DIR   directory with compiler/, cpu/, memory/ and device/
                                (default: EMUSTUDIO_PLUGINS_DIR, or the
                                installation)
      -V, --version           Print version information and exit.
    Virtual computer
          -cf, --computer-file=FILE
                              virtual computer configuration file
          -ci, --computer-index=INDEX
                              virtual computer index (see -cl for options)
          -cn, --computer-name=NAME
                              virtual computer name (see -cl for options)
    Commands:
      automation, auto  run emulation automation

Choose at most one virtual computer with `-cn`, `-cf`, or `-ci`. Without it, emuStudio shows the computers to choose
from. For example, this command opens a source file in MITS Altair8800:

    ./emuStudio -cn "MITS Altair8800" -i hello.asm

The user interface depends on `--no-gui` and `automation`:

| Arguments | User interface |
|:--|:--|
| none | [Main window]({{ '/application/main-window' | relative_url }}) |
| `--no-gui` | [Text version in the terminal]({{ '/application/main-window#work-in-a-terminal' | relative_url }}) |
| `automation` | Windows of memory and devices, with a progress window |
| `automation --no-gui` | Console input and output only |

`--config-dir DIR` and `--plugins-dir DIR` select the configuration and plugin roots. See
[configuration and plugin roots]({{ site.baseurl }}/application/configuration-file#configuration-and-plugin-roots)
for environment variables and path resolution.

### Control an automatic run

The `automation` command, or `auto` for short, has its own help:

    $ ./emuStudio auto --help
    Usage: emuStudio automation [-hV] [--no-gui] [--config-dir=DIR]
                                [--format=FORMAT] [-p=ADDRESS] [--plugins-dir=DIR]
                                [-w=MILLIS] [--set=TARGET.KEY=VALUE]...
    run emulation automation
          --config-dir=DIR    directory with emuStudio.toml and config/ (default:
                                EMUSTUDIO_CONFIG_DIR, or the installation)
          --format=FORMAT     output file format of the compiler, given by its
                                extension, e.g. hex or bin
      -h, --help              Show this help message and exit.
          --no-gui            no windows: a text UI in the terminal, or console
                                input/output with automation
      -p, --program-location=ADDRESS
                              address where the CPU starts
          --plugins-dir=DIR   directory with compiler/, cpu/, memory/ and device/
                                (default: EMUSTUDIO_PLUGINS_DIR, or the
                                installation)
          --set=TARGET.KEY=VALUE
                              plugin setting for this run only (repeatable). TARGET
                                is compiler, cpu, memory or device:<index, name or
                                ID>; VALUE is a TOML literal
      -V, --version           Print version information and exit.
      -w, --waitmax=MILLIS    limit emulation time to max MILLIS (force kill
                                afterwards)

{: .warning}
Put `-i`, `-cn`, `-cf`, `-ci`, and `-cl` before `auto`. Only `--no-gui`, `--config-dir`, and `--plugins-dir` work on
either side of it.

See [automation]({{ site.baseurl }}/application/automation) for examples, program input and output, the time limit, and
the exit status.
