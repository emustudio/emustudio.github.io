---
layout: default
title: Set up the compiler plugin
parent: Writing a compiler
nav_order: 1
permalink: /compiler/setup/
---

{% include analytics.html category="developer_compiler" %}

# Set up the compiler plugin

The plugin root gives emuStudio the file types, compilation entry point, and editor lexer. Keep parsing and
code generation in separate classes so they can be tested independently. The [Z80 plugin root][z80-root]{:target="_blank"}
shows how to wire them together.

1. Create a public class that extends [AbstractCompiler][abstract-compiler]{:target="_blank"}. Give it the public
   constructor `(long pluginId, ApplicationApi applicationApi, PluginSettings settings)` and pass those arguments
   to `super`.
2. Put `META-INF/emustudio/plugin.toml` in the JAR. Set `type = "compiler"` and set `pluginClass` to the root's
   fully qualified class name. See [Plugin structure]({{ site.baseurl }}/plugin_basics/#plugin-structure) for
   the complete descriptor and constructor contract.
3. Return a `List<FileType>` from `getSourceFileTypes()` and `getOutputFileTypes()`. List the preferred type
   first, and put the preferred extension first within each type. For example, return
   `List.of(new FileType("Intel HEX", "hex"))` for a compiler that only writes Intel HEX.
4. Implement `compile(Path input, Path output)` and `createLexer()`. The former receives a resolved output path.
   The latter returns a new [lexical analyzer]({{ site.baseurl }}/compiler/editor/) for the editor.

## Compilation entry points

The host and [standalone launcher]({{ site.baseurl }}/compiler/testing/#run-from-the-command-line) call the public
`compile(Path, Optional<Path>)` method. `AbstractCompiler` handles listener notifications, derives the output
path if the caller omits it, and calls your protected `compile(Path, Path)` method.

For example, with `hex` as the preferred output extension, compiling `demo.asm` with `Optional.empty()`
writes `demo.hex`. If you support multiple formats, choose the writer from the resolved output path and report
unsupported extensions before writing a file.

## Bundled ANTLR compiler

If you are adding an ANTLR compiler to the emuStudio repository, use the [Z80 Gradle module][z80-build]{:target="_blank"}
as a starting point. For the MiniZ80 example, add `include ':plugins:compiler:mini-z80'` to
`settings.gradle` and put this build file in `plugins/compiler/mini-z80`.

```groovy
plugins {
    id 'idea'
    id 'antlr'
}

ext {
    antlrPackage = 'example.miniz80'
    examplesDirectory = 'miniz80'
}

dependencies {
    antlr libs.antlr
    implementation libs.antlrRuntime
}

apply from: "$rootDir/gradle/conventions/antlr-compiler-conventions.gradle"
```

Put the [grammar files]({{ site.baseurl }}/compiler/grammar/) under `src/main/antlr` and the hand-written
Java classes in `src/main/java/example/miniz80`. The shared convention gives the generated classes the
same package and generates the lexer, parser, and visitors before Java compilation.
The MiniZ80 examples use the Java 11 toolchain configured by that convention.

Set `pluginClass = "example.miniz80.MiniZ80Compiler"` in the descriptor. In that class, return
`List.of(new FileType("Assembly source", "asm"))` from `getSourceFileTypes()` and Intel HEX from
`getOutputFileTypes()`. Use the example [compile method]({{ site.baseurl }}/compiler/pipeline/#call-the-assembler-from-the-plugin)
and [editor lexer method]({{ site.baseurl }}/compiler/editor/#map-miniz80-tokens) to delegate to the generated
parser and assembly passes.

[abstract-compiler]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/AbstractCompiler.html
[z80-root]: https://github.com/emustudio/emuStudio/blob/develop/plugins/compiler/as-z80/src/main/java/net/emustudio/plugins/compiler/asZ80/AssemblerZ80.java
[z80-build]: https://github.com/emustudio/emuStudio/blob/develop/plugins/compiler/as-z80/build.gradle
