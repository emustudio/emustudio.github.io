---
layout: default
title: Optional machine debugging
nav_order: 5
parent: Writing a CPU
permalink: /cpu/debugging
---

# Optional machine debugging

A CPU plugin can implement `Debugging` alongside `CPU`. emuStudio owns breakpoints, watches, recording, and execution
control. The plugin supplies the CPU state, instruction boundaries, and ordered guest accesses. Add this support
after the engine can Run and Step through the same instruction logic.

## Debugging interface

Implement [Debugging][debugging]{:target="_blank"} on the CPU plugin root to supply machine-specific expressions
and report executed instructions. emuStudio already manages watches, breakpoints, and recordings.

For a register watch such as `A`, resolve the name in `compile()` and return an expression that reads the accumulator
when tested or displayed. This lets a single compiled watch follow the register as it changes. Use `ExpressionParser`
to share the expression syntax and `ByteMemoryExpressions` for byte memory. In `getExpressionsHelp()`, list the
syntax, registers or other names, and functions the Watches panel accepts.

| Capture mode | What to provide |
|---|---|
| `INSTRUCTION` | The decoded instruction and resulting address. |
| `ACCESSES` | The same instruction details plus guest accesses. |
| `FULL` | The instruction details, guest accesses, and a recorded `StepView`. |

## Engine integration

Wrap the instruction operation shared by Run and Step. [DebuggingSupport][debugging-support]{:target="_blank"}
can manage the observer and capture mode. The [8080 engine][engine-8080]{:target="_blank"} wraps its dispatch
with `begin(PC)` and `end(completed, PC)` on its machine-specific debugger helper.

1. At the instruction boundary, call the observer's `beforeStep()`. If it requests a stop, leave the guest PC and
   state at that boundary. When using `DebuggingSupport.begin()`, a `false` result means the observer requested a stop.
2. Capture the decoded instruction before execution. If an instruction writes over its own encoding, the recording
   should still show the bytes originally dispatched. Collect guest accesses in the engine's read, write, and I/O helpers.
3. After the attempt, report whether the instruction completed and the resulting PC, when available. Use a `finally`
   block around execution so a fault also closes the capture. Respect a stop requested by `afterStep()` and preserve
   the original guest stop or fault if one already occurred.
4. If an interrupt is accepted at that boundary, report the interrupt and resulting PC. If decoding fails, report
   the failure with the available details. Supply a `StepView` only in `FULL` mode.

Use the CPU's [memory mapping]({{ site.baseurl }}/memory/#cell-type-size-and-annotations) for inspection and keep
inspection reads out of the guest access log. Keep repeated accesses to the same address in order. Record a guest
write attempt even when the target rejects it.

Plugin controls apply register and memory edits directly, including while the CPU is running. Keep Swing work on
its event-dispatch thread.

## Values and recorded presentation

Use `ValueView` for the text and formats shown in a watch. Use `StepView` for a recorded instruction's summary and
details, such as a register's before and after values. Capture the values during execution so a later display can
use them independently of the loaded virtual computer.

For example, `ADI 01h` changes `A` from `FFh` to `00h` when the accumulator starts at `FFh`. Store both values in the
step details. The Watches panel reads `A` when it evaluates the watch and displays the current value instead.

To link an access to an earlier write, tag the write row and put a `NavLink` with the same tag on the access row.

## Failure behavior

Report an invalid watch or an instrumentation failure through the debugger so the user can correct it.
Keep emulation running unless an observer requested a stop. During recording, deliver the requested events even
when writing the recording slows execution.

## Runtime instruction flow

Report the PC produced by execution, including after branches, calls, and returns. The debugger adds these
transitions to its graph. For a conditional jump at `0102h`, report the jump target when the condition is true
and the fall-through address when it is false. A successful CPU reset clears the graph and keeps annotations.

### Optimized execution

Use [ExecutedBlock][executed-block]{:target="_blank"} only when `DebuggingSupport.begin()` allows execution and
`canBatchInstructions()` permits instruction-only batching. Report the executed transitions, including the final
instruction and its resulting PC, in `endBlock()`. Report fresh information after reset or when the observer changes.

Use individual steps when batching would hide a stop, a fault, a device access, or requested details. Keep blocks
short enough for pause and stop requests to take effect promptly. The BrainDuck engine batches simple operations
when the observer permits it and exits the batch before I/O or a possible failure. If the observer requests accesses
or full details, capture each instruction individually.

## Reference

See [Debugging][debugging]{:target="_blank"}, [StepView][step-view]{:target="_blank"}, and
[DecodedInstruction][decoded]{:target="_blank"} for the complete API.

[debugging]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/debugger/Debugging.html
[debugging-support]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/debugger/DebuggingSupport.html
[executed-block]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/debugger/ExecutedBlock.html
[step-view]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/debugger/StepView.html
[decoded]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/cpu/DecodedInstruction.html
[engine-8080]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/8080-cpu/src/main/java/net/emustudio/plugins/cpu/intel8080/EmulatorEngine.java
