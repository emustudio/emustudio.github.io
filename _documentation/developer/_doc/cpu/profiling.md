---
layout: default
title: Profiling a CPU emulator
nav_order: 6
parent: Writing a CPU
permalink: /cpu/profiling
---

# Profiling a CPU emulator

Profile the virtual computer to find where users lose time. Then run the same engine without host clock pacing to
measure instruction execution. Use both measurements before changing [execution technique]({{ site.baseurl }}/cpu/engine).
A virtual computer that maintains its configured frequency can spend much of its wall-clock time waiting in
`AccurateFrequencyRunner` by design. A machine that falls behind may be limited by the CPU, memory, or a connected device.

## Set up the comparison

1. Pick a repeatable guest workload that exhibits the problem. Keep the computer configuration, program or disk image,
   guest input, frequency, and stop condition fixed. For example, stop after the same frame or guest program result.
   Record the emuStudio revision, JDK version, and host CPU. Keep the benchmark JDK and JVM flags the same in both runs.
2. Record the normal run with its original devices and debugger settings. If performance changes during instruction
   recording, repeat with recording off and with the capture mode that causes the slowdown. For a graphical slowdown,
   keep the GUI in the reproduction and compare a headless run separately.
3. Warm up each engine in its own JVM, then measure the same guest work several times. Use the median and range of
   the measurements with profiling off for the comparison. Use separate profiled runs to explain the difference. Count original
   guest instructions, including instructions combined by an optimized path, or use one fixed guest task with a checked result.
4. Report host nanoseconds per guest instruction for the isolated engine and elapsed time or achieved guest frequency
   for the full virtual computer. Compare guest cycle totals and output independently of host time.

## Record the full virtual computer

Start emuStudio, load the guest workload, and pause before the part you want to measure. In a terminal, use `jcmd`
from the JDK to find the emuStudio JVM. Run it as the same user as the JVM.

```bash
jcmd -l
printf 'emuStudio JVM PID: '
read -r cpu_pid
jcmd "$cpu_pid" JFR.start name=machine settings=profile
```

Resume the workload and reproduce the slowdown. After it finishes, dump the recording while emuStudio is still
open, then stop the recording. Use an absolute output path because the target JVM resolves the filename.

```bash
jcmd "$cpu_pid" JFR.dump name=machine "filename=$PWD/emuStudio-machine.jfr"
jcmd "$cpu_pid" JFR.stop name=machine
jfr summary emuStudio-machine.jfr
jfr print --events jdk.ExecutionSample --stack-depth 15 emuStudio-machine.jfr
```

Open the recording in [JDK Mission Control][jmc]{:target="_blank"} for the caller tree, allocation sites, and
the time range. Start with the threads and stacks that reach the CPU engine. Check the Swing event-dispatch thread
and device threads too if the symptom is dropped frames or slow input. The [JDK command reference][jcmd]{:target="_blank"}
describes the recording commands and the `profile` configuration.

- **Execution samples.** Expand stacks from `EmulatorEngine.run()` or the dispatch method. Look at samples in the
  method itself and in the methods it calls. The call tree under dispatch can contain memory, device, and opcode handler work.
- **Allocations and GC.** On JDK 21, look at `jdk.ObjectAllocationSample` and `jdk.GarbageCollection`. Inspect where
  memory is allocated, especially `DecodedInstruction`, recorded accesses, copied buffers, and debugger UI updates.
- **Waiting.** Look at `jdk.ThreadSleep`, `jdk.ThreadPark`, and `jdk.JavaMonitorEnter` around the slow interval.
  Follow the call stack to tell a frequency runner's intentional wait from device I/O, lock contention, or recording output.

For a reproducible [headless automation run](/documentation/user/application/automation), start the recording with
the distribution's launcher and let it write the file when the process exits. To try it, save this countdown as
`workload.asm` in the installed emuStudio directory. It exercises arithmetic and branches for several seconds at
the Altair's default clock, then halts. Increase the initial `B` value for a longer capture.

