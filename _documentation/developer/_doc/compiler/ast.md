---
layout: default
title: Build the program
parent: Writing a compiler
nav_order: 3
permalink: /compiler/ast/
---

{% include analytics.html category="developer_compiler" %}

# Build the program

The parser makes a parse tree. It contains every token, so it is hard to work with. This step changes it to simple
classes, which contain only what the code generator needs. They are called an abstract syntax tree (AST).

An SSEM program is just a list of instructions, so its "tree" is flat. First, this page shows classes for it, and then the
visitor which creates them.

## Write classes for the program

There are two classes, both without any reference to ANTLR trees:

**`Instruction`** has a type and an operand. It checks its operand when it is created, so a wrong instruction never exists:

{:.code-example}
```java
@Immutable
public class Instruction {
    public final int tokenType;
    public final long operand;

    public Instruction(int tokenType, long operand, SourceCodePosition instrPosition, SourceCodePosition operandPosition) {
        checkUnknownInstruction(!OPCODES.containsKey(tokenType), instrPosition);
        checkOperandOutOfBounds(operandPosition, tokenType, operand);
        this.tokenType = tokenType;
        this.operand = operand;
    }
```

**`Program`** has instructions by their line in the memory, the start line, and positions in the source file:

{:.code-example}
```java
public void add(int line, Instruction instruction, SourceCodePosition pos) {
    checkDuplicateLineDefinition(instructions.containsKey(line), pos, line);
    checkLineOutOfBounds(pos, line);
    instructions.put(line, instruction);
    if (pos != null) {
        positions.put(line, pos);
    }
}
```

Remember positions of everything what can be wrong later. Errors and the debugger need them.

## Walk through the parse tree

ANTLR generates a visitor with one method for each parser rule. Override only methods which you need.
[ProgramParser][programParser]{:target="_blank"} needs only one, for the rule `line`:

{:.code-example}
```java
@Override
public Program visitLine(SSEMParser.LineContext ctx) {
    if (ctx.linenumber != null) {
        SourceCodePosition linePosition = position(ctx.linenumber);
        long lineNumber = parseNumber(ctx.linenumber);
        checkLineOutOfBounds(linePosition, lineNumber);
        int line = (int) lineNumber;

        if (ctx.command != null) {
            Token tokenInstr = ctx.command.instr;
            Token tokenOperand = ctx.command.operand;

            long operand = 0;
            if (tokenOperand != null) {
                if (tokenInstr.getType() == SSEMParser.BNUM) {
                    operand = parseBinary(tokenOperand);
                } else {
                    operand = parseNumber(tokenOperand);
                }
            }

            int instrType = tokenInstr.getType();
            if (instrType == SSEMParser.START) {
                program.setStartLine(line, linePosition);
            } else {
                program.add(
                        line,
                        new Instruction(instrType, operand, position(tokenInstr), position(tokenOperand)),
                        linePosition
                );
            }
        }
    }
    return program;
}
```

Names from the grammar are now fields: `linenumber`, `command`, `instr`, and `operand`. Parts which are missing in the
source code are `null`.

### Remember positions

ANTLR counts lines from 1 and columns from 0. `SourceCodePosition` does the same, so no conversion is needed:

{:.code-example}
```java
private SourceCodePosition position(Token token) {
    if (token == null) {
        return null;
    }
    return new SourceCodePosition(source, token.getLine(), token.getCharPositionInLine());
}
```

The position contains the file. If your language can include other files, create the visitor for each of them with the right
file.

## Larger languages

If the language has labels, an instruction can use a label which is defined later. The value is not known when the visitor
comes to it. Compilers solve it with more passes through the AST:

1. The visitor creates nodes, and a use of a label is a node with its name.
2. The first pass computes addresses of all instructions and remembers labels.
3. The second pass puts values in place of names. If a name does not exist, it reports an error.

Compilers of [RAM][ramc]{:target="_blank"} and RASP are good examples of this.

[programParser]: https://github.com/emustudio/emuStudio/blob/develop/plugins/compiler/as-ssem/src/main/java/net/emustudio/plugins/compiler/ssem/ast/ProgramParser.java
[ramc]: https://github.com/emustudio/emuStudio/tree/develop/plugins/compiler/ramc-ram
