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

[`CompilerContext<C>`][compiler-context]{:target="_blank"} connects a compiler that publishes payloads
of type `C` to plugins that can load them. Each load target registers a
[`CompiledProgramListener<C>`][load-listener]{:target="_blank"}. The host uses that listener to check and
load an exact [`CompiledProgram<C>`][compiled-program]{:target="_blank"} snapshot.

### Compiler publication

1. Register an [AbstractCompilerContext][abstract-context]{:target="_blank"} under
   `CompilerContext.class` when a context pool is available. Return the exact payload class from
   `getPayloadClass()` and declare the provided interface in the
   [plugin descriptor]({{ site.baseurl }}/plugin_basics/context#describe-lookups-in-the-plugin-descriptor).
2. Create a new `CompiledProgram` from the immutable payload, optional entry point, source mappings,
   captured source texts, and artifacts. Use [ByteCode][byte-code]{:target="_blank"} for
   addressed bytes, or define an immutable payload for a target that needs structured data.
3. Call `publishProgram(context, program)` after the output files are written successfully. The compiler
   must leave emulated memory and CPU state untouched. `AbstractCompiler` clears the previous publication
   at the start of the next compilation and clears any publication from a failed build. File output also
   works without a registered context.

### Load target registration

The virtual computer must connect the receiving plugin to the compiler. For a one-way connection, the receiving
plugin is `from` and the compiler is `to`. The usual typed lookup uses a compiler context on the
compiler's default port. Declare the receiver's dependency in its plugin descriptor. Set `optional = true`
when the plugin can work without a compiler.

```toml
[[requires]]
interface = "net.emustudio.emulib.plugin.compiler.CompilerContext"
optional = true
```

In `initialize()`, call [`getCompiler(pluginID, ByteCode.class)`][get-compiler]{:target="_blank"} with
the receiving plugin's ID and the exact payload class it accepts. Register the listener with a non-blank
target name. Keep the context and the listener instance so `destroy()` can remove the same listener.
For an optional dependency, handle `ContextNotFoundException` by leaving the load target unregistered.

For example, a device that implements `CompiledProgramListener<ByteCode>` itself can register `this`.
The methods below belong to that plugin.

```java
private CompilerContext<ByteCode> compiler;

@Override
public void initialize() {
    try {
        compiler = applicationApi.getContextPool().getCompiler(pluginID, ByteCode.class);
    } catch (ContextNotFoundException unavailable) {
        return;
    }
    compiler.addCompiledProgramListener("Example device", this);
}

@Override
public void destroy() {
    if (compiler != null) {
        compiler.removeCompiledProgramListener(this);
        compiler = null;
    }
}
```

### Load request

| Callback | Contract |
| --- | --- |
| `canLoadProgram(program)` | After a successful build, the host uses this result to enable or disable **Load to** followed by the registered name. Return `true` when the payload is compatible and the destination is available. The check must be side-effect free. |
| `loadProgram(program)` | When the user selects the action, the host passes the snapshot bound to that action. Recheck any destination conditions that can change after the eligibility check. Apply the supplied payload, return when the operation completes, or throw a runtime exception with a message the host can report. |

The snapshot remains the input to the request even if a newer build has been published. Read the load data
from `program.getPayload()`. Artifact paths identify exported files and can help name a destination file.
For `ByteCode`, each block gives a destination address and its bytes. The entry point is where execution
starts. The target uses the block addresses for placement.

The [Byte Memory plugin][byte-memory-loader]{:target="_blank"} registers the memory plugin instance itself
as the listener named `memory`. For that target, the host coordinates loading with CPU execution, resets the
CPU at the entry point (or address zero if absent), and installs the build's debugger mappings when possible.
The plugin's callbacks use its configured destination and delegate writing to its own `MemoryImageLoader`.
The loader clears writable memory first when `ByteCode.replacesMemory()` is true, then places the addressed
blocks using the destination's write rules.

```java
@Override
public boolean canLoadProgram(CompiledProgram<ByteCode> program) {
    return loadDestination != null;
}

@Override
public void loadProgram(CompiledProgram<ByteCode> program) {
    MemoryImageLoader.load(program.getPayload(), loadDestination);
}
```

A device target owns the destination operation and any CPU coordination it needs. For example,
[88-DCDD][disk-loader]{:target="_blank"} checks that the build can be saved as a CP/M program and that a
writable disk is mounted, then offers to save the supplied snapshot.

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

Use [`SourceCodePosition.of(line, column, fileName)`][source-position]{:target="_blank"} for both
diagnostics and debugger source mappings. Lines start at 1. Columns count Unicode code points from 0, and a
tab counts as one column. If your parser gives a UTF-16 offset within the line, use
`lineText.codePointCount(0, offset)` to get the column.

Use the path of the file that contains the position, including for errors and mappings in includes. The host
resolves these positions against the reported text and skips positions it cannot resolve. Editor token offsets
always use UTF-16.

[artifact]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/payload/Artifact.html
[abstract-context]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/AbstractCompilerContext.html
[compiler-context]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/CompilerContext.html
[compiled-program]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/CompiledProgram.html
[load-listener]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/CompilerContext.CompiledProgramListener.html
[get-compiler]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/application/ContextPool.html#getCompiler%28long,java.lang.Class%29
[byte-code]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/payload/ByteCode.html
[byte-memory-loader]: https://github.com/emustudio/emuStudio/blob/develop/plugins/memory/byte-mem/src/main/java/net/emustudio/plugins/memory/bytemem/MemoryImpl.java
[disk-loader]: https://github.com/emustudio/emuStudio/blob/develop/plugins/device/88-dcdd/src/main/java/net/emustudio/plugins/device/mits88dcdd/gui/CompilerSaveContext.java
[read-source]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/AbstractCompiler.html#readSource%28java.nio.file.Path%29
[annotation]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/application/annotations/MemoryAnnotations.Entry.html
[source-position]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/SourceCodePosition.html#of%28int,int,java.lang.String%29
