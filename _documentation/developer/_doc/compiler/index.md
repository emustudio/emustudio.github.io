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

A compiler plugin translates source code to a program for the CPU of a virtual computer. It does three jobs:

- It writes an output file, such as Intel HEX.
- It offers the program to other plugins, so users can load it to the memory.
- It tells the editor how to highlight source code.

This chapter explains the assembler of SSEM, `as-ssem`. It is small, but it has all parts which a bigger compiler needs.
This is a program in its language, which computes 5 + 3. Each line starts with an address:

{:.code-example}
```
01 LDN 29  -- A = -X
02 SUB 30  -- A = -X - Y
03 STO 31  -- store -Sum
04 LDN 31  -- A = -(-Sum)
05 STO 31  -- store Sum
06 STP

29 NUM 5   -- X Parameter
30 NUM 3   -- Y Parameter
```

Source code goes through these steps, and each one has its own class:

![Steps of a compiler. The lexer splits text to tokens, the parser makes a parse tree, a visitor makes the program, and the code generator makes bytes. Bytes go to the output file and to the compiler context. Positions of the program lines go to annotations.]({{ site.baseurl }}/assets/compiler-steps.svg)

The pages follow the picture:

1. [Set up the plugin]({{ site.baseurl }}/compiler/setup/): the root class, file types, and the build file.
2. [Write the grammar]({{ site.baseurl }}/compiler/grammar/): the lexer and the parser in ANTLR.
3. [Build the program]({{ site.baseurl }}/compiler/ast/): classes for instructions, made from the parse tree.
4. [Compile a file]({{ site.baseurl }}/compiler/pipeline/): code generation, errors, and joining all steps.
5. [Publish the program]({{ site.baseurl }}/compiler/output/): loading to the memory and connection with the debugger.
6. [Support the editor]({{ site.baseurl }}/compiler/editor/): highlighting of source code.
7. [Test the compiler]({{ site.baseurl }}/compiler/testing/): unit tests and the command line.

The whole source code is in [as-ssem][as-ssem]{:target="_blank"}. After you understand it, look at
[as-8080-z80][as-z80]{:target="_blank"}, which has labels, expressions, macros, and included files.

[as-ssem]: https://github.com/emustudio/emuStudio/tree/develop/plugins/compiler/as-ssem
[as-z80]: https://github.com/emustudio/emuStudio/tree/develop/plugins/compiler/as-8080-z80
