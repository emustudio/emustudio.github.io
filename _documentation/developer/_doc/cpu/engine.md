---
layout: default
title: Emulator engine
nav_order: 3
parent: Writing a CPU
permalink: /cpu/engine
---

{% include analytics.html category="developer_cpu" %}

# Emulator engine

The emulator engine executes instructions. This page starts with one instruction and ends with techniques of the fastest
emulators:

1. *Execute one instruction*: fetch, decode, execute, and select the code by an opcode.
2. *Work with the rest of the computer*: memory, ports, interrupts, and time.
3. *Go faster*: caching, joining instructions, and translation. Most CPUs do not need these.

Begin with `stepInternal()`, which executes one instruction. The whole SSEM engine fits there:

{:.code-example}
```java
@Override
protected RunState stepInternal() {
    int current = (ci + 1) & LINE_MASK;
    ci = current;
    int instruction = readLine(memory, current);
    pi = instruction;
    addCycles(CYCLES_PER_INSTRUCTION);

    int line = instruction & LINE_MASK;
    switch ((instruction >>> 13) & 7) {
        case FUNCTION_JMP:
            return jump(current, readLine(dataMemory, line));
        case FUNCTION_JRP:
            return jump(current, current + readLine(dataMemory, line));
        case FUNCTION_LDN:
            a = -readLine(dataMemory, line);
            return RunState.STATE_RUNNING;
        case FUNCTION_STO:
            writeLine(line, a);
            return RunState.STATE_RUNNING;
        case FUNCTION_SUB:
            a -= readLine(dataMemory, line);
            return RunState.STATE_RUNNING;
        case FUNCTION_CMP:
            if (a < 0) {
                ci = (current + 1) & LINE_MASK;
            }
            return RunState.STATE_RUNNING;
        case FUNCTION_STP:
            return RunState.STATE_STOPPED_NORMAL;
        default:
            return RunState.STATE_STOPPED_BAD_INSTR;
    }
}
```