```asm
    MVI B, 06h
outer:
    LXI D, 0000h
inner:
    DCX D
    MOV A, D
    ORA E
    JNZ inner
    DCR B
    JNZ outer
    HLT
```

```bash
JAVA_TOOL_OPTIONS="-XX:StartFlightRecording=settings=profile,dumponexit=true,filename=machine.jfr" \
  ./emuStudio -cf config/MITSAltair8800.toml --input-file workload.asm auto --no-gui
```

Check for `Run result: NORMAL_STOP` and open `machine.jfr`. That recording includes JVM startup and assembly.
Select the execution interval in Mission Control or attach to a running GUI instance to exclude startup and compilation.

## Measure the 8080 engine without pacing

This example runs the real bundled 8080 engine and a simple in-memory `MemoryContext`. The program loops over
`ADI 01h`, `STA 2000h`, and `JMP 0000h`. Each trip executes three guest instructions, covers opcode dispatch,
operand reads, and a guest write, and leaves a byte that the harness can check.

Use this loop to isolate changes to the interpreter. It steps the engine directly, so the frequency runner, device
cycle listeners, and host debugger UI are outside the measurement. Use the full virtual computer run to measure
those paths. Replace the three-instruction loop with a representative guest program before choosing a larger change.

Save the example as `CpuProfile.java` in the emuStudio application checkout, beside `gradlew`.

```java
import jdk.jfr.Configuration;
import jdk.jfr.Recording;
import net.emustudio.emulib.plugin.cpu.CPU;
import net.emustudio.emulib.plugin.memory.AbstractMemoryContext;
import net.emustudio.plugins.cpu.intel8080.Context8080Impl;
import net.emustudio.plugins.cpu.intel8080.EmulatorEngine;

import java.nio.file.Path;
import java.util.Arrays;

public final class CpuProfile {
    private static final int RESULT = 0x2000;
    private static final int INSTRUCTIONS_PER_TRIP = 3;

    public static void main(String[] args) throws Exception {
        long warmupTrips = Long.parseLong(args[0]);
        long measuredTrips = Long.parseLong(args[1]);
        long instructions = Math.multiplyExact(measuredTrips, INSTRUCTIONS_PER_TRIP);
        ByteMemory memory = new ByteMemory();
        int[] program = {0xC6, 0x01, 0x32, 0x00, 0x20, 0xC3, 0x00, 0x00};
        for (int address = 0; address < program.length; address++) {
            memory.write(address, (byte) program[address]);
        }

        Context8080Impl context = new Context8080Impl();
        EmulatorEngine engine = new EmulatorEngine(memory, context);
        context.setCpu(engine);
        engine.reset(0);
        execute(engine, Math.multiplyExact(warmupTrips, INSTRUCTIONS_PER_TRIP));

        engine.reset(0);
        memory.write(RESULT, (byte) 0);
        try (Recording recording = args.length == 3
                ? new Recording(Configuration.getConfiguration("profile")) : null) {
            if (recording != null) {
                recording.start();
            }
            long start = System.nanoTime();
            execute(engine, instructions);
            long elapsed = System.nanoTime() - start;
            if (recording != null) {
                recording.stop();
                recording.dump(Path.of(args[2]));
            }
            if (engine.PC != 0 || (memory.read(RESULT) & 0xFF) != (measuredTrips & 0xFF)) {
                throw new IllegalStateException("Unexpected 8080 result");
            }
            System.out.printf("%.2f ns/guest instruction%n", (double) elapsed / instructions);
        }
    }

    private static void execute(EmulatorEngine engine, long instructions) throws Exception {
        for (long i = 0; i < instructions; i++) {
            CPU.RunState state = engine.step();
            if (state != CPU.RunState.STATE_STOPPED_BREAK && state != CPU.RunState.STATE_RUNNING) {
                throw new IllegalStateException("8080 stopped at step " + i + " with " + state);
            }
        }
    }

    private static final class ByteMemory extends AbstractMemoryContext<Byte> {
        private final byte[] bytes = new byte[0x10000];

        @Override public String getName() { return "Profile memory"; }
        @Override public int getSize() { return bytes.length; }
        @Override public Class<Byte> getCellTypeClass() { return Byte.class; }
        @Override public Byte read(int address) { return bytes[address]; }
        @Override public void write(int address, Byte value) { bytes[address] = value; }
        @Override public void clear() { Arrays.fill(bytes, (byte) 0); }

        @Override
        public Byte[] read(int address, int count) {
            Byte[] cells = new Byte[Math.min(count, bytes.length - address)];
            for (int i = 0; i < cells.length; i++) {
                cells[i] = bytes[address + i];
            }
            return cells;
        }

        @Override
        public void write(int address, Byte[] cells, int count) {
            for (int i = 0; i < count; i++) {
                bytes[address + i] = cells[i];
            }
        }
    }
}
```

