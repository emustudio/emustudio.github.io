---
layout: default
title: Optional machine debugging
nav_order: 5
parent: Writing a CPU
permalink: /cpu/debugging
---

# Optional machine debugging

A CPU plugin can implement `Debugging` alongside `CPU`. emuStudio owns breakpoints, watches, recording, and execution
control. The plugin supplies its machine's values, such as processor registers or symbolic tape cells.

## Debugging interface

Implement [Debugging][debugging]{:target="_blank"} on the CPU plugin root to supply machine-specific expressions
and report executed instructions. emuStudio already manages watches, breakpoints, and recordings.

In `compile()`, parse the expression and resolve names without reading the current virtual computer state. Read the state
when the returned expression is tested or displayed. Use `ExpressionParser` to share the expression syntax and
`ByteMemoryExpressions` for byte memory. In `getExpressionsHelp()`, list the syntax, registers or other names,
and functions the Watches panel accepts.

| Capture mode | What to provide |
|---|---|
| `INSTRUCTION` | The decoded instruction and resulting address. |
| `ACCESSES` | The same instruction details plus guest accesses. |
| `FULL` | The instruction details, guest accesses, and a recorded `StepView`. |

## Engine integration

1. Call `beforeStep()` before the instruction changes the virtual computer state. If it returns `true`, stop before executing it.
2. Capture the decoded instruction before executing it. After the attempt, call `afterStep()` with whether it
   completed and the resulting program counter when available. Stop if that callback returns `true`.
3. For an interrupt or a failure without a decoded instruction, report only the details you have. Include a
   `StepView` only in `FULL` mode.

[DebuggingSupport][debugging-support]{:target="_blank"} can manage the observer and capture mode. Use the CPU's
[memory mapping]({{ site.baseurl }}/memory/#cell-type-size-and-annotations) for inspection and keep those reads
out of the guest access log. Record a guest write attempt even when the target rejects it.

Plugin controls apply register and memory edits directly, including while the CPU is running. Keep Swing work on
its event-dispatch thread.

## Values and recorded presentation

Use `ValueView` for the text and formats shown in a watch. Use `StepView` for a recorded instruction's summary and
details, such as a register's before and after values. Capture the values during execution so a later display can
use them independently of the loaded virtual computer.

To link an access to an earlier write, tag the write row and put a `NavLink` with the same tag on the access row.

## Failure behavior

Report an invalid watch or an instrumentation failure through the debugger so the user can correct it.
Keep emulation running unless an observer requested a stop. During recording, deliver the requested events even
when writing the recording slows execution.

## Runtime instruction flow

Report the PC produced by execution, including after branches, calls, and returns. The debugger adds these
transitions to its graph. A successful CPU reset clears the graph and keeps annotations.

### Optimized execution

Use [ExecutedBlock][executed-block]{:target="_blank"} only when `DebuggingSupport.begin()` allows execution and
`canBatchInstructions()` permits instruction-only batching. Report the executed transitions, including the final
instruction and its resulting PC, in `endBlock()`. Report fresh information after reset or when the observer changes.

Use individual steps when batching would hide a stop, a fault, a device access, or requested details. Keep blocks
short enough for pause and stop requests to take effect promptly.

## Reference

See [Debugging][debugging]{:target="_blank"}, [StepView][step-view]{:target="_blank"}, and
[DecodedInstruction][decoded]{:target="_blank"} for the complete API.

[debugging]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/debugger/Debugging.html
[debugging-support]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/debugger/DebuggingSupport.html
[executed-block]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/debugger/ExecutedBlock.html
[step-view]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/debugger/StepView.html
[decoded]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/cpu/DecodedInstruction.html
