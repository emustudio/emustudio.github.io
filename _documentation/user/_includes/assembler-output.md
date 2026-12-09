## Output files

In the source editor, choose an extension beside **Save & Compile source file**, then compile. Hover over the format selector for a description. The assembler defaults to `hex` and writes the file beside the source. When running the standalone assembler, choose the extension with `--output`, for example `--output program.bin`. Automation also accepts `--format` for one run. See [Automation]({{ site.baseurl }}/application/automation#program-source).

| Extension | Whole-program output |
|---|---|
| `hex` | Intel HEX with physical load addresses. |
| `bin` | Raw bytes from the lowest to highest emitted address, with zeros in the gaps. |
| `tap` | Spectrum CODE tape with the start address and length in its header. |
| `tzx` | Spectrum CODE tape with standard or custom timings. |
| `rsx` | Page-relocatable file for CP/M Plus `GENCOM`. The standalone assembler also accepts `.prl` on an explicit output path. |

TAP and TZX require consecutive emitted bytes. Use `DS` to fill gaps or use `SAVE TAP` to put separate ranges on one tape. To set the name in the tape header, choose **Project → Compiler settings…** and enter **Tape name**. A blank name uses the output filename without its extension. The header holds up to 10 printable ASCII characters.

TZX uses Spectrum ROM speed by default. In **Compiler settings…**, select **Use custom data timings** to change the data block's pulse lengths and pilot count. The header stays at standard speed. Set **Pure tone pulse count** above zero to add a tone before the data block. Pulse lengths are in T-states and pauses are in milliseconds. Use a matching loader for custom timings.

For `rsx`, start the image at `0100h`, keep it contiguous, and use matching assembly and load addresses. Include the RSX prefix in the source. The assembler marks relocatable address bytes, including `DW label + constant` and `DB label >> 8`. Fixed addresses such as `CALL 5` and relative branches within the image stay fixed.

### Save part of a program

Add `SAVE` directives to make extra files during compilation. Relative filenames are resolved beside the entry source file. Each `start` refers to a physical load address. You can use labels declared later in the source or supply a numeric load address when `DISP` gives a label a different assembly address.

Save this example as `ranges.asm` and compile it to create `data.bin` and `data.tap`.

```asm
    SAVE BIN "data.bin", data_start, data_end - data_start
    SAVE TAP "data.tap", EMPTY
    SAVE TAP "data.tap", CODE, "DATA", data_start, data_end - data_start

    ORG 8000h
data_start:
    DB 1, 2, 3
data_end:
```

`SAVE BIN "file", start[, length]` replaces the file and fills gaps with zeros. Omit `length` to save through the highest emitted address. A `SAVE TAP` range requires an emitted byte at every requested address.

`SAVE TAP "file", EMPTY` creates or clears a tape. Each following block command appends to it in source order. Put `EMPTY` before the first block to rebuild the same tape each time. Omit it to append to an existing tape. Give the whole-program output a different filename from any `SAVE` destination.

| Arguments after the TAP filename | Block |
|---|---|
| `BASIC, "name", start, length[, autorun[, lengthWithoutVariables]]` | BASIC program. By default, BASIC uses the full length and waits for you to start the program. Use `8000h` for `autorun` to set the length without variables and keep that behavior. |
| `CODE, "name", start, length[, loadAddress[, headerParameter]]` | Machine code or data. The load address defaults to `start`, and the third header parameter defaults to `8000h`. |
| `NUMBERS, "name", start, length[, letter]` | Numeric array. Give the variable letter in quotes, such as `'B'`. The default is `A`. |
| `CHARS, "name", start, length[, letter]` | Character array. The variable letter defaults to `A`. |
| `HEADLESS, start, length[, flag]` | Data block without a header. The flag defaults to `FFh`. |