Build the distribution from the same emuStudio revision as the engine you are measuring. These commands use a
Bash shell and a JDK 21 on `PATH`. The launch classpath includes the 8080 plugin and the same emuLib used by the app.

```bash
./gradlew :application:installDist
cpu_dist="$PWD/application/build/install/emuStudio"
cpu_cp="$cpu_dist/cpu/8080-cpu.jar:$cpu_dist/lib/*"
mkdir -p profile-classes
javac -cp "$cpu_cp" -d profile-classes CpuProfile.java

for run in 1 2 3 4 5; do
  java -Xms256m -Xmx256m -cp "profile-classes:$cpu_cp" CpuProfile 5000000 50000000
done

java -Xms256m -Xmx256m -cp "profile-classes:$cpu_cp" \
  CpuProfile 5000000 50000000 engine.jfr
jfr summary engine.jfr
jfr print --events jdk.ExecutionSample --stack-depth 15 engine.jfr
jfr print --events jdk.ObjectAllocationSample,jdk.GarbageCollection --stack-depth 15 engine.jfr
```

The first two arguments are warm-up trips and measured trips. The optional third argument enables a recording of
the measured interval. Start with the sample trip counts, then increase the measured count if the engine finishes
too quickly to collect useful samples. For example, if it executes the measured count in two seconds, multiply
that count by ten for a separate, roughly twenty-second profile. Keep the same work for the baseline and candidate.

In this example, `STA` and `JMP` call `EmulatorEngine.readWord()`. The allocation profile can show a `Byte[]`
created by `CpuProfile$ByteMemory.read(int, int)` below `readWord()`. That is a bulk memory read inside the handler.
If it accounts for much of the cost, compare dispatch changes with the same memory implementation, then check whether
the real memory plugin shows the same cost in the full virtual computer.

To relate the isolated result to the guest clock, divide the configured frequency in hertz by the average guest
cycles per instruction in the workload. This example spends `7 + 13 + 10 = 30` guest cycles per trip, or 10 per
instruction. At 2 MHz it needs `2,000,000 / 10 = 200,000` guest instructions per second, a budget of 5,000 host
nanoseconds per guest instruction. Include synchronous memory, device, and debugger work on the CPU thread when
evaluating that budget.

## Confirm the bottleneck with a second tool

Use [async-profiler][async-profiler]{:target="_blank"} when you want a flame graph with Java and native stacks, or
when you need a wall-clock profile. The following commands each capture a separate reproduction on a supported host.
Use the PID of the running emuStudio JVM and keep the workload active for the whole capture.

```bash
asprof -e cpu -d 20 -f engine-cpu.html "$cpu_pid"
asprof -e wall -d 20 -f machine-wall.html "$cpu_pid"
asprof -e alloc -d 20 -f machine-alloc.html "$cpu_pid"
```

In each flame graph, wider frames account for more of the selected event. A wide memory or I/O frame below dispatch
suggests that the memory or device path is expensive. A wide thread wait in the wall-clock profile with little CPU
sampling points to time spent waiting. Open the corresponding stack to see who requested the wait. See the
[async-profiler event modes][async-modes]{:target="_blank"} for event availability and sampling behavior.