It increments the register CI, reads a line of the memory, and selects the operation by three bits. `memory` and
`dataMemory` are the same memory. The second one [reports reads](#route-memory-io-and-interrupts) to the debugger. emuStudio
calls the same method for running and for stepping, so both give the same results.

## Fetch, decode, and execute

Every engine repeats these four steps:

1. Check whether the CPU accepts an interrupt. If it does, jump to the interrupt routine and end the step. One step is
   one instruction *or* one interrupt, never both. `AbstractCPU` checks breakpoints and pausing, so the engine does not.
2. Read the opcode from the current PC. Advance the PC by the cells consumed, using the CPU's address width.
   Read any prefix and operand cells in the order the CPU specifies. If the machine stores instruction objects,
   fetch the object and take its opcode and operands directly from it.
3. Execute the handler. Keep intermediate arithmetic wide enough to compute flags. Truncate the result to the
   register width when you store it. For a branch, replace the fall-through PC only when the branch is taken.
   For a call, save the architectural return address before assigning the target PC.
4. Report cycles with `addCycles` and return a [run state]({{ site.baseurl }}/cpu/runstate). It says whether the CPU can
   go on or why it stopped.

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
computes the same flags with lookup tables.

Computing flags in the handler gives you a reference implementation. If profiling shows that flag computation
costs enough to optimize, try lazy evaluation. Store the operation, operands, result, and any flags the operation
preserves. A following jump that tests zero only needs the zero flag. Compute pending flags before any instruction
overwrites the information you still need, and supply their correct values when the guest, debugger, or interrupt
entry sequence reads the flag register. Keep those observation boundaries when fusing or translating instructions.

## Centralized switch dispatch

Use a `switch` to select a handler when the opcode set is small. SSEM, [RAM][cpu-ram]{:target="_blank"}, and
[BrainDuck][cpu-brainduck]{:target="_blank"} do it. RAM reads an instruction from a symbolic memory and switches on its
opcode, which is an enum. BrainDuck switches on a byte.

Write a case for each operation and handle unsupported encodings explicitly. Keep shared operations such as stack
access or sign extension in methods so every opcode applies the same rules.

## Opcode-table dispatch {#data-driven-opcode-dispatch}

When many opcodes use the same dispatch pattern, use the unsigned opcode as an index into a table of handlers.
The 8080 has the table in the class [DispatchTables][dispatch-8080]{:target="_blank"}:

{:.code-example}
```java
public final static MethodHandle[] DISPATCH_TABLE = new MethodHandle[256];

static {
    MethodHandles.Lookup lookup = MethodHandles.lookup();
    MethodType retInt = MethodType.methodType(int.class);
    // ...
    DISPATCH_TABLE[0xC6] = lookup.findVirtual(EmulatorEngine.class, "I_ADI", retInt);
```

The engine reads an opcode, finds the handler, and calls it. The handler returns the number of cycles:

{:.code-example}
```java
lastOpcode = fetchByte();
MethodHandle instruction = DISPATCH_TABLE[lastOpcode];
if (instruction == null) {
    runState = RunState.STATE_STOPPED_BAD_INSTR;
    return 0;
}
PC = (PC + 1) & 0xFFFF;
return (int) instruction.invokeExact(this);
```

An empty slot means that the instruction does not exist. Keep the table `static final`, otherwise the JVM calls handles
slowly. Z80 has seven tables and selects one by prefix bytes.

When you add an opcode, change the table, the handler, and `cpu.eds` together. The table selects code to execute, and
`cpu.eds` gives the text and the length of the instruction to the debugger. Test both with the same bytes. See
[Instruction decoder]({{ site.baseurl }}/cpu/disassembler).

### Decode a prefixed Z80 instruction

In the two-byte form of `RES b,r`, `CBh` selects the CB table. The highest two bits of the next byte are
`10` for `RES`. The following three bits select which bit to clear, and the lowest three bits select the operand.

![Two-byte Z80 RES encoding, numbered from bit 7 to bit 0 in each byte. The first byte is the hexadecimal CB prefix. In the second byte, bits 7 and 6 are 10, bits 5 to 3 select the bit to clear, and bits 2 to 0 select the operand.]({{ site.baseurl }}/assets/z80-res-encoding.svg)

For `CB 86`, the second byte is `10000110` in binary. The bit field is `000` and the operand field is `110`, so
the CPU clears bit 0 of the byte addressed by `HL`. With `CB 80`, operand code `000` selects register `B`.
Both entries call `I_RES_N_R` in the [bundled Z80 dispatch table][dispatch-z80]{:target="_blank"}. The handler
extracts `(opcode >>> 3) & 7` and `opcode & 7`, then clears the requested bit with `value & ~(1 << bit)`. It preserves
the flags. It takes 8 cycles with a register and 15 with `(HL)`. The `DD CB` and `FD CB` forms use their own
tables and consume an index displacement before the final opcode.

## Threaded dispatch

In a threaded interpreter, each instruction handler ends by selecting and jumping to the next handler. The
representation of the instruction stream determines how it finds that handler. See
[Dispatch techniques][dispatch-techniques]{:target="_blank"} and the
[direct and indirect threading examples][gforth-threading]{:target="_blank"}.

| Variant | What the instruction stream holds | What a handler does next |
|:--------|:----------------------------------|:-------------------------|
| Token threading | Opcodes or compact indices into a handler table. | Read the next token, look up its handler address, and jump to it. |
| Indirect threading | References to entries containing handler addresses. | Read the next entry's address, load the handler address from it, and jump. |
| Direct threading | Handler addresses and decoded operands. | Read the next handler address from the stream and jump to it. |

The arrows show how the host gets from guest instruction A to guest instruction B. Switch dispatch and opcode-table
dispatch revisit one central branch or call site. Threaded dispatch places the jump in the instruction handler.

![Dispatch paths from instruction A to B. Switch and opcode-table dispatch return to a central loop. Token, indirect, and direct threading jump to the next handler using a table lookup, an entry reference, or a handler address.]({{ site.baseurl }}/assets/cpu-dispatch.svg)

A native engine can implement these jumps with GNU C's computed `goto`. For direct threading, build the separate
stream from guest memory and retain a mapping back to guest addresses. Guest writes and debugger edits must invalidate
affected entries. Use this representation wherever the engine can preserve observable instruction fetches. See the
[GCC reference for label addresses][gcc-labels]{:target="_blank"}.

To use a threaded engine in emuStudio, call it from [`runInternal()`]({{ site.baseurl }}/cpu/runstate#speed-up-the-loop)
with a limited number of instructions or cycles. It can end with `STATE_RUNNING`, and emuStudio calls it again. Breakpoints
and requests to pause must be checked between instructions with `canContinue`. For `stepInternal()`, limit it to one
instruction.

## Route memory, I/O, and interrupts

The engine reads instructions and data with `read` of the memory context, and writes with `write`. Fetch opcodes and
operands from the memory context itself, and read data through `observeReads(memory)`, so users see them in the
[recording]({{ site.baseurl }}/cpu/debugging#report-memory-reads). For a multi-byte operand, read
the cells in guest order and combine them using the guest byte order. Handle wrapping or unmapped addresses at each
access according to the machine's rules.

For port I/O, have the instruction handler compute the full port address and call the CPU context or the connected
bus. For memory-mapped I/O, use the same guest memory route as other loads and stores so device side effects happen
at the right access. The debugger and the decoder use `peek` instead, which has no side effects.

Report every port access with `reportInput` and `reportOutput` of `AbstractCPU`, and every accepted interrupt with
`reportInterrupt`. Then users see them in the [recording]({{ site.baseurl }}/cpu/debugging#report-inputs-and-outputs).

Let devices request an interrupt through a [CPU context]({{ site.baseurl }}/cpu/rootclass#cpu-context). Any thread can do
it, so only store the request atomically, and let the engine check it before the next instruction. Apply the CPU's mask, priority, and interrupt-enable delay there.
When the CPU accepts it, follow the hardware's sequence for acknowledging the device, saving the return address,
and fetching or selecting a vector. Test a pending masked interrupt and an interrupt that wakes a halted CPU if the
target supports that behavior.

## Emulating accurate timing

Use guest cycles to advance the CPU and devices along one virtual timeline. At each execution boundary, let devices
process events due by that guest time. Check for eligible interrupts before fetching the next instruction. A halted CPU
can still receive a timer interrupt, so keep advancing the devices while the CPU waits for an interrupt. If your model
knows the next event and the guest has no work before then, it can advance directly to that event.

Use a separate host clock to pace Run. Calculate an accumulated deadline from the start of the timing interval,
so time spent executing the instructions counts toward their wall-clock duration.

```text
guest time (seconds) = elapsed guest cycles / clock frequency (Hz)
host deadline        = host start time + guest time (seconds)

4 cycles / 3,500,000 Hz = 0.000001143 seconds ≈ 1.14 microseconds
3,500 cycles / 3,500,000 Hz = 0.001 seconds = 1 millisecond
```

After 3,500 guest cycles at 3.5 MHz, the target host time is one millisecond after the interval started. If the
engine reaches that point after 0.7 milliseconds, it has 0.3 milliseconds left to wait. If it arrives late, it
continues without waiting.

In emuStudio, `addCycles` does all of this. It calls cycle listeners and then waits if the CPU is ahead. If the host
stopped for a while, the CPU catches up at most 100 milliseconds, so users do not see a sudden jump. Waiting is precise,
because it is a busy loop. It also means that a CPU with a limited speed uses one core of the host fully.

### Count cycles per instruction

Use instruction totals if the connected devices only need updates at instruction boundaries. Return the cycle count
from each opcode handler. Choose a different total when the architecture charges different timing for a branch,
memory operand, or interrupt. This is `stepInternal()` of a CPU with a separate engine:

{:.code-example}
```java
@Override
protected RunState stepInternal() throws Exception {
    EmulatorEngine engine = this.engine;
    engine.runState = RunState.STATE_RUNNING;
    addCycles(engine.step());
    return engine.runState;
}
```

Calling `addCycles` for each instruction costs something. When the frequency is high, the 8080 overrides `runInternal()`
and [calls it once per 128 instructions][cpu-8080]{:target="_blank"}. Devices then learn about time later, but still
several times in each millisecond.

### Advance time at bus accesses

Use bus-cycle timing when two instructions with the same total can produce different device behavior. A video
device sharing memory with the CPU may need to insert wait cycles when an access reaches it during display fetch.
If the engine only reports the final total, the device cannot tell which access coincided with the display fetch.

Z80 solves this with its own [context][context-z80]{:target="_blank"}. It counts most cycles per instruction, and adds two
ways to work with a part of an instruction:

- *Wait states.* A memory or a port calls `addWaitStates(cycles)` while the CPU accesses it. The access takes longer by
  these cycles.
- *Internal cycles.* An `InternalCyclesListener` learns about cycles in which the CPU does not access the memory, and
  which address stays on the bus.

A device which knows both can compute the exact position of each access. The
[ZX Spectrum bus][zx-bus]{:target="_blank"} does it, because its video circuit stops the CPU when both need the memory.
Each cycle must be counted only once. See the [Zilog timing diagrams][z80-manual]{:target="_blank"} for positions of
accesses in Z80 instructions.

For `LD (HL), 2Ah`, the Z80 plugin reads opcode `36h` at the starting PC, reads `2Ah` from the next cell, then
writes it to the address in `HL`. With no waits, the three operations span ten T-states, the Z80's clock periods.

![Z80 bus timeline. The opcode fetch ends at T-state 4. The operand read ends and the write begins at T-state 7, or at T-state 9 with two wait states.]({{ site.baseurl }}/assets/z80-bus-timing.svg)

If the operand read incurs two wait cycles, the write starts at T-state 9 instead of 7. The instruction takes
`4 + (3 + 2) + 3 = 12` T-states. A device checking the bus at T-state 8 can see whether the write phase has started.
An instruction-total update of twelve cycles gives the right duration while omitting that ordering information.

If the machine must suspend the CPU partway through an instruction, split the handler into smaller operations
such as fetch, operand read, and result write. Store the current operation and any temporary values in the engine.
Advance one bus phase or clock tick at a time internally. `stepInternal()` must still execute a whole instruction, so
repeat ticks until the instruction ends.

## Cache decoded operations and fuse instructions {#cache-decoded-operations}

If repeated decoding takes measurable time, cache the decoded opcode, operands, and instruction length by guest
address. Keep memory values that an instruction reads at execution time out of the cache. Key each entry by any
mapping or CPU mode that changes how the bytes decode. Invalidate affected entries on guest writes, program loads,
and debugger edits, or check the current bytes before reusing an entry. Clear stale state on reset.

BrainDuck has a similar cache in the class [Profile][profile-brainduck]{:target="_blank"}. It also joins instructions, which
is called instruction fusion:

- `REPEAT` is one instruction repeated many times, such as `+++++`.
- `COPY` is a loop which adds a cell to other cells, such as `[->+>++<<]`.
- `SCAN` is a loop which searches for a zero, such as `[>]`.

Joined instructions must behave as if they ran one by one. BrainDuck follows these rules:

- Only `runInternal()` uses them. `stepInternal()` always executes a single instruction.
- A joined operation never contains a breakpoint, except at its first address.
- Near the end of the memory, instructions run one by one, so a wrong address stops the CPU at the right place.
- When the program changes itself, it is profiled again.
- Reading from the input is never joined.

## Translate blocks at runtime

Binary translation has a pipeline similar to a compiler. Decode the guest machine code, lower it to operations such
as register reads and arithmetic, then emit executable code. A static translator does this ahead of time. It needs to
identify reachable code, which is difficult when guest programs jump to computed addresses, generate code, or modify
instructions. A dynamic translator discovers code as it runs. For a Java CPU plugin, one possible target is JVM bytecode.

For dynamic translation, cache each block by guest PC, CPU mode, and the memory mapping it assumes. A bank switch
can change which ROM supplies `8000h` without changing a byte of either ROM. Use the mapped memory identity or a
mapping version in the cache key, or invalidate the affected entries when the mapping changes. Also invalidate
blocks when writes or debugger edits change the instruction bytes they use. The [QEMU translator guide][qemu-tcg]{:target="_blank"}
describes the general block and invalidation model.

![Cached translation dispatcher. Service events at the guest boundary and check interrupts. Find or translate the block, execute within its cycle budget, then report the resulting PC, elapsed cycles, and stop reason.]({{ site.baseurl }}/assets/cpu-dynamic-translation.svg)

Run the translated path from `runInternal()` through the same memory, device, and cycle accounting as the
interpreter. At each boundary, service due events and check stops and eligible interrupts before entering guest code.
If the next device event is six guest cycles away and the block needs twelve, use a shorter block or return to the
interpreter. At instruction granularity, deliver the event at the first instruction boundary at or after its deadline.
When an event can change a bus access within an instruction, resume with bus-cycle timing so the device advances
before that access. For an example of limiting blocks around timer deadlines and I/O, see
[QEMU instruction counting][qemu-icount]{:target="_blank"}.

Start with blocks that end at a branch, call, return, or operation that needs the interpreter. Preserve enough guest
state to report the correct PC on a fault. Exit for memory or I/O operations that can change the next deadline, and
call `canContinue` where the debugger can stop. Retain the interpreter for `stepInternal()`. emuStudio uses it also when
it records instructions. If profiling later shows that several blocks usually execute in the same order, a trace can translate that
path together. Give it an exit to the correct guest PC when a branch leaves the trace.

[engine-8080]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/8080-cpu/src/main/java/net/emustudio/plugins/cpu/intel8080/EmulatorEngine.java
[cpu-8080]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/8080-cpu/src/main/java/net/emustudio/plugins/cpu/intel8080/CpuImpl.java
[dispatch-8080]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/8080-cpu/src/main/java/net/emustudio/plugins/cpu/intel8080/DispatchTables.java
[cpu-ram]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/ram-cpu/src/main/java/net/emustudio/plugins/cpu/ram/CpuImpl.java
[cpu-brainduck]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/brainduck-cpu/src/main/java/net/emustudio/plugins/cpu/brainduck/CpuImpl.java
[profile-brainduck]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/brainduck-cpu/src/main/java/net/emustudio/plugins/cpu/brainduck/Profile.java
[context-z80]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/z80-cpu/src/main/java/net/emustudio/plugins/cpu/zilogZ80/api/ContextZ80.java
[zx-bus]: https://github.com/emustudio/emuStudio/tree/develop/plugins/device/zxspectrum-bus
[dispatch-z80]: https://github.com/emustudio/emuStudio/blob/develop/plugins/cpu/z80-cpu/src/main/java/net/emustudio/plugins/cpu/zilogZ80/DispatchTables.java
[z80-manual]: https://www.zilog.com/docs/z80/um0080.pdf#page=22
[qemu-tcg]: https://www.qemu.org/docs/master/devel/tcg.html
[qemu-icount]: https://www.qemu.org/docs/master/devel/tcg-icount.html
[dispatch-techniques]: https://www.cs.toronto.edu/~matz/dissertation/matzDissertation-latex2html/node6.html
[gforth-threading]: https://gforth.org/manual/Threading.html
[gcc-labels]: https://gcc.gnu.org/onlinedocs/gcc/Labels-as-Values.html
