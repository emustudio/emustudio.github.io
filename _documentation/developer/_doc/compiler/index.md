---
layout: default
title: Writing a compiler
nav_order: 4
has_children: true
has_toc: false
permalink: /compiler/
---

{% include analytics.html category="developer_compiler" %}

# Writing a compiler

A compiler plugin reads a source file and writes a program file. It can also publish the build so a connected
plugin can load it. The guide builds MiniZ80, a small assembler that turns a few Z80 statements into an Intel HEX
file. The [bundled Z80 assembler][z80-assembler]{:target="_blank"} shows how the same pieces fit into a full plugin.

1. [Set up the compiler plugin]({{ site.baseurl }}/compiler/setup/) so emuStudio can discover it and call it.
2. [Write the ANTLR grammar]({{ site.baseurl }}/compiler/grammar/) to recognize tokens, lines, and operands.
3. [Build the abstract syntax tree]({{ site.baseurl }}/compiler/ast/) with Java records and a parser visitor.
4. [Parse and assemble source]({{ site.baseurl }}/compiler/pipeline/) to resolve labels, encode bytes, and write Intel HEX.
5. [Write and publish a build]({{ site.baseurl }}/compiler/output/) to offer the result for loading.
6. [Support the editor]({{ site.baseurl }}/compiler/editor/) with highlighting, comment commands, and include navigation.
7. [Test and package the compiler]({{ site.baseurl }}/compiler/testing/) and verify a build from the editor and command line.

## Source reads and debugger mappings

[Record the source files and address ranges]({{ site.baseurl }}/compiler/output/#source-reads-and-debugger-mappings)
so the debugger can match the loaded program to its source.

### Source-position coordinates

[Declare the compiler's column unit]({{ site.baseurl }}/compiler/output/#source-position-coordinates) and use the same
coordinates for source mappings throughout the build.

## Lexical analyzer

[Implement the lexical analyzer]({{ site.baseurl }}/compiler/editor/#lexical-analyzer) to highlight source as users type.

### Generic editing metadata

[Add editing metadata]({{ site.baseurl }}/compiler/editor/#generic-editing-metadata) to enable language-aware editor commands.

[z80-assembler]: https://github.com/emustudio/emuStudio/tree/develop/plugins/compiler/as-z80
