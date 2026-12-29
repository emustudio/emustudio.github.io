---
layout: default
title: Device "simh-pseudo"
nav_order: 15
parent: MITS Altair8800
permalink: /altair8800/simh-pseudo
---

{% include analytics.html category="Altair8800" %}

# Pseudo-device "simh-pseudo"

The `simh-pseudo` plugin lets a program inside the virtual computer use services of the host and of emuStudio. No such
hardware existed. The device comes from the [SIMH][simh]{:target="_blank"} emulator, and CP/M disk images made for
SIMH rely on it. Programs send commands to CPU port `FEh` to:

- read and set the guest clocks, and measure time
- switch memory banks
- attach host files to the paper tape reader and punch
- list host files and read text from a URL
- generate interrupts and change the CPU frequency

The bundled computer **MITS Altair8800 (Z80)** contains the device. To use it in another Altair computer, add it in the
computer editor and make the [connections](#connections-and-configuration).

The device differs from SIMH in these points:

- It implements only the commands listed on this page.
- Commands 19 and 20 do not switch the CPU. Choose the CPU plugin in the computer editor.
- Commands 0, 1, 2, and 15 write their messages to the emuStudio log, which appears on the console by default.

## Original manuals

- [SIMH AltairZ80 emulator documentation and source][simh-source]{:target="_blank"}

## Programming

All communication goes through port `FEh`. This section explains how to call a command, lists the commands, and then
describes them in groups. Every two-byte number is sent and returned with the low byte first.

### How to call a command

1. Write the command number to port `FEh`.
2. Next, if the command has input, write all its bytes to the same port, one `OUT` for each byte. The device runs the
   command after the last one.
3. Finally, if the command has output, read all its bytes from the same port, one `IN` for each byte.

The device is then ready for another command. For example, this code sets the CPU frequency to 2,000 kHz (`07D0h`)
and reads the number of memory banks:

{:.code-example}
```
ld a, 32         ; command 32: set the CPU frequency
out (0xFE), a
ld a, 0xD0       ; input byte 0 (low)
out (0xFE), a
ld a, 0x07       ; input byte 1 (high)
out (0xFE), a

ld a, 18         ; command 18: get the bank count
out (0xFE), a
in a, (0xFE)     ; A = output byte 0
```

An unknown command number is ignored. Reading when there is no output left returns `00h`.

#### Return to a known state

A program that starts after an interrupted one can find the device in the middle of a command. The next bytes then
count as input of the old command, even if they are 14 (reset). To recover:

1. Read port `FEh` once and discard the value. This cancels a command that waits for input.
2. Then write 14 to port `FEh` twice. The first write ends an unfinished URL response, and the second one runs the
   [reset command](#reset-command-14).

The device now accepts a new command. To verify it, send command 6 and check that the first byte is `53h`.

{: .warning}
Some SIMH programs send command 14 many times without reading the port first. If command 8 or 10 waits for its
address, the device takes two of these bytes as the address `0E0Eh` and sets the clock from the data stored there.

### List of commands

|---
Command | Purpose | Input | Output
|-|-|-|-
0       | Log the host time in milliseconds | None | None
1       | Start a timer on the top of the timer stack | None | None
2       | Stop the timer on the top of the stack and log its time | None | None
3       | Rewind the reader tape | None | None
4       | Attach a file to the reader | None (file name in the CP/M command line) | 1 byte: `0` success, `1` failure
5       | Detach the reader file | None | None
6       | Get the device version | None | 8 bytes: `SIMH004` and NUL
7       | Get the ZSDOS clock | None | 6 BCD bytes: YY MM DD HH MM SS
8       | Set the ZSDOS clock | 2 bytes: address of a 6-byte block | None
9       | Get the CP/M 3 clock | None | 5 bytes: 2 bytes for the day number, then BCD HH MM SS
10      | Set the CP/M 3 clock | 2 bytes: address of a 5-byte block | None
11      | Get the selected memory bank | None | 1 byte: bank index
12      | Select a memory bank | 1 byte: bank index | None
13      | Get the common boundary | None | 2 bytes: the first shared address
14      | Reset the command interface | None | None
15      | Log the time of the timer on the top of the stack | None | None
16      | Attach a file to the punch | None (file name in the CP/M command line) | 1 byte: `0` success, `1` failure
17      | Detach the punch file | None | None
18      | Get the number of memory banks | None | 1 byte: bank count
19      | Set the CPU to a Z80 (not supported, logs a warning) | None | None
20      | Set the CPU to an 8080 (not supported, logs a warning) | None | None
21      | Start timer interrupts | None | None
22      | Stop timer interrupts | None | None
23      | Set the timer interval | 2 bytes: milliseconds | None
24      | Set the address called by timer interrupts | 2 bytes: address | None
25      | Reset the stop watch | None | None
26      | Read the stop watch | None | 2 bytes: milliseconds
27      | Sleep for 1 millisecond | None | None
28      | Get the host path separator | None | 1 byte: `/` or `\`
29      | List host files that match a pattern | None (pattern in the CP/M command line) | Names, each ended by NUL, and one more NUL
30      | Read text from a URL | URL ended by NUL | Pairs of availability and data bytes, then `0`
31      | Get the CPU frequency | None | 2 bytes: kHz
32      | Set the CPU frequency | 2 bytes: kHz | None
33      | Generate an interrupt | 2 bytes: unused byte, data byte | None
|---

### Command details

Each group below states the input and output formats and what is specific to emuStudio. Input and output are left out
where a command has none.

#### Host time and version (commands 0, 6-10)

These commands identify the device and work with two independent guest clocks, one for ZSDOS and one for CP/M 3.

- **Command 0** logs the host time as `SIMH: Current time in milliseconds = ` and the milliseconds since
  1 January 1970.
- **Command 6** returns the version.
    - Output: `53h 49h 4Dh 48h 30h 30h 34h 00h`, which is `SIMH004` followed by NUL.
- **Command 7** reads the ZSDOS clock.
    - Output: year modulo 100, month, day, hour, minute, and second, all in BCD. The value 23 is `23h`.
- **Command 8** sets the ZSDOS clock.
    - Input: address of a 6-byte block in the format of command 7. Years `00`–`49` mean 2000–2049, and `50`–`99` mean
      1950–1999.
- **Command 9** reads the CP/M 3 clock.
    - Output: a two-byte day number, then hour, minute, and second in BCD. Day 1 is 1 January 1978.
- **Command 10** sets the CP/M 3 clock.
    - Input: address of a 5-byte block in the format of command 9.

The clocks follow the local time of the host. Commands 8 and 10 store only a difference from it, and the host clock does
not change. A device reset returns both guest clocks to the host time.

If a part of the date or time is out of its range, the clock moves to the next or previous unit. For example, 32 January
becomes 1 February, and month 0 is December of the previous year.

{: .warning}
A block that runs past the end of memory stops the emulation with an error. Check the address before you send command 8
or 10.

#### SIMH memory control

Commands 11, 12, 13, and 18 work with the banks of
[byte-mem]({{ site.baseurl }}/altair8800/byte-mem#memory-bank-switching). Banks affect addresses below the common
boundary. Addresses from the boundary up are shared by all banks.

- **Command 11** returns the selected bank.
    - Output: bank index, starting from 0.
- **Command 12** selects a bank.
    - Input: bank index from 0 to the bank count minus 1. The device ignores other values and logs a warning.
- **Command 13** returns the common boundary.
    - Output: the first shared address. The bundled Z80 computer returns `C000h`.
- **Command 18** returns the number of banks.
    - Output: bank count. `1` means that memory has no banks, and `0` means 256 banks. The bundled Z80 computer
      returns 8.

{: .warning}
Run the code that switches banks from shared memory. Otherwise, the next instruction comes from the new bank.

#### Paper tape commands (3-5, 16, 17)

These commands control the [88-ptr-ptp]({{ site.baseurl }}/altair8800/88-ptr-ptp) device connected to `simh-pseudo`.
Programs then transfer the data through the ports of `88-ptr-ptp`.

- **Command 3** rewinds the reader tape to its first byte.
- **Command 4** attaches a host file to the reader.
    - Input: file name in the [CP/M command line](#pass-a-file-name).
    - Output: `0` on success, `1` on failure. After a failure, the previous tape stays attached.
- **Command 5** detaches the reader file.
- **Command 16** attaches a host file to the punch.
    - Input: file name in the [CP/M command line](#pass-a-file-name).
    - Output: `0` on success, `1` on failure.
- **Command 17** detaches the punch file.

The reader and the punch cannot use the same file at once. If no `88-ptr-ptp` is connected, commands 4 and 16 return
`1`, and the other commands do nothing.

{: .warning}
Command 16 creates the file, or deletes the content of an existing one. It does not append.

##### Pass a file name

Commands 4, 16, and 29 take their text from the place where CP/M stores the command line of a program:

|---
| Address | Content
|-|-
| `0080h` | Number of characters from address `0081h`
| `0081h` | A space, which the device skips
| `0082h` and up | File name or pattern, up to 126 characters
|---

The rest of the command line is one name, including any spaces. A relative name starts in the working directory of
emuStudio.

{: .note}
CP/M converts the command line to upper case. On hosts with case-sensitive file names, such as Linux, `IN.TXT` does
not match a file named `in.txt`.

#### Timer stack (commands 1, 2, 15)

The timer stack measures nested intervals of host time and reports them to the person who runs emuStudio. The results
go to the log, and the program does not receive them.

- **Command 1** starts a new timer on the top of the stack. The stack holds 10 timers. Starting another one only logs a
  warning.
- **Command 2** stops the top timer, removes it, and logs its elapsed milliseconds.
- **Command 15** logs the elapsed milliseconds of the top timer, which keeps running.

If the stack is empty, commands 2 and 15 log `SIMH: No timer active`. To measure time inside a program, use the
[stop watch](#stop-watch-commands-25-26).

#### Timer interrupts (commands 21-24)

These commands generate a periodic interrupt that calls a handler in guest memory.

- **Command 21** starts the interrupts.
- **Command 22** stops the interrupts.
- **Command 23** sets the interval.
    - Input: 1–65,535 milliseconds. The default is 100. The value 0 restores the default and logs a warning.
- **Command 24** sets the handler address.
    - Input: address. The default is `FC00h`.

The device sends the CPU a `CALL` instruction with the handler address. To receive the interrupts:

1. Set the stack pointer to writable memory.
2. Write the handler. It must preserve the registers it uses, and end with `EI` and `RET`, because the CPU disables
   interrupts when it accepts one.
3. Send commands 23 and 24 if the default values do not fit.
4. On the Z80, select interrupt mode 0 with `IM 0`. The Z80 also starts in this mode after a reset.
5. Finally, send command 21 and enable interrupts with `EI`.

The CPU now calls the handler once per interval. To verify it, increment a counter in the handler: with the default
interval, it grows by about 10 every second.

emuStudio counts the interval in CPU cycles at the set CPU frequency. If the frequency is unlimited, the device uses
the host time. An interrupt that comes while interrupts are disabled is lost.

{: .note}
In other Z80 interrupt modes, the handler address has no effect. In `IM 1`, the CPU calls `0038h`. In `IM 2`, it uses
`CDh` as the low byte of the vector table address.

#### Stop watch (commands 25, 26)

The stop watch measures one interval of host time and returns it to the program.

- **Command 25** resets the stop watch, which starts counting from zero.
- **Command 26** reads the stop watch, which keeps running.
    - Output: milliseconds since command 25. After 65,535 ms, the value starts from zero again.

Send command 25 first. Without it, command 26 returns a meaningless number. A device reset does not affect the stop
watch.

#### CPU clock frequency (commands 31, 32)

The CPU frequency sets the speed of the emulated processor.

- **Command 31** returns the set frequency.
    - Output: frequency in kHz. The value 0 means unlimited speed.
- **Command 32** sets the frequency.
    - Input: 1–65,535 kHz, or 0 for unlimited speed. For example, 2 MHz is 2,000 kHz, so write `D0h 07h`.

A new frequency applies immediately to the running program, and it stays after a device reset. emuStudio also saves it
as the `frequency_khz` setting of the CPU, except during automation.

#### Host sleep and path separator (commands 27, 28)

These commands help programs that wait in a loop or build host file names.

- **Command 27** pauses the emulation for about 1 ms of host time. It does nothing while timer interrupts run.
- **Command 28** returns the character that separates directories on the host.
    - Output: `/` on Linux and macOS, `\` on Windows.

#### File-name expansion (command 29)

- **Command 29** lists host files that match a pattern.
    - Input: pattern in the [CP/M command line](#pass-a-file-name), for example `*.COM` or `tapes/*.TXT`.
    - Output: file names, each ended by NUL. One more NUL ends the list. If no file matches, the first byte is NUL.

The names keep the directory from the pattern and come in no particular order. Wildcards work only in the last part of
the path. They follow the [glob syntax of Java][java-glob]{:target="_blank"}, which differs from CP/M patterns. For
example, `*` alone matches every name, with or without an extension.

Read the list to its end. If a program stops earlier, the next command 29 continues with the old list. Send command 14
to discard it.

#### URL text (command 30)

- **Command 30** reads text from a URL.
    - Input: URL and a final NUL. The device ignores characters after the first 1,023.
    - Output: pairs of bytes. The first one is `1` if a character follows, and the second one is the character. A
      single `0` ends the text.

To read the text:

1. Write 30, then the characters of the URL, then `00h`. The emulation waits while the host reads the URL. The
   connection and each read time out after 10 seconds.
2. Next, read one byte. If it is `0`, the text ends here.
3. Otherwise, read the character and repeat from step 2.

The program receives at most 1,024 characters. Lines end with LF, also when the source uses CR and LF. The command
suits plain ASCII text. It does not preserve binary data or other characters.

If reading fails, the output is an error message that starts with `Could not read from URL:`. URLs with the `file:`
scheme work as well.

#### Software interrupt (command 33)

- **Command 33** sends one interrupt to the CPU.
    - Input: an unused byte, then the data byte that the CPU receives. For example, `00h FFh` requests `RST 7`, which
      calls address `0038h`.

The CPU handles the data byte in the same way as from a hardware device:

- **8080** and **Z80 in mode 0** accept only the `RST` instructions (`C7h`, `CFh`, … `FFh`). Other values are ignored.
- **Z80 in mode 1** calls `0038h` for any value.
- **Z80 in mode 2** uses the value as the low byte of the vector table address.

Enable interrupts with `EI` before you send the command. Otherwise, the interrupt is lost.

#### Reset command (14)

- **Command 14** clears the current command, all timers on the timer stack, and an unfinished list of files.

A device reset in emuStudio does the same. It also returns the guest clocks to the host time and stops timer interrupts. Neither
of them changes the CPU frequency, the stop watch, the timer interval, the handler address, or the attached files.

## Examples

Two complete programs show how to read results: a status page and a stop watch. Both are written for the `as-z80`
assembler and the bundled **MITS Altair8800 (Z80)** computer. They print to the terminal through `88-sio` (status port
`10h`, data port `11h`).

To run an example:

1. Open **MITS Altair8800 (Z80)** and paste the program into the source code editor.
2. Compile the program and start the emulation.
3. Next, show the window of the `adm3A-terminal` device. It displays the text listed under the program. The emulation
   then stops at the `halt` instruction.

### Example: Status page

This program displays the device version, the current time from the ZSDOS clock, and the CPU frequency.

{:.code-example}
```
; Status Page - reads information from SIMH-pseudo and displays it
; Assembler: as-z80, Computer: Altair8800 (Z80)
;
; SIMH-pseudo commands used:
;   6  - get SIMH version (8 bytes, null-terminated ASCII)
;   7  - get time in ZSDOS format (6 BCD bytes: YY MM DD HH MM SS)
;   31 - get CPU clock frequency (2 bytes, low byte first, kHz)

SIOSTA  equ 0x10            ; 88-SIO status port
SIODAT  equ 0x11            ; 88-SIO data port
SIMH    equ 0xFE            ; SIMH-pseudo device port

        org 0
        ld sp, 0xFF00       ; set up stack

        ; --- Print SIMH Version ---
        ld hl, ver_msg
        call puts
        ld a, 6             ; cmd 6: get SIMH version
        out (SIMH), a
ver_lp: in a, (SIMH)        ; read next version byte
        or a                ; null terminator?
        jr z, ver_end
        call putch
        jr ver_lp
ver_end:
        call crlf

        ; --- Print Current Time (ZSDOS) ---
        ld hl, time_msg
        call puts
        ld a, 7             ; cmd 7: get clock ZSDOS
        out (SIMH), a
        in a, (SIMH)        ; byte 0: year (BCD)
        call putbcd
        ld a, "/"
        call putch
        in a, (SIMH)        ; byte 1: month (BCD)
        call putbcd
        ld a, "/"
        call putch
        in a, (SIMH)        ; byte 2: day (BCD)
        call putbcd
        ld a, " "
        call putch
        in a, (SIMH)        ; byte 3: hour (BCD)
        call putbcd
        ld a, ":"
        call putch
        in a, (SIMH)        ; byte 4: minute (BCD)
        call putbcd
        ld a, ":"
        call putch
        in a, (SIMH)        ; byte 5: second (BCD)
        call putbcd
        call crlf

        ; --- Print CPU Frequency ---
        ld hl, freq_msg
        call puts
        ld a, 31            ; cmd 31: get CPU clock frequency
        out (SIMH), a
        in a, (SIMH)        ; byte 0 (low byte)
        ld l, a
        in a, (SIMH)        ; byte 1 (high byte)
        ld h, a
        call putd16         ; print HL as decimal
        ld hl, khz_msg
        call puts
        call crlf

        halt

; ==== Subroutines ====

; Print character in A to terminal
putch:  push af
putchw: in a, (SIOSTA)
        and 2               ; bit 1 = transmitter ready
        jr z, putchw
        pop af
        out (SIODAT), a
        ret

; Print null-terminated string at HL
puts:   ld a, (hl)
        or a
        ret z
        call putch
        inc hl
        jr puts

; Print CR+LF
crlf:   ld a, 0x0D
        call putch
        ld a, 0x0A
        call putch
        ret

; Print BCD byte in A as two decimal digits
putbcd: push af
        rrca
        rrca
        rrca
        rrca
        and 0x0F
        add a, "0"
        call putch
        pop af
        and 0x0F
        add a, "0"
        call putch
        ret

; Print 16-bit value in HL as decimal, no leading zeros
putd16: ld b, 0             ; leading zero suppression flag
        ld de, 10000
        call pd16d
        ld de, 1000
        call pd16d
        ld de, 100
        call pd16d
        ld de, 10
        call pd16d
        ld a, l             ; ones digit, always printed
        add a, "0"
        call putch
        ret
pd16d:  ld c, 0             ; digit counter
pd16dl: or a                ; clear carry
        sbc hl, de
        jr c, pd16dd
        inc c
        jr pd16dl
pd16dd: add hl, de          ; restore HL (went one too far)
        ld a, c
        or b                ; any non-zero digit printed yet?
        ret z               ; skip leading zero
        ld b, 1             ; mark: we printed a digit
        ld a, c
        add a, "0"
        call putch
        ret

; ==== Data ====

ver_msg:  db "Version: ", 0
time_msg: db "Time:    ", 0
freq_msg: db "CPU:     ", 0
khz_msg:  db " kHz", 0
```

When run, the output might look like:

```
Version: SIMH004
Time:    26/03/21 14:05:33
CPU:     4000 kHz
```

The time is the local time of the host. `4000 kHz` is the default frequency of the bundled computer.

### Example: Stopwatch

This program resets the stop watch, runs a busy loop, and displays the elapsed time in milliseconds.

{:.code-example}
```
; Stopwatch - measures elapsed time of a busy loop
; Assembler: as-z80, Computer: Altair8800 (Z80)
;
; SIMH-pseudo commands used:
;   25 - reset the millisecond stop watch (starts counting)
;   26 - read the millisecond stop watch (2 bytes, low byte first, ms)

SIOSTA  equ 0x10            ; 88-SIO status port
SIODAT  equ 0x11            ; 88-SIO data port
SIMH    equ 0xFE            ; SIMH-pseudo device port

        org 0
        ld sp, 0xFF00       ; set up stack

        ; --- Reset (start) the stop watch ---
        ld hl, start_msg
        call puts

        ld a, 25            ; cmd 25: reset stop watch
        out (SIMH), a

        ; --- Do some work (busy loop, 65536 iterations) ---
        ld bc, 0            ; BC = 65536 (wraps from 0)
delay:  dec bc
        ld a, b
        or c
        jr nz, delay

        ; --- Read the stop watch ---
        ld a, 26            ; cmd 26: read stop watch
        out (SIMH), a
        in a, (SIMH)        ; byte 0 (low byte)
        ld (elapsed), a
        in a, (SIMH)        ; byte 1 (high byte)
        ld (elapsed+1), a

        ; --- Display elapsed time ---
        ld hl, result_msg
        call puts
        ld a, (elapsed+1)   ; load the elapsed time into HL
        ld h, a
        ld a, (elapsed)
        ld l, a
        call putd16         ; print HL as decimal
        ld hl, ms_msg
        call puts
        call crlf

        halt

; ==== Subroutines ====

; Print character in A to terminal
putch:  push af
putchw: in a, (SIOSTA)
        and 2               ; bit 1 = transmitter ready
        jr z, putchw
        pop af
        out (SIODAT), a
        ret

; Print null-terminated string at HL
puts:   ld a, (hl)
        or a
        ret z
        call putch
        inc hl
        jr puts

; Print CR+LF
crlf:   ld a, 0x0D
        call putch
        ld a, 0x0A
        call putch
        ret

; Print 16-bit value in HL as decimal, no leading zeros
putd16: ld b, 0             ; leading zero suppression flag
        ld de, 10000
        call pd16d
        ld de, 1000
        call pd16d
        ld de, 100
        call pd16d
        ld de, 10
        call pd16d
        ld a, l             ; ones digit, always printed
        add a, "0"
        call putch
        ret
pd16d:  ld c, 0             ; digit counter
pd16dl: or a                ; clear carry
        sbc hl, de
        jr c, pd16dd
        inc c
        jr pd16dl
pd16dd: add hl, de          ; restore HL (went one too far)
        ld a, c
        or b                ; any non-zero digit printed yet?
        ret z               ; skip leading zero
        ld b, 1             ; mark: we printed a digit
        ld a, c
        add a, "0"
        call putch
        ret

; ==== Data ====

start_msg:  db "Stopwatch started...", 0x0D, 0x0A, 0
result_msg: db "Elapsed: ", 0
ms_msg:     db " ms", 0
elapsed:    db 0, 0
```

When run, the output might look like:

```
Stopwatch started...
Elapsed: 427 ms
```

One pass of the loop takes 26 cycles, so 65,536 passes take about 426 ms at 4 MHz. The result varies by a few
milliseconds, and it changes with the [CPU frequency](#cpu-clock-frequency-commands-31-32).

## Configuration

<span id="connections-and-configuration"></span>

The device has no window, no settings dialog, and no plugin-specific configuration keys. It always uses CPU port
`FEh`, so no other device can use this port. In the computer editor, connect `simh-pseudo` to:

|---
| Plugin | Connection | Used by
|-|-|-
| `8080-cpu` or `z80-cpu` | Required | Port `FEh`, interrupts, and CPU frequency
| `byte-mem` | Required | Memory banks, clock blocks, and the CP/M command line
| `88-ptr-ptp` | Optional | [Paper tape commands](#paper-tape-commands-3-5-16-17)
|---

[simh]: http://simh.trailing-edge.com/
[simh-source]: https://github.com/simh/simh/tree/master/AltairZ80
[java-glob]: https://docs.oracle.com/javase/8/docs/api/java/nio/file/FileSystem.html#getPathMatcher-java.lang.String-
