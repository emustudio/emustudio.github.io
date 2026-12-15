---
layout: default
title: Writing a device
nav_order: 7
permalink: /device/
---

{% include analytics.html category="developer_device" %}

# Writing a device

Implement [Device][device]{:target="_blank"} on a [plugin root]({{ site.baseurl }}/plugin_basics/#plugin-structure).
Keep device behavior separate from its windows so it can also work in headless mode.

- If other plugins need to read from or write to the device, provide a [DeviceContext][deviceContext]{:target="_blank"}
  and register it in the constructor. Look up any CPU or memory context the device needs in `initialize()`.
- If the device has a main window, implement `showGUI()` and `isGuiSupported()`. For a separate settings window,
  implement `showSettings()` and `isShowSettingsSupported()`. Check `PluginSettings.EMUSTUDIO_NO_GUI` and create
  windows only when the GUI is available.
- In `destroy()`, dispose any windows, remove listeners, and close resources the device opened.

The [SSEM display][ssem-display]{:target="_blank"} is a small example. It looks up memory in `initialize()`, opens
its display only in GUI mode, and disposes it in `destroy()`.

## Device I/O

`DeviceContext<R, W>` reads with `readData(address)` and writes with `writeData(address, value)`.
Document the endpoint's address space and value range. For example, a device can accept absolute I/O ports,
register offsets, or tape positions. Use separate read and write types when they differ.

Terminals and serial links use `DeviceContext<Byte, Byte>` at address 0. Byte-wide CPU ports use
`DeviceContext<Integer, Integer>` with unsigned values from 0 to 255. Return the matching class from
`getReadType()` and `getWriteType()`. Use `Void` and `Void.class` for an unsupported direction.
Register a device-specific interface for parameterized values or device-specific operations.

```java
// Provider's constructor
pool.register(providerId, endpoint, DeviceContext.class);

// Consumer's initialize()
DeviceContext<Byte, Byte> connected = pool.getDevice(pluginId, Byte.class, Byte.class);
connected.writeData(0, (byte) 0x41);
```

Attach port devices with `attachDevice(port, device)`. If a device decodes the full I/O address,
override `acceptsRead(port)` and `acceptsWrite(port)` for the operations it responds to. Both methods
default to `true`. Attach the device at each low-byte slot it can respond to. The ZX Spectrum bus lets
several devices share a slot. It combines matching reads with bitwise AND and sends writes to every
matching device.

## Audio and recording resources

Choose an [audio utility]({{ site.baseurl }}/plugin_basics/utility_classes#audio-playback) based on the input.
Use `AudioSink` for PCM samples the device generates and `SamplePlayer` for prerecorded effects.
Use [RecordingSession]({{ site.baseurl }}/plugin_basics/utility_classes#video-and-audio-recording) to record
frames and audio.

Time frames and samples with [CPU cycle listeners]({{ site.baseurl }}/cpu/rootclass#cycle-listeners).
Use worker threads for blocking playback, encoding, and saving. On reset, flush pending audio so it does not play in
the next run. On destruction, remove the cycle listener and close the audio and recording resources.

[device]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/device/Device.html
[deviceContext]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/device/DeviceContext.html
[ssem-display]: https://github.com/emustudio/emuStudio/blob/develop/plugins/device/ssem-display/src/main/java/net/emustudio/plugins/device/ssem/display/DeviceImpl.java
