---
layout: default
title: Publish the program
parent: Writing a compiler
nav_order: 5
permalink: /compiler/output/
---

{% include analytics.html category="developer_compiler" %}

# Publish the program

The output file is only one result of a compilation. The compiler also gives the program to other plugins and connects it
with source code. This page explains:

- how to *publish the program*, so users can load it,
- how to *annotate addresses*, so the debugger shows source code,
- how *another plugin loads* the program.

## Compiling and loading are two steps

Compiling never changes the memory. Users decide what happens with the program:

1. The user compiles a file. The compiler publishes the program.
2. emuStudio asks plugins which of them can take the program, and shows buttons such as **Load to memory**.
3. The user clicks on one of them. If it is the memory, emuStudio pauses the CPU. Then the plugin takes the program.
4. The user resets the computer. The CPU starts at the first instruction of the program.

The compiler does only step 1. In [automation]({{ site.baseurl }}/plugin_basics/automation), emuStudio does all steps
itself.

## Publish a program

The compiler registered `CompilerContext` in [its constructor]({{ site.baseurl }}/compiler/setup/#write-the-root-class).
At the end of `compileInternal`, publish the program there:

{:.code-example}
```java
byte[] memory = Arrays.copyOfRange(code, 4, code.length);
int firstLine = (program.getStartLine() + 1) & 31;
ByteCode byteCode = new ByteCode(List.of(new ByteCode.Block(0, memory)));
publish(context, new CompiledProgram<>(byteCode, output, OptionalInt.of(firstLine * 4)));
info("The program starts at line " + firstLine);
```

[CompiledProgram][compiledProgram]{:target="_blank"} has three parts:

- *Payload* is the program itself. [ByteCode][byteCode]{:target="_blank"} is a list of blocks of bytes, each with its
  address. All bundled compilers for CPUs with bytes use it.
- *Output file* is the file which the compiler wrote.
- *Entry point* is the address where the CPU starts after a reset. If the program does not say it, use
  `OptionalInt.empty()`.

`publish` takes effect only if the whole compilation succeeds. After an error, the context is empty, and users cannot load
an old program by mistake.

If the memory does not hold bytes, make your own class for the payload. The compiler of RAM publishes a list of
instructions and values. Such a class must be immutable, and both plugins must know it. See
[Plugin dependencies]({{ site.baseurl }}/plugin_basics/#plugin-dependencies).

## Connect the program with source code {#source-reads-and-debugger-mappings}

`annotate` adds an [annotation]({{ site.baseurl }}/plugin_basics/annotations) to addresses. The SSEM assembler does it for
each instruction:

{:.code-example}
```java
List<String> sourceLines = Files.readAllLines(source, StandardCharsets.UTF_8);
program.forEach((line, instruction) -> program.getPosition(line).ifPresent(position -> {
    String text = sourceLines.get(position.getLine() - 1).trim();
    annotate(line * 4, line * 4 + 4, Annotations.Kind.SOURCE, text, position);
}));
```

The arguments are the first address, the address after the last one, a kind, a text, and a position in the source file.
A compiler usually adds two kinds:

- `SOURCE` for a line of source code. Users can then go from an instruction to its line and back, and put breakpoints
  directly in the editor.
- `LABEL` for a label. Users see it in the debugger, and can use its name instead of an address.

As with `publish`, annotations appear only after a success. They replace annotations from the previous compilation.

## Load the program in another plugin

A plugin which wants programs adds a [ProgramLoader][programLoader]{:target="_blank"} to the context of the compiler. The
memory of SSEM does it in `initialize()`:

{:.code-example}
```java
applicationApi.getContextPool().get(CompilerContext.class)
        .ifPresent(compiler -> compiler.addProgramLoader("memory", new Loader()));
```

`get` returns an empty result if the computer has no compiler. The text `memory` is in the button **Load to memory**. The
loader has two methods:

{:.code-example}
```java
private final class Loader implements ProgramLoader<ByteCode> {

    @Override
    public boolean canLoad(CompiledProgram<ByteCode> program) {
        Object payload = program.getPayload();
        return (payload instanceof ByteCode) && MemoryImage.fits((ByteCode) payload);
    }

    @Override
    public void load(CompiledProgram<ByteCode> program) throws IOException {
        image.load(program.getPayload(), program.getEntryPoint());
    }
}
```

`canLoad` must not change anything. Check the type of the payload there, because users can connect any compiler. `load`
must not reset the computer.

Not only a memory can load programs. For example, [88-floppy][disk-loader]{:target="_blank"} saves the program as a `.COM`
file to a CP/M disk. It offers this only if the program starts at `0100h` and a disk is in a drive.

[compiledProgram]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/CompiledProgram.html
[byteCode]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/ByteCode.html
[programLoader]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/ProgramLoader.html
[disk-loader]: https://github.com/emustudio/emuStudio/blob/develop/plugins/device/88-floppy/src/main/java/net/emustudio/plugins/device/mits88floppy/CpmProgramLoader.java