On Linux, use [`perf stat`][perf-stat]{:target="_blank"} if profiling points to dispatch overhead and you want to
test a branch prediction hypothesis. For a native switch-versus-threading experiment, run the same workload with
both variants and keep compiler options fixed. This example collects counters over the whole Java harness process,
including JVM startup and warm-up. Use a long measured region so startup has a small effect, and compare the
counters alongside the harness's timing of the measured loop.

```bash
perf stat -r 5 -e cycles,instructions,branches,branch-misses \
  -- java -Xms256m -Xmx256m -cp "profile-classes:$cpu_cp" CpuProfile 5000000 50000000
```

Check whether the machine exposes the selected hardware events. `branch-misses / branches` is the miss rate of the
whole process. To attribute that cost to dispatch, change only the dispatch technique and confirm that elapsed
time and branch misses move together. These hardware counters count host CPU events. Keep them separate from the
number of emulated guest instructions.

## Choose an emulation technique from the profile

### Calculate the budget and experiment threshold

Treat the cutoffs as starting heuristics. Compare equal guest work. Count synchronous device and debugger work
toward the budget, excluding pacing waits. For hot spots, count each CPU sample once.

| Measure | Calculation | Starting rule |
|:--------|:------------|:--------------|
| Load per guest interval | `host work (ns) / (10⁹ × guest cycles / guest Hz)` | Aim for 95th-percentile load `≤ 0.80`. Above `1.00`, the interval misses its deadline. |
| Candidate gain | `1 − candidate median / baseline median` | Alternate versions over at least five fresh runs each. Aim for `max(5%, 2 × relative noise)`. |
| Relative noise | `median(abs(baseline run − baseline median)) / baseline median` | Repeat if timings drift or overlap substantially. |
| Estimated gain | `p × (1 − 1/s)` for CPU time share `p` and local speedup `s` | Halving a `25%` hot spot saves `12.5%` of total CPU time before overhead. |

At 3.5 MHz, 70,000 guest cycles give a 20 ms budget. At 17 ms of host work, load is `0.85`. Save 1 ms to reach `0.80`.

### Match the measurements to a technique

Shares below are percentages of CPU samples. Dispatch share measures handler selection itself.

| Measured signal | Technique to try | Compare or verify |
|:----------------|:-----------------|:------------------|
| Load `≤ 0.80` and dispatch `< 15%`. | **Centralized switch dispatch** for a new engine. Keep existing dispatch if it meets the budget. | Load on the slowest representative workload. |
| Java opcode selection `≥ 15%`. | **Opcode-table dispatch**. | Switch vs. table with identical handlers. |
| Native dispatch `≥ 20%` with opcode tokens. | **Token threading**. | Host time and branch misses per guest instruction. |
| Hot token lookup and repeated execution of stable code. | **Direct threading**, or **indirect threading** if shared entries reduce stream updates. | Build, update, and execute time combined. |
| Repeated decoding `≥ 15%` and hit rate above break-even. | **Decode caching**. | Lookup, miss, and invalidation cost. |
| Flag work `≥ 10%` and `≥ 50%` of produced flags overwritten before a read. | **Lazy flag evaluation**. | Deferred cost and flag values at guest and debugger reads. |
| One short sequence covers `≥ 10%` of guest instructions without overlapping occurrences. | **Instruction fusion**. | Time per original guest instruction. |
| Runtime compilation misses the startup budget and reachable code and mappings are known ahead of time. | **Static binary translation**. | Startup with loading, validation, and fallback. |
| Hot blocks execute at least `2×` their break-even count per cache lifetime. | **Dynamic binary translation**. | Translation cost and state at block exits. |
| Device tests pass with instruction totals and per-cycle callbacks account for `≥ 10%`. | **Instruction-level timing**. | Guest cycle totals and device output. |
| A reproducible timing mismatch occurs between instruction boundaries. | **Bus-cycle or clock-level timing**. | Access order and guest cycle numbers. |
| Dispatch gain falls below the threshold and memory, devices, or recording dominate. | **Keep the CPU technique** and optimize the measured path. | Paced run with the required devices and recording mode. |

