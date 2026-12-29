---
layout: default
title: Writing a device
nav_order: 7
permalink: /device/
---

{% include analytics.html category="developer_device" %}

# Writing a device

A device is everything in a computer besides the CPU and the memory: displays, terminals, disks, or interface cards. The
plugin root extends [AbstractPlugin][abstractPlugin]{:target="_blank"} and implements [Device][device]{:target="_blank"},
which adds only methods for a window. The rest depends on how the device communicates:

- *It watches a memory.* Displays with a video memory work this way.
- *It exchanges data with a CPU.* Terminals, disks, and most cards are connected to ports of a CPU.
- *It works in real time.* Sound and video must keep up with the emulated clock.

The following sections show one example for each. Devices often combine them.

## Watch a memory

The [SSEM display][ssemDisplay]{:target="_blank"} shows the content of the memory. Nobody sends data to it, so it has no
context. In `initialize()` it finds the memory and adds a listener:

{:.code-example}
```java
@Override
@SuppressWarnings("unchecked")
public void initialize() throws PluginInitializationException {
    MemoryContext<Byte> memory = applicationApi.getContextPool().getOrThrow(MemoryContext.class);
    Crt newCrt = new Crt(memory);
    memory.addMemoryListener(newCrt::memoryChanged);
    crt = newCrt;

    if (applicationApi.getRunMode() == RunMode.CLI_AUTO) {
        applicationApi.getMachineControl().addRunStateListener(this::printWhenStopped);
    }
}
```

The listener runs on the emulation thread and gets the range of changed addresses. It draws only this part to a
[text screen]({{ site.baseurl }}/plugin_basics/gui#emulate-a-screen). The last condition is for
[automation]({{ site.baseurl }}/plugin_basics/automation#write-to-the-console), where the device prints the picture
instead.

`Crt` does not need a window. It is a separate class which can work without a screen, so the device works also in
automation and tests are easy to write.

## Exchange data with a CPU

A device which exchanges data implements [DeviceContext][deviceContext]{:target="_blank"}. Its data type is usually
`Byte`. The example is a terminal: it sends keys to the CPU and shows characters which the CPU writes.

### Connect the device

Two ways of connecting exist, and the CPU decides which one is used:

**The device attaches itself to a port.** CPUs with ports, such as 8080 and Z80, have a method for it in their context.
The device finds the CPU and passes its context to it:

{:.code-example}
```java
@Override
public void initialize() throws PluginInitializationException {
    ExampleCpuContext cpu = applicationApi.getContextPool().getOrThrow(ExampleCpuContext.class);
    cpu.attachDevice(settings.getInt("port").orElse(16), port);
    if (automation) {
        consoleReader.start();
    }
}
```

`Context8080` has the same method. It returns `false` if another device already has the port; report it to the user. Let
users choose port numbers in [settings]({{ site.baseurl }}/plugin_basics/settings).

**The CPU finds the device.** The device registers its context in the constructor, and the CPU gets it from the context
pool. BrainDuck works this way, because it has only one input and one output. Serial cards find terminals the same way.

{:.code-example}
```java
applicationApi.getContextPool().register(DeviceContext.class, port);
```

### Implement the context

The context of the terminal has a queue of keys. The UI thread adds keys to it, and the emulation thread takes them:

{:.code-example}
```java
private final class Port implements DeviceContext<Byte> {
    @Override
    public Class<Byte> getDataType() {
        return Byte.class;
    }

    @Override
    public boolean canRead() {
        return true;
    }

    @Override
    public boolean canWrite() {
        return true;
    }

    @Override
    public ReadState getReadState(int address) {
        boolean ended = inputEnded;     // must be read before the keys, because the last key could come in between
        if (!keys.isEmpty()) {
            return ReadState.READY;
        }
        return ended ? ReadState.ENDED : ReadState.WAITING;
    }

    @Override
    public Byte read(int address) {
        Byte key = keys.poll();
        return key == null ? 0 : key;
    }

    @Override
    public void write(int address, Byte value) {
        if (automation) {
            try {
                applicationApi.getConsole().out().write(value);
            } catch (IOException e) {
                throw new UncheckedIOException(e);
            }
        } else if (text != null) {
            text.append(String.valueOf((char) (value & 0x7F)));
        }
    }
}
```

These rules apply to every device:

- *`read` never waits.* It returns immediately even if there are no data, because the CPU could not be paused otherwise.
  The CPU waits itself if `getReadState` returns `WAITING`.
- *`ENDED` means that no data will ever come*, for example at the end of a file. Without it, a program in automation would
  wait forever.
- *`address` tells the register or port.* A device with one register ignores it.
- *`canRead` and `canWrite` do not change.* Return `false` for a direction which the device does not support.

## Work in real time

A device must not measure time with the clock of the host, because the CPU can be slower, faster, or paused. It counts CPU
cycles instead. Add a [cycle listener]({{ site.baseurl }}/cpu/rootclass#cycle-listeners) and do the work when enough
cycles have passed. For example, at 3.5 MHz a frame of a 50 Hz display takes 70 000 cycles.

The listener runs on the emulation thread for every instruction or a small group of them, so keep it fast. Saving of files
and encoding belong to another thread.

Computers often play sound and record video. emuLib has [utilities]({{ site.baseurl }}/plugin_basics/utility_classes#sound)
for both, which never slow down the emulation.

## Clean up

The computer can be opened and closed many times while emuStudio runs. Two methods return the device to a clean state:

`reset()` puts the device to its state after power on. Forget unfinished data and sounds. Keep what survives a reset in
reality, such as a disk in a drive.

`destroy()` releases what the device opened: threads, files, and sound outputs. Windows are closed by emuStudio.

[abstractPlugin]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/AbstractPlugin.html
[device]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/device/Device.html
[deviceContext]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/device/DeviceContext.html
[ssemDisplay]: https://github.com/emustudio/emuStudio/tree/develop/plugins/device/ssem-display
