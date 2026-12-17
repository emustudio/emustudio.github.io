---
layout: default
title: Device "88-dcdd"
nav_order: 8
parent: MITS Altair8800
permalink: /altair8800/88-dcdd
---
{% include analytics.html category="Altair8800" %}

# Altair Floppy Disk (88-DCDD)

[Altair floppy disk][disk]{:target="_blank"} (88-DCDD) offered the advantage of permanent store including relatively
fast access to data. The speed of data transfer was 250 Kbit/s (The plugin does not emulate this). Data transfer was
serial, byte after byte.

![Altair disk]({{ site.baseurl }}/assets/altair8800/altair-disk.jpg)

(The image was borrowed from [deramp.com][deramp]{:target="_blank"}).

The 88-DCDD hardware contained three parts:

- a [Pertec FD400][pertec]{:target="_blank"} drive for 8-inch hard-sectored diskettes
- two boards connected to S-100 bus
    - the first one performed communication operations between the bus and CPU
    - the second one performed communication with the disk drives

<span id="original-manual"></span>

## Original manuals

- [MITS Altair Floppy Disk Documentation (88-DCDD, PDF)][manual]{:target="_blank"}

<span id="open-and-use-the-device"></span>

## 88-DCDD Window

In **Emulator → Peripheral devices**, select `88-dcdd` and choose **Show device…**:

