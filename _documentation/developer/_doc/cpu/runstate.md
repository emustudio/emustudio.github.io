---
layout: default
title: Run states
nav_order: 2
parent: Writing a CPU
permalink: /cpu/runstate
---

{% include analytics.html category="developer" %}

# Run states

Return a [CPU.RunState][runstate]{:target="_blank"} from the plugin's execution methods. The engine uses it to
decide whether to fetch another instruction. emuStudio uses it to update the debugger and decide which commands
are available.

![Common run, step, pause, stop, and reset transitions]({{ site.baseurl }}/assets/runstate.svg)

## Report why execution stopped

| Run state | When to use it |
|:----------|:---------------|
| `STATE_RUNNING` | A normal instruction completed and the Run loop may continue. If Step returns it, `AbstractCPU` publishes `STATE_STOPPED_BREAK` to the context so the user can step again. |
| `STATE_STOPPED_BREAK` | Execution is ready to resume from the current PC, such as after a debugger stop. `AbstractCPU` also publishes this after a successful reset. |
| `STATE_STOPPED_NORMAL` | The guest or host ends the run normally. The bundled 8080 uses this for `HLT`. |
| `STATE_STOPPED_ADDR_FALLOUT` | The engine attempted an address the virtual computer cannot access. |
| `STATE_STOPPED_BAD_INSTR` | The engine encountered an invalid encoding or an execution failure classified as a bad instruction. |

Check your target's halt behavior before assigning a stop state. When a halted guest still accepts interrupts,
keep halt in the engine's CPU state. Advance or wait for guest time according to the machine model and check for a
wake-up interrupt. The user must still be able to pause or stop the emulation while the guest is halted.

Use guest-defined traps when the architecture handles an invalid instruction or address itself. For failures that
escape the engine, `AbstractCPU` publishes a stop state and propagates the original exception. Its default
classification maps an `IndexOutOfBoundsException` or its immediate wrapper to address fallout.

## Thread ownership and completion

emuStudio calls `execute()` on its execution worker. Keep the Run loop on that worker and return when the loop
exits. Check for interruption between instructions, inside long blocks, and while waiting for devices. If a wait
throws `InterruptedException`, restore the interrupt flag with `Thread.currentThread().interrupt()` before
returning. Pause, Stop, Reset, and Close wait for execution to exit. Pause leaves a resumable state and Stop ends
the run, unless the engine already reported a guest stop or error.

To check the boundary, run a loop in a test virtual computer and pause it while it is active. Once Pause returns,
check that no further guest instructions execute. Step once from that PC, then resume. Repeat with Reset and check
that the new run starts at the configured reset address with the reset register state.

Use `CPUContext.CPUListener` if a view needs to update when execution or the current instruction changes. Remove the
listener when the view closes and send Swing updates to the event-dispatch thread.

[runstate]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/cpu/CPU.RunState.html
