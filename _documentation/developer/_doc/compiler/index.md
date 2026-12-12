---
layout: default
title: Writing a compiler
nav_order: 4
permalink: /compiler/
---

{% include analytics.html category="developer_compiler" %}

# Writing a compiler

A compiler plugin reads source text, writes a program file, and can publish the result for loading into the virtual computer.
Implement [Compiler][compiler]{:target="_blank"} on a [plugin root]({{ site.baseurl }}/plugin_basics/#plugin-structure).
Extend [AbstractCompiler][abstractCompiler]{:target="_blank"} to use the standard output-path handling
and compiler messages.

1. Return the accepted source file types from `getSourceFileTypes()` and the supported output file types from
   [`getOutputFileTypes()`]({{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/Compiler.html#getOutputFileTypes%28%29).
   Return a `List<FileType>` in order of preference. Put the default type first and list the preferred extension
   first for each type. For Intel HEX output, return `List.of(new FileType("Intel HEX", "hex"))`.
2. In `compile(Path input, Path output)`, read the source, parse it, and check errors before writing output.
   Report errors with a filename, line, and column so the editor can take users to the problem.
3. If the compiler supports loading, register a [CompilerContext][compiler-context]{:target="_blank"} for the
   payload type. After a successful build, use `publishProgram(context, program)` to publish a
   [CompiledProgram][compiled-program]{:target="_blank"}. A connected plugin can accept the payload and load it
   when emuStudio requests it. File output works independently of the connection.

The [Z80 assembler][z80-assembler]{:target="_blank"} uses ANTLR to parse the source. Its passes expand includes and
macros, resolve labels, check operands, and generate bytes. It writes the chosen output format and publishes a
`ByteCode` payload with the entry point when available. The memory plugin loads that payload on request.

In a standalone launcher, attach a compiler listener to report messages and call
`compile(Path, Optional<Path>)` on the compiler. Pass `Optional.empty()` to use the default output
path. Return a failure status on `CompileException`. See the [Z80 launcher][z80-launcher]{:target="_blank"} for an
example and [Incorporating a plugin in emuStudio]({{ site.baseurl }}/plugin_basics/#incorporating-a-plugin-in-emustudio)
for packaging.

## Source reads and debugger mappings

Read the main source file and each include through [`AbstractCompiler.readSource(Path)`]({{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/AbstractCompiler.html#readSource%28java.nio.file.Path%29).
It reads UTF-8 and preserves the exact text, including line endings. Pass the map from `sourceTexts()` to
`CompiledProgram` with its source mappings. If you implement `Compiler` directly, capture the same path-to-text
map while reading each file.

The application uses the snapshot's text and source mappings for source navigation after loading and resetting the
CPU. A failed build leaves the mappings for the loaded program in place.

### Source-position coordinates

Override `getSourcePositionColumnUnit()` when you publish source positions. Use `CODE_POINT` if the parser counts
Unicode code points, as the bundled ANTLR assemblers do. Use `UTF16` if it counts Java `String` code units. Use
one-based line numbers and zero-based columns, with each tab counting as one column.

Use the path of the file that contains the source position, including for errors and annotations in included files.
A point annotation covers one generated cell. Mark a range if the mapping covers more cells. The application checks
coordinates against the reported text and skips positions it cannot resolve. Lexical token offsets always use UTF-16.

## Lexical analyzer

Return a [LexicalAnalyzer][lexical-analyzer]{:target="_blank"} from `createLexer()` so the editor can highlight source
text. For ANTLR, extend [AntlrLexicalAnalyzer][antlr-lexical-analyzer]{:target="_blank"} and map your grammar's tokens to
emuLib token types. For example, the Z80 assembler maps register names to `Token.REGISTER` and comments to
`Token.COMMENT`. Use the same grammar for the editor and compiler.

### Generic editing metadata

Add token metadata when your language supports these editor features.

| Editor feature | What to provide |
|---|---|
| Indent a block | Mark its boundaries with `Token.BLOCK_START` and `Token.BLOCK_END`. |
| Navigate to a declaration | Mark it with `Token.SYMBOL_DEFINITION` and return its name without the trailing colon. |
| Toggle comments | Return the opening delimiter and any closing delimiter from `getLineCommentStartAndEnd()`. |
| Open an included file | Return an `IncludeReference` from `Compiler.findIncludes(Path, String)`. Give the filename's UTF-16 range and resolve it using the same rules as compilation. |

[compiler]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/Compiler.html
[abstractCompiler]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/AbstractCompiler.html
[compiler-context]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/CompilerContext.html
[compiled-program]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/CompiledProgram.html
[lexical-analyzer]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/LexicalAnalyzer.html
[antlr-lexical-analyzer]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/antlr/AntlrLexicalAnalyzer.html
[z80-assembler]: https://github.com/emustudio/emuStudio/blob/develop/plugins/compiler/as-z80/src/main/java/net/emustudio/plugins/compiler/asZ80/AssemblerZ80.java
[z80-launcher]: https://github.com/emustudio/emuStudio/blob/develop/plugins/compiler/as-z80/src/main/java/net/emustudio/plugins/compiler/asZ80/Runner.java
