---
layout: default
title: Build the abstract syntax tree
parent: Writing a compiler
nav_order: 3
permalink: /compiler/ast/
---

{% include analytics.html category="developer_compiler" %}

# Build the abstract syntax tree

Walk the [ANTLR parse tree]({{ site.baseurl }}/compiler/grammar/) once and build an abstract syntax tree (AST)
for the assembly passes. Keep the statements, their operands, and their source positions. The grammar has already
checked punctuation and line endings, so the assembly passes can work with Java values and node types.

## Choose node types

For `start: jr done`, make one line with a label named `start` and a jump that refers to `done`.
Keep the reference unresolved until after assigning addresses. Give both the reference and the instruction a
position so errors can point to the operand and debugger mappings can point to the instruction.

Put these Java 11 classes in `src/main/java/example/miniz80`. Each node stores its values in final fields.
This example groups the small AST in one file.
The [bundled Z80 assembler][z80-ast]{:target="_blank"} groups its larger AST by instructions, expressions,
and directives.

`Ast.java`

```java
package example.miniz80;

import java.util.List;
import java.util.Optional;
import net.emustudio.emulib.plugin.compiler.SourceCodePosition;

final class Ast {
    static final class Program {
        final List<Line> lines;

        Program(List<Line> lines) {
            this.lines = List.copyOf(lines);
        }
    }

    static final class Line {
        final Optional<Symbol> label;
        final Optional<Statement> statement;

        Line(Optional<Symbol> label, Optional<Statement> statement) {
            this.label = label;
            this.statement = statement;
        }
    }

    static final class Symbol {
        final String name;
        final SourceCodePosition position;

        Symbol(String name, SourceCodePosition position) {
            this.name = name;
            this.position = position;
        }
    }

    static final class NumberLiteral {
        final int value;
        final SourceCodePosition position;

        NumberLiteral(int value, SourceCodePosition position) {
            this.value = value;
            this.position = position;
        }
    }

    abstract static class Statement {
        final SourceCodePosition position;

        Statement(SourceCodePosition position) {
            this.position = position;
        }
    }

    static final class Origin extends Statement {
        final NumberLiteral address;

        Origin(NumberLiteral address, SourceCodePosition position) {
            super(position);
            this.address = address;
        }
    }

    static final class DataByte extends Statement {
        final NumberLiteral value;

        DataByte(NumberLiteral value, SourceCodePosition position) {
            super(position);
            this.value = value;
        }
    }

    static final class Jump extends Statement {
        final Symbol target;

        Jump(Symbol target, SourceCodePosition position) {
            super(position);
            this.target = target;
        }
    }

    static final class Halt extends Statement {
        Halt(SourceCodePosition position) {
            super(position);
        }
    }
}
```

## Convert parser rules into nodes

The visitor reads the fields labeled in the grammar. For example, `target=ID` becomes `context.target` in
`visitRelativeJump`. Normalize symbol names at both definitions and references, and convert number tokens
once so the assembly passes can use their values directly.

`CreateProgramVisitor.java`

