---
layout: default
title: Automation and console
nav_order: 6
parent: Plugin basics
permalink: /plugin_basics/automation
---

{% include analytics.html category="developer" %}

# Automation and console

Automation compiles a program, runs it, and exits, without any interaction with the user. People use it to test their
programs and to run emuStudio from scripts. This page shows a run from the point of view of a plugin, explains what the
plugin must do to support it, and describes the console through which it talks to the outside world. Users find all
options in [Automation][userAutomation]{:target="_blank"}.

## What happens in a run

This command runs a program on the SSEM computer without any window:

{:.code-example}
```bash
./emuStudio --no-gui -cn "SSEM (Baby)" -i examples/ssem/addition.ssem automation --waitmax 5000
```

emuStudio goes through these steps:

1. It constructs all plugins and asks each of them with `isAutomationSupported()`. One `false` ends the run.
2. It initializes the plugins. With a GUI, it also calls `showGUI()` of memories and devices which have a window.
3. It compiles the input file and loads the program to the memory.
4. It resets the computer and starts the CPU.
5. It waits until the CPU stops, or until the time given by `--waitmax` passes.
6. It destroys the plugins and exits. The exit code is `0` if the CPU stopped normally or the time passed, `1` if the run
   failed, and `2` if the command line was wrong.

Log messages go to the standard error output, and the standard output belongs to plugins. The output of the command
above is therefore only the picture from the SSEM display:

```
00 ................................
01 #.###.........#.................
02 .####..........#................
...
31 ...#............................
```

The SSEM CPU also writes its registers and the memory to the file `ssem.out` in the current directory.

## Support automation

A plugin supports automation when it can work without a user. Return `true` from `isAutomationSupported()` if the plugin
meets these conditions:

- *It gets its input without the user*, from a file given in [settings]({{ site.baseurl }}/plugin_basics/settings) or
  from the console.
- *It writes its output without a window*, to a file or to the console.
- *It works even if nobody calls `showGUI()`*, because in automation without a GUI there is no window.
- *It does not wait on the emulation thread.* The CPU could not stop then.

Dialogs need no special care. In automation they do not wait: messages are logged and questions get an empty answer.

Many plugins need no other code. A plugin which behaves differently in automation asks for the run mode. For example, the
SSEM CPU writes its registers and the memory to the file from its setting `output_file`, but only in automation. These
modes exist:

{:.table-responsive}
{:.table .table-stripped}
|---
| `RunMode` | `isGui()` | `isAutomation()` | Started by
|-|-|-|-
| `GUI` | yes | no | `./emuStudio`
|---
| `CLI` | no | no | `./emuStudio --no-gui`
|---
| `GUI_AUTO` | yes | yes | `./emuStudio … automation`
|---
| `CLI_AUTO` | no | yes | `./emuStudio --no-gui … automation`
|===

## Write to the console

`applicationApi.getConsole().out()` is the standard output of emuStudio, shared by all plugins. Each `write` call is
atomic, so write a whole line or picture at once.

The SSEM display prints its picture when the CPU stops. In `initialize()`, it registers a listener:

{:.code-example}
```java
if (applicationApi.getRunMode() == RunMode.CLI_AUTO) {
    applicationApi.getMachineControl().addRunStateListener(this::printWhenStopped);
}
```

The listener remembers that the CPU was running, and prints the picture after the run:

{:.code-example}
```java
private void printWhenStopped(CPU.RunState state) {
    if (state == CPU.RunState.STATE_RUNNING) {
        running.set(true);
    } else if (running.getAndSet(false)) {
        try {
            applicationApi.getConsole().out().write(crt.toText().getBytes(StandardCharsets.UTF_8));
        } catch (IOException e) {
            LOGGER.error("Cannot write the picture of the CRT", e);
        }
    }
}
```

{: .warning }
> The console exists only in automation. In other modes `getConsole()` throws `IllegalStateException`.

## Read from the console

`applicationApi.getConsole().in()` is the standard input. Every plugin gets its own copy of the whole input, so two
terminals do not steal characters from each other.

Reading blocks until data come. Read the console in a thread of the plugin and pass data to the emulation thread with a
queue:

{:.code-example}
```java
private void readConsole() {
    try {
        InputStream input = applicationApi.getConsole().in();
        for (int key = input.read(); key != -1; key = input.read()) {
            keys.put((byte) key);
        }
    } catch (InterruptedException | InterruptedIOException e) {
        // the computer is closing
    } catch (IOException e) {
        applicationApi.getDialogs().showError("Cannot read the console: " + e.getMessage(), "Terminal");
    } finally {
        inputEnded = true;
    }
}
```

`initialize()` starts the thread and `destroy()` interrupts it. [Device]({{ site.baseurl }}/device/#exchange-data-with-a-cpu)
shows the rest of this terminal, including what the CPU gets when the input ends.

A reset must not clear characters which came from the console, because they cannot be read again. emuStudio resets the
computer just before the run.

[userAutomation]: https://www.emustudio.net/documentation/user/application/automation
