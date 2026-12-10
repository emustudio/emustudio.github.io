---
layout: default
title: Utility classes
nav_order: 4
parent: Plugin basics
permalink: /plugin_basics/utility_classes
---

{% include analytics.html category="developer" %}

# Utility classes

emuLib provides shared utilities for plugin developers. This page covers common uses; see the
[emuLib Javadoc][emulib]{:target="_blank"} for full contracts.

## Intel HEX file generator

Use [IntelHEX][emulib_intelhex]{:target="_blank"} to write the bytes produced by a compiler to an Intel HEX file.
Set the address before adding bytes when the program starts at a specific address or has gaps.

```java
byte[] program = ...;

IntelHEX hex = new IntelHEX();
hex.setNextAddress(0x100); // optional; sparse output can set addresses explicitly
hex.add(program);

hex.generate(Path.of("output-file.hex"));
hex.loadIntoMemory(memory); // MemoryContext<Byte>
```

If the compiler also loads programs into the virtual computer, use the same `IntelHEX` object to write the bytes
to a `MemoryContext<Byte>`. See [File loaders]({{ site.baseurl }}/plugin_basics/file_loaders) for reading existing files.

## Audio playback

In emuLib 12.1.0, `net.emustudio.emulib.audio` provides two playback utilities.
Plugins own their output resources and close them when the device is destroyed.

`AudioSink` accepts interleaved signed 16-bit little-endian PCM, with a configurable sample rate and channel count:

```java
AudioSink output = AudioSink.open(48_000, 2);
output.accept(pcm, length); // complete stereo frames; buffer can be reused after this call
output.flushAudio();       // on reset: discard pending audio, rather than drain it
output.close();            // on device destruction
```

The Java Sound output copies batches into a bounded queue and writes them on a worker thread. A full queue drops
the newest batch without blocking emulation. `AudioSink.NULL` discards samples for headless or silent execution.
Opening a device can fail; the plugin decides whether to continue silently or report an initialization error.
Generate and scale PCM in the plugin, then submit the same bytes to playback and recording sinks.

`SamplePlayer<K>` plays overlapping effects identified by a plugin's enum, strings or other keys:

```java
SamplePlayer<String> effects = new SamplePlayer<>(48_000);
effects.setVolumePercent(25);
effects.load("alarm", Path.of("alarm.wav"));
effects.play("alarm", true);                   // restart and loop until stopped
byte[] stereoPcm = effects.captureAudio(800);   // for one 60 Hz recording frame
effects.stop("alarm");
effects.close();
```

Files are converted to mono PCM at the configured rate. Capture mixes currently playing effects into stereo PCM,
applying volume and clipping overlapping samples to the signed 16-bit range. It reads host playback positions;
it does not advance effects or provide an emulated clock. Missing identifiers are silent, while loading errors
are reported to the caller. `stopAll()` stops effects without unloading them; `close()` releases samples but
retains volume and permits later loading. Hardware synthesis, timing, filename conventions and controls stay in
the plugin. Playback uses only the JDK, with no additional dependency.

## Video and audio recording

`net.emustudio.emulib.recording.RecordingSession` records MP4 video with stereo PCM audio. It owns H.264
encoding, audio buffering, the bounded worker queue and temporary file cleanup. Plugins supply native frames,
their timing, and already mixed signed 16-bit little-endian stereo PCM. JCodec is an emuLib runtime dependency;
plugins use only the emuLib API.

```java
RecordingSession session = new RecordingSession(width, height, 1, 60, 48_000);
session.captureVideo(frame);              // inputs are copied
session.captureAudio(stereoPcm, length);
session.stop(outputPath);                 // save MP4; call off the UI thread
```

Dimensions must be positive and even. The third and fourth constructor arguments define the rational frame rate
as `videoRate / videoScale`; Spectrum can use its frame T-states and CPU frequency without rounding to 50 fps.
Capture returns false when stopped or failed; `getFailure()` supplies the failure. Queue overload fails recording
instead of blocking emulation. `stop(null)` or `close()` discards the recording.

For Swing displays, [`RecordingControls`]({{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/ui/components/RecordingControls.html)
handles the record button, save chooser, and background work. Call `start(createSession, attach)` on the event-dispatch
thread. The factory creates the session in the background, and the callback attaches the frame and audio inputs on the
event-dispatch thread. On stop, detach those inputs, then call `stop(session, true)` to prompt for a file or
`stop(session, false)` to discard. When the window closes, call `discardPendingStart()` to discard a session that is
still being created. The plugin supplies frame pacing and audio.

## Bits utilities

Use [Bits][emulib_bits]{:target="_blank"} to transform an integer value extracted from an instruction.
An [Edigen-generated disassembler]({{ site.baseurl }}/cpu/disassembler) applies operand transforms such as
byte-order reversal and formats the result for display.

## Number utilities

Use [Numbers][emulib_numbers]{:target="_blank"} to read integers from memory cells. Choose the byte order of the
emulated CPU. For example, `Numbers.readInt(word, Numbers.Strategy.LITTLE_ENDIAN)` treats the first cell as the low byte.

Use `parseRadix()` to accept values such as `0x1F` or `1Fh` from a text field. Trim the input first if you accept
surrounding spaces, and handle `NumberFormatException` for invalid input. Use `formatHex()` to display a value with
leading zeroes. The digit count is a minimum, so a four-digit field can display a longer value.

## Sleep utilities

Use [SleepUtils.preciseSleepNanos][emulib_sleeputils]{:target="_blank"} for a short timed wait on a worker thread.
It combines sleeping and spinning based on measured sleep precision.

## CPU timing

Use [AccurateFrequencyRunner]({{ site.baseurl }}/cpu/engine#emulating-accurate-timing) to pace a CPU at its configured
frequency. Devices that need to time actions such as video frames or tape transitions should use
[CPU cycle listeners]({{ site.baseurl }}/cpu/rootclass#cycle-listeners).

[emulib]: {{ site.baseurl }}/emulib_javadoc/
[emulib_intelhex]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/io/IntelHEX.html

[emulib_bits]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/Bits.html
[emulib_numbers]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/Numbers.html

[emulib_sleeputils]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/SleepUtils.html
