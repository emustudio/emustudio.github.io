---
layout: default
title: Getting started
nav_order: 1
has_children: true
permalink: /getting_started/
---

{% include analytics.html category="developer_getting_started" %}

# Getting started

This guide is for people who want to build emuStudio from source, or write plugins for it. This page explains what
emuStudio consists of, how to build it, and where to find its repositories.

emuStudio is a Java application with an editor of virtual computers, a source code editor, and a debugger. It runs in a
window or in a terminal. At startup, the user selects a computer configuration. emuStudio loads plugins from the
configuration, connects them together, and controls them with the debugger.

A virtual computer can have at most one compiler, one CPU, and one memory plugin, plus any number of device plugins.
Its design is inspired by the [von Neumann model][vonNeumann]{:target="_blank"}.

To write your first plugin, start with [Plugin basics]({{ site.baseurl }}/plugin_basics/). Then continue with the chapter
for the type of your plugin: a [compiler]({{ site.baseurl }}/compiler/), a [CPU]({{ site.baseurl }}/cpu/),
a [memory]({{ site.baseurl }}/memory/), or a [device]({{ site.baseurl }}/device/).

## Building the application and plugins

You need JDK 11 or later. The code is always compiled for Java 11, so use only its language features and classes.

1. Get the source code. For a released version, add its tag, for example `--branch RELEASE-XXX`:

   {:.code-example}
   ```sh
   git clone https://github.com/emustudio/emuStudio.git
   cd emuStudio
   ```

2. Build and test everything. On Windows, use `gradlew.bat`:

   {:.code-example}
   ```sh
   ./gradlew build
   ```

3. Install emuStudio to a directory:

   {:.code-example}
   ```sh
   ./gradlew :application:installDist
   ```

4. Start it with `emuStudio`, or `emuStudio.bat` on Windows:

   {:.code-example}
   ```sh
   application/build/install/emuStudio/emuStudio
   ```

The dialog with virtual computers appears. The directory contains all bundled plugins, computer configurations, and
examples. Some computers need ROMs, which emuStudio cannot include. Each of them has a `README.md`
in its directory in `media/`, which says which files it needs.

These tasks are useful too:

{:.table-responsive}
{:.table .table-stripped}
|---
| Task | Result
|-|-
| `:plugins:cpu:ssem-cpu:build` | Builds and tests one plugin
|---
| `:application:distZip`, `:application:distTar` | Archives in `application/build/distributions`
|---
| `:application:releaseDist` | The same archives for a release. It fails if emuStudio uses a `SNAPSHOT` version of a library
|---
| `doc` | Architecture of emuStudio as HTML in `docs/output`
|===

### Build with local libraries

A change in emuStudio sometimes needs a change in a library, for example in emuLib. You do not have to publish the
library. Tell Gradle where its source code is:

{:.code-example}
```sh
./gradlew -PemuLibPath=../emuLib build
```

Gradle then builds emuLib together with emuStudio. emuLib needs JDK 17 or later for this. There is a property for each
library:

{:.table-responsive}
{:.table .table-stripped}
|---
| Property | Library
|-|-
| `emuLibPath` | emuLib
|---
| `edigenPath` | Edigen
|---
| `edigenPluginPath` | Edigen Gradle plugin
|---
| `cpuTestSuitePath` | CPU testing suite
|===

## GitHub repositories

- [emuStudio][emustudio-github]{:target="_blank"} - application and plugins
- [emuLib][emulib-github]{:target="_blank"} - a shared run-time library used by emuStudio and plugins. Javadoc is [here][emulib-javadoc]{:target="_blank"}.
- [Edigen][edigen-github]{:target="_blank"} - CPU instruction decoder and disassembler generator based on a specification file.
- [Edigen Gradle plugin][edigen-github-gradle]{:target="_blank"} - runs Edigen from a Gradle build.
- [CPU testing suite][cpu-testsuite-github]{:target="_blank"} - a general unit-testing framework for testing CPU plugins. Tests are
  specified in a declarative way.
- [emuStudio website][website-github]{:target="_blank"} - this documentation and the website.

## Publications

<!-- vale Vale.Terms = NO -->

|---
| emuStudio version | Year | Reference
|-|-|-
| 0.40 | 2020 | [Development of ATmega 328P micro-controller emulator for educational purposes][atmega-2020]{:target="_blank"}
|---
| 0.39 | 2017 | [RASP Abstract Machine Emulator — Extending the emuStudio Platform][rasp-2017]{:target="_blank"}
|---
| 0.38 | 2012 | [An instruction decoder and disassembler generator for EmuStudio platform][edigen-2012]{:target="_blank"} - Proceeding of the Faculty of Electrical Engineering and Informatics of the Technical University of Košice. Page 660-663. ISBN 978-80-553-0890-6
|---
| 0.36-rc1 | 2010 | [Preserving host independent emulation speed][cse-2010]{:target="_blank"}
|---
| 0.36-rc1 | 2010 | [Standardization of computer emulation][standard-2010]{:target="_blank"}
|---
| 0.36-rc1 | 2010 | [Communication model of emuStudio emulation platform][model-2010]{:target="_blank"}
|---
| 3.6b1 | 2008 | [Software-based CPU emulation][emulation-2008]{:target="_blank"}
|===

<!-- vale Vale.Terms = YES -->


[vonNeumann]: https://en.wikipedia.org/wiki/Von_Neumann_architecture

[emulib-github]: https://github.com/emustudio/emuLib
[emulib-javadoc]: {{ site.baseurl }}/emulib_javadoc/
[emustudio-github]: https://github.com/emustudio/emuStudio
[edigen-github]: https://github.com/emustudio/edigen
[edigen-github-gradle]: https://github.com/emustudio/edigen-gradle-plugin
[cpu-testsuite-github]: https://github.com/emustudio/cpu-testsuite
[website-github]: https://github.com/emustudio/emustudio.github.io

[atmega-2020]: https://www.researchgate.net/publication/349929732_Development_of_ATmega_328P_micro-controller_emulator_for_educational_purposes
[rasp-2017]: https://www.researchgate.net/publication/320277321_RASP_ABSTRACT_MACHINE_EMULATOR_-_EXTENDING_THE_EMUSTUDIO_PLATFORM
[edigen-2012]: https://dusan.medved.website.tuke.sk/APVV/APVV-0385-07/clanky/Bena4.pdf
[standard-2010]: https://ieeexplore.ieee.org/document/5423733
[model-2010]: https://www.researchgate.net/publication/220482121_Communication_model_of_emuStudio_emulation_platform
[emulation-2008]: http://www.aei.tuke.sk/papers/2008/4/08_Simonak.pdf
[cse-2010]: {{ site.baseurl }}/assets/published/preserving-speed.pdf