![88-DCDD runtime window with numbered drive selection, flags, position and mounted image]({{ site.baseurl }}/assets/altair8800/88-dcdd-gui.png){: style="max-width: 604px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Drives A–P**. Select the drive whose state appears below. |
| <span class="circle">2</span> | **Flags**. Inspect the selected drive’s status bits. |
| <span class="circle">3</span> | **Position**. Read the current track, sector, and byte position. |
| <span class="circle">4</span> | **Mounted image**. Read the path of the selected drive’s disk image. |

Choose a drive button to inspect that drive. Green indicates that the guest selected the drive. Red indicates an
unselected drive. The **Port 1** display shows a letter when its corresponding status bit is 0:

- `R` (bit 7) means data is available to read from Port 3.
- `Z` (bit 6) means the head is at track 0.
- `I` (bit 5) is the hardware's interrupt-enabled indicator. The emulator leaves this bit at 1.
- `H` (bit 2) means the head is loaded.
- `M` (bit 1) means head movement is allowed.
- `W` (bit 0) means the drive is ready for write data on Port 3.

**Port 2** displays the current sector number and shows `(SR0)` when the sector-true bit is 0.

## Diskette formats

A diskette was introduced by [IBM in 1971][diskette-history]{:target="_blank"} for being able to load programs into IBM
mainframes. Soon a revolution in personal computers brought diskettes into the world of microcomputers.

![IBM diskette]({{ site.baseurl }}/assets/altair8800/altair-diskette.png)

Image from the [Pertec FD400 manual][pertec]{:target="_blank"}.

Standard Altair 8" diskette had the following parameters:

{:.table-responsive}
{:.table .table-stripped}
| Description | Value |
|--------------------|-------------------------------------------|
| Raw sector capacity | 337,568 bytes (about 330 KiB) |
| Sector payload capacity before filesystem overhead | 315,392 bytes (308 KiB) |
| Recording density | 6331 bits per radian (3268 bits per inch) |
| Tracks | 77 |
| Sectors per track | 32 |
| Sector size | 137 raw bytes, including 128 payload bytes |

(info from [Pertec FD400][pertec]{:target="_blank"} manual, [this blogpost][programming-history]{:target="_blank"} and
[simh][simh-disk]{:target="_blank"} emulator)

## Features of the plugin

The `88-dcdd` plugin emulates basic functionality of the whole disk system for Altair 8800 computer.
It is not only disk controller, but also includes 16 disk drives.

Feature highlights are:

- [x] Up to 16 disk images can be mounted, optionally mounted automatically on startup
- [x] CPU ports can be set manually
- [x] GUI showing disk activity in runtime
- [x] Interrupts are supported

## Programming

Select a mounted drive, step to the desired track, and poll for the sector before transferring data. The emulator
uses the configured sectors per track and sector size to calculate the byte position in the raw image. Keep the
track number within the image. A standard 77-track image has tracks 0–76.

For historical context on disk geometry, see [Sectors, Tracks and Bytes][programming-history]{:target="_blank"}.

### Setting the position

On the original drive, disk rotation determines the current sector. In emuStudio, reads of Port 2 advance the sector
on every other poll while the head is loaded. Poll until the result has bit 0 clear and bits 5–1 contain the desired
sector number. Then use Port 3 to transfer the sector bytes in order. Poll Port 1 for readiness during the transfer.
Reading Port 2 again can move to another sector.

To reach an offset for reading, discard the preceding bytes from Port 3. Each read advances the byte position.
Count bytes during the transfer. Further reads after the last byte start the same sector again. An extra write is
discarded and sets the write-ready bit to 1.

### CPU Ports

The plugin uses the same three I/O ports as the controller. The details below describe the emulator, with hardware
timing and signaling differences called out where they affect guest programs.

|---
|Port | Address | Input | Output
|-|-|-|-
|1 | `0x08`    | Disk and controller status | Select disk
|2 | `0x09`    | Get number of sector | Disk settings
|3 | `0x0A`    | Read data | Write data
|---

Now, detailed description of the ports follow. Bits are ordered in a byte as follows:

    D7 D6 D5 D4 D3 D2 D1 D0

where `D7` is the most significant bit, and `D0` the least significant bit.

### Port 1 (default address: 0x08)

*WRITE*:

Select a drive with a mounted image. Control writes and data transfers target the drive addressed most recently.
To deselect the current drive explicitly before selecting another, write `80h`.

- `D7`         : if the value is 1, disable the drive. If the value is 0, select and enable the drive.
- `D6 D5 D4`   : unused bits
- `D3 D2 D1 D0`: index of the drive to be selected. From 0-15.

*READ*:

Read disk status of the selected drive.

- `D7` is 0 when data is available on Port 3. The emulator clears this bit on head load and sets it on head unload.
  The original hardware sets it after each byte is read while it waits for the next byte.
- `D6` : _Track 0_. Indicates if the head is positioned at track 0 (value=0).
- `D5` is the hardware's active-low interrupt-enabled flag. In the emulator it stays at 1 even when interrupts are enabled.
- `D4 D3` are unused and read as 0.
- `D2` : _Head Status_. Indicates the correctness of the head setting. If the value is 0, reading sector number from
  Port 2 will be valid.
- `D1` is 0 when head movement is allowed. The emulator clears it when a mounted drive is selected.
- `D0` is 0 when the device is ready for write data on Port 3.

With no drive selected, Port 1 returns `E7h`.

### Port 2 (default address: 0x09)

*WRITE*:

Control the disk head, and other settings if a disk drive is selected.

- `D7` starts a write to the current sector at byte offset 0 and clears Port 1 bit `D0`. The emulator writes raw
  bytes up to the configured sector size and accepts them without hardware timing or sync-bit checks. On the original
  controller, software sets bit 7 of the first byte as the sync bit and sends a zero after the sector bytes.
- `D6` : _Head Current Switch_. On real disks the bit should be set to 1 when a program is writing data to tracks from
  43-76. The plugin ignores this bit.
- `D5` disables interrupts for the addressed drive.
- `D4` enables interrupts for the addressed drive. With **Interrupts supported** enabled and a CPU that supports
  interrupts, the emulator sends the configured `RST` opcode on the Port 2 poll that advances the sector.
- `D3` : _Head unload_. Removes head from the disk surface. Reading sector number will now become invalid. In addition,
  value of bit `D7` from Port 1 (_New read data available_) become 1 (no new data).
- `D2` loads the head. Sector polling becomes active and Port 1 bit `D7` clears, indicating that data can be read.
- `D1` : _Step Out_. Move the disk head back by 1 track (the track number is decremented). It is required to check
  bit `D1` of Port 1 (_Move head_) to have value 0.
- `D0` : _Step In_. Move the disk head ahead by 1 track (the track number is incremented). It is required to check
  bit `D1` of Port 1 (_Move head_) to have value 0.

*READ*:

With a drive selected and its head loaded, Port 2 reports the sector and the sector-true signal. It returns `FFh`
with the head unloaded and `C1h` when no drive is addressed.

- `D7 D6` : Unused bits; they are always 1.
- `D5 D4 D3 D2 D1`: Number of the sector, counted from 0.
- `D0` is _Sector True_, an active-low pulse that lasts about 30 microseconds on the original controller. In the
  emulator it alternates on successive polls. The poll that advances the sector reports 1, and the next reports 0
  for that same sector.

### Port 3 (default address: 0x0A)

*WRITE*:

Write `80h` to Port 2 to start a write sequence. Then send the sector bytes to Port 3 while Port 1 bit `D0` is 0.

*READ*:

Load the head with Port 2 bit `D2`, find the sector, and read its bytes from Port 3 while Port 1 bit `D7` is 0.

### Program example

Mount a disposable, writable 8-inch image in drive **A** with the default ports and geometry. Assemble and run this
program from `0000h` on the Altair 8800. Make sure the stack below `FF00h` and the result address `0200h` are writable.

The program writes `41h` (ASCII `A`) at track 1, sector 18, byte offset 20 and reads it back into memory at `0200h`.
After it halts, check that `0200h` contains `41h`. The example relies on the emulator's shared read and write byte
position to update one byte. Use a scratch image because the raw write can damage filesystem data or its checksum.

{:.code-example}

```
disk0  equ 0    ; disk number
track  equ 1    ; track number
sector equ 18   ; sector number
offset equ 20   ; offset within the sector
data   equ 41h  ; ASCII 'A'

lxi sp, 0FF00h  ; initialize stack in writable RAM

mvi a, disk0    ; select disk
out 08h

call ltrack     ; set track number

call lsector    ; set sector number
call we         ; set 'write enable' sequence after sector selection
call loffset    ; set sector offset
call write      ; write data

call lsector    ; set sector number (for clearing the offset)
call loffset    ; set sector offset
call read       ; read data

lxi h, readdata ; load address for reading the data
mov m, a        ; move the data there

hlt             ; end

ltrack0:        ; the procedure will set track number to 0
in 08h          ; read disk status
ani 1000000b    ; track 0 ?
rz              ; yes, return
mvi a, 1000b    ; head unload
out 09h
call movetrk    ; wait until the disk head can be moved
mvi a, 10b      ; step out, decrement track number
out 09h
jmp ltrack0

ltrack:         ; procedure sets a track number
call ltrack0    ; at first, set track number to 0
mvi b, track+1  ; b = track + 1
stepin:         ; stepin: {
dcr b           ;   b--;
rz              ;   if (b == 0) return;
call movetrk    ;   wait until the disk head can be moved
mvi a, 1        ;   step in, increment track number
out 09h
jmp stepin      ;   goto stepin;
                ; }

movetrk:        ; procedure waits until the disk head can be moved
in 08h          ; read disk status
ani 10b         ; can the disk head be moved?
jnz movetrk     ; nope, try again...
ret             ; yes, return

lsector:        ; procedure sets a sector number
mvi a, 100b     ; head load
out 09h
waits:
in 09h          ; read sector number
ani 3Fh         ; clear unused bits
rrc
cpi sector      ; is the number what is requested?
jnz waits       ; nope, try again
ret             ; yes, return

loffset:        ; procedure sets a sector offset
mvi b, offset+1 ; b = offset + 1
stepoff:        ; stepoff: {
dcr b           ;   b--;
rz              ;   if (b == 0) return;
call read       ;   read data; the offset is incremented
jmp stepoff     ;   goto stepoff;
                ; }

read:           ; procedure reads data from the disk
in 08h          ; read disk status
ani 100b        ; check if the disk head is loaded on the disk surface
rnz             ; if not, return
waitr:
in 08h          ; read disk status
ani 10000000b   ; New read data available ?
jnz waitr       ; nope, try again...
in 0Ah          ; yes, read data
ret             ; return

we:             ; procedure enables 'write enable' sequence
mvi a, 10000000b ; write enable
out 09h
ret

write:          ; procedure writes data to the disk
in 08h          ; read disk status
ani 100b        ; check if the disk head is loaded on the disk surface
rnz             ; if not, return
waitw:
in 08h          ; read disk status
ani 1           ; enter new write data ?
jnz waitw       ; nope, try again...
mvi a, data     ; yes, write data
out 0Ah
ret

org 200h
readdata: db 0
```

## CP/M support {#experimental-cpm-support}

The bundled `88-dcdd` command-line tool can list, extract, copy, and remove files on CP/M disk images. It also
creates blank CP/M data disks. **Create CP/M Image** and the command-line tool both read the standalone
`config/88-dcdd/cpm-formats.toml` file from the emuStudio installation.

Run the installed `bin/88-dcdd` launcher from any working directory. On Windows, use `bin\88-dcdd.bat`.
To use a different catalog with the command-line tool, pass `-F FILE` or `--format-file FILE`.

Run `bin/88-dcdd -l` to list profile IDs. Choose a profile for the specific image, since disks running the same
version of CP/M can use different layouts. A directory can look valid with the wrong profile.

| Image | Profile |
|:--|:--|
| `altcpm.dsk` | `cpm2-simh` |
| Schorn's `cpm2.dsk`, `cpm3.dsk`, and most Schorn application disks | `cpm3-simh` |
| Schorn's CP/M 1.4 system disk `cpm1.dsk` | `cpm1-simh` |
| DeRamp's 8-inch CP/M 3 system images | `cpm3-altair8-deramp` |
| DeRamp's 5.25-inch CP/M 2.2 minidisk `CPM56K-1.DSK` | `cpm2-altair-minidisk-deramp` |

### Moving host files into CP/M {#example-files-readingwriting}

Stop emulation and unmount the image before editing it on the host. Work on a writable copy. The tool opens
existing images for reading and writing, including when you list or extract files.

For a working copy of `altcpm.dsk`, the following commands list the directory, display a text file, copy a host
file in, and copy it back out. The `cpm://` prefix identifies the end of a copy that is inside the image. Use
CP/M filenames of up to eight characters with an optional three-character extension; the tool rejects longer
names. Files are read from any user area. If the same name exists in more than one user area, `cat` and copying
out fail, because each of those is a different file.

```sh
bin/88-dcdd -f cpm2-simh -i altcpm-work.dsk cpmfs ls
bin/88-dcdd -f cpm2-simh -i altcpm-work.dsk cpmfs cat CBIOS.ASM
bin/88-dcdd -f cpm2-simh -i altcpm-work.dsk cpmfs copy ./HELLO.TXT cpm://HELLO.TXT
bin/88-dcdd -f cpm2-simh -i altcpm-work.dsk cpmfs copy cpm://HELLO.TXT ./HELLO-exported.TXT
```

Copy supports files spanning multiple directory extents. It checks free allocation blocks and directory entries
before writing. A failed copy returns a nonzero exit status. Add `--help` after `cpmfs` to see the other file
commands. `cpm` is an alias for `cpmfs`.

For a working copy of the `cpm2.dsk` image from Peter Schorn, use `cpm3-simh` to import a BASIC program.

```sh
bin/88-dcdd -f cpm3-simh -i /path/to/cpm2-work.dsk cpmfs ls
bin/88-dcdd -f cpm3-simh -i /path/to/cpm2-work.dsk cpmfs copy /path/to/HELLO.BAS cpm://HELLO.BAS
```

You can also use [`cpmtools`](https://www.moria.de/~michael/cpmtools/) with a matching disk definition or use [R]({{ site.baseurl }}/altair8800/software#run-simh-read) and [W]({{ site.baseurl }}/altair8800/software#run-simh-write) from CP/M.

To prepare a separate data disk in emuStudio, [create a blank CP/M image](#create-cpm-image) in **Drive settings**.

### Save a compiled program to a CP/M disk {#save-to-cpm-disk}

**Load to 88-DCDD** in the source editor saves an assembled program as a CP/M `.COM` file in user area 0 of a
mounted image. emuStudio enables the button when both conditions hold:

- The program is one continuous block that starts at `0100h`. Begin the source with `org 0100h`.
- A drive holds a writable image with a **CP/M format** selected in **Drive settings**.

1. Compile the program. The status reads **Compiled**.
2. Click **Load to 88-DCDD**. The **Save to CP/M disk** dialog opens.
3. Choose the **Drive**, then check the **Filename**. emuStudio suggests the source name, shortened to eight
   characters, with the `.COM` extension.
4. Click **Save**. The status beside **Compiler output** changes to **Loaded to 88-DCDD**.

Saving to the disk leaves the CPU and memory unchanged.

### Create a blank data disk

Choose the profile your guest expects and give the formatter a new filename:

```sh
bin/88-dcdd -f cpm2-simh -i blank.dsk cpmfs format
```

This profile creates an empty 70-track CP/M data image without boot files or system software. The tool refuses
to overwrite an existing file. Mount the new image in a spare drive and boot from your system disk in drive A.

### Disk formats

Each format describes how the tool maps CP/M records to raw sectors. This is the packaged profile for
`altcpm.dsk`:

```
# Altair 8" floppy disks for SIMH CP/M 2.2
#
# altcpm.dsk    https://simh.trailing-edge.com/kits/ceoaltair.zip
[[format]]
id = 'cpm2-simh'
sectorSize = 137
sectorSkew = 17
sectorOps = 'altair-floppy-mits'
bcInterpretsAsUnused = false
dateFormat = 'NOT_USED'

[format.dpb]
driveSpt = 32
spt = 32
bsh = 3
# or blm = 7
dsm = 254
drm = 255
al0 = 0xFF
al1 = 0
ofs = 6
```

The diskette format contains two sections: `[[format]]`, which is the main (root) section, and `[format.dpb]` which
is a subsection with disk-parameters-block (DPB).

The main section supports the following parameters:

|---
|Name | Default value | Valid values | Description
|-|-|-|-
|`id`        | | any string without spaces | Disk format ID
|`sectorSize`        | | > 0 | Raw sector size in bytes
|`sectorSkew`        | 1 | optional; > 0 | Sector interleave factor, not a byte offset. Omit when supplying a nonempty `sectorSkewTable`.
|`sectorSkewTable`   | | optional, one entry per logical sector | Translates each of the `spt` logical sectors to a number from 0 to `driveSpt - 1`. The sector layout may apply further track-specific skew. Supplying both a nonempty table and `sectorSkew` is an error.
|`sectorOps`         | `dummy` | `altair-floppy-mits`, `altair-floppy-deramp`, `altair-minidisk-deramp`, `dummy` | Sector operations - how to extract data from raw sector when reading, or how to encode data to raw sector when writing. Any other value is an error. See below for more information.
|`bcInterpretsAsUnused`| false | true/false | `BC` is a value in a CP/M file record saying number of used bytes in the last data record for the file (`false`) or number of unused bytes in the record (`true`).
|`dateFormat`        | `NOT_USED` | `NOT_USED`, `NATIVE`, `NATIVE2`, `DATE_STAMPER` | What type of date format this CP/M filesystem uses. See a description below.
|---

In `[format.dpb]`, `driveSpt` is the number of raw sectors per track, `spt` is the number of logical CP/M
records per track, and `ofs` is the number of reserved tracks. The optional `exm` sets the CP/M extent mask.
The default derives from `bsh` and `dsm`.
The mask must be zero or a contiguous run of low bits within the derived maximum. A directory entry covers
`(exm + 1) × 16 KiB`. For example, `cpm3-altair8-deramp` sets `exm = 0`, so each directory entry covers up to
16 KiB using eight 2 KiB blocks.

### Sector operations (`sectorOps`)

In CP/M, data records are usually prefixed and/or appended with additional data like checksum in order to obtain full
sector. A CP/M data record has 128 bytes (this is fixed for all CP/M versions). But standard Altair 8" diskette had
capacity
of 137 bytes, thus still having available space of 9 bytes.

Sector layouts place the 128-byte payload at different offsets. The tool extracts it from the offset defined by
the profile. The Altair layouts generate headers and checksums when writing and extract the payload without
validating the checksum when reading.

This section will describe sector operations supported in 88-dcdd CP/M tool. There are more possibilities of sector
arrangement, but currently only the following are supported.

**Dummy**

Value: `dummy`

Record is not manipulated at all. Sector size is respected, so the 128-byte record is placed in the beginning
of the sector, padding the rest of available sector space with 0.

**Altair Floppy: MITS**

Value: `altair-floppy-mits`

This layout is used by the [SIMH Altair][altair-schorn]{:target="_blank"} profiles and requires 137-byte raw
sectors. Byte offsets start at zero.

|---
|Byte | Description
|-|-
|0| Track number + 0x80
|1| Header sector number `(logical sector × 17) mod 32`. The configured translation determines the slot in the image.
|2| 0
|3 - 130| Data (128 bytes)
|131| 0xFF ("stop byte")
|132| Data checksum (sum of bytes 3-130)
|133| 0
|134| 0
|135| 0
|136| 0
|---

**Altair Floppy: DeRamp**

Value: `altair-floppy-deramp`

Use the packaged `cpm3-altair8-deramp` profile for DeRamp's 8-inch CP/M 3 images. Its BIOS translation table maps
logical sectors to translated sectors. On tracks 0–5, including the directory, the translated sector is the slot
in the image. On tracks 6–76, the slot is `(translated sector × 17) mod 32`. Byte 1 on those tracks stores the
translated sector before that multiplication.

**Altair Minidisk: DeRamp**

Value: `altair-minidisk-deramp`

Use `cpm2-altair-minidisk-deramp` for DeRamp's 5.25-inch CP/M 2.2 images, such as `CPM56K-1.DSK`. The profile uses
35 tracks, 16 sectors per track, and a sector interleave of 2. Byte 1 on data tracks stores the physical sector
number after interleave.

Both DeRamp layouts use 137-byte sectors. Byte 0 stores the track number with bit 7 set. The checksum is the low
byte of the sum of the 128 payload bytes. Byte offsets start at zero.

| Layout | Tracks | Bytes 1–2 | Payload | Stop byte `FFh` | Checksum |
|:--|:--|:--|:--|--:|--:|
| 8-inch system | 0–5 | `00h 01h` | 3–130 | 131 | 132 |
| 8-inch data | 6–76 | Translated sector, `00h` | 7–134 | 135 | 4 |
| Minidisk system | 0–3 | `00h 01h` | 3–130 | 131 | 132 |
| Minidisk data | 4–34 | Physical sector, `00h` | 7–134 | 135 | 4 |

### Date formats (`dateFormat`)

Date formats are partially described in various manuals: [CP/M tools manual][cpm-tools]{:target="_blank"},
[BDOS replacements for CP/M 2 and 3][bdos-replacements]{:target="_blank"}, 
[CP/M 2.2 file format][cpm-2.2]{:target="_blank"},
[CP/M 3.1 file format][cpm-3.1]{:target="_blank"} and [CP/M 4.1 file format][cpm-4.1]{:target="_blank"}.

**Native 1**

Value: `NATIVE`

This layout stores a creation date and separate modification and access timestamps. Each fourth directory entry
holds timestamps for the preceding three entries:

    21 00 C1 C1 M1 M1 M1 M1 A1 A1 A1 A1 C2 C2 M2 M2
    M2 M2 A2 A2 A2 A2 C3 C3 M3 M3 M3 M3 A3 A3 A3 A3

- `C1` = File 1 Create date
- `M1` = File 1 Modify date/time
- `A1` = File 1 Access date/time
- `C2` = File 2 Create date
- `M2` = File 2 Modify date/time
- `A2` = File 2 Access date/time
- `C3` = File 3 Create date
- `M3` = File 3 Modify date/time
- `A3` = File 3 Access date/time

**Native 2**

Value: `NATIVE2`

P2DOS and CP/M Plus use this layout. Each fourth directory entry holds timestamps for the preceding three entries:

    21 C1 C1 C1 C1 M1 M1 M1 M1 00 00 C2 C2 C2 C2 M2
    M2 M2 M2 00 00 C3 C3 C3 C3 M3 M3 M3 M3 00 00 00

- `C1` = File 1 Create date/time
- `M1` = File 1 Modify date/time
- `C2` = File 2 Create date/time
- `M2` = File 2 Modify date/time
- `C3` = File 3 Create date/time
- `M3` = File 3 Modify date/time

Each timestamp has three fields:

- 2 bytes (little-endian) days starting with 1 at 01-01-1978
- 1 byte hour in BCD format
- 1 byte minute in BCD format

The tool shows day 0 as no timestamp. A timestamp whose hour or minute is not a valid BCD time is shown as
`invalid` and is written back unchanged.

CP/M Plus can use the first timestamp for access time. The tool always reads and writes that field as creation
time.

**Date stamper**

Value: `DATE_STAMPER`

File date/times are saved in a special file called `!!!TIME&.DAT` in the CP/M filesystem. The file during CP/M runtime
is managed by the special software called DateStamper, which must be installed to BDOS manually (
described [here][cpm-tools2]{:target="_blank"},
[here][cpm-filesystem]{:target="_blank"} and [here][zsdos-pdf]{:target="_blank"}).

The tool skips the first entry of each directory sector when allocating entries under `DATE_STAMPER`. It does
not read or update timestamps in `!!!TIME&.DAT`.

## Configuration

### Mounting disk images

1. Make a writable copy of the disk image. The plugin opens the image for reading and writing.
2. Select `88-dcdd` in the device list, choose **Show settings…**, and open **Drive settings**.
3. Select drive **A** for a boot disk. Browse to the image and set **32 sectors per track** and **137 bytes per sector**
   for a standard 8-inch image.
4. Choose **Mount**, then **Save**. Follow the [Altair software guide]({{ site.baseurl }}/altair8800/software) for
   the boot procedure for your system.

Use the [88-MDS]({{ site.baseurl }}/altair8800/88-mds) for 5.25-inch Altair minidisks. The two controllers
share the default ports `08h`–`0Ah`.

![88-DCDD Drive settings with Create CP/M Image between Browse and Unmount]({{ site.baseurl }}/assets/altair8800/88-dcdd-settings-drive-settings.png?capture=3){: style="max-width: 641px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Drive selector**. Choose which of the sixteen drives to configure. |
| <span class="circle">2</span> | **Image**. Enter the selected drive’s disk-image path. |
| <span class="circle">3</span> | **Browse**. Choose a disk image. |
| <span class="circle">4</span> | **Create CP/M Image**. Create a blank CP/M disk image. |
| <span class="circle">5</span> | **Mount / Unmount**. Insert or eject the selected drive's image. |
| <span class="circle">6</span> | **Unmount all**. Unmount every drive. |
| <span class="circle">7</span> | **Sectors per track**. Set the image’s track geometry. |
| <span class="circle">8</span> | **Sector size**. Set the number of bytes in each sector. |
| <span class="circle">9</span> | **Set default**. Restore the standard geometry. |
| <span class="circle">10</span> | **Save**. Apply and save the drive settings. |

### Create a blank CP/M image {#create-cpm-image}

1. In **Drive settings**, select the drive and set its geometry. A standard 8-inch image uses 32 sectors per track
   and 137 bytes per sector.
2. Choose **Create CP/M Image**. The list shows formats that match the drive geometry. Choose the format your
   CP/M system expects, then select a new filename. emuStudio refuses to overwrite an existing file.
3. If the drive is empty, the new path appears in **Image**. Choose **Mount**, then **Save**, to use the disk.
   If a disk is already mounted, it stays in the drive. Use **Browse** on an empty drive to select the new image.

The new image is a data disk. Boot CP/M from a separate system disk.

<span id="cpu-ports-settings"></span>

### CPU port settings

A control board of Altair disk communicates with CPU through its ports. There are three ports overall, each for
different function. By default, the port mapping to CPU port numbers is as follows:

- Port 1: `0x08` - in: disk status information, out: select disk
- Port 2: `0x09` - in: get number of sector, out: disk settings
- Port 3: `0x0A` - in: read data, out: write data

Open **Connection with CPU** in the settings window to change the port mapping. Choose distinct addresses that are
free on the CPU and match the guest software. After changing the interrupt vector, close and reopen the virtual computer
so the device uses the new vector.

![88-DCDD CPU connection settings with numbered CPU ports, interrupt support, vector, default mapping and Save]({{ site.baseurl }}/assets/altair8800/88-dcdd-settings-connection-with-cpu.png){: style="max-width: 643px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Port 1**. Set the drive-selection and status port. |
| <span class="circle">2</span> | **Port 2**. Set the control port. |
| <span class="circle">3</span> | **Port 3**. Set the data port. |
| <span class="circle">4</span> | **Interrupts supported**. Allow the device to send interrupts when the guest enables them. |
| <span class="circle">5</span> | **Interrupt vector**. Choose the RST vector sent to the CPU. |
| <span class="circle">6</span> | **Set default**. Restore the standard port mapping and interrupt vector. |
| <span class="circle">7</span> | **Save**. Apply and save the CPU connection settings. |

<span id="configuration-file"></span>

The following table shows the plugin settings:

|---
|Name | Default value | Valid values | Description
|-|-|-|-
|`port1CPU`        | 0x08 | 0–255 | Number of Port 1
|`port2CPU`        | 0x09 | 0–255 | Number of Port 2
|`port3CPU`        | 0x0A | 0–255 | Number of Port 3
|`sectorsPerTrack0` ... `sectorsPerTrack15` | 32 | 1–32 | Raw sectors per track on drive A (0) through P (15)
|`sectorSize0` ... `sectorSize15`           | 137 | > 0 | Size of one sector in bytes on disk A (0) up to P (15)
|`image0` ... `image15`                     | N/A | Path to a writable image | Image mounted at startup on drive A (0) through P (15). Remove the path to leave the drive empty.
|`imageMounted0` ... `imageMounted15`       | false | true/false | Mount state saved by the GUI. Startup uses the image path on its own.
|`interruptVector`                          | 7 | 0 to 7 | Interrupt vector to be used when an interrupt is signalled to CPU
|`interruptsSupported`                      | true | true/false | Whether interrupts are supported (independent on Port 2 runtime settings)
|---

[manual]: https://deramp.com/downloads/altair/hardware/8_inch_floppy/Altair%20Floppy%20(88-DCDD)%20Manual.pdf
[pertec]: http://cini.classiccmp.org/pdf/iCOM/FD400-5x0-5x1_Mar77.pdf
[simh]: http://simh.trailing-edge.com/
[altair-schorn]: https://schorn.ch/altair_3.php
[deramp]: https://deramp.com/altair.html
[disk]: http://vtda.org/docs/computing/MITS/MITS_AltairFloppyDisk88-DCDD_Specs.pdf
[ibm-diskette]: https://en.wikipedia.org/wiki/List_of_floppy_disk_formats#IBM_8-inch_formats
[diskette-history]: https://en.wikipedia.org/wiki/History_of_the_floppy_disk
[simh-disk]: https://github.com/open-simh/simh/blob/master/AltairZ80/altairz80_dsk.c
[programming-history]: https://sectordisk.pw/?doc/sectorstracksbytes
[bdos-replacements]: https://www.seasip.info/Cpm/dosses.html
[cpm-tools]: https://linux.die.net/man/5/cpm
[cpm-tools2]: https://manpages.debian.org/testing/cpmtools/cpm.5.en.html
[cpm-2.2]: https://www.seasip.info/Cpm/format22.html
[cpm-3.1]: https://www.seasip.info/Cpm/format31.html
[cpm-4.1]: https://www.seasip.info/Cpm/format41.html
[zsdos]: https://github.com/wwarthen/RomWBW/tree/master/Source/ZSDOS
[cpm-filesystem]: https://deramp.com/downloads/digital_research/Manuals/CPM%20File%20System.pdf
[zsdos-pdf]: https://github.com/wwarthen/RomWBW/blob/master/Source/ZSDOS/zsdos.pdf
