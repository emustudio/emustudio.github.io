---
layout: default
title: Write the ANTLR grammar
parent: Writing a compiler
nav_order: 2
permalink: /compiler/grammar/
---

{% include analytics.html category="developer_compiler" %}

# Write the ANTLR grammar

The examples in this guide build a small Z80 assembler called MiniZ80. Its grammar accepts `ORG` with an
address, `DB` with one byte, `JR` with a label operand, and `HALT`. It also accepts blank lines, comments,
and label definitions. Use [the sample program]({{ site.baseurl }}/compiler/pipeline/#assign-addresses-and-emit-bytes)
to check each stage.

## Define the tokens

Save this grammar as `src/main/antlr/MiniZ80Lexer.g4`. Token rules use uppercase names. A fragment such
as `DIGIT` helps define other tokens and never produces a token on its own.

```antlr
lexer grammar MiniZ80Lexer;

options { caseInsensitive = true; }

ORG     : 'org';
DB      : 'db';
JR      : 'jr';
HALT    : 'halt';
COLON   : ':';
HEX     : DIGIT [0-9a-f]* 'h';
DECIMAL : DIGIT+;
ID      : [a-z_] [a-z_0-9]*;
EOL     : '\r'? '\n';
COMMENT : ';' ~[\r\n]* -> channel(HIDDEN);
WS      : [ \t]+ -> channel(HIDDEN);

fragment DIGIT : [0-9];
```

- List keywords before `ID` so ties such as `JR` produce the keyword token. ANTLR first takes the longest
  match, so `jr_loop` is still an identifier.
- Require a leading digit in a suffix-style hex literal. This makes `0ABh` a number and `ABh` a label name.
- Keep line endings visible to the parser because they end statements. Put comments and spaces on the hidden
  channel so `CommonTokenStream` can skip them during parsing and the editor lexer can still see them.

## Define the line and operand rules

Save the second grammar as `src/main/antlr/MiniZ80Parser.g4`. `tokenVocab` references the lexer grammar.
Parser rules use lowercase names. The names after `#` become distinct parse-tree types and visitor methods.

```antlr
parser grammar MiniZ80Parser;

options { tokenVocab = MiniZ80Lexer; }

program   : (line? EOL)* line? EOF;
line      : origin | label statement? | statement;
origin    : ORG address=number;
label     : name=ID COLON;
statement : DB value=number # dataByte
          | JR target=ID    # relativeJump
          | HALT            # halt
          ;
number    : HEX | DECIMAL;
```

`program` accepts a final statement even when the file has no newline. Requiring `EOF` makes the parser
check the entire file. A line permits a label by itself or before a statement. `ORG` has its own line so a
label cannot be attached to a directive that changes the address.

`JR finish` and `finish: HALT` pass the grammar. `JR 12` and `HALT 1` fail because their operands
do not match the rules. `JR missing` parses successfully because `missing` is an identifier. The
[assembly pass]({{ site.baseurl }}/compiler/pipeline/#resolve-operands-and-encode) checks whether it is defined.

## Generate the parser and visitor

From the emuStudio checkout, run the Gradle grammar task after [setting up the MiniZ80 module]({{ site.baseurl }}/compiler/setup/#bundled-antlr-compiler).

```bash
./gradlew :plugins:compiler:mini-z80:generateGrammarSource
```

Look under `plugins/compiler/mini-z80/build/generated-src/antlr/main` for `MiniZ80Lexer`, `MiniZ80Parser`,
and `MiniZ80ParserBaseVisitor`. The [AST example]({{ site.baseurl }}/compiler/ast/) extends the generated
visitor. For a grammar with more Z80 instructions, see the bundled [lexer][z80-lexer]{:target="_blank"} and
[parser][z80-parser]{:target="_blank"}.

[z80-lexer]: https://github.com/emustudio/emuStudio/blob/develop/plugins/compiler/as-z80/src/main/antlr/AsZ80Lexer.g4
[z80-parser]: https://github.com/emustudio/emuStudio/blob/develop/plugins/compiler/as-z80/src/main/antlr/AsZ80Parser.g4
