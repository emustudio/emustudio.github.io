---
layout: default
title: Logging
nav_order: 7
parent: emuStudio Application
permalink: /application/logging
---

{% include analytics.html category="Application" %}

# Logging

emuStudio logs startup, plugin, and execution messages. The supplied configuration writes general messages to the
console, and automation messages also to a file. When reporting a problem, include the relevant messages, the computer
config file, and the steps needed to reproduce it.

## Save general messages to a file

Open the distribution's `logback.xml` and replace the `STDOUT` reference in the `<root>` section with `FILE`:

```xml
<root level="info">
    <appender-ref ref="FILE"/>
</root>
```

General messages are then appended to `logs/emuStudio.log`, relative to the current working directory. Keep both
appender references if you also want console output. The
[terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal) of emuStudio always writes to this
file, because its window occupies the console.

The supplied rolling policy keeps up to 10 days of archived logs, rolls each file at 5 MB, and limits archived logs
to 100 MB in total.

The command-line tools in `bin/`, for example `as-8086`, use `logback-tools.xml` instead. It shows only warnings and
errors on the console, and writes no files.

For other logging options, see the [Logback configuration manual][logback]{:target="_blank"}.

## Read the automation log

The supplied configuration also creates `logs/automation.log`. It records progress, compiler messages, the reason why
the CPU stopped, and the final instruction address. Starting emuStudio again overwrites the file, so copy it first to
retain the result.

Check this file and the devices' output when evaluating [automatic emulation]({{ site.baseurl }}/application/automation).
The exit status alone does not tell a finished program from one stopped by the time limit: both return `0`.

[logback]: http://logback.qos.ch/manual/configuration.html
