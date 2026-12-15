---
layout: default
title: Write and publish a build
parent: Writing a compiler
nav_order: 5
permalink: /compiler/output/
---

{% include analytics.html category="developer_compiler" %}

# Write and publish a build

Write the program file after the source passes all checks. If the virtual computer can load the result,
publish the same build through a compiler context so the user can choose when to load it.

## Write the requested format

Keep the address of each emitted block until you write the requested format. An addressed format such as Intel
HEX can represent blocks at different origins. If you also export raw binary, define the range the file covers
and how gaps are filled. Preserve the addresses in the build you publish for loading.

Use the protected compile method's `output` path for the primary file. If source directives request more
files, include the files actually written in the build's [artifact list][artifact]{:target="_blank"} and put
the primary file first.

## Publish a loadable program

1. Register an [AbstractCompilerContext][abstract-context]{:target="_blank"} under
   [CompilerContext][compiler-context]{:target="_blank"} when a context pool is available. Return the payload
   class from `getPayloadClass()` and declare the provided interface in the
   [plugin descriptor]({{ site.baseurl }}/plugin_basics/context#describe-lookups-in-the-plugin-descriptor).
2. Create a [CompiledProgram][compiled-program]{:target="_blank"} from the payload, optional entry point,
   source mappings, captured source texts, and artifacts. Use [ByteCode][byte-code]{:target="_blank"} for
   addressed bytes, or define an immutable payload for a target that needs structured data.
3. Call `publishProgram(context, program)` after the output files are written successfully. Leave memory and
   CPU state untouched during compilation. File output works even without a context pool or a connected load target.

A connected plugin registers a load target for the payload it accepts. The host offers the target after a
successful build and passes it the selected program snapshot on request. The target can load that snapshot
even if the exported file has changed. A new compilation clears the previous result, and a failed build
leaves no new load action. Mappings for a program already loaded stay with that program.

## Source reads and debugger mappings

Read the main file and each include through [`readSource(Path)`][read-source]{:target="_blank"}. It reads
UTF-8 and captures the exact text, including line endings. Pass `sourceTexts()` to `CompiledProgram`.
If you implement `Compiler` directly, capture the same path-to-text map while reading each file.

For each mapped instruction or data item, record its source position and generated address range in a
[memory annotation][annotation]{:target="_blank"}. The range uses CPU-visible addresses and excludes the end
address. In the [Z80 example]({{ site.baseurl }}/compiler/pipeline/#assign-addresses-and-emit-bytes), the jump
maps line 2 to the range from `0100h` up to `0102h`. A one-cell mapping ends at the start address plus one.
Pass the mappings with the build so the host can use them for the loaded program.

### Source-position coordinates

Use one-based line numbers and zero-based columns in `SourceCodePosition`. Each tab counts as one column.
For diagnostics, count Unicode code points so the editor can move to the reported column. If the parser
returns a UTF-16 index within the line, use `lineText.codePointCount(0, column)` to convert it.

For source mappings, return the unit you use from [`getSourcePositionColumnUnit()`][column-unit]{:target="_blank"}.
Return `SourceCodePosition.ColumnUnit.CODE_POINT` when you reuse the diagnostic coordinates. If your mappings
store UTF-16 columns, declare `UTF16`.

Use the path of the file that contains the position, including for errors and mappings in includes. The host
resolves these positions against the reported text and skips positions it cannot resolve. Editor token offsets
always use UTF-16.

[artifact]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/payload/Artifact.html
[abstract-context]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/AbstractCompilerContext.html
[compiler-context]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/CompilerContext.html
[compiled-program]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/CompiledProgram.html
[byte-code]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/payload/ByteCode.html
[read-source]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/AbstractCompiler.html#readSource%28java.nio.file.Path%29
[annotation]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/application/annotations/MemoryAnnotations.Entry.html
[column-unit]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/Compiler.html#getSourcePositionColumnUnit%28%29
