---
layout: default
title: Compile a file
parent: Writing a compiler
nav_order: 4
permalink: /compiler/pipeline/
---

{% include analytics.html category="developer_compiler" %}

# Compile a file

Now all parts are ready except the last one, which makes bytes. This page writes the code generator, joins all steps in
`compileInternal`, and explains how to report errors.

## Generate code

The generator goes through the program and writes bytes. An SSEM file has 132 bytes: the start line, and 32 lines of the
memory with 4 bytes each:

{:.code-example}
```java
public class CodeGenerator {
    private final ByteBuffer code = ByteBuffer.allocate(33 * 4); // one is for start line

    public ByteBuffer generateCode(Program program) {
        code.position(0);
        code.putInt(program.getStartLine());

        program.forEach((line, instruction) -> {
            code.position(4 * (line + 1));
            if (instruction.tokenType == SSEMParser.BNUM) {
                code.putInt((int) instruction.operand);
            } else if (instruction.tokenType == SSEMParser.NUM) {
                code.putInt(Numbers.reverseBits((int) instruction.operand, 32));
            } else {
                writeInstruction(instruction.getOpcode(), instruction.operand);
            }
        });
        return code.clear();
    }

    private void writeInstruction(int opcode, long operand) {
        int instruction = Numbers.reverseBits((int) operand & 0x1F, 32) | ((opcode & 0x07) << 16);
        code.putInt(instruction);
    }
}
```

The generator does not know files or emuStudio, so it is easy to test. For CPUs with bytes, use
[IntelHEX]({{ site.baseurl }}/plugin_basics/utility_classes) from emuLib, which remembers addresses and writes a HEX file.

## Join the steps

`compileInternal` runs all steps in order:

{:.code-example}
```java
@Override
protected void compileInternal(Path source, Path output) throws IOException {
    SyntaxErrorListener errors = new SyntaxErrorListener(source, this::report);
    SSEMLexer lexer = new SSEMLexer(CharStreams.fromPath(source, StandardCharsets.UTF_8));
    lexer.removeErrorListeners();
    lexer.addErrorListener(errors);
    SSEMParser parser = new SSEMParser(new CommonTokenStream(lexer));
    parser.removeErrorListeners();
    parser.addErrorListener(errors);

    ParseTree tree = parser.start();
    if (hasErrors()) {
        return;
    }
    ProgramParser programParser = new ProgramParser(source);
    programParser.visit(tree);
    Program program = programParser.getProgram();

    byte[] code = new CodeGenerator().generateCode(program).array();
    Files.write(output, code);

    // ... publish the program
}
```

Step by step:

1. Create the lexer and the parser. [SyntaxErrorListener][syntaxErrorListener]{:target="_blank"} from emuLib sends their
   errors to users. ANTLR would only print them to the console.
2. Parse the file. ANTLR goes on after an error, so users see all syntax errors at once.
3. End if there were errors. The tree is not complete then.
4. Build the program, generate code, and write the file.
5. [Publish the program]({{ site.baseurl }}/compiler/output/).

The method does not say if it succeeded. The compilation fails if it reported an error or threw an exception.

{: .note }
> The window of emuStudio waits until the compilation ends, so the compiler must be fast and must not open dialogs. It must
> not write to the memory. Loading is another step, which users start.

## Report errors

There are two ways to report an error:

**Report a message** with `error(text, position)` if the compiler can go on and find more errors. `warning` and `info` work
in the same way, but the compilation does not fail.

**Throw [CompileException][compileException]{:target="_blank"}** if there is no sense to go on. `AbstractCompiler` changes
it to an error message. The SSEM assembler does this for errors in the meaning of the program:

{:.code-example}
```java
public static void checkLineOutOfBounds(SourceCodePosition pos, long line) {
    if (line < 0 || line > 31) {
        throw new CompileException("Line number is out of bounds <0;31>: " + line, pos);
    }
}
```

Always give a position. The message then shows a file, a line, and a column, and users can click on it to get there:

```text
bad.ssem:2:7: Operand must be between <0, 31>; it was 40
```

A good message says what is wrong and what is allowed. Do not catch `IOException`, `AbstractCompiler` reports it too.

[syntaxErrorListener]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/antlr/SyntaxErrorListener.html
[compileException]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/CompileException.html
