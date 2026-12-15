---
layout: default
title: Emulator engine
nav_order: 3
parent: Writing a CPU
permalink: /cpu/engine
---

{% include analytics.html category="developer" %}

# Emulator engine

Build an instruction interpreter first. Give it one operation that executes a single guest instruction. Run repeats
that operation and Step calls it once. Keep the CPU state and guest memory and I/O helpers in the engine so both
commands produce the same result from the same starting state.

## Fetch, decode, and execute

1. At the instruction boundary, check whether execution must pause and whether the CPU accepts a pending interrupt.
   If accepting an interrupt changes where execution goes, apply the CPU's interrupt entry sequence before fetching
   the next opcode. Keep the address of the original boundary for the debugger.
2. Read the opcode from the current PC. Advance the PC by the cells consumed, using the CPU's address width.
   Read any prefix and operand cells in the order the CPU specifies. If the machine stores instruction objects,
   fetch the object and take its opcode and operands directly from it.
3. Execute the handler. Keep intermediate arithmetic wide enough to compute flags. Truncate the result to the
   register width when you store it. For a branch, replace the fall-through PC only when the branch is taken.
   For a call, save the architectural return address before assigning the target PC.
4. Account for guest cycles and report the resulting PC and stop reason. Use [Run states]({{ site.baseurl }}/cpu/runstate)
   to distinguish an instruction that completed from a guest stop, fault, or debugger stop.

### Walk through an 8080 addition

At `0100h`, the bytes `C6 01` encode `ADI 01h`. Fetching `C6` selects the `I_ADI` handler and leaves the PC at
`0101h`. The handler reads the operand and advances the PC to `0102h`. Java `byte` is signed, so use `& 0xFF` when
widening a memory byte. On this CPU the PC wraps at 16 bits, including between the opcode and operand.

The following code spells out the flag arithmetic from `I_ADI`. It assumes the engine already fetched the opcode
and holds the 8-bit accumulator in `a`. The code stores each flag in a separate `boolean` field.

{:.code-example}
```java
int executeAdi() {
    int immediate = memory.read(pc) & 0xFF;
    pc = (pc + 1) & 0xFFFF;

    int sum = a + immediate;
    int result = sum & 0xFF;
    carry = sum > 0xFF;
    auxiliaryCarry = (a & 0x0F) + (immediate & 0x0F) > 0x0F;
    zero = result == 0;
    sign = (result & 0x80) != 0;
    parity = (Integer.bitCount(result) & 1) == 0;
    a = result;
    return 7;
}
```

With `A = FFh`, keep the full sum long enough to calculate the two carries. Apply the register mask before
checking zero, sign, and parity.

```text
Full sum         FFh + 01h = 100h   carry out of bit 7
Low nibble        Fh +  1h =  10h   carry out of bit 3
Stored A         100h AND FFh = 00h
Zero and sign    00h = 0, bit 7 = 0
Even parity      00h contains zero set bits
```

The handler returns seven guest cycles. In the [bundled 8080 engine][engine-8080]{:target="_blank"}, `I_ADI`
computes the same flags with a lookup table and reads through the engine's bus helper.

## Centralized switch dispatch

Use a `switch` to select a handler when the opcode set is small. The [RAM engine][engine-ram]{:target="_blank"}
looks up an instruction in a symbolic memory, advances its instruction pointer, and selects behavior from the
instruction's opcode. The [BrainDuck engine][engine-brainduck]{:target="_blank"} switches on an opcode stored in a byte.
Write a case for each operation and handle unsupported encodings explicitly. Keep shared operations such as stack
access or sign extension in engine methods so every opcode applies the same rules.

## Opcode-table dispatch {#data-driven-opcode-dispatch}

When many opcodes use the same dispatch pattern, use the unsigned opcode as an index into a table of handlers.
The 8080 resolves method names to `MethodHandle` entries when it loads
[`dispatch-tables.txt`][dispatch-8080]{:target="_blank"}. The row `C6 I_ADI` maps byte `C6h` to the method that
reads the next byte and returns to the dispatch code. An empty slot produces a bad-instruction stop in that engine.
The Z80 selects a table using the prefix bytes before it looks up the final opcode. Both engines use a central
dispatch path with indirect calls to the handlers.

When adding an opcode to either plugin, update the table, the engine handler, and `cpu.eds` in the same change.
The table selects executable code. Edigen supplies the mnemonic and instruction length for the debugger listing.
Test both against the same encoding. See [Instruction decoder]({{ site.baseurl }}/cpu/disassembler).

## Threaded dispatch

