---
layout: default
title: Writing a CPU
nav_order: 5
has_children: true
permalink: /cpu/
---

{% include analytics.html category="developer_cpu" %}

# Writing a CPU

A CPU plugin executes instructions and lets emuStudio show and control the state of the virtual computer.

1. Set up the [CPU root class]({{ site.baseurl }}/cpu/rootclass). It connects the CPU to memory and exposes the
   operations the host calls for Run, Step, and Reset.
2. Write an [execution loop]({{ site.baseurl }}/cpu/engine) that updates the virtual computer state and returns a stop reason.
3. Supply an [instruction decoder]({{ site.baseurl }}/cpu/disassembler) for the debugger listing. You can write it
   yourself or generate it with Edigen.
4. Implement `getStatusPanel()` to show CPU state, such as registers and flags. Create and cache the panel on its first
   call. The debugger calls it on Swing's event-dispatch thread.

Use [Optional machine debugging]({{ site.baseurl }}/cpu/debugging) to add watches, guest-access recording, or
observed instruction flow.

## Testing instructions

The optional [CPU testing suite][cpu-testsuite]{:target="_blank"} executes instruction tests with generated operands.
Use the artifact matching your emuLib major version. The emuStudio build uses the following test dependency.

{:.code-example}
```groovy
dependencies {
    testImplementation 'net.emustudio:cpu-testsuite_12:1.2.1'
}
```

The suite needs JUnit 4 and a linearly addressed `Byte` or `Short` memory context. Supply a `CpuRunner` adapter for
registers, flags, PC and SP, a `CpuVerifier` adapter for assertions, and a concrete generic `TestBuilder`. Names such
as `ByteTestBuilder` are CPU-specific consumer helpers, not library classes. The [consumer setup][cpu-testsuite]{:target="_blank"}
shows how to build those adapters and generate test cases.

Configure the test memory's byte order to match the CPU. The suite sets up each operand pair, steps the CPU once,
and checks the result with your verifier.

[cpu-testsuite]: https://github.com/emustudio/cpu-testsuite#consumer-setup
