---
layout: default
title: Write the grammar
parent: Writing a compiler
nav_order: 2
permalink: /compiler/grammar/
---

{% include analytics.html category="developer_compiler" %}

# Write the grammar

A grammar describes how source code looks. ANTLR generates Java classes from it. There are two grammars, each in its own
file:

**The lexer grammar** splits text to tokens, such as a number or the word `LDN`. The compiler and the editor both use it.

**The parser grammar** says in what order tokens can come. Only the compiler uses it.

## Define tokens

A lexer rule has a name in capital letters and a pattern. This is a shorter version of
[SSEMLexer.g4][lexer]{:target="_blank"}:

{:.code-example}
```antlr
lexer grammar SSEMLexer;

WS : (' ' | '\t') -> channel(HIDDEN);
COMMENT: ('//' | '--' | ';' | '#' ) ~[\r\n]*;
EOL: '\r'? '\n';

fragment L: [lL];
fragment D: [dD];
fragment N: [nN];
// ... other letters

// reserved
LDN: L D N;
// ... other instructions

// preprocessor
START: S T A R T;
NUM: N U M;
BNUM: ((B N U M) | (B I N S)) -> pushMode(BIN);

// literals
NUMBER: [\-]? [0-9]+;
HEXNUMBER: [\-]? ('0x'|'0X') [0-9a-fA-F]+;
ERROR : .;

mode BIN;
BWS : (' ' | '\t') -> channel(HIDDEN);
BinaryNumber: [01]+ -> popMode;
BERROR : .;
```

It shows four things which most languages need:

- *Letters of any case.* A `fragment` is not a token, only a part of other rules. `L D N` matches `LDN`, `ldn`, and `Ldn`.
- *Hidden tokens.* The parser does not see tokens in the channel `HIDDEN`, but the editor does. Do not use `skip`, or the
  editor would not know about spaces.
- *Errors.* The last rule matches any character. The lexer then never fails, and the editor can show what is wrong.
- *Modes.* `101` is a decimal number, but after `BNUM` it is a binary one. `pushMode` switches to other rules, and
  `popMode` goes back.

If two rules match a text of the same length, the first one wins. Put reserved words before names.

## Define statements

A parser rule has a name in small letters. This is the whole [SSEMParser.g4][parser]{:target="_blank"}:

{:.code-example}
```antlr
parser grammar SSEMParser;

options {
   tokenVocab = SSEMLexer;
}

start:
 (line EOL line)* EOF
 | line EOF
 ;

line:
  linenumber=(NUMBER|HEXNUMBER) command=statement? comment
  | comment
  ;

comment: COMMENT? ;

statement:
  instr=START
  | instr=JMP operand=(NUMBER|HEXNUMBER)
  | instr=JPR operand=(NUMBER|HEXNUMBER)
  | instr=LDN operand=(NUMBER|HEXNUMBER)
  | instr=STO operand=(NUMBER|HEXNUMBER)
  | instr=SUB operand=(NUMBER|HEXNUMBER)
  | instr=CMP
  | instr=STP
  | instr=NUM operand=(NUMBER|HEXNUMBER)
  | instr=BNUM operand=BinaryNumber
  ;
```

Two things make the next step easier:

- *Names of parts.* `instr=` and `operand=` become fields of generated classes, so Java code reads `ctx.instr`.
- *`EOF` at the end* of the first rule. Without it, the parser stops at the first text which it does not understand, and
  reports no error.

Keep the grammar simple. It does not check that a line number is less than 32, because Java code can give a much better
message.

## Check the grammar

Generate the classes and look for warnings:

{:.code-example}
```bash
./gradlew :plugins:compiler:as-ssem:generateGrammarSource
```

Now `build/generated-src` contains `SSEMLexer`, `SSEMParser`, and `SSEMParserBaseVisitor`. Continue with
[building the program]({{ site.baseurl }}/compiler/ast/).

[lexer]: https://github.com/emustudio/emuStudio/blob/develop/plugins/compiler/as-ssem/src/main/antlr/SSEMLexer.g4
[parser]: https://github.com/emustudio/emuStudio/blob/develop/plugins/compiler/as-ssem/src/main/antlr/SSEMParser.g4