In a threaded interpreter, each instruction handler ends by selecting and jumping to the next handler. The guest
instruction stream can be represented in two ways. [Dispatch techniques][dispatch-techniques]{:target="_blank"}
and the [GCC reference for label addresses][gcc-labels]{:target="_blank"} show the underlying control transfers.

| Variant | What the instruction stream holds | What a handler does next |
|:--------|:----------------------------------|:-------------------------|
| Token threading | Opcodes or compact indices into a handler table. | Read the next token, look up its handler address, and jump to it. |
| Direct threading | Handler addresses and decoded operands. | Read the next handler address from the stream and jump to it. |

The arrows show how the host gets from guest instruction A to guest instruction B. Switch dispatch and opcode-table
dispatch revisit one central branch or call site. Threaded dispatch places the jump in the instruction handler.

![Four dispatch paths from instruction A to B. Switch and opcode-table dispatch return to a central loop. Token threading looks up the next handler, and direct threading reads its address from the stream.]({{ site.baseurl }}/assets/cpu-dispatch.svg)

A native engine can implement these jumps with GNU C's computed `goto`. For direct threading, build the separate
stream from guest memory and retain a mapping back to guest addresses. Guest writes and debugger edits must invalidate
affected entries. Use this representation wherever the engine can preserve observable instruction fetches.

To integrate a threaded engine, give it a Run entry point with a bounded instruction or cycle budget. Check for
interrupts, pause, breakpoints, and tracing at guest instruction boundaries. Return the resulting guest PC and
stop reason to the Java plugin. For Step, use an instruction budget of one or keep a single-instruction entry
point that shares the same handlers.

## Route memory, I/O, and interrupts

Pass the memory context into the engine at initialization. Use helpers for opcode fetch, operand reads, and writes
so you can apply address mapping, guest timing, and access recording consistently. For a multi-byte operand, read
the cells in guest order and combine them using the guest byte order. Handle wrapping or unmapped addresses at each
access according to the machine's rules.

