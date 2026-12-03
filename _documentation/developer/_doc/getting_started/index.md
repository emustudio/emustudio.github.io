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

Each plugin is a JAR file. Bundle private libraries in that JAR and declare
[dependencies on other plugins]({{ site.baseurl }}/plugin_basics/#plugin-dependencies) in its manifest.
emuStudio supplies these shared libraries on the classpath.

- [emuLib][emulib-github]{:target="_blank"} (Maven [here][emulib-maven]{:target="_blank"})
- [ANTLR4 runtime][antlr-runtime]{:target="_blank"}
- [SLF4J logging][slf4j]{:target="_blank"}
- [Picocli][picoli]{:target="_blank"} for command-line parsing

Plugins use these application services.

- plugin configuration management through [PluginSettings][pluginSettings]{:target="_blank"}
- context registration and lookup through `ApplicationApi.getContextPool()`
- communication with emuStudio through [ApplicationApi][applicationApi]{:target="_blank"}

Plugin constructors receive a plugin ID, `ApplicationApi`, and `PluginSettings`. emuStudio supports a **compiler** that
produces code for emulated memory, a **CPU** emulator, **memory**, and **devices**. A computer can have at most one compiler,
CPU, and memory plugin, and any number of devices. Its basic model is inspired by the
[von Neumann model][vonNeumann]{:target="_blank"}.

Each plugin implements the emuLib API and is installed in the corresponding emuStudio subdirectory.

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

emuStudio 0.50 uses `net.emustudio:emulib:12.1.0`. emuLib's Gradle 9.0 wrapper and local sibling builds require
**JDK 17 or later** to run Gradle. This example uses JDK 21. Keep JDK 11 available for emuStudio's compilation and tests.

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


[antlr-runtime]: https://www.antlr.org/
[slf4j]: https://www.slf4j.org/
[picoli]: https://picocli.info/
[pluginSettings]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/application/settings/PluginSettings.html
[applicationApi]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/application/ApplicationApi.html
[vonNeumann]: https://en.wikipedia.org/wiki/Von_Neumann_architecture

[emulib-maven]: https://central.sonatype.com/artifact/net.emustudio/emulib
[emulib-github]: https://github.com/emustudio/emuLib
[emulib-javadoc]: {{ site.baseurl }}/emulib_javadoc/
[emustudio-github-all]: https://github.com/orgs/emustudio/repositories
[emustudio-github]: https://github.com/emustudio/emuStudio
[edigen-github]: https://github.com/emustudio/edigen
[edigen-github-gradle]: https://github.com/emustudio/edigen-gradle-plugin
[cpu-testsuite-github]: https://github.com/emustudio/cpu-testsuite
[website-github]: https://github.com/emustudio/emustudio.github.io
