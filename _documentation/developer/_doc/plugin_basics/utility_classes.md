---
layout: default
title: Utility classes
nav_order: 8
parent: Plugin basics
permalink: /plugin_basics/utility_classes
---

{% include analytics.html category="developer" %}

# Utility classes

emuLib has utilities for problems which many plugins share. They are in three packages:

- `number` parses, formats, and converts numbers,
- `io` works with files, sound, and video,
- `emulation` helps with timing and locks.

This page shows common uses. See the [emuLib Javadoc][emulib]{:target="_blank"} for full contracts, and
[File loaders]({{ site.baseurl }}/plugin_basics/file_loaders) for reading of memory images and tapes.

## Numbers

Use [Numbers][numbers]{:target="_blank"} for every number which users see or type, so all plugins show them the same
way. Methods `format…` take a value and its width in bits:

{:.code-example}
```java
Numbers.formatHex(31, 16);          // "0x001F"
Numbers.formatHexDigits(31, 16);    // "001F"
Numbers.formatSigned(0xFF, 8);      // "-1"
Numbers.formatUnsigned(-1, 8);      // "255"
```

`parseInt` and `parseLong` accept numbers such as `31`, `0x1F`, `1Fh`, `0b11111`, or `37o`. Trim the text first, because
they do not accept spaces around the number, and handle `NumberFormatException`.

`readInt` joins up to four memory cells into one number, and `writeInt` does the opposite. A strategy tells the byte order
of the virtual computer:

{:.code-example}
```java
int word = Numbers.readInt(memory.read(address, 2), Numbers.Strategy.LITTLE_ENDIAN);
```

The SSEM stores the lowest bit first, therefore it uses `Numbers.Strategy.REVERSE_BITS`. Other methods convert BCD numbers
(`bcd2bin`, `bin2bcd`) and arrays (`nativeBytesToBytes`).

[Bits][bits]{:target="_blank"} is a number with a length in bits. Instruction decoders use it to transform operands, for
example to reverse bytes before they format them.

## Intel HEX files

Use [IntelHEX][intelHex]{:target="_blank"} to write the output of a compiler. Bytes go to consecutive addresses until you
set another one:

{:.code-example}
```java
IntelHEX hex = new IntelHEX();
hex.setNextAddress(0x100);
hex.add(program);
hex.generate(output);
```

`new ByteCode(hex.getCode())` makes the payload of a [compiled program]({{ site.baseurl }}/compiler/output) from the same
data. `IntelHEX.parse(file)` reads a file back.

## CP/M disk images

Package [`net.emustudio.emulib.io.cpmfs`][cpmfs]{:target="_blank"} reads and writes files in images of CP/M disks.
`CpmFormat` describes the disk, `DriveIO` accesses the image, and `CpmFileSystem` lists, reads, and writes files.

## Sound

Two classes in `net.emustudio.emulib.io.audio` play sound. `AudioSink` plays samples which the plugin computes, and
`SamplePlayer` plays audio files. A plugin which opens them must also close them in `destroy()`.

**`AudioSink`** accepts signed 16-bit little-endian PCM with interleaved channels:

{:.code-example}
```java
AudioSink output = AudioSink.open(48_000, 2);
output.accept(pcm, length); // the array can be used again after this call
output.flushAudio();        // in reset(): forget sound which was not played yet
output.close();             // in destroy()
```

Another thread does the playback, so `accept` never slows down the emulation. If samples come faster than the sound card
plays them, the newest ones are dropped. `open` throws `LineUnavailableException` if there is no sound card; use
`AudioSink.NULL` then, which plays nothing. `WavRecorder` is also an `AudioSink`, and stores samples in a WAV file.

**`SamplePlayer`** plays files identified by a key, usually an enum or a string:

{:.code-example}
```java
SamplePlayer<String> effects = new SamplePlayer<>(48_000);
effects.setVolumePercent(25);
effects.load("alarm", Path.of("alarm.wav"));
effects.play("alarm", true); // repeat until stopped
effects.stop("alarm");
effects.close();
```

More samples can play at once. A key without a loaded file is silent, so the device can work without optional files.
`captureAudio` returns the mix of samples which play now, for a recording.

## Video recording

[RecordingSession][recording]{:target="_blank"} records MP4 files with stereo sound. The plugin supplies pictures and
samples, and the session encodes them in its own thread:

{:.code-example}
```java
RecordingSession session = new RecordingSession(width, height, 1, 60, 48_000);
session.captureVideo(pixels);        // width × height colors 0xRRGGBB
session.captureAudio(pcm, length);   // signed 16-bit little-endian stereo
session.stop(file);                  // or null to discard the recording
```

Width and height must be even. The third and fourth arguments are the frame rate as a fraction: 60 / 1 frames per second
in the example. A computer with an unusual rate can give its frame length in cycles and its CPU frequency in Hz.

The session never slows down the emulation. If the encoder cannot keep up, recording fails: capture methods return
`false`, and `getFailure()` tells why. `stop` waits for the encoder, so do not call it on the UI thread. The device
`spaceinvaders-display` has a complete example in [VideoRecorder][videoRecorder]{:target="_blank"}.

## Timing

`CpuClock` paces a CPU, see [Emulating accurate timing]({{ site.baseurl }}/cpu/engine#emulating-accurate-timing). Devices
measure time in CPU cycles, see [Cycle listeners]({{ site.baseurl }}/cpu/rootclass#cycle-listeners).

`Sleep.precise(nanos)` waits in real time, more precisely than `Thread.sleep`. The last part of the wait keeps one host
core busy, so do not use it for long waits.

[emulib]: {{ site.baseurl }}/emulib_javadoc/
[numbers]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/number/Numbers.html
[bits]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/number/Bits.html
[intelHex]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/io/IntelHEX.html
[cpmfs]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/io/cpmfs/package-summary.html
[recording]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/io/recording/RecordingSession.html
[videoRecorder]: https://github.com/emustudio/emuStudio/blob/develop/plugins/device/spaceinvaders-display/src/main/java/net/emustudio/plugins/device/spaceinvaders/VideoRecorder.java
