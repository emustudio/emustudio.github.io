---
layout: default
title: Annotations
nav_order: 7
parent: Plugin basics
permalink: /plugin_basics/annotations
---

{% include analytics.html category="developer" %}

# Annotations

An annotation attaches information to a range of memory addresses. Compilers add labels and lines of source code,
users add comments and breakpoints, and the debugger shows them all. This page describes the kinds of annotations, who
owns them, and how a plugin works with them.

## Kinds of annotations

There are four kinds. All have a start address, an end address, and a text.

{:.table-responsive}
{:.table .table-stripped}
|---
| Kind | Meaning | Usually added by
|-|-|-
| `LABEL` | Name of an address in the source code | Compiler
|---
| `SOURCE` | Source code of an instruction or data, with its position in the file | Compiler
|---
| `COMMENT` | Note for the user | User
|---
| `BREAKPOINT` | The CPU stops before it executes the instruction at the address | User
|===

Addresses are those which the CPU sees. An annotation does not know memory banks. The range includes `start` and
excludes `end`, so an instruction with 4 bytes at address 8 has the range from 8 to 12.

## Add annotations

Get the service with `applicationApi.getAnnotations()`. This call marks a buffer in the memory:

{:.code-example}
```java
Annotations annotations = applicationApi.getAnnotations();
annotations.add(0x80, 0x100, Annotations.Kind.COMMENT, "Disk buffer");
```

A compiler does not call the service directly. `AbstractCompiler` has the method `annotate`, which also takes a
position in the source code. The SSEM compiler annotates every line of the memory with its source:

{:.code-example}
```java
List<String> sourceLines = Files.readAllLines(source, StandardCharsets.UTF_8);
program.forEach((line, instruction) -> program.getPosition(line).ifPresent(position -> {
    String text = sourceLines.get(position.getLine() - 1).trim();
    annotate(line * 4, line * 4 + 4, Annotations.Kind.SOURCE, text, position);
}));
```

A new compilation replaces annotations of the previous one, so a compiler does not remove them.

## Find annotations

Two ways of reading suit two purposes:

**`contains(address, kind)`** tells whether an address has an annotation of some kind. It takes constant time and does
not lock, so the emulation thread can call it for every instruction. `AbstractCPU` looks for breakpoints with it.

**`get(address)` and `get(start, end)`** return whole annotations. They are slower and suit windows. For example, a memory
window can show comments of the selected cell. `getColor` returns the color which the debugger uses for an annotation, so
the window can mark the same cells.

## Follow the rules of ownership

An annotation belongs to the plugin which added it, or to the user. A plugin can read all annotations, but `remove` and
`removeAll` work only with its own. An attempt to remove an annotation of somebody else causes `IllegalStateException`.

Breakpoints are only annotations, and CPUs have no list of their own. To set a breakpoint, add an annotation of the kind
`BREAKPOINT` at the address of an instruction.

Add an [AnnotationListener][listener]{:target="_blank"} to learn about changes made by anybody. Remove the listener in
`destroy()`.

See [Annotations][annotations]{:target="_blank"} for the full contract.

[annotations]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/application/annotations/Annotations.html
[listener]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/application/annotations/AnnotationListener.html
