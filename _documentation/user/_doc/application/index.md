---
layout: default
title: emuStudio Application
description: "emuStudio application guide — how to use the emulation platform, source code editor, debugger, and virtual computer designer."
nav_order: 2
has_children: true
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

On the first desktop launch from a package with bundled Java, emuStudio copies `examples/` and `media/` into the
`emuStudio` folder under Documents. Open and edit the copies there. Updates preserve your existing files. On Windows,
emuStudio uses your current Documents location, including a redirected folder.
If you use Flatpak, put your own source and media files in the same folder so emuStudio can open them.

The original files stay with the package. Look in the Windows installation folder, in `Contents/Resources/`
inside the macOS app, or in `emuStudio/lib/app/` in the portable Linux archive. The Flatpak keeps its originals
in `/app/share/emustudio/` inside the sandbox. The ZIP and TAR releases without bundled Java keep the originals in
the unpacked archive.

On Linux, look under `/usr/share/emustudio/` for a distribution package or `/usr/local/share/emustudio/` for a local
system installation.

## Command-line arguments

emuStudio accepts several command line arguments. Their description is accessible with `--help` argument:

    $ ./emuStudio --help
    Usage: emuStudio [-hV] [-cl] [-cf=FILE] [-ci=INDEX] [-cn=NAME]
                     [--config-dir=DIR] [-i=FILE] [--plugins-dir=DIR] [COMMAND]
    Universal emulation platform and framework
          -cf, --computer-file=FILE
                              virtual computer configuration file
          -ci, --computer-index=INDEX
                              virtual computer index (see -cl for options)
          -cl, --computers-list
                              list all existing virtual computers
          -cn, --computer-name=NAME
                              virtual computer name (see -cl for options)
          --config-dir=DIR    configuration base directory
      -h, --help              Show this help message and exit.
      -i, --input-file=FILE   input file name (source code)
          --plugins-dir=DIR   plugin base directory
      -V, --version           Print version information and exit.
    Commands:
      automation, auto  run emulation automation

`--config-dir DIR` and `--plugins-dir DIR` select the configuration and plugin roots. See
[configuration and plugin roots]({{ site.baseurl }}/application/configuration-file#configuration-and-plugin-roots)
for environment variables and path resolution.

Automation command has its own usage:

    $ ./emuStudio auto --help
    Usage: emuStudio automation [-hV] [-cl] [--[no-]gui] [-cf=FILE] [-ci=INDEX]
                                [-cn=NAME] [--config-dir=DIR] [-i=FILE]
                                [-p=LOCATION] [--plugins-dir=DIR] [-w=MILLIS]
    run emulation automation
          -cf, --computer-file=FILE
                              virtual computer configuration file
          -ci, --computer-index=INDEX
                              virtual computer index (see -cl for options)
          -cl, --computers-list
                              list all existing virtual computers
          -cn, --computer-name=NAME
                              virtual computer name (see -cl for options)
          --config-dir=DIR    configuration base directory
          --[no-]gui          show/don't show GUI during automation
      -h, --help              Show this help message and exit.
      -i, --input-file=FILE   input file name (source code)
      -p, --program-location=LOCATION
                              program start location
          --plugins-dir=DIR   plugin base directory
      -V, --version           Print version information and exit.
      -w, --waitmax=MILLIS    wait at most MILLIS for the running CPU to stop

Place inherited options such as `--input-file` or `--computer-name` on either side of `auto`. Specify each option once and
choose at most one computer selector (`-cf`, `-ci`, or `-cn`).

The wait limit applies to CPU execution. When it expires, emuStudio stops the CPU, waits for plugin cleanup, and closes
the virtual computer. See [automation]({{ site.baseurl }}/application/automation) for timeout behavior,
program start addresses, and interpreting the logs.
