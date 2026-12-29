---
layout: default
title: Profiling a CPU emulator
nav_order: 6
parent: Writing a CPU
permalink: /cpu/profiling
---

{% include analytics.html category="developer_cpu" %}

# Profiling a CPU emulator

Profile a CPU when it cannot keep its speed. Users see it in the status panel: the measured frequency is lower than the
required one. This page goes from the whole computer to the CPU alone:

1. Prepare a workload which you can repeat.
2. Record the whole virtual computer and find out if the CPU is the problem.
3. Measure the CPU without a speed limit.
4. Choose a better [execution technique]({{ site.baseurl }}/cpu/engine) by the numbers.

## Prepare a workload

Follow these rules, otherwise results of two runs cannot be compared:

1. Choose a program which shows the problem and ends by itself. Keep the same computer, input, and frequency.
2. Write down the version of emuStudio, the JDK, and the host CPU.
3. Repeat each measurement at least five times. Each run is a new process. Compare medians, and look at the range too.
4. Measure time with the profiler off. Use separate runs with the profiler on to explain the time.

If the computer is slow only while recording instructions, measure it with recording on and off. Recording always uses
`stepInternal()`, so it does not profit from an optimized `runInternal()`.

The examples below use this program for the 8080. Save it as `workload.asm`. It executes about 1.34 billion instructions
and stops:

{:.code-example}
```asm
    MVI C, 14h
again:
    MVI B, 0FFh
outer:
    LXI D, 0000h
inner:
    DCX D
    MOV A, D
    ORA E
    JNZ inner
    DCR B
    JNZ outer
    DCR C
    JNZ again
    HLT
```

## Record the whole virtual computer

JDK Flight Recorder (JFR) is a profiler which is a part of the JDK. Record emuStudio while it runs:

1. Start emuStudio, load the program, and pause before the part to measure.
2. Find the number of the emuStudio process with `jcmd -l`, and start recording. Replace `PID` with the number:

   ```bash
   jcmd PID JFR.start name=machine settings=profile
   ```

3. Run the program until the problem shows up.
4. Save the recording. Use an absolute path, because the emuStudio process writes the file:

   ```bash
   jcmd PID JFR.dump name=machine filename=/tmp/machine.jfr
   jcmd PID JFR.stop name=machine
   ```

5. Open the file in [JDK Mission Control][jmc]{:target="_blank"}, or print it:

   ```bash
   jfr print --events jdk.ExecutionSample --stack-depth 15 /tmp/machine.jfr
   ```

The recording has samples of what threads did. The CPU works on the thread `emuStudio-emulation`. Look at these events:

- **Execution samples** show where the CPU spends time. Samples in `CpuClock` are waiting, because the clock waits in a
  busy loop. If there are many, the CPU is fast enough. Samples below `read` and `write` of a context belong to the memory
  or to a device.
- **Allocations and garbage collection** (`jdk.ObjectAllocationSample`, `jdk.GarbageCollection`) show objects created
  while instructions run. A good engine creates none.
- **Waiting** (`jdk.ThreadPark`, `jdk.JavaMonitorEnter`) on the emulation thread means that a device blocks the CPU.

If the display is slow but the CPU is not, look at the thread `AWT-EventQueue-0`, which draws the GUI.

## Measure the CPU without a speed limit

[Automation]({{ site.baseurl }}/plugin_basics/automation) runs a program without a GUI. Set the frequency to infinity, and
the CPU never waits:

{:.code-example}
```bash
./emuStudio --no-gui -cf config/MITSAltair8800.toml -i workload.asm automation --set cpu.frequency_khz=inf
```

The time is in `logs/automation.log`, between `Running emulation...` and `Normal stop`:

```text
2026-12-29 12:47:18,028 [INFO] Running emulation...
2026-12-29 12:47:27,899 [INFO] Normal stop
```

To record the same run, pass options to the JVM. It writes the file when it ends:

{:.code-example}
```bash
JAVA_TOOL_OPTIONS="-XX:StartFlightRecording=settings=profile,dumponexit=true,filename=engine.jfr" \
  ./emuStudio --no-gui -cf config/MITSAltair8800.toml -i workload.asm automation --set cpu.frequency_khz=inf
```

### Read the result

This is a result of five runs on a 64-bit ARM computer with Amazon Corretto 21. Your numbers will be different, but the
steps are the same:

1. *Time of an instruction.* The median is 9.87 s, and `9.87 s / 1.337 billion = 7.4 ns` per instruction.
2. *Budget.* The inner loop takes 24 cycles for 4 instructions, so 6 cycles per instruction on average. At 2 MHz, there are
   `6 / 2,000,000 Hz = 3,000 ns` for one instruction.
3. *Load.* `7.4 / 3,000` is about 0.25 %. The CPU is more than fast enough, and there is no reason to change it.

Execution samples of the run show what the rest of the time is:

{:.table-responsive}
{:.table .table-stripped}
|---
| Method on the top of the stack | Samples | What it is
|-|-|-
| `Invokers.checkCustomized` | 337 | Calling a handler from the table
|---
| `CpuImpl.runInternal` | 258 | The loop, with small methods which the JVM put into it
|---
| `EmulatorEngine.getreg`, `getpair` | 78 | Reading registers
|---
| `MemoryContextImpl.read` | 48 | Reading instructions from the memory
|---
| `addCycles` | 21 | The clock and cycle listeners
|===

Selecting a handler takes the largest part. If this CPU were too slow, that would be the first thing to improve.

Simple changes can help more than a new technique. The 8080 once read addresses from the memory as an array of two bytes,
and a profile showed that all allocations came from there. Two reads of a single byte made a test loop with `STA` and `JMP`
36 % faster.

## Confirm the bottleneck with a second tool

JFR samples only at some places of the code, so check surprising results with another tool.

**async-profiler** shows a [flame graph][async-profiler]{:target="_blank"}, where wider frames took more time. It can
measure CPU time, real time with waiting, and allocations:

```bash
asprof -e cpu -d 20 -f engine-cpu.html PID
asprof -e wall -d 20 -f machine-wall.html PID
asprof -e alloc -d 20 -f machine-alloc.html PID
```

See its [profiling modes][async-modes]{:target="_blank"} for what your system supports.

**perf stat** counts events of the host CPU on Linux. Use it if you think that the host predicts jumps between handlers
badly:

```bash
perf stat -r 5 -e cycles,instructions,branches,branch-misses -- \
  ./emuStudio --no-gui -cf config/MITSAltair8800.toml -i workload.asm automation --set cpu.frequency_khz=inf
```

The share of badly predicted jumps is `branch-misses / branches`. The numbers include the start of emuStudio, so use a long
program. Change only the way of selecting handlers, and check that both time and misses get lower. See the
[perf stat manual][perf-stat]{:target="_blank"}.

## Choose an emulation technique from the profile

### Calculate the budget and experiment threshold

Treat the cutoffs as starting heuristics. Compare equal guest work. Count work of devices on the emulation thread
toward the budget, but not waiting in `CpuClock`. For hot spots, count each CPU sample once.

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

After each change, run tests of instructions again. Then check that the computer keeps its speed with all devices and
with the speed limit on.

[jmc]: https://openjdk.org/projects/jmc/
[async-profiler]: https://github.com/async-profiler/async-profiler/blob/master/docs/GettingStarted.md
[async-modes]: https://github.com/async-profiler/async-profiler/blob/master/docs/ProfilingModes.md
[perf-stat]: https://man7.org/linux/man-pages/man1/perf-stat.1.html
