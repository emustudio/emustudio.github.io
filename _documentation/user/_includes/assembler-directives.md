### Storage with `DS`

`DS count[, value ...]` emits a block of bytes. `DEFS` and `BLOCK` are aliases.
Without fill values, the block contains zeros. Supply numbers or quoted strings to start
the block with specific bytes. The assembler repeats the final byte to fill the rest of the block.
Add `z` after a string to append a zero byte or `c` to set the high bit of its last character.

```asm
DS 5, "AB"       ; 41 42 42 42 42
DS 5, "AB", -1   ; 41 42 FF FF FF
```

You can supply up to 256 fill bytes. Numeric values outside `-256` through `255` produce a
warning and keep their low byte. If the fill bytes exceed the block size, the assembler warns
and keeps only the bytes that fit. The block must fit in the 16-bit address space.
A negative count moves the assembly and load addresses backward, emits no bytes, and produces a warning.

### Alignment with `ALIGN`

`ALIGN [boundary[, fill]]` advances the assembly address to the next multiple of the
boundary. The boundary defaults to 4 and must be a power of two from 1 through 32768.
The assembler emits padding at the load address. The fill byte defaults to 0 and can range
from 0 to 255. An already aligned address needs no padding.

```asm
ORG 23
ALIGN 8, 55h     ; writes 55h at address 23
DB 7             ; writes 07h at address 24
```

### Binary files with `INCBIN`

`INCBIN filename[, offset[, length]]` emits bytes from a file at the current load address.
`BINARY` and `INSERT` are aliases. Use a bare filename, single or double quotes, or angle
brackets. Quote filenames that contain spaces or commas. Join filename parts with `..`.

The offset starts at 0 by default. A negative offset counts backward from the end of the
file. Omit the length to read through the end. A negative length sets the end of the slice
relative to the end of the file. For example, `-1` leaves out the final byte. Use two commas
before the length to omit the offset.

If `payload.bin` contains `10 20 30 40` in hexadecimal, these directives emit the indicated bytes.

```asm
INCBIN payload.bin,1,2      ; 20 30
INCBIN "payload.bin",-2,-1  ; 30
INCBIN "payload.bin",,1     ; 10
```

Bare and quoted relative paths start in the directory of the source file that contains the
directive. Inside a macro, they start in the directory of the macro call. If the file is
absent there, the assembler searches the include paths. Angle brackets search the include
paths first and then the source directory. See [command line](#command-line) for search order.

### Assembly checks with `ASSERT`

`ASSERT expression[, message]` stops assembly if the expression evaluates to zero.
An assertion can refer to symbols defined later. Add a message after the comma to explain
what failed.

```asm
table: DB 10, 20, 30
ASSERT $ - table == 3, expected three table bytes
```

### Repeated blocks with `DUP` and `REPT`

Start a block with `DUP count[, counter]` or `REPT count[, counter]` and close it with
`EDUP` or `ENDR`. The count must resolve to a nonnegative integer. Declare a symbol used
as the count before the block. The symbol's value can depend on a later definition.

A named counter starts at 0 and increases by 1 each iteration. You can assign to it inside
the block. The next iteration resets it to that iteration's index. Its final value stays
available after the block.

```asm
REPT 3, item
    DB item
ENDR
DB item          ; the four bytes are 00 01 02 02
```

A zero count skips the body. Repeat blocks can nest and can use directives such as `ORG`
and `INCLUDE`, as well as calls to existing macros. Each label or `EQU` symbol still needs
a unique name across the assembled program. The assembler allows up to 100,000 iterations
per assembly pass across all repeat blocks. Nested iterations and iterations that emit no
bytes count toward the limit.
