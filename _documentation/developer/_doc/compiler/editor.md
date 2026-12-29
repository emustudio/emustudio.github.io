---
layout: default
title: Support the editor
parent: Writing a compiler
nav_order: 6
permalink: /compiler/editor/
---

{% include analytics.html category="developer_compiler" %}

# Support the editor

emuStudio has its own source code editor. The compiler helps it with one method, `createLexer()`. The editor uses the lexer
to color text while users write.

## Create the lexer

Use the lexer which ANTLR generated for the compiler. [AntlrLexer][antlrLexer]{:target="_blank"} from emuLib adapts it, and
you only say what each token means:

{:.code-example}
```java
@Override
public LexicalAnalyzer createLexer() {
    return new AntlrLexer(new SSEMLexer(null), TOKEN_TYPES);
}

private static Map<Integer, TokenType> createTokenTypes() {
    Map<Integer, TokenType> types = new HashMap<>();
    types.put(SSEMLexer.COMMENT, TokenType.COMMENT);
    types.put(SSEMLexer.EOL, TokenType.WHITESPACE);
    types.put(SSEMLexer.WS, TokenType.WHITESPACE);
    types.put(SSEMLexer.JMP, TokenType.RESERVED);
    types.put(SSEMLexer.LDN, TokenType.RESERVED);
    // ... other instructions
    types.put(SSEMLexer.START, TokenType.PREPROCESSOR);
    types.put(SSEMLexer.NUM, TokenType.PREPROCESSOR);
    types.put(SSEMLexer.NUMBER, TokenType.LITERAL);
    // ... other numbers
    return types;
}
```

Tokens which are not in the map are errors, so the rule `ERROR` from the
[grammar]({{ site.baseurl }}/compiler/grammar/#define-tokens) needs no line here.

`createLexer()` must return a new object each time, because the lexer has a state.

## Choose token types

The editor has a color for each type:

{:.table-responsive}
{:.table .table-stripped}
|---
| Type | Use it for
|-|-
| `RESERVED` | Instructions
|---
| `PREPROCESSOR` | Directives of the compiler, such as `org`
|---
| `REGISTER` | Registers of the CPU
|---
| `LABEL` | A definition of a label
|---
| `IDENTIFIER` | Other names
|---
| `LITERAL` | Numbers, characters, and strings
|---
| `OPERATOR`, `SEPARATOR` | `+`, or a comma
|---
| `COMMENT` | Comments
|---
| `INCLUDE_PATH` | A path to an included file. Ctrl+click opens the file
|---
| `WHITESPACE` | Spaces and ends of lines
|---
| `ERROR` | Text which does not belong to the language
|===

Two of them do more than color. `LABEL` must be only on a definition, not where the label is used. The RAM compiler has a
separate lexer rule for a name with a colon. `INCLUDE_PATH` needs a separate rule too, for example with a mode after the
word `include`.

## Rules for a lexer

The editor calls the lexer after each change, usually for one line. If you write a lexer by hand, follow these rules:

- It never throws an exception. Source code in the editor is often not finished.
- Tokens cover the whole text, with spaces.
- After the last token, it returns `EOF` again and again.

Then start emuStudio, open a source file, and check colors of each kind of token. Write a comment and a text with an error
too.

[antlrLexer]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/antlr/AntlrLexer.html