### Calculate cache and translation break-even

| Experiment | Break-even calculation | Worked example |
|:-----------|:-----------------------|:---------------|
| Decode cache | `hit rate = (lookup + insertion + invalidation) / (decode avoided + insertion)`. Lookup and invalidation are per attempt, insertion per miss, and decode avoided per hit. | Decode `12 ns`, lookup `3 ns`, insertion `5 ns`, invalidation `1 ns`. Break-even is `9 / 17 ≈ 53%` hits. |
| Dynamic translation | `executions = (translation + cleanup) / (interpreted time − translated time)`. Translated time includes lookup and guards and must be lower. | Build and cleanup `100,000 ns`, interpreter `400 ns`, translated `150 ns`. Break-even is `400` executions. Aim for `800` before eviction or invalidation. |

Check guest state, access order, cycle counts, and debugger stops. Confirm the gain and budget in the normal paced run.

### Worked example from the 8080 harness

This run used the bundled `0.52-SNAPSHOT` 8080 plugin on an Apple M2 Max under Linux with `Amazon Corretto 21.0.11`.
The JVM used a fixed 256 MiB heap and could run on performance cores 4–11. Runs with JFR off used the documented
5 million warm-up trips and 50 million measured trips. The JFR run used 500 million measured trips to capture
about 24 seconds of `ADI`, `STA`, and `JMP`.

| Measure | Observed result |
|:--------|:----------------|
| Packaged engine time | `15.69 ns/guest instruction` median, with a range of `15.66–15.98 ns`. |
| Share of the 2 MHz instruction budget | `15.69 / 5,000 ≈ 0.31%` for the isolated loop at its median speed. |
| JFR execution samples in the measured loop | `1,100 / 2,039` (`53.9%`) ended in `ByteMemory.read()`. `916 / 2,039` (`44.9%`) included `EmulatorEngine.readWord()` in the stack. These groups can overlap. |
| JFR allocation weight in the measured loop | `99.99%` came from the `Byte[]` allocation in `ByteMemory.read(int, int)` under `readWord()`. |

Filter the JFR events to stacks containing `CpuProfile.execute()`. Count each execution sample once per group, and
sum `jdk.ObjectAllocationSample.weight` by allocation site. The profile points to **keeping opcode-table dispatch
and testing the operand-read path first**. A dispatch frame higher in the stack also covers work done by its handlers.

To test the read path, rebuild two temporary copies of the same engine source. Keep the opcode table intact. In the
variant, replace `memory.read(address, 2)` inside `readWord()` with two single-byte reads, keeping the bus captures
and little-endian result. Prepend the corresponding class directory to the harness classpath for each run. These
are the results from alternating fresh JVM runs with profiling off.

| Rebuilt engine | Median host time | Range |
|:---------------|:-----------------|:------|
| Bulk read returning `Byte[]` | `15.61 ns/guest instruction` | `14.63–15.83 ns` |
| Two single-byte reads | `10.00 ns/guest instruction` | `9.99–10.07 ns` |

The rebuilt bulk-read control had relative noise of `0.21 / 15.61 ≈ 1.35%`, so the gain threshold was
`max(5%, 2 × 1.35%) = 5%`.
The read variant cut time by `1 − 10.00 / 15.61 ≈ 35.9%` and passed the harness's guest result check. Its follow-up
recording contained no bulk-array allocation samples in the measured loop. This result applies to the flat-memory
harness. Before adopting the change in a CPU plugin, check bulk and single-byte access behavior on its real memory
and repeat the paced workload with its devices and debugger settings.

[jcmd]: https://docs.oracle.com/en/java/javase/21/docs/specs/man/jcmd.html
[jmc]: https://openjdk.org/projects/jmc/
[async-profiler]: https://github.com/async-profiler/async-profiler/blob/master/docs/GettingStarted.md
[async-modes]: https://github.com/async-profiler/async-profiler/blob/master/docs/ProfilingModes.md
[perf-stat]: https://man7.org/linux/man-pages/man1/perf-stat.1.html
