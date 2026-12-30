---
layout: default
title: Writing a memory
nav_order: 6
permalink: /memory/
---

{% include analytics.html category="developer_memory" %}

# Writing a memory

A memory stores what the CPU executes. It has two main classes: the *memory context*, which other plugins use for reading
and writing, and the *plugin root*, which connects the context with emuStudio. This page writes both for the memory of
the SSEM computer, which has 32 lines of 32 bits. After that, it adds loading of programs, and a window.

All code is from the plugin [ssem-mem][ssemMem]{:target="_blank"}.

## Describe the plugin

The [descriptor]({{ site.baseurl }}/plugin_basics/#plugin-descriptor) tells which class is the plugin root, which
contexts the plugin provides, and which it uses. The compiler is optional, because a computer can work without it:

{:.code-example}
```yaml
type: memory
pluginClass: net.emustudio.plugins.memory.ssem.MemoryImpl
title: SSEM memory (Williams–Kilburn tube)
version: "@project.version@"

provides:
  - context: net.emustudio.emulib.plugin.memory.MemoryContext
    cellType: java.lang.Byte
requires:
  - context: net.emustudio.emulib.plugin.compiler.CompilerContext
    optional: true

settings:
  - name: image
    label: Image loaded at start
    description: A compiled program, so it can run without its source
    type: file
    extensions: [bssem]
  - name: input_file
    label: File with input data
    description: Binary 32-bit words, as in the memory. They are written into the memory at each reset, over the program.
    type: file
  - name: input_address
    label: Address of input data
    description: In bytes, so it is the line multiplied by 4
    type: integer
    min: 0
    max: 124
    default: 0
```

The cell type is the smallest unit with its own address. Most memories have `Byte`. The Random Access Machine stores whole
instructions, so its cell type is a class with an instruction. Users can connect a CPU only to a memory with the cell
type which the CPU requires.

The [settings]({{ site.baseurl }}/plugin_basics/settings) are optional too. With these three, users can run a program
which is already compiled, and give it input data.

## Write the context

[MemoryContext][memoryContext]{:target="_blank"} is what CPUs and devices see. Extend
[AbstractMemoryContext][abstractMemoryContext]{:target="_blank"}, which already manages listeners, and implement reads
and writes:

{:.code-example}
```java
@ThreadSafe
public class MemoryContextImpl extends AbstractMemoryContext<Byte> {
    public static final int LINES = 32;
    public static final int NUMBER_OF_CELLS = LINES * 4;

    @GuardedBy("this")
    private final byte[] cells = new byte[NUMBER_OF_CELLS];

    @Override
    public Byte read(int address) {
        return peek(address);
    }

    @Override
    public void write(int address, Byte value) {
        checkRange(address, 1);
        synchronized (this) {
            cells[address] = value;
        }
        notifyMemoryChanged(address, address);
    }

    @Override
    public Byte peek(int address) {
        checkRange(address, 1);
        synchronized (this) {
            return cells[address];
        }
    }

    @Override
    public Class<Byte> getCellType() {
        return Byte.class;
    }

    // ... read and write of more cells
}
```

The contract has four rules:

- *A wrong address throws `IndexOutOfBoundsException`.* If an instruction causes it, the CPU stops with the state "address
  fallout".
- *Every change calls `notifyMemoryChanged`* with the first and the last changed address. Windows and displays then draw
  the new content. Call it after you release locks, because listeners are foreign code.
- *`peek` has no side effects.* The debugger reads the memory with it. Usually it is the same as `read`. It differs if
  reading does something in the real computer, such as a change of a bank.
- *A write to a read-only cell does nothing.* It is not an error, because real computers ignore it too.

The emulation thread reads the memory while windows read and write it, so the context must be thread-safe. SSEM executes
only hundreds of instructions per second and can afford a lock. For a fast CPU, a lock in each access is expensive. The
byte memory therefore works without locks on the read path.

If the memory has more functions, such as banks or ROM, extend `MemoryContext` with your own interface and
[register the context]({{ site.baseurl }}/plugin_basics/context) under both.

## Write the plugin root

The root extends [AbstractPlugin][abstractPlugin]{:target="_blank"}, implements [Memory][memory]{:target="_blank"}, and
registers the context in its constructor:

{:.code-example}
```java
public class MemoryImpl extends AbstractPlugin implements Memory {
    private final MemoryContextImpl context = new MemoryContextImpl();
    private final MemoryImage image = new MemoryImage(context);
    private final Path inputFile; // null if it is not set
    private final int inputAddress;
    private MemoryWindow window; // UI thread only

    public MemoryImpl(long pluginId, ApplicationApi applicationApi, PluginSettings settings) {
        super(pluginId, applicationApi, settings);
        this.inputFile = settings.getPath(SETTING_INPUT_FILE).orElse(null);
        this.inputAddress = settings.getInt(SETTING_INPUT_ADDRESS).orElse(0);
        applicationApi.getContextPool().register(MemoryContext.class, context);
    }

    @Override
    public void reset() {
        // The memory keeps its content, except the input data
        try {
            loadInput();
        } catch (IOException e) {
            showError(cannotLoad(inputFile, e), e);
        }
    }

    // ...
}
```

`reset()` must not erase the memory. Users load the program first and reset the computer after that, so the program would
be lost. SSEM writes only the input data again, because the previous run could have changed them.

## Load compiled programs

A compiler does not know the memory. Instead, it offers `CompilerContext`, and everything that can accept a program adds a
*program loader* to it. The memory adds its loader in `initialize()`:

{:.code-example}
```java
@Override
@SuppressWarnings("unchecked")
public void initialize() throws PluginInitializationException {
    applicationApi.getContextPool().get(CompilerContext.class)
            .ifPresent(compiler -> compiler.addProgramLoader("memory", new Loader()));
    loadImage();
    // ... in automation, check the input file
}
```

`get` returns an `Optional`, so the memory works also in a computer without a compiler. The name of the loader is what
users see in **Load to memory**. `loadImage` reads the file from the setting `image` and sets the program start with
`MachineControl`, so the program runs also without a compiler.

The loader says which programs it can accept, and writes them:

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

`ByteCode` is a program made of bytes with addresses. Check the type of the payload, because a different compiler can
produce something else. The loader only writes the program and must not reset the computer. Users reset it before they
run the program, and the CPU then starts at the entry point. See [Output and loading]({{ site.baseurl }}/compiler/output)
for the compiler side.

## Add a window

A memory usually has a window with a table of cells. The [GUI page]({{ site.baseurl }}/plugin_basics/gui) shows the
window of this memory: its toolbar, its table model, and how the table follows changes of the memory.

Memory windows often have the same commands. Offer those which make sense: load an image from a file, dump the content to
a file, and erase the memory. See [File loaders]({{ site.baseurl }}/plugin_basics/file_loaders) for reading images.

To show labels and comments of cells, read [annotations]({{ site.baseurl }}/plugin_basics/annotations).

[memory]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/memory/Memory.html
[memoryContext]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/memory/MemoryContext.html
[abstractPlugin]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/AbstractPlugin.html
[abstractMemoryContext]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/memory/AbstractMemoryContext.html
[ssemMem]: https://github.com/emustudio/emuStudio/tree/develop/plugins/memory/ssem-mem
