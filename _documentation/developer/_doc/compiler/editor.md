---
layout: default
title: Support the editor
parent: Writing a compiler
nav_order: 6
permalink: /compiler/editor/
---

{% include analytics.html category="developer_compiler" %}

# Support the editor

The editor uses the compiler's lexer to highlight source as users type. Add declaration and include information
when the language supports folding and source navigation.

## Lexical analyzer

Return a fresh [LexicalAnalyzer][lexical-analyzer]{:target="_blank"} from `createLexer()`. For ANTLR, extend
[AntlrLexicalAnalyzer][antlr-lexical-analyzer]{:target="_blank"} and map your grammar's token types to
emuLib token types. Use the same grammar for the editor and compiler. For example, the
[Z80 lexical analyzer][z80-lexer]{:target="_blank"} maps register names to `Token.REGISTER`, mnemonics to
`Token.RESERVED`, and comments to `Token.COMMENT`.

The editor can reset the analyzer with a slice of a character array. Check that your lexer handles empty
and incomplete input, and that token offsets use UTF-16 code units. For operations that need a whole source
snapshot, `analyze(String)` returns immutable tokens. A parser visitor can use that method to identify
declarations that cannot be recognized from the lexer alone.

### Map MiniZ80 tokens

Use the lexer generated from [MiniZ80Lexer.g4]({{ site.baseurl }}/compiler/grammar/#define-the-tokens)
in the compiler root's `createLexer()` method. Pass `";"` as the comment prefix. The adapter supplies the
editor's UTF-16 input stream when it resets the lexer.

```java
@Override
public LexicalAnalyzer createLexer() {
    int[] types = new int[MiniZ80Lexer.VOCABULARY.getMaxTokenType() + 1];
    types[MiniZ80Lexer.ORG] = Token.PREPROCESSOR;
    types[MiniZ80Lexer.DB] = Token.PREPROCESSOR;
    types[MiniZ80Lexer.JR] = Token.RESERVED;
    types[MiniZ80Lexer.HALT] = Token.RESERVED;
    types[MiniZ80Lexer.COLON] = Token.SEPARATOR;
    types[MiniZ80Lexer.HEX] = Token.LITERAL;
    types[MiniZ80Lexer.DECIMAL] = Token.LITERAL;
    types[MiniZ80Lexer.ID] = Token.IDENTIFIER;
    types[MiniZ80Lexer.EOL] = Token.WHITESPACE;
    types[MiniZ80Lexer.WS] = Token.WHITESPACE;
    types[MiniZ80Lexer.COMMENT] = Token.COMMENT;

    var lexer = new MiniZ80Lexer(null);
    lexer.removeErrorListeners();
    return new AntlrLexicalAnalyzer(lexer, types, ";");
}
```

Import `LexicalAnalyzer`, `Token`, and `antlr.AntlrLexicalAnalyzer` from the emuLib compiler package.
The same lexer produces an `ID` token for both `done:` and `jr done`. To mark only the definition,
use the `label` parser rule when you add declaration metadata.

## Generic editing metadata

Add these token types and methods for the editor features your language supports.

| Editor feature | What to provide |
| --- | --- |
| Indent a block | Mark its boundaries with `Token.BLOCK_START` and `Token.BLOCK_END`. |
| Highlight a declaration | Return `Token.LABEL`. Keep the trailing colon in an address label so the debugger can use it as a fold boundary. |
| Toggle comments | Return the opening delimiter and any closing delimiter from `getLineCommentStartAndEnd()`. |
| Open an included file | Return an [IncludeReference][include-reference]{:target="_blank"} from `findIncludes(Path, String)`. |

For include navigation, scan the text supplied by the editor so unsaved edits are recognized. Return the
UTF-16 range of the filename, with an exclusive end offset, and the target path resolved using the compiler's
include rules. For example, in `include "defs.inc"` at the start of the buffer, the filename spans offsets
9 through 16, with 17 as the exclusive end. The [Z80 source analysis][z80-source-analysis]{:target="_blank"}
shows how to get the filename and its range from a parser token.

[lexical-analyzer]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/LexicalAnalyzer.html
[antlr-lexical-analyzer]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/antlr/AntlrLexicalAnalyzer.html
[include-reference]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/plugin/compiler/Compiler.IncludeReference.html
[z80-lexer]: https://github.com/emustudio/emuStudio/blob/develop/plugins/compiler/as-z80/src/main/java/net/emustudio/plugins/compiler/asZ80/LexicalAnalyzerImpl.java
[z80-source-analysis]: https://github.com/emustudio/emuStudio/blob/develop/plugins/compiler/as-z80/src/main/java/net/emustudio/plugins/compiler/asZ80/SourceAnalysis.java