For port I/O, have the instruction handler compute the full port address and call the CPU context or the connected
bus. For memory-mapped I/O, use the same guest memory route as other loads and stores so device side effects happen
at the right access. Give the [debugger a separate inspection route]({{ site.baseurl }}/cpu/disassembler#decoded-instruction).

Let devices request an interrupt through a context. Store a pending request or line state and have the engine
sample it at the hardware-defined boundary. Apply the CPU's mask, priority, and interrupt-enable delay there.
When the CPU accepts it, follow the hardware's sequence for acknowledging the device, saving the return address,
and fetching or selecting a vector. Test a pending masked interrupt and an interrupt that wakes a halted CPU if the
target supports that behavior.

## Emulating accurate timing

Use guest cycles to advance the virtual computer and host time to pace Run. Convert frequency to cycles per second
to calculate the target elapsed time.

```text
guest time (seconds) = elapsed guest cycles / clock frequency (Hz)

4 cycles / 3,500,000 Hz = 0.000001143 seconds ≈ 1.14 microseconds
3,500 cycles / 3,500,000 Hz = 0.001 seconds = 1 millisecond
```

After 3,500 guest cycles at 3.5 MHz, the Run loop should be about one millisecond into that run. If it is ahead,
the frequency runner waits. The virtual computer still advances by the same 3,500 cycles.

### Count cycles per instruction

Use instruction totals if the connected devices only need updates at instruction boundaries. Return the cycle count
from each opcode handler. Choose a different total when the architecture charges different timing for a branch,
memory operand, or interrupt. The 8080 Run loop adds the total returned by `dispatch()` to its
[AccurateFrequencyRunner][frequency-runner]{:target="_blank"} and sends it to the CPU context's
[cycle listeners]({{ site.baseurl }}/cpu/rootclass#cycle-listeners).

The runner takes frequency in kHz. Pass a frequency supplier and an instruction callback to `run()`. Call
`addExecutedCycles()` as instructions execute. The runner waits when execution gets ahead of the configured rate.
During Step, skip the host wait. If devices must advance during Step, deliver the same guest timing through the
engine's instruction operation.

### Advance time at bus accesses

Use bus-cycle timing when two instructions with the same total can produce different device behavior. A video
device sharing memory with the CPU may need to insert wait cycles when an access reaches it during display fetch.
If the engine only reports the final total, the device cannot tell which access coincided with the display fetch.

Place cycle updates at the points shown in the processor's bus timing diagrams. For example, the
[Z80 engine][engine-z80]{:target="_blank"} exposes an M1 opcode fetch through `notifyM1Fetch(address)`, reads the
byte, advances the PC and refresh register, and advances four base cycles. Its `advanceCycles()` reports individual
cycles to listeners. Place memory reads, writes, port accesses, and internal cycles in their own positions in the
instruction. Include wait cycles at the access that caused them. Each cycle should contribute once to guest time
and once to host pacing. See the [Zilog timing diagrams][z80-manual]{:target="_blank"}.

For `LD (HL), 2Ah`, the Z80 plugin reads opcode `36h` at the starting PC, reads `2Ah` from the next cell, then
writes it to the address in `HL`. With no waits, the three operations span ten T-states, the Z80's clock periods.

![Z80 bus timeline. The opcode fetch ends at T-state 4. The operand read ends and the write begins at T-state 7, or at T-state 9 with two wait states.]({{ site.baseurl }}/assets/z80-bus-timing.svg)

If the operand read incurs two wait cycles, the write starts at T-state 9 instead of 7. The instruction takes
`4 + (3 + 2) + 3 = 12` T-states. A device checking the bus at T-state 8 can see whether the write phase has started.
An instruction-total update of twelve cycles gives the right duration while omitting that ordering information.

If the machine must suspend the CPU partway through an instruction, split the handler into smaller operations
such as fetch, operand read, and result write. Store the current operation and any temporary values in the engine.
Advance one bus phase or clock tick at a time internally. Keep emuStudio's Step command at the instruction level
by repeating those internal ticks until the current instruction completes or the engine stops.

## Cache decoded operations and fuse instructions {#cache-decoded-operations}

If repeated decoding takes measurable time, cache the decoded opcode, operands, and instruction length by guest
address. Keep memory values that an instruction reads at execution time out of the cache. Key each entry by any
mapping or CPU mode that changes how the bytes decode. Invalidate affected entries on guest writes, program loads,
and debugger edits, or check the current bytes before reusing an entry. Clear stale state on reset.

BrainDuck's `Profiler` also recognizes sequences such as repeated increments and stores a combined operation.
This is instruction fusion. A handler that implements several guest operations is often called a superinstruction.
For a similar optimization, verify that intermediate addresses stay in bounds and that the sequence can preserve
the guest's memory, timing, and debugger behavior. Keep the single-instruction path for Step. See the
[BrainDuck profiler][profiler-brainduck]{:target="_blank"} and the
[debugger batching rules]({{ site.baseurl }}/cpu/debugging#optimized-execution).

## Translate blocks at runtime

A dynamic translator decodes a block of guest instructions, lowers it to operations such as register reads and
arithmetic, then emits host code. For a Java CPU plugin, one possible target is JVM bytecode. Cache the generated
code by guest PC and the mapping and CPU mode it assumes. Run it from `executeInternal()` through the same memory,
device, and cycle accounting used by the interpreter. The [QEMU translator guide][qemu-tcg]{:target="_blank"}
describes the general block and invalidation model.

![Dynamic translation flow. A cache hit runs an existing block. A miss decodes guest instructions, emits host code, and caches the block before running it. Both paths report the resulting guest PC and stop reason.]({{ site.baseurl }}/assets/cpu-dynamic-translation.svg)

Start with blocks that end at control flow or an operation that needs the interpreter. Keep enough guest state at
each instruction boundary to report the correct PC on a fault and resume there when required. End or bypass blocks
when an interrupt is due, a breakpoint must be checked, or a requested recording needs per-instruction events.
Invalidate translated code when any instruction bytes it depends on change. Bound block length so Run responds to
pause and stop requests. Retain the interpreter as the reference for Step and for comparing optimized results.

[frequency-runner]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/cpu/AccurateFrequencyRunner.html
[engine-8080]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/8080-cpu/src/main/java/net/emustudio/plugins/cpu/intel8080/EmulatorEngine.java
[dispatch-8080]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/8080-cpu/src/main/resources/net/emustudio/plugins/cpu/intel8080/dispatch-tables.txt
[engine-ram]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/ram-cpu/src/main/java/net/emustudio/plugins/cpu/ram/EmulatorEngine.java
[engine-brainduck]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/brainduck-cpu/src/main/java/net/emustudio/plugins/cpu/brainduck/EmulatorEngine.java
[profiler-brainduck]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/brainduck-cpu/src/main/java/net/emustudio/plugins/cpu/brainduck/Profiler.java
[engine-z80]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/z80-cpu/src/main/java/net/emustudio/plugins/cpu/zilogZ80/EmulatorEngine.java
[z80-manual]: https://www.zilog.com/docs/z80/um0080.pdf#page=22
[qemu-tcg]: https://www.qemu.org/docs/master/devel/tcg.html
[dispatch-techniques]: https://www.cs.toronto.edu/~matz/dissertation/matzDissertation-latex2html/node6.html
[gcc-labels]: https://gcc.gnu.org/onlinedocs/gcc/Labels-as-Values.html
