---
layout: default
title: Test the compiler
parent: Writing a compiler
nav_order: 7
permalink: /compiler/testing/
---

{% include analytics.html category="developer_compiler" %}

# Test the compiler

Test each step separately, and then all of them together. If a test fails, you see which step is wrong. This page shows
tests of the SSEM assembler from the lexer to the finished plugin.

## Test the steps

These two tests need only strings. The helper methods are in [`Utils`][utils]{:target="_blank"}.

**The lexer** makes the right tokens. The method tries small and capital letters:

{:.code-example}
```java
@Test
public void testParseReservedWords() {
    assertTokenTypesForCaseVariations("jmp", JMP, EOF);
    assertTokenTypesForCaseVariations("jrp", JPR, EOF);
```

**The parser** makes the right program:

{:.code-example}
```java
@Test
public void testLineThenCommentWorks() {
    Program program = parseProgram("0x10 -- comment");
    assertTrue(program.getInstructions().isEmpty());
}
```

## Test the whole compiler

The compiler is a normal class, so a test creates it with a mock of `ApplicationApi`. Compile files in a temporary
directory, and check both the file and the published program:

{:.code-example}
```java
@Test
public void testEntryPointIsTheLineAfterTheStartLine() throws Exception {
    assertTrue(compile("05 START\n06 STP\n"));

    assertEquals(6 * 4, context.getCompiledProgram().orElseThrow().getEntryPoint().orElseThrow());
    assertArrayEquals(new byte[]{0, 0, 0, 5}, Arrays.copyOf(Files.readAllBytes(output), 4));
}

@Test
public void testSyntaxErrorIsReportedWithPosition() throws Exception {
    assertFalse(compile("01 STP\n02 LDN\n"));

    SourceCodePosition position = firstError().getPosition().orElseThrow();
    assertEquals(source, position.getFile());
    assertEquals(2, position.getLine());
    assertTrue(context.getCompiledProgram().isEmpty());
}
```

See [SSEMCompilerTest][compilerTest]{:target="_blank"} for the preparation of mocks. Do not forget to test:

- each instruction, compared with bytes from the manual of the CPU,
- the smallest and the largest operand, and one more than that,
- positions in error messages,
- no published program after an error,
- annotations of a line,
- an empty file.

Run the tests of one compiler with Gradle:

{:.code-example}
```bash
./gradlew :plugins:compiler:as-ssem:test
```

## Run from the command line

A compiler can work without emuStudio. The class [Runner][runner]{:target="_blank"} has the method `main`, creates the
compiler, and prints messages:

{:.code-example}
```java
compiler.addCompilerListener(new CompilerListener() {
    @Override
    public void onMessage(CompilerMessage message) {
        System.err.println(message);
    }
});
return compiler.compile(source, output) ? 0 : 1;
```

There is no emuStudio around, so the compiler gets a simple `ApplicationApi` which does nothing.

Build the distribution with `./gradlew :application:installDist` and try it in
`application/build/install/emuStudio`:

```text
$ bin/as-ssem -o addition.bssem examples/ssem/addition.ssem
SSEM Assembler, version 0.52-SNAPSHOT
The program starts at line 1
```

After an error, it prints a message and ends with the exit code 1.

## Try it in emuStudio

At last, check the compiler as users see it:

1. Start emuStudio and open a computer with the compiler.
2. Open a source file. Its text has colors.
3. Compile it. Messages appear in **Compiler output**.
4. Load the program to the memory and reset the computer. The debugger shows the first instruction of the program.
5. Make an error in the source code and compile again. The cursor goes to the error, and there is no button for loading.

[utils]: https://github.com/emustudio/emuStudio/blob/develop/plugins/compiler/as-ssem/src/test/java/net/emustudio/plugins/compiler/ssem/Utils.java
[compilerTest]: https://github.com/emustudio/emuStudio/blob/develop/plugins/compiler/as-ssem/src/test/java/net/emustudio/plugins/compiler/ssem/SSEMCompilerTest.java
[runner]: https://github.com/emustudio/emuStudio/blob/develop/plugins/compiler/as-ssem/src/main/java/net/emustudio/plugins/compiler/ssem/Runner.java
