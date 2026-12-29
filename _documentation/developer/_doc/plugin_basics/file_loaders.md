---
layout: default
title: File loaders
nav_order: 9
parent: Plugin basics
permalink: /plugin_basics/file_loaders
---

{% include analytics.html category="developer" %}

# File loaders

[FileLoader][fileloader]{:target="_blank"} reads memory images (BIN, Intel HEX) and tapes (TAP, TZX). It splits a file
into blocks and passes them to a listener one by one. This page starts with reading of blocks, then shows two uses:
loading an image into a memory, and playing a tape.

## Read blocks

Find the format by the extension, then load the file:

{:.code-example}
```java
FileLoader.Format format = FileLoader.Format.fromPath(path).orElse(FileLoader.Format.BIN);
FileLoader.load(path, format, block -> {
    byte[] data = block.getData();
    // use the data
});
```

Fall back to BIN only if raw bytes make sense for a file with an unknown extension.

A BIN file is one block without an address. An Intel HEX file has one block for each continuous range of addresses. A tape
has a block for each block of the file, and the loader follows jumps, loops, and calls of TZX.

`load` returns after the last block. It throws `IOException` if the file is broken or the listener refuses a block. To
cancel loading from another thread, interrupt the loading thread.

## Load an image into a memory

Blocks of Intel HEX have addresses. For BIN, the user must choose one:

{:.code-example}
```java
FileLoader.load(path, format, block -> {
    int address = block.getAddress().orElse(startAddress);
    memory.write(address, Numbers.nativeBytesToBytes(block.getData()));
});
```

If the third block is wrong, the first two are already in the memory. The byte memory therefore collects all blocks in a
list, checks that they fit, and writes them at the end.

Tapes need more work, because the address is in a header block before the data. Method `getSpectrumHeader` decodes the
header of ZX Spectrum files. See [TapeCode][tapeCode]{:target="_blank"} in the byte memory, which loads files of the type
CODE and rejects blocks which need a real playback.

## Play a tape

A tape player needs signals instead of bytes. Pass a [TapeListener][tapelistener]{:target="_blank"} to the loader:

{:.code-example}
```java
FileLoader.Format format = FileLoader.Format.fromPath(path)
        .filter(FileLoader.Format::isTape)
        .orElseThrow(() -> new IOException("Unsupported tape file"));
FileLoader.load(path, format, tapeListener);
```

The listener gets standard data blocks, pulses, data without a pilot tone, direct recordings, pauses, and signal levels.
Lengths of pulses are in T-states of a 3.5 MHz Z80. The loader does not wait between signals, so the device must schedule
them by [cycles of the CPU]({{ site.baseurl }}/cpu/rootclass#cycle-listeners).

A listener remembers its position on the tape. Use a new one for each file which loads at the same time.

[fileloader]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/io/FileLoader.html
[tapelistener]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/io/TapeListener.html
[tapeCode]: https://github.com/emustudio/emuStudio/blob/develop/plugins/memory/byte-mem/src/main/java/net/emustudio/plugins/memory/bytemem/TapeCode.java
