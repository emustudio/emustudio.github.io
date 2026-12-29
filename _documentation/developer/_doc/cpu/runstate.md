---
layout: default
title: Run states
nav_order: 2
parent: Writing a CPU
permalink: /cpu/runstate
---

{% include analytics.html category="developer_cpu" %}

# Run states

A run state says whether the CPU executes instructions, and if not, why. Users see it in the status panel, and emuStudio
enables commands by it. This page describes the states, shows which of them your CPU returns, explains what happens on
the emulation thread, and ends with controlling the CPU from another plugin.

![States of a CPU. Run and step are possible only from the breakpoint state. Every stopped state needs a reset.]({{ site.baseurl }}/assets/runstate.svg)

## Meaning of the states

A CPU is always in one of five states of the enum [CPU.RunState][runstate]{:target="_blank"}:

{:.table-responsive}
{:.table .table-stripped}
|---
| State | Meaning | Can continue
|-|-|-
| `STATE_RUNNING` | The CPU executes instructions | Runs already
|---
| `STATE_STOPPED_BREAK` | The CPU is paused: after a reset, a step, a pause, or at a breakpoint | Yes
|---
| `STATE_STOPPED_NORMAL` | The program ended, or users stopped it | After a reset
|---
| `STATE_STOPPED_ADDR_FALLOUT` | An instruction used an address which does not exist | After a reset
|---
| `STATE_STOPPED_BAD_INSTR` | An instruction does not exist or failed | After a reset
|===

## Return a state from an instruction

`stepInternal()` returns the state after one instruction:

- `STATE_RUNNING` if the CPU can go on. This is the usual result, even when users only step.
- `STATE_STOPPED_NORMAL` after an instruction which stops the CPU, such as `STP` in SSEM or `HLT` in the 8080.
- `STATE_STOPPED_BAD_INSTR` for an instruction which does not exist.
- `STATE_STOPPED_BREAK` if it makes no sense to go on now, but the CPU could. SSEM returns it when an instruction jumps to
  itself.

You do not have to check addresses. If the memory throws `IndexOutOfBoundsException`, `AbstractCPU` changes it to
`STATE_STOPPED_ADDR_FALLOUT`. Any other exception ends with `STATE_STOPPED_BAD_INSTR` and is in the log.

If an instruction only waits for an interrupt, as `HALT` in Z80 does, keep the CPU running. Return `STATE_RUNNING` and
count cycles until the interrupt comes. Otherwise devices would stop too.

## Run on the emulation thread

emuStudio calls `run()` and `step()` of the CPU on its emulation thread. `AbstractCPU` implements both. `run()` goes
through these steps:

1. It changes the state to `STATE_RUNNING` and tells listeners.
2. It executes the first instruction, even if it has a breakpoint. Otherwise users could not continue from a breakpoint.
3. Before each other instruction, it checks breakpoints and requests to pause or stop.
4. When it cannot go on, it changes the state and tells listeners again.

Pause and stop are only requests. They take effect after the current instruction, so an instruction must not wait for
anything. If it needs input from a device, wait in short intervals and end when the thread is interrupted.
`AbstractCPU` changes `InterruptedException` to a pause.

### Speed up the loop

The loop in `runInternal()` calls `stepInternal()` for each instruction. A CPU can override it with a faster one, for
example to keep registers in local variables. It must have this form:

{:.code-example}
```java
@Override
protected RunState runInternal() throws Exception {
    RunState state;
    do {
        state = stepInternal();
    } while (state == RunState.STATE_RUNNING && canContinue(getInstructionLocation()));
    return state;
}
```

`canContinue` checks breakpoints and requests, and is fast enough to be called for each instruction. Do not leave it out.
`stepInternal()` must still work, because emuStudio uses it for stepping and for recording of instructions.

## Listen to states

A plugin which needs to know the state has two options:

**`CPUListener`**, added to `CPUContext`, belongs to the CPU. It has `runStateChanged` and `internalStateChanged`. The
second one is called when registers could change: after a run, a step, a reset, or a change in the debugger.

**`RunStateListener`**, added to `MachineControl`, belongs to the whole computer. emuStudio can execute steps with a
delay between them. The CPU stops after each step, but the computer is running all the time. Prefer this listener, unless
you show registers.

## Control the CPU from a plugin {#control-the-cpu-from-a-plugin}

A front panel or a memory window sometimes needs to run or reset the computer. Plugins never call the CPU directly. They
use [MachineControl][machineControl]{:target="_blank"}, which puts all commands to one queue. The SSEM memory resets the
CPU after it loads an image:

{:.code-example}
```java
MachineControl control = applicationApi.getMachineControl();
control.setProgramStart(entryPoint);
control.resetCpu(entryPoint);
```

These commands exist:

{:.table-responsive}
{:.table .table-stripped}
|---
| Command | What it does
|-|-
| `start()`, `pause()`, `step()`, `stop()` | The same as buttons in the main window
|---
| `reset()` | Resets the CPU, the memory, and devices
|---
| `resetCpu(address)` | Resets only the CPU
|---
| `resetDevices()` | Resets only devices
|---
| `setProgramStart(address)` | Sets where the CPU starts after next resets. It is not a command and takes effect at once
|===

Commands return immediately with a `CompletableFuture`. It completes when the command is finished, or fails if the
command is not possible in the current state.

{: .warning }
> Never wait for the future on the emulation thread, for example in `read` or `write` of a device. The command waits for the
> end of the instruction, and the instruction would wait for the command.

[runstate]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/cpu/CPU.RunState.html
[machineControl]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/application/MachineControl.html
