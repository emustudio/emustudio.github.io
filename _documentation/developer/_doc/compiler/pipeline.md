---
layout: default
title: Parse and assemble source
parent: Writing a compiler
nav_order: 4
permalink: /compiler/pipeline/
---

{% include analytics.html category="developer_compiler" %}

# Parse and assemble source

Use the [MiniZ80 AST]({{ site.baseurl }}/compiler/ast/) to assign addresses and resolve forward references.
The first pass records the addresses of statements and labels. The second pass looks up branch targets, checks
operand ranges, and emits bytes.

## Turn source into an abstract syntax tree

Start with the [lexer and parser rules]({{ site.baseurl }}/compiler/grammar/) and the
[Java parser visitor]({{ site.baseurl }}/compiler/ast/#convert-parser-rules-into-nodes).

## Assign addresses and emit bytes

Save this Z80 example as `demo.asm` to exercise a forward reference.

```asm
org 0100h
start: jr done
       db 0
done:  halt
```

The two-byte `jr` starts at `0100h`, the data byte is at `0102h`, and `done` is at `0103h`. The branch
displacement is `+1` from the address following the jump. The resulting bytes at `0100h` are
`18 01 00 76`.

### Record the layout

Start the location counter at zero. `ORG` changes the counter without emitting bytes. A label records the
current address, and each other statement reserves one byte for `DB` or `HALT`, or two for `JR`.
Keep the statement and its assigned address together for the next pass.

### Resolve operands and encode

Use the completed symbol table when encoding `JR`. Subtract the address after the instruction from the
target address, wrap the difference to 16 bits, and require it to fit in a signed byte. Check `DB` against
the range 0–255. Cast values to `byte` only after the checks. Reject overlapping writes if a later `ORG`
moves the location counter back into emitted code.

`MiniAssembler.java`

```java
package example.miniz80;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.Map;
import java.util.NavigableMap;
import java.util.TreeMap;
import net.emustudio.emulib.plugin.compiler.CompileException;

final class MiniAssembler {
    private static final class PlacedStatement {
        final int address;
        final Ast.Statement statement;

        PlacedStatement(int address, Ast.Statement statement) {
            this.address = address;
            this.statement = statement;
        }
    }

    static NavigableMap<Integer, Byte> assemble(Ast.Program program) {
        Map<String, Integer> symbols = new HashMap<>();
        var statements = new ArrayList<PlacedStatement>();
        int address = 0;

        for (Ast.Line line : program.lines) {
            if (line.label.isPresent()) {
                Ast.Symbol label = line.label.get();
                if (address > 0xFFFF) {
                    throw new CompileException(label.position, "Label is outside the address space");
                }
                if (symbols.putIfAbsent(label.name, address) != null) {
                    throw new CompileException(label.position, "Duplicate label: " + label.name);
                }
            }

            if (line.statement.isEmpty()) {
                continue;
            }
            Ast.Statement statement = line.statement.get();
            if (statement instanceof Ast.Origin) {
                Ast.Origin origin = (Ast.Origin) statement;
                address = checkedValue(origin.address, 0xFFFF);
                continue;
            }

            int size = statement instanceof Ast.Jump ? 2 : 1;
            if (address + size > 0x10000) {
                throw new CompileException(statement.position, "Statement exceeds the address space");
            }
            statements.add(new PlacedStatement(address, statement));
            address += size;
        }

        var code = new TreeMap<Integer, Byte>();
        for (PlacedStatement placed : statements) {
            byte[] bytes = encode(placed, symbols);
            for (int i = 0; i < bytes.length; i++) {
                if (code.putIfAbsent(placed.address + i, bytes[i]) != null) {
                    throw new CompileException(placed.statement.position, "Output overlaps earlier bytes");
                }
            }
        }
        return code;
    }

    private static byte[] encode(PlacedStatement placed, Map<String, Integer> symbols) {
        Ast.Statement statement = placed.statement;
        if (statement instanceof Ast.DataByte) {
            Ast.DataByte data = (Ast.DataByte) statement;
            return new byte[] {(byte) checkedValue(data.value, 0xFF)};
        }
        if (statement instanceof Ast.Jump) {
            return new byte[] {0x18, displacement((Ast.Jump) statement, placed.address, symbols)};
        }
        if (statement instanceof Ast.Halt) {
            return new byte[] {0x76};
        }
        throw new IllegalStateException("Statement has no encoding: " + statement.getClass().getSimpleName());
    }

    private static int checkedValue(Ast.NumberLiteral literal, int max) {
        if (literal.value < 0 || literal.value > max) {
            throw new CompileException(literal.position, "Value must be between 0 and " + max);
        }
        return literal.value;
    }

    private static byte displacement(Ast.Jump jump, int address, Map<String, Integer> symbols) {
        Ast.Symbol target = jump.target;
        Integer destination = symbols.get(target.name);
        if (destination == null) {
            throw new CompileException(target.position, "Undefined label: " + target.name);
        }
        int displacement = (short) (destination - (address + 2));
        if (displacement < -128 || displacement > 127) {
            throw new CompileException(target.position, "Relative jump is out of range");
        }
        return (byte) displacement;
    }
}
```

The two passes work because every statement's size can be determined before evaluating the jump operand.
If you add a directive whose expression can change the layout, check that symbol values and addresses settle
before encoding. The bundled [Z80 assembly driver][z80-driver]{:target="_blank"} repeats passes when forward
dependencies require it and reports ambiguous or circular dependencies.

## Report diagnostics

Give each error a message and the position of the token or expression that triggered it. For example,
`error(position, "Undefined label: " + name)` reports a diagnostic through the compiler listener.
Use the [source coordinate rules]({{ site.baseurl }}/compiler/output/#source-position-coordinates) so the editor
can take the user to the error, including errors inside included files.

Stop before writing or publishing if parsing or semantic checks fail. Calling `error(...)` marks the build as
failed, and your method still needs to stop the write. You can also throw a
[CompileException][compile-exception]{:target="_blank"} with the source position to abort immediately.

## Call the assembler from the plugin

In the compiler root's protected method, read the source through `readSource`, then pass the AST to the assembler.
The validated address-to-byte map can be written with emuLib's `IntelHEX`. This body uses
`net.emustudio.emulib.io.IntelHEX`.

```java
@Override
protected void compile(Path input, Path output) throws IOException {
    Ast.Program program = SourceParser.parse(input, readSource(input));
    var code = MiniAssembler.assemble(program);

    IntelHEX hex = new IntelHEX();
    code.forEach((address, value) -> {
        hex.setNextAddress(address);
        hex.add(value);
    });
    hex.generate(output);
}
```

When adding includes, pass `this::readSource` to the code that reads them. To add debugger mappings, keep
each placed statement's source position and byte range with the result. See
[Write and publish a build]({{ site.baseurl }}/compiler/output/) for how to publish the program and mappings.

[z80-driver]: https://github.com/emustudio/emuStudio/blob/develop/plugins/compiler/as-z80/src/main/java/net/emustudio/plugins/compiler/asZ80/visitors/SourceAssembler.java
[compile-exception]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/CompileException.html
