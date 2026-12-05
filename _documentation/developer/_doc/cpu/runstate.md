---
layout: default
title: Run states
nav_order: 2
parent: Writing a CPU
permalink: /cpu/runstate
---

{% include analytics.html category="developer" %}

# Run states

Return a [CPU.RunState][runstate]{:target="_blank"} from the plugin's execution methods. emuStudio uses the
result to update the debugger and decide which commands are available.

![Common run, step, pause, stop, and reset transitions]({{ site.baseurl }}/assets/runstate.svg)

- A successful reset leaves the virtual computer ready to run or step (`STATE_STOPPED_BREAK`).
- When an instruction completes normally, return `STATE_RUNNING`. Run continues. After a single step,
  emuStudio puts the virtual computer back into `STATE_STOPPED_BREAK`.
- Return `STATE_STOPPED_NORMAL` when the guest stops. A processor that halts until the next interrupt may keep running.
- Report `STATE_STOPPED_ADDR_FALLOUT` for an invalid address or `STATE_STOPPED_BAD_INSTR` for an invalid instruction.
  `AbstractCPU` also turns exceptions into a stop state and reports the original exception.

## Thread ownership and completion

emuStudio calls the CPU on its own worker. Run `execute()` on that thread and return when its instruction loop exits.
Check for interruption in the loop and preserve it when handling interrupted waits. Pause, stop, reset, and close
wait for execution to exit before proceeding. Pause returns to a resumable state and Stop ends the run, unless the
engine already reported a guest stop or error.

Use `CPUContext.CPUListener` if a view needs to update when execution or the current instruction changes. Remove the
listener when the view closes and send Swing updates to the event-dispatch thread.

[runstate]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/cpu/CPU.RunState.html
[cpu]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/cpu/CPU.html
[abstractCPU]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/cpu/AbstractCPU.html