```java
package example.miniz80;

import java.nio.file.Path;
import java.util.Locale;
import java.util.Optional;
import java.util.stream.Collectors;

import net.emustudio.emulib.Numbers;
import net.emustudio.emulib.plugin.compiler.CompileException;
import net.emustudio.emulib.plugin.compiler.SourceCodePosition;
import org.antlr.v4.runtime.Token;

final class CreateProgramVisitor extends MiniZ80ParserBaseVisitor<Ast.Statement> {
    private final Path source;

    CreateProgramVisitor(Path source) {
        this.source = source;
    }

    Ast.Program create(MiniZ80Parser.ProgramContext program) {
        return new Ast.Program(program.line().stream().map(this::line).collect(Collectors.toList()));
    }

    private Ast.Line line(MiniZ80Parser.LineContext context) {
        var label = Optional.ofNullable(context.label()).map(definition -> symbol(definition.name));
        if (context.origin() != null) {
            return new Ast.Line(label, Optional.of(visitOrigin(context.origin())));
        }
        return new Ast.Line(label, Optional.ofNullable(context.statement()).map(this::visit));
    }

    @Override
    public Ast.Origin visitOrigin(MiniZ80Parser.OriginContext context) {
        return new Ast.Origin(number(context.address.getStart()), position(context.getStart()));
    }

    @Override
    public Ast.DataByte visitDataByte(MiniZ80Parser.DataByteContext context) {
        return new Ast.DataByte(number(context.value.getStart()), position(context.getStart()));
    }

    @Override
    public Ast.Jump visitRelativeJump(MiniZ80Parser.RelativeJumpContext context) {
        return new Ast.Jump(symbol(context.target), position(context.getStart()));
    }

    @Override
    public Ast.Halt visitHalt(MiniZ80Parser.HaltContext context) {
        return new Ast.Halt(position(context.getStart()));
    }

    private Ast.Symbol symbol(Token token) {
        return new Ast.Symbol(token.getText().toLowerCase(Locale.ROOT), position(token));
    }

    private Ast.NumberLiteral number(Token token) {
        try {
            return new Ast.NumberLiteral(Numbers.parseRadix(token.getText()), position(token));
        } catch (NumberFormatException failure) {
            throw new CompileException(position(token), "Invalid number: " + token.getText(), failure);
        }
    }

    private SourceCodePosition position(Token token) {
        return SourceCodePosition.of(token.getLine(), token.getCharPositionInLine(), source.toString());
    }
}
```

For a larger instruction set, follow the bundled [CreateProgramVisitor][z80-visitor]{:target="_blank"} and
give instructions and expressions their own visitors. For example, when adding `label + 2` operands, use
expression nodes for the reference, integer, and addition. Resolve the expression after the symbol addresses
are known.

## Stop on syntax errors

Use the same error listener for the lexer and parser. A lexer error such as an unrecognized character and
a parser error such as a missing operand both produce a positioned `CompileException`. Create the AST only
after calling the grammar's `program()` rule successfully. `CharStreams.fromString` counts code points, so
the reported columns match the [diagnostic coordinates]({{ site.baseurl }}/compiler/output/#source-position-coordinates).

`SourceParser.java`

```java
package example.miniz80;

import java.nio.file.Path;
import net.emustudio.emulib.plugin.compiler.CompileException;
import net.emustudio.emulib.plugin.compiler.SourceCodePosition;
import org.antlr.v4.runtime.BaseErrorListener;
import org.antlr.v4.runtime.CharStreams;
import org.antlr.v4.runtime.CommonTokenStream;
import org.antlr.v4.runtime.RecognitionException;
import org.antlr.v4.runtime.Recognizer;

final class SourceParser {
    static Ast.Program parse(Path path, String text) {
        BaseErrorListener errors = new BaseErrorListener() {
            @Override
            public void syntaxError(Recognizer<?, ?> recognizer, Object symbol, int line, int column,
                                    String message, RecognitionException cause) {
                var position = SourceCodePosition.of(line, column, path.toString());
                throw new CompileException(position, message, cause);
            }
        };

        var lexer = new MiniZ80Lexer(CharStreams.fromString(text));
        lexer.removeErrorListeners();
        lexer.addErrorListener(errors);

        var parser = new MiniZ80Parser(new CommonTokenStream(lexer));
        parser.removeErrorListeners();
        parser.addErrorListener(errors);
        return new CreateProgramVisitor(path).create(parser.program());
    }
}
```

Proceed to [address assignment and encoding]({{ site.baseurl }}/compiler/pipeline/) once the visitor builds
the expected nodes for the sample.

[z80-ast]: https://github.com/emustudio/emuStudio/tree/develop/plugins/compiler/as-z80/src/main/java/net/emustudio/plugins/compiler/asZ80/ast
[z80-visitor]: https://github.com/emustudio/emuStudio/blob/develop/plugins/compiler/as-z80/src/main/java/net/emustudio/plugins/compiler/asZ80/visitors/CreateProgramVisitor.java
