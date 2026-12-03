---
layout: default
title: Getting started
nav_order: 2
has_children: true
permalink: /getting_started/
---

{% include analytics.html category="developer_getting_started" %}

# Getting started

emuStudio is a Java Swing application with a virtual computer editor, source code editor, and debugger. At startup,
the user selects a computer configuration. The application loads and connects plugin instances according to that
configuration, then controls their execution through the debugger.

A virtual computer can have at most one compiler, one CPU, and one memory plugin, plus any number of device plugins.
Its design is inspired by the [von Neumann model][vonNeumann]{:target="_blank"}.

For plugin development, see [Plugin structure]({{ site.baseurl }}/plugin_basics/#plugin-structure),
[Third-party dependencies]({{ site.baseurl }}/plugin_basics/#third-party-dependencies), and
[Plugin dependencies]({{ site.baseurl }}/plugin_basics/#plugin-dependencies).

## Building the application and plugins

For a standard build, run emuStudio's Gradle 8.14.4 wrapper on **JDK 11**. Gradle uses a Java 11 toolchain for
compilation and tests. Run these commands from the emuStudio checkout.

{:.code-example}
```sh
export JAVA_HOME=/path/to/jdk-11
./gradlew build
```

The build compiles and tests the application and plugins using the published dependencies, as CI does.
`./gradlew doc` renders the repository's architecture documentation.

If Gradle reports that no Java 11 toolchain matches, check that the configured path points to a JDK containing `bin/javac`.
Run `./gradlew -q javaToolchains` to inspect discovered installations. This build does not configure automatic toolchain
downloads.

To build against a local emuLib checkout, use **JDK 17 or later** to run Gradle 9.0. This example uses JDK 21.
Keep JDK 11 available for emuStudio's compilation and tests.

{:.code-example}
```sh
JAVA_HOME=/path/to/jdk-21 ./gradlew -PemuLibPath=../emuLib build
```

The composite build substitutes compatible sibling sources for the published emuLib artifact. The normal build resolves
snapshots from the Central Portal snapshot repository and releases from Maven Central.
Use `-PcpuTestSuitePath=../cpu-testsuite` when developing against local CPU test helpers.
For public API details, use the [emuLib reference][emulib-javadoc]{:target="_blank"}.

## Build a development distribution

With JDK 11 selected, clone emuStudio and build the installation:

{:.code-example}
```sh
git clone --branch develop https://github.com/emustudio/emuStudio.git
cd emuStudio
./gradlew :application:installDist :application:distZip :application:distTar
```

On Windows, run `gradlew.bat` with the same tasks. If Gradle cannot find JDK 11, add
`-Porg.gradle.java.installations.paths=/path/to/jdk-11` with the installed JDK path.

Open `application/build/install/emuStudio/`, or unpack one of the archives in
`application/build/distributions/`. From the resulting emuStudio directory, run `./emuStudio` on Linux or
`emuStudio.bat` on Windows. The installation includes bundled configurations and examples. Supply the ROMs required
by the [Spectrum](/documentation/user/zxspectrum48k/) and [Space Invaders](/documentation/user/spaceinvaders/) guides.

## GitHub repositories

From architecture perspective, emuStudio is a family of [GitHub repositories][emustudio-github-all]{:target="_blank"}, a
combination of multiple sister projects:

- [emuStudio][emustudio-github]{:target="_blank"} - application and plugins
- [emuLib][emulib-github]{:target="_blank"} - a shared run-time library used by emuStudio and plugins. Javadoc is [here][emulib-javadoc]{:target="_blank"}.
- [Edigen][edigen-github]{:target="_blank"} - CPU instruction decoder and disassembler generator based on a specification file.
- [Edigen Gradle plugin][edigen-github-gradle]{:target="_blank"}
- [CPU testing suite][cpu-testsuite-github]{:target="_blank"} - a general unit-testing framework for testing CPU plug-ins. Tests are
  specified in a declarative way.
- [emuStudio website][website-github]{:target="_blank"}


[vonNeumann]: https://en.wikipedia.org/wiki/Von_Neumann_architecture

[emulib-github]: https://github.com/emustudio/emuLib
[emulib-javadoc]: {{ site.baseurl }}/emulib_javadoc/
[emustudio-github-all]: https://github.com/orgs/emustudio/repositories
[emustudio-github]: https://github.com/emustudio/emuStudio
[edigen-github]: https://github.com/emustudio/edigen
[edigen-github-gradle]: https://github.com/emustudio/edigen-gradle-plugin
[cpu-testsuite-github]: https://github.com/emustudio/cpu-testsuite
[website-github]: https://github.com/emustudio/emustudio.github.io
