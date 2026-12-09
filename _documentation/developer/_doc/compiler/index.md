---
layout: default
title: Writing a compiler
nav_order: 4
permalink: /compiler/
---

{% include analytics.html category="developer_compiler" %}

# Writing a compiler

A compiler plugin reads source text, writes a program file, and can load the result into the virtual computer.
Implement [Compiler][compiler]{:target="_blank"} on a [plugin root]({{ site.baseurl }}/plugin_basics/#plugin-structure).
Extend [AbstractCompiler][abstractCompiler]{:target="_blank"} to use the standard output-path handling
and compiler messages.

1. Return the accepted source file types from `getSourceFileTypes()` and the supported output file types from
   [`getOutputFileTypes()`]({{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/Compiler.html#getOutputFileTypes%28%29).
   Return a `List<FileType>` in order of preference. Put the default type first and list the preferred extension
   first for each type. For Intel HEX output, return
   `List.of(new FileType("Intel HEX", "hex"))`. If you extend `AbstractCompiler`, return the default extension
   without a dot from `getOutputExtension()`, such as `"hex"`.
2. In `compile(Path input, Path output)`, read the source, parse it, and check errors before writing output.
   Report errors with a filename, line, and column so the editor can take users to the problem.
3. If the compiler can load programs, look up the memory context in `initialize()`. For byte output, use
   `getMemory(pluginID, Byte.class)`. If memory is optional, catch `ContextNotFoundException` and still write
   the program file.

The [Z80 assembler][z80-assembler]{:target="_blank"} uses ANTLR to parse the source. Its passes expand includes and
macros, resolve labels, check operands, and generate bytes. It writes the resulting
[`IntelHEX`]({{ site.baseurl }}/plugin_basics/utility_classes#intel-hex-file-generator) to a file, sets the program start
address, and loads the bytes when it has a memory context.

Use `AbstractCompiler.runCommandLine(...)` if the compiler also runs as a standalone tool. See
[Incorporating a plugin in emuStudio]({{ site.baseurl }}/plugin_basics/#incorporating-a-plugin-in-emustudio) to package a
launcher.

## Source reads and debugger mappings

Read the main source file and each include through [`AbstractCompiler.readSource(Path)`]({{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/AbstractCompiler.html#readSource%28java.nio.file.Path%29).
It reads UTF-8 and reports the exact text to the application, including line endings. If you implement `Compiler`
directly, send the same text through `CompilerListener.onSourceRead()`.

After loading the compiled program, publish its source positions through `applicationApi.getAnnotations()`. Use one
`replaceOwner(pluginID, entries)` call for the full set of mappings. This replaces only your compiler's annotations.
Keep the previous mappings if compilation fails. The application uses the reported text and new mappings for source
navigation after a successful compilation and CPU reset.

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
[lexical-analyzer]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/LexicalAnalyzer.html
[antlr-lexical-analyzer]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/antlr/AntlrLexicalAnalyzer.html
[z80-assembler]: https://github.com/emustudio/emuStudio/blob/develop/plugins/compiler/as-z80/src/main/java/net/emustudio/plugins/compiler/asZ80/AssemblerZ80.java
