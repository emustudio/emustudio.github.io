---
layout: default
title: Set up the plugin
parent: Writing a compiler
nav_order: 1
permalink: /compiler/setup/
---

{% include analytics.html category="developer_compiler" %}

# Set up the plugin

A compiler needs a descriptor, a root class, and a build file. This page creates all three. After that, emuStudio can load
the plugin, but it does not compile anything yet.

## Describe the plugin

Create `src/main/resources/META-INF/emustudio/plugin.yaml`. A compiler which offers its programs to other plugins provides
`CompilerContext`:

{:.code-example}
```yaml
type: compiler
pluginClass: net.emustudio.plugins.compiler.ssem.SSEMCompiler
title: SSEM Assembler
version: "@project.version@"
description: Assembler of the SSEM (Manchester Baby) language

provides:
  - context: net.emustudio.emulib.plugin.compiler.CompilerContext
```

See [Plugin descriptor]({{ site.baseurl }}/plugin_basics/#plugin-descriptor) for all keys.

## Write the root class

Extend [AbstractCompiler][abstractCompiler]{:target="_blank"}, which reports messages and publishes results:

{:.code-example}
```java
public class SSEMCompiler extends AbstractCompiler {
    private static final List<FileType> SOURCE_FILE_TYPES = List.of(new FileType("SSEM source", "ssem"));
    private static final List<FileType> OUTPUT_FILE_TYPES = List.of(new FileType("SSEM memory image", "bssem"));

    private final DefaultCompilerContext<ByteCode> context = new DefaultCompilerContext<>();

    public SSEMCompiler(long pluginId, ApplicationApi applicationApi, PluginSettings settings) {
        super(pluginId, applicationApi, settings);
        applicationApi.getContextPool().register(CompilerContext.class, context);
    }

    @Override
    public List<FileType> getSourceFileTypes() {
        return SOURCE_FILE_TYPES;
    }

    @Override
    public List<FileType> getOutputFileTypes() {
        return OUTPUT_FILE_TYPES;
    }
```

Then implement these methods:

{:.table-responsive}
{:.table .table-stripped}
|---
| Method | What it does
|-|-
| `compileInternal(source, output)` | Compiles a file, see [Compile a file]({{ site.baseurl }}/compiler/pipeline/)
|---
| `createLexer()` | Creates a lexer for the editor, see [Support the editor]({{ site.baseurl }}/compiler/editor/)
|---
| `getSourceFileTypes()` | File types which users can open
|---
| `getOutputFileTypes()` | File types which users can choose for the output
|---
| `isAutomationSupported()` | Returns `true` if the compiler works without a GUI. It usually does
|===

A file type can have more extensions, for example `new FileType("Assembly source", "asm", "inc")`. The first extension of
the first type is the default. If you support more output formats, choose the right one by the extension of `output`.

## Build with ANTLR

[ANTLR][antlr]{:target="_blank"} generates a lexer and a parser from a grammar. You can write them by hand, but all bundled
compilers use ANTLR. This is `build.gradle` of the assembler:

{:.code-example}
```groovy
plugins {
  id 'antlr'
}

ext.examplesDirectory = 'ssem'

// The root build.gradle configures all bundled plugins
dependencies {
  antlr libs.antlr
  compileOnly libs.antlrRuntime
  testImplementation libs.antlrRuntime
}

// The ANTLR plugin puts the tool on the compile classpath; emuStudio provides only the runtime
configurations.api.setExtendsFrom([])

generateGrammarSource {
  maxHeapSize = "128m"
  arguments += ['-package', 'net.emustudio.plugins.compiler.ssem', '-visitor', '-no-listener']
  outputDirectory = file("${buildDir}/generated-src/antlr/main/net/emustudio/plugins/compiler/ssem")
}

jar {
  manifest {
    attributes('Main-Class': 'net.emustudio.plugins.compiler.ssem.Runner')
  }
}
```

Grammars are in `src/main/antlr`. The ANTLR runtime is a part of emuStudio, so do not put it in the JAR. Use the same
version as emuStudio, which is now 4.13.

To add the compiler to the emuStudio repository, include it in `settings.gradle`:

{:.code-example}
```groovy
include ':plugins:compiler:as-ssem'
```

If the JAR has `Main-Class`, the build makes a script in the directory `bin` of the distribution. Users then run the
compiler as `bin/as-ssem`. Files from `src/main/examples` go to `examples/ssem`.

[abstractCompiler]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/AbstractCompiler.html
[antlr]: https://www.antlr.org/
