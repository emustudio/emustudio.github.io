---
layout: default
title: Writing a CPU
nav_order: 5
has_children: true
has_toc: false
permalink: /cpu/
---

{% include analytics.html category="developer_cpu" %}

# Writing a CPU

A CPU plugin models the processor that runs a guest program. Its engine updates registers, memory, and devices.
Its plugin root connects that engine to emuStudio so the user can load a program, reset, step, and run it.
The engine and decoder pages follow one Intel 8080 instruction, `ADI 01h`, from the bytes in memory to the result
in the accumulator and the text in the debugger.

## Build the first runnable CPU

1. List the state the guest can observe. Include registers, flags, the program counter (PC), reset values, and any
   pending interrupts. Write down what an address selects. On the 8080 it selects a byte. In the RAM machine's
   program memory it selects an instruction object.
2. Set up the [plugin root]({{ site.baseurl }}/cpu/rootclass) and connect a compatible memory plugin. Choose a reset
   address and check that the debugger can select it.
3. Implement an [instruction interpreter]({{ site.baseurl }}/cpu/engine) for a small sequence, such as a load, an
   arithmetic instruction, a branch, and a stop. Follow the [Run and Step contract]({{ site.baseurl }}/cpu/runstate)
   so both commands use the same instruction logic.
4. Provide an [instruction decoder]({{ site.baseurl }}/cpu/disassembler) and step through the sequence in the
   debugger. Check the addresses and encodings against memory, then check the register changes against the CPU manual.

## Choose an execution technique

Choose how to execute guest instructions, where to advance guest time, and what the virtual computer must expose
to the debugger. You can make these decisions independently. The bundled 8080 and Z80 both interpret instructions
with opcode tables. The 8080 Run loop reports instruction totals to devices, while the Z80 advances guest time at
bus accesses and internal cycles.

![Software techniques for running a guest CPU. Interpretation includes decode and dispatch, decoding in advance, and direct, indirect, or token threading. Binary translation can happen before execution or at runtime.]({{ site.baseurl }}/assets/cpu-execution-techniques.svg)

An interpreter calls existing handlers. It can decode instructions as it goes, cache decoded fields for reuse, or
dispatch by jumping from one handler to the next. A binary translator generates code from guest instructions before
they run or when they are first encountered. An engine can interpret rarely used code, translate frequently executed
blocks, and keep the same Run and Step operations at the plugin boundary.

Start with [decode and dispatch]({{ site.baseurl }}/cpu/engine#fetch-decode-and-execute). BrainDuck and RAM show
how to select a handler with a switch. When you need higher throughput, use the
[profiling decision table]({{ site.baseurl }}/cpu/profiling#choose-an-emulation-technique-from-the-profile) to
choose a technique based on where the engine spends time. Add [optional machine debugging]({{ site.baseurl }}/cpu/debugging)
when you need watches, guest-access recording, or observed instruction flow.

## Testing instructions

Start with a test that places explicit instruction bytes in memory, sets registers and flags, and steps once. For
`ADI 01h`, load `C6 01` at `0100h` and set `A` to `FFh`. Expect `A = 00h`, `PC = 0102h`, and the carry, zero,
auxiliary carry, and parity flags to be set. Expect the sign flag to be clear. Use the same bytes in a decoder test
and check that the instruction occupies two cells.

- Check branch taken and fall-through, stack byte order, address wrapping, and the CPU's behavior for invalid encodings.
- Check bus and interrupt behavior with a fake memory or device that records the order of requests and the guest
  cycle at each request. Check elapsed guest cycles independently of host time.
- Run a short program through the plugin and compare the final state with single stepping it. If you add an optimized
  path, compare it with the interpreter and repeat with a breakpoint inside the optimized region.

The optional [CPU testing suite][cpu-testsuite]{:target="_blank"} runs instruction tests with generated operands.
Use the artifact matching your emuLib major version. This example uses the released artifact for emuLib 12.

{:.code-example}
```groovy
dependencies {
    testImplementation 'net.emustudio:cpu-testsuite_12:1.2.1'
}
```

For a `JUnit` 4 test with linearly addressed `Byte` or `Short` memory, supply a `CpuRunner` to set up the CPU state
and a `CpuVerifier` to check the result. Add a concrete `TestBuilder` for your CPU, such as the 8080 plugin's
`ByteTestBuilder`. Configure the test memory's byte order to match the CPU. The suite sets up each operand pair,
steps once, and checks the result. See the [consumer setup][cpu-testsuite]{:target="_blank"} and the
[8080 test adapters][8080-tests]{:target="_blank"}.

[cpu-testsuite]: https://github.com/emustudio/cpu-testsuite#consumer-setup
[8080-tests]: https://github.com/emustudio/emuStudio/tree/develop/plugins/cpu/8080-cpu/src/test/java/net/emustudio/plugins/cpu/intel8080/suite
