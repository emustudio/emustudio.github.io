---
layout: default
title: Optional machine debugging
nav_order: 5
parent: Writing a CPU
permalink: /cpu/debugging
---

# Optional machine debugging

`Debugging` is an optional interface on the CPU plugin root. The plugin defines the machine's expressions and
reports what the CPU executes. emuStudio uses those reports for breakpoints, watches, recording, and execution control.

## Debugging interface

In [Debugging][debugging]{:target="_blank"}, `compile(source)` binds names and functions to the machine.
The returned expression's `test()` and `display()` read the current state without changing it.
`getExpressionsHelp()` returns a plain-text reference for the accepted syntax, names, and functions.

`observe(observer, capture)` installs one observer. Closing the returned handle detaches it. The capture mode
determines what the plugin collects during execution.

| Capture mode | Instruction and resulting address, when available | Ordered guest accesses | Recorded `StepView` |
|---|---|---|---|
| `INSTRUCTION` | Yes | — | — |
| `ACCESSES` | Yes | Yes | — |
| `FULL` | Yes | Yes | Yes |

## DebuggingSupport

Most CPUs implement `Debugging` with [DebuggingSupport][debugging-support]{:target="_blank"}. It evaluates
expressions, records steps, and hands them to the observer. The plugin describes its machine once and reports
each step:

```java
DebuggingSupport debugger = new DebuggingSupport("8080", StepView.AccessFormat.BYTE,
        new DecoderImpl(DebuggingSupport.readOnly(memory, at -> at & 0xFFFF)));
debugger.register("A", 1, () -> regs[REG_A]);
debugger.register("H", 1, () -> regs[REG_H]);
debugger.register("L", 1, () -> regs[REG_L]);
debugger.registerPair("HL", "H", "L");
debugger.register("PC", 2, () -> PC);
debugger.addMemoryFunctions(memory);
debugger.onActivityChanged(accesses -> engineMemory = accesses ? debugger.instrument(memory) : memory);
```

The CPU's `compile()`, `getExpressionsHelp()`, and `observe()` delegate to it. Expressions then accept the
registered names, `reg("name")`, `mem[address]` and its 16- and 32-bit variants, and `read[address]` and
`write[address]` for the current step's accesses. `addFunction()` adds machine-specific functions, and
`setValueFormatter()` adds display formats.

Machines without byte memory choose another access format: `WIDE_BYTE` for addresses above 16 bits, `WORD` for
32-bit cells, or named tapes. Such plugins report accesses through `access()` or `tapeAccess()` instead of
`instrument()`.

## Engine integration

Run and Step share the same execution callbacks on the CPU worker.

- `beforeStep()` runs at the instruction boundary, before any guest effects. A return value of `true` requests a
  stop and leaves the guest PC and state at that boundary.
- The decoded instruction describes the encoding before execution. This preserves the dispatched bytes when an
  instruction overwrites itself. Guest reads, writes, and I/O are collected at their point of execution.
- `afterStep(step)` closes the execution attempt, including a fault. `Debugging.Step` holds the result:
  `completed()` reports whether the attempt completed. `instruction()` and `nextAddress()` are optional and
  must reflect the facts available. An interrupt-only step has no decoded instruction. In `FULL` mode,
  `capture()` holds a `StepView` that can describe the interrupt.
- A return value of `true` from `afterStep()` requests a stop at the resulting boundary. An existing guest stop
  or fault takes precedence.

Inspection follows the [CPU's memory mapping]({{ site.baseurl }}/memory/#cell-type-size-and-annotations) and
produces no guest access events. Guest accesses retain their order, including repeated accesses to the same
address. A rejected guest write still counts as a write attempt.

Plugin controls apply register and memory edits directly, including while the CPU is running. Swing work runs on
the event-dispatch thread.

With `DebuggingSupport`, the engine calls `begin(PC)` before each instruction and `end(completed, PC)` after it.
`begin()` returns `false` when `beforeStep()` requests a stop; `end()` returns `true` when `afterStep()` does.
The [8080 engine][engine-8080]{:target="_blank"} pairs them in a `finally` block. `describeInterrupt()` and
`decodeAt()` describe steps that acknowledge an interrupt.

## Values and recorded presentation

`Debugging.Value` describes a watch value and its display formats. `StepView` is an immutable record of a step's summary
and details. It contains the captured values needed to render the step without the original virtual computer.

If `ADI 01h` changes `A` from `FFh` to `00h`, the recorded details can show both values. An `A` watch reads the
accumulator each time the expression is evaluated.

Each access row has a tag that identifies the accessed location, so the debugger can find the step that last
wrote it.

## Failure behavior

Invalid expressions are reported as watch errors. Instrumentation failures are diagnostic and leave guest
execution in control. When decoding fails, the step can still report completion and the resulting PC if known,
with the decoded instruction field empty. The plugin delivers the requested events even when writing a recording
slows execution.

## Runtime instruction flow

The debugger builds its runtime graph from completed decoded instructions and their actual resulting addresses.
For a conditional jump at `0102h`, the edge goes to the jump target when the condition is true and to the
fall-through address when it is false. A successful CPU reset clears the graph and keeps annotations.

### Optimized execution

Batching is available in `INSTRUCTION` mode after `DebuggingSupport.begin()` allows execution and
`canBatchInstructions()` confirms observer opt-in. `endBlock()` delivers a [Debugging.Block][block]{:target="_blank"}
with actual instruction and transition facts, including the final instruction and the edge to its resulting PC.
Unchanged facts may be omitted after delivery to the same observer. A reset or a new observer requires fresh facts.

Blocks must preserve stop behavior at instruction boundaries and allow prompt pauses and stops. A block ends
before an instruction whose fault or device access would be hidden by batching. `ACCESSES` and `FULL` always
report individual steps. The BrainDuck engine, for example, ends a block before I/O or a possible failure.

## Reference

See [Debugging][debugging]{:target="_blank"}, [DebuggingSupport][debugging-support]{:target="_blank"},
[StepView][step-view]{:target="_blank"}, and
[DecodedInstruction][decoded]{:target="_blank"} for the complete API.

[debugging]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/debugger/Debugging.html
[debugging-support]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/debugger/DebuggingSupport.html
[block]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/debugger/Debugging.Block.html
[step-view]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/debugger/StepView.html
[decoded]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/cpu/DecodedInstruction.html
[engine-8080]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/8080-cpu/src/main/java/net/emustudio/plugins/cpu/intel8080/EmulatorEngine.java
