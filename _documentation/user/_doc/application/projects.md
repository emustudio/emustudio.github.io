---
layout: default
title: Projects
nav_order: 6.2
parent: emuStudio Application
permalink: /application/projects
---

{% include analytics.html category="Application" %}

# Projects

A project is a folder with the source files of one program. Its file `project.emu` names the main file, which
emuStudio compiles. With a project, you can edit an included file and compile the whole program without switching
tabs.

## Create or open a project

Use the **Project** menu:

|---
| Command | What it does
|-|-
| **New Project...** | Choose a folder. emuStudio writes `project.emu` there and opens the project. If the folder already has `project.emu`, emuStudio opens it.
| **Open Project...** | Choose a `project.emu` file. emuStudio closes the open project and opens the main file.
| **Close Project** | Close the tabs of files in the project folder. Tabs of other files stay open.
| **Set current file as main** | Make the active file the main file. Save it in the project folder first.
| **Compile** | Save the changed files and compile the main file.
| **Reopen last project at startup** | Open the last project when emuStudio starts. It is on by default.
|---

Only one project is open at a time. The window title shows its name. Closing a project with unsaved files asks to save
them; **Cancel** keeps the project open. When emuStudio exits, the project stays the last one, so the next start
opens it again. **Close Project** forgets it.

## Compile a project

The compile button reads **Save & Compile** with the name of the main file. Compilation saves every changed file that
has a name and compiles the main file, whichever tab is active. If the main file is not set or is missing, emuStudio asks
which file to compile and remembers it as the main file.

If the compilation fails, emuStudio opens the file of the first error and moves the caret to it.

Without a project, the button reads **Save & Compile source file** and compiles the active file.

## The project file

`project.emu` is a [TOML](https://toml.io/) file:

```toml
name = "Hello"
main = "src/hello.asm"
```

|---
| Key | Description
|-|-
| `name` | Name of the project. Without it, the project has the name of its folder.
| `main` | Path of the main file, relative to the project folder. Use `/` between folders. The file must be inside the project folder.
|---

emuStudio keeps comments and other keys when it saves the file.

## Search order of included files {#include-search-order}

An `INCLUDE` with a relative path is searched in these folders, in this order:

1. the folder of the file which contains the directive;
2. the project folder, when a project is open;
3. the [standard library](#standard-library).

**Ctrl+click** (**Cmd+click** on macOS) on an include path in the editor opens the file the compiler would use.
Automation and the terminal version search the folder of the file and then the standard library. The command-line
assemblers have their own options, see [as-8080]({{ site.baseurl }}/altair8800/as-8080#search-order-of-included-files),
[as-z80]({{ site.baseurl }}/altair8800/as-z80#search-order-of-included-files) and
[as-8086]({{ site.baseurl }}/ibmpcxt/as-8086#include-source-files).

## Standard library

The `stdlib` folder in the emuStudio installation has routines for the terminal of the Altair 8800. Its 88-SIO board
uses port `10h` for status and `11h` for data.

|---
| File | Routine
|-|-
| `8080/altair/getchar.inc`, `z80/altair/getchar.inc` | `getchar` waits for a key, echoes it, and returns it in `A`.
| `8080/altair/getline.inc`, `z80/altair/getline.inc` | `getline` reads a line to the address in `DE` and ends it with `10`, `13`, `0`.
| `8080/altair/putchar.inc`, `z80/altair/putchar.inc` | `putchar` prints the character in `A`.
| `8080/altair/putstr.inc`, `z80/altair/putstr.inc` | `putstr` prints the string at the address in `HL`, which ends with `0`.
| `8080/altair/newline.inc`, `z80/altair/newline.inc` | `newline` prints `10`, `13`. Include `putchar.inc` too.
|---

Each file starts with a comment that lists the registers it uses. Put the includes after the code of the program, so
the routines are not executed at the start:

```asm
    lxi sp, 0FF00h ; stack in writable memory
    lxi h, text
    call putstr
    hlt

text: db 'Hello', 0

include '8080/altair/putstr.inc'
```

A file of the same name in the folder of the program or in the project folder comes first, so a project can replace a
library routine.
