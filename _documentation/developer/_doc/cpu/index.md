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

A CPU plugin executes instructions of a program in the memory. This chapter builds one step by step. Two real CPUs serve
as examples:

- *SSEM* has 7 instructions, and its whole CPU is one short class. It shows how a CPU fits into emuStudio.
- *Intel 8080* has 256 opcodes, flags, and ports. It shows techniques which larger CPUs need.

The pages go in the order of work: [plugin root]({{ site.baseurl }}/cpu/rootclass),
[run states]({{ site.baseurl }}/cpu/runstate), [emulator engine]({{ site.baseurl }}/cpu/engine),
[instruction decoder]({{ site.baseurl }}/cpu/disassembler), and [debugging]({{ site.baseurl }}/cpu/debugging). If the CPU
is too slow in the end, see [profiling]({{ site.baseurl }}/cpu/profiling).

## Build the first runnable CPU

Start small, and add instructions when the first ones work:

1. Write down what a program can observe: registers, flags, the program counter (PC), values after a reset, and
   interrupts. Find out what an address selects. In the 8080 it is a byte. In the Random Access Machine it is a whole
   instruction.
2. Write the [plugin root]({{ site.baseurl }}/cpu/rootclass). After this step, the CPU can be used in a computer and
   reset.
3. Implement a few [instructions]({{ site.baseurl }}/cpu/engine): a load, an arithmetic instruction, a jump, and a stop.
   After this step, a short program runs. Check that it stops in the right [run state]({{ site.baseurl }}/cpu/runstate).
4. Write the [instruction decoder]({{ site.baseurl }}/cpu/disassembler). After this step, the debugger shows the program.
   Step through it and compare registers with the manual of the CPU.
5. Show registers in the [debugger]({{ site.baseurl }}/cpu/debugging), then add the remaining instructions.

## Choose an execution technique

There are two basic ways to execute instructions of another CPU:

**An interpreter** has a piece of code for each instruction and calls it when the instruction comes. It is simple, and its
speed is enough for most old computers. All bundled CPUs are interpreters.

**A binary translator** turns instructions into code of the host and runs that. It is much faster, but also harder to
write, because the program can change itself, and devices need exact timing.

![Software techniques for running a guest CPU. Interpretation includes decode and dispatch, decoding in advance, and direct, indirect, or token threading. Binary translation can happen before execution or at runtime.]({{ site.baseurl }}/assets/cpu-execution-techniques.svg)

Start with an interpreter which [decodes and dispatches]({{ site.baseurl }}/cpu/engine#fetch-decode-and-execute). SSEM,
BrainDuck, and RAM select instructions with a `switch`, and 8080 and Z80 with a table. Think about faster techniques only
when the CPU cannot keep its speed. The
[decision table]({{ site.baseurl }}/cpu/profiling#choose-an-emulation-technique-from-the-profile) helps you to choose one
by measured numbers.

## Test instructions

Test each instruction separately. A test writes the instruction to a memory, sets registers, executes one step, and checks
the result. For the 8080 instruction `ADI 01h`, write `C6 01` at `0100h` and set `A` to `FFh`. After one step, `A` is `00h`,
PC is `0102h`, and the flags carry, auxiliary carry, zero, and parity are set.

Add tests of things which are easy to get wrong:

- a jump which is taken and one which is not,
- the order of bytes on the stack,
- addresses which wrap around the end of the memory,
- opcodes which do not exist,
- a short program with a breakpoint in the middle, which must end in the same state as without it.

[CPU testing suite][cpu-testsuite]{:target="_blank"} is a library which runs one test with many operands. Its version
belongs to a major version of emuLib:

{:.code-example}
```groovy
dependencies {
    testImplementation 'net.emustudio:cpu-testsuite_13:2.0.0'
}
```

This test of SSEM checks subtraction with hundreds of pairs of numbers:

{:.code-example}
```java
@Test
public void testSUB() {
    Generator.forSome16bitBinary(test
            .firstIsAccumulator()
            .secondIsLine(LINE)
            .verifyAccumulator(context -> signed(context.first) - signed(context.second))
            .runInstruction(SUB, LINE));
}
```

The first operand goes to the accumulator and the second one to a line of the memory. `verifyAccumulator` computes the
expected result. The suite does not know registers of your CPU, so you write three small classes: `CpuRunner` sets
registers, `CpuVerifier` checks them, and `TestBuilder` gives names such as `firstIsAccumulator` to both. See the
[SSEM tests][ssem-tests]{:target="_blank"} for all three.

[cpu-testsuite]: https://github.com/emustudio/cpu-testsuite#consumer-setup
[ssem-tests]: https://github.com/emustudio/emuStudio/tree/develop/plugins/cpu/ssem-cpu/src/test/java/net/emustudio/plugins/cpu/ssem
