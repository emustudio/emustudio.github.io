---
layout: default
title: Debugging
nav_order: 5
parent: Writing a CPU
permalink: /cpu/debugging
---

{% include analytics.html category="developer_cpu" %}

# Debugging

emuStudio has one debugger for all CPUs. It lists instructions, shows registers, watches expressions, and records what a
program did. Your plugin only tells it about things which it cannot know:

- [*Symbols*](#register-symbols) are names of registers and functions for expressions.
- [*Columns*](#change-debugger-columns) are parts of the list of instructions.
- [*Status entries*](#show-registers-in-the-status-panel) are values in the status panel.
- [*Inputs and outputs*](#report-inputs-and-outputs) are values which instructions read from
  the memory or exchange with devices.

The first three are set in `initialize()`, through [Debugging][debugging]{:target="_blank"} from
`applicationApi.getDebugging()`. After all plugins are initialized, they cannot change.

## Register symbols

A symbol gives a name to a value which can be used in expressions. Users write expressions as watches, and
you use them for columns and status entries. SSEM has its three registers and one function:

{:.code-example}
```java
Debugging debugging = applicationApi.getDebugging();
debugging.register(Symbol.value("acc", "Accumulator (A)", ValueType.signed(32), () -> a));
debugging.register(Symbol.value("ci", "Control instruction (CI), the line of the current instruction",
        ValueType.number(5), () -> ci));
debugging.register(Symbol.value("pi", "Present instruction (PI)", ValueType.number(32), () -> pi));
debugging.register(Symbol.function("line", "Number in a line of the memory", ValueType.signed(32),
        List.of(ValueType.number(5)), arguments -> peekLine((int) arguments.number(0))));
```

There are two kinds of symbols:

**A value** has a name, a description, a type, and code which reads it. There are three types:

- `ValueType.number(bits)` is an unsigned number. Use it for registers of common CPUs.
- `ValueType.signed(bits)` is a signed number. Use it if the computer works with negative numbers in the first place, as
  SSEM does.
- `ValueType.TEXT` is a text.

**A function** has also types of its arguments. Here `line(20)` returns the number in the line 20.

emuStudio reads symbols from any thread and while the CPU runs. The code must be fast and must not change anything. Read
memory with `peek`, and make fields with registers `volatile` if a value must be fresh.

A name must be unique in the whole computer. Any plugin can register symbols: the byte memory adds the function
`mem(address)`, and a device can add its registers.

### Expressions

Expressions look like in Java or C, for example `acc < 0 && line(20) > 5`. Calculations use 64 bits. They are
signed if one of the operands is signed, otherwise unsigned. A signed result is shown in decimal and an unsigned one in
hexadecimal.

These symbols always exist:

{:.table-responsive}
{:.table .table-stripped}
|---
| Symbol | Value
|-|-
| `pc`, `state`, `freq` | Address of the next instruction, run state, and measured frequency
|---
| `addr` | Address of the row, in a column of the debugger
|---
| `instr(a)`, `opcode(a)`, `len(a)`, `next(a)` | Text, bytes, and length of the instruction at the address, and the address after it
|---
| `label(a)`, `comment(a)` | Label and comment at the address
|---
| `hex(x, bits)`, `oct(x, bits)`, `bin(x, bits)`, `dec(x)`, `sdec(x, bits)`, `flt(x, bits)`, `chr(x)` | A number as text: hexadecimal, octal, binary, decimal, signed decimal, floating point, or a character
|===

If a plugin registers `mem(address)` which returns a byte, emuStudio adds functions for longer numbers: `mem16` and
`mem32` in little endian, `mem16be` and `mem32be` in big endian.

If a plugin needs an expression itself, `compile` returns an object which can be evaluated many times.

## Change debugger columns

Most CPUs keep the default columns: address, label, instruction, opcode, and comment. SSEM programs work with numbers of
lines, so its CPU adds a column for them:

{:.code-example}
```java
debugging.clearDebugColumns();
for (Map.Entry<String, String> column : Debugging.DEFAULT_DEBUG_COLUMNS) {
    debugging.addDebugColumn(column.getKey(), column.getValue());
    if (column.getKey().equals("Address")) {
        debugging.addDebugColumn("Line", "dec(addr / 4)");
    }
}
```

A column is a title and an expression, which emuStudio evaluates for each row. New columns go to the end, so the example
first removes all columns and then adds them in the right order. emuStudio shows breakpoints itself.

## Show registers in the status panel

emuStudio draws the status panel of the CPU, so the plugin has no GUI code for it. It adds values with a group, a label,
and an expression:

{:.code-example}
```java
debugging.addStatusEntry("Registers", "A", "sdec(acc, 32)");
debugging.addStatusEntry("Registers", "A (hex)", "hex(acc, 32)");
debugging.addStatusEntry("Registers", "CI", "dec(ci)");
debugging.addStatusEntry("Registers", "PI", "hex(pi, 32)");
debugging.addStatusEntry("CPU", "State", "state");
debugging.addStatusEntry("CPU", "Frequency", "freq");
debugging.addStatusEntry("CPU", "Next", "instr(pc)");
```

Entries of the same group are shown together. While the CPU runs, emuStudio shows only the state and the frequency.
Other values are blank until it stops.

An expression with an error does not stop the computer. The panel shows the error in place of the value.

## Report inputs and outputs

Users can record instructions and look at them later. emuStudio finds out instructions and changes of the memory by
itself. The CPU must tell it about the rest: ports, interrupts, and data which instructions read from the memory.

### Report ports and interrupts

The CPU reports ports and interrupts from `stepInternal()`. The 8080 does it like this:

{:.code-example}
```java
int readPort(int port) {
    byte value = context.read(port);
    reportInput("port", port, value);
    return value & 0xFF;
}

void writePort(int port, byte value) {
    context.write(port, value);
    reportOutput("port", port, value);
}
```

There are three methods in `AbstractCPU`:

- `reportInput(source, address, value)` for a value which came from a device,
- `reportOutput(source, address, value)` for a value which went to a device,
- `reportInterrupt(description)` for an accepted interrupt, such as `RST 7`.

If nothing is recorded, they do nothing, so call them always. `source` is a short name for users.

### Report memory reads

`observeReads(memory)` returns the same memory, which also reports what is read from it. SSEM creates it in
`initialize()`:

{:.code-example}
```java
memory = applicationApi.getContextPool().getOrThrow(MemoryContext.class);
dataMemory = observeReads(memory);
```

Use each of the two objects for its own purpose:

- *`dataMemory` is for data of instructions*, such as the number which SSEM subtracts. Read from it only on the emulation
  thread.
- *`memory` is for everything else*: fetching of instructions, the decoder, and symbols. emuStudio already shows
  the bytes of the instruction, so they should not be among its data.

### Optimized execution {#optimized-execution}

While users record, emuStudio calls only `stepInternal()`. An optimized `runInternal()` does not have to report anything.
Because of that, `stepInternal()` has three duties:

- It executes exactly one instruction, or accepts one interrupt.
- It writes to the memory through the memory context. emuStudio learns about changes from the memory, not from the CPU.
- It reads data through `observeReads(memory)`, and reports ports and interrupts.

## Breakpoints

The CPU does not know about breakpoints. They are [annotations]({{ site.baseurl }}/plugin_basics/annotations) at addresses
of the CPU, and `canContinue` checks them. If your CPU overrides `runInternal()`, call it
[between instructions]({{ site.baseurl }}/cpu/runstate#speed-up-the-loop).

## Check the result

After you add symbols, start the computer in emuStudio and check that:

1. The status panel shows registers, and no value is an error.
2. A watch with your symbol shows the right value after a step.
3. The CPU stops at a breakpoint, and shows registers from before the instruction.
4. A recorded step shows values which the instruction read from the memory, and values of ports which it used.

[debugging]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/application/debugging/Debugging.html
