---
layout: default
title: Automation
nav_order: 2
parent: MITS Altair8800
permalink: /altair8800/automation
---

{% include analytics.html category="Altair8800" %}

# Automation for MITS Altair8800

Automate the Altair to compile and run a program from the launcher. Choose interactive mode for a terminal window or headless mode to supply input and collect output through files.

In case of the non-interactive mode (`--no-gui` flag set in the command line), the input and output of the terminal
ADM-3A will be redirected to files, instead of terminal GUI. The input/output file names are configurable, please refer
to [ADM-3A terminal documentation]({{ site.baseurl }}/altair8800/adm3a-terminal#configuration-file).

![Headless emuStudio run for MITS Altair8800]({{ site.baseurl }}/assets/altair8800/headless-automation.png)

## Example

In this example we will run a non-interactive automatic emulation. Input for the terminal will be stored in a default
file name `adm3A-terminal.in`. The content of the file must be prepared in the advance, e.g.:

{:.code-example}
```
Hello, world!

```

{: .note}
> Do not forget to keep the last EOL character!

The following command will start the virtual computer and run "reverse text" program on it:

    ./emuStudio -cf config/MITSAltair8800.toml --input-file examples/altair8800/8080/reverse.asm auto --no-gui

- emuStudio opens the MITS Altair8800 virtual computer from the computer config file `config/MITSAltair8800.toml`
- input file for compiler is one of the examples
- (`auto`) automatic emulation will be executed
- (`--no-gui`) non-interactive mode will be set

After the program finishes, emuStudio is closed. The program output will be in the file `adm3A-terminal.out`:

{:.code-example}
```
Reversed text ...

Enter text: Hello, world!

!dlrow ,olleH
```

The console reports emulation progress. Logging prefixes and plugin details depend on the logging configuration:

{:.code-example}
```
[INFO] [88-SIO, device=LSI ADM-3A terminal] Device was attached
[INFO] Starting emulation automation...
[INFO] Emulating computer: MITS Altair8800
[INFO] Compiling input file: examples/altair8800/8080/reverse.asm
[INFO] Compiler started working.
[INFO] Compilation finished.
[INFO] Resetting CPU...
[INFO] Running emulation...
[INFO] Normal stop
[INFO] Emulation completed
```

## Headless settings by plugin

Use the keys in the corresponding compiler, CPU, memory, or device settings table. To override a value for one run, use [per-run settings]({{ site.baseurl }}/application/automation#override-plugin-settings). When the same device occurs more than once, use its zero-based position in the device list.

### `as-8080`

There are no plugin-specific configuration keys for headless operation.

### `8080-cpu`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `frequency_khz` | `2000` | CPU frequency (kHz). Type is integer. |

### `byte-mem`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `banksCount` | `1` | Number of banks. Type is integer. |
| `commonBoundary` | `0` | Common memory boundary. Type is integer. |
| `imageAddress0` | — | Image address 0. Type is integer. |
| `imageAddress1` | — | Image address 1. Type is integer. |
| `imageAddress2` | — | Image address 2. Type is integer. |
| `imageAddress3` | — | Image address 3. Type is integer. |
| `imageBank0` | `0` | Image bank 0. Type is integer. |
| `imageBank1` | `0` | Image bank 1. Type is integer. |
| `imageBank2` | `0` | Image bank 2. Type is integer. |
| `imageBank3` | `0` | Image bank 3. Type is integer. |
| `imageName0` | — | Image file 0. Type is string. |
| `imageName1` | — | Image file 1. Type is string. |
| `imageName2` | — | Image file 2. Type is string. |
| `imageName3` | — | Image file 3. Type is string. |
| `memorySize` | `65536` | Memory size (bytes). Type is integer. |
| `ROMfrom0` | — | ROM start address 0. Type is integer. |
| `ROMfrom1` | — | ROM start address 1. Type is integer. |
| `ROMfrom2` | — | ROM start address 2. Type is integer. |
| `ROMfrom3` | — | ROM start address 3. Type is integer. |
| `ROMto0` | — | ROM end address 0. Type is integer. |
| `ROMto1` | — | ROM end address 1. Type is integer. |
| `ROMto2` | — | ROM end address 2. Type is integer. |
| `ROMto3` | — | ROM end address 3. Type is integer. |
| `size` | `"64K"` | Memory size. Type is string. |

### `88-dcdd`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `image0` | — | Disk image file 0. Type is string. |
| `image1` | — | Disk image file 1. Type is string. |
| `image2` | — | Disk image file 2. Type is string. |
| `image3` | — | Disk image file 3. Type is string. |
| `image4` | — | Disk image file 4. Type is string. |
| `image5` | — | Disk image file 5. Type is string. |
| `image6` | — | Disk image file 6. Type is string. |
| `image7` | — | Disk image file 7. Type is string. |
| `image8` | — | Disk image file 8. Type is string. |
| `image9` | — | Disk image file 9. Type is string. |
| `image10` | — | Disk image file 10. Type is string. |
| `image11` | — | Disk image file 11. Type is string. |
| `image12` | — | Disk image file 12. Type is string. |
| `image13` | — | Disk image file 13. Type is string. |
| `image14` | — | Disk image file 14. Type is string. |
| `image15` | — | Disk image file 15. Type is string. |
| `imageMounted0` | `false` | Mount image on startup 0. Type is boolean. |
| `imageMounted1` | `false` | Mount image on startup 1. Type is boolean. |
| `imageMounted2` | `false` | Mount image on startup 2. Type is boolean. |
| `imageMounted3` | `false` | Mount image on startup 3. Type is boolean. |
| `imageMounted4` | `false` | Mount image on startup 4. Type is boolean. |
| `imageMounted5` | `false` | Mount image on startup 5. Type is boolean. |
| `imageMounted6` | `false` | Mount image on startup 6. Type is boolean. |
| `imageMounted7` | `false` | Mount image on startup 7. Type is boolean. |
| `imageMounted8` | `false` | Mount image on startup 8. Type is boolean. |
| `imageMounted9` | `false` | Mount image on startup 9. Type is boolean. |
| `imageMounted10` | `false` | Mount image on startup 10. Type is boolean. |
| `imageMounted11` | `false` | Mount image on startup 11. Type is boolean. |
| `imageMounted12` | `false` | Mount image on startup 12. Type is boolean. |
| `imageMounted13` | `false` | Mount image on startup 13. Type is boolean. |
| `imageMounted14` | `false` | Mount image on startup 14. Type is boolean. |
| `imageMounted15` | `false` | Mount image on startup 15. Type is boolean. |
| `interruptsSupported` | `true` | Enable interrupts. Type is boolean. |
| `interruptVector` | `7` | Interrupt vector. Type is integer. |
| `port1CPU` | `8` | Status port. Type is integer. |
| `port2CPU` | `9` | Control port. Type is integer. |
| `port3CPU` | `10` | Data port. Type is integer. |
| `sectorSize0` | `137` | Sector size (bytes) 0. Type is integer. |
| `sectorSize1` | `137` | Sector size (bytes) 1. Type is integer. |
| `sectorSize2` | `137` | Sector size (bytes) 2. Type is integer. |
| `sectorSize3` | `137` | Sector size (bytes) 3. Type is integer. |
| `sectorSize4` | `137` | Sector size (bytes) 4. Type is integer. |
| `sectorSize5` | `137` | Sector size (bytes) 5. Type is integer. |
| `sectorSize6` | `137` | Sector size (bytes) 6. Type is integer. |
| `sectorSize7` | `137` | Sector size (bytes) 7. Type is integer. |
| `sectorSize8` | `137` | Sector size (bytes) 8. Type is integer. |
| `sectorSize9` | `137` | Sector size (bytes) 9. Type is integer. |
| `sectorSize10` | `137` | Sector size (bytes) 10. Type is integer. |
| `sectorSize11` | `137` | Sector size (bytes) 11. Type is integer. |
| `sectorSize12` | `137` | Sector size (bytes) 12. Type is integer. |
| `sectorSize13` | `137` | Sector size (bytes) 13. Type is integer. |
| `sectorSize14` | `137` | Sector size (bytes) 14. Type is integer. |
| `sectorSize15` | `137` | Sector size (bytes) 15. Type is integer. |
| `sectorsPerTrack0` | `32` | Sectors per track 0. Type is integer. |
| `sectorsPerTrack1` | `32` | Sectors per track 1. Type is integer. |
| `sectorsPerTrack2` | `32` | Sectors per track 2. Type is integer. |
| `sectorsPerTrack3` | `32` | Sectors per track 3. Type is integer. |
| `sectorsPerTrack4` | `32` | Sectors per track 4. Type is integer. |
| `sectorsPerTrack5` | `32` | Sectors per track 5. Type is integer. |
| `sectorsPerTrack6` | `32` | Sectors per track 6. Type is integer. |
| `sectorsPerTrack7` | `32` | Sectors per track 7. Type is integer. |
| `sectorsPerTrack8` | `32` | Sectors per track 8. Type is integer. |
| `sectorsPerTrack9` | `32` | Sectors per track 9. Type is integer. |
| `sectorsPerTrack10` | `32` | Sectors per track 10. Type is integer. |
| `sectorsPerTrack11` | `32` | Sectors per track 11. Type is integer. |
| `sectorsPerTrack12` | `32` | Sectors per track 12. Type is integer. |
| `sectorsPerTrack13` | `32` | Sectors per track 13. Type is integer. |
| `sectorsPerTrack14` | `32` | Sectors per track 14. Type is integer. |
| `sectorsPerTrack15` | `32` | Sectors per track 15. Type is integer. |

### `88-sio`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `clearInputBit8` | `false` | Clear input bit 8. Type is boolean. |
| `clearOutputBit8` | `false` | Clear output bit 8. Type is boolean. |
| `dataPorts` | `""` | Data ports. Type is string. |
| `inputInterruptVector` | `7` | Input interrupt vector. Type is integer. |
| `inputToUpperCase` | `false` | Uppercase input. Type is boolean. |
| `interruptsSupported` | `true` | Enable interrupts. Type is boolean. |
| `mapBackspaceChar` | `"UNCHANGED"` | Map Backspace. Values are `"BACKSPACE"`, `"DELETE"`, `"UNDERSCORE"`, `"UNCHANGED"`. |
| `mapDeleteChar` | `"UNCHANGED"` | Map Delete. Values are `"BACKSPACE"`, `"DELETE"`, `"UNDERSCORE"`, `"UNCHANGED"`. |
| `outputInterruptVector` | `7` | Output interrupt vector. Type is integer. |
| `statusPorts` | `""` | Status ports. Type is string. |
| `use2SioControlRegister` | `false` | Use 2-SIO control register. Type is boolean. |

### `adm3A-terminal`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `deviceIndex` | `0` | Serial device index. Type is integer. |
| `halfDuplex` | `false` | Half duplex. Type is boolean. |
| `inputFileName` | `"adm3A-terminal.in"` | Input file. Type is string. |
| `inputReadDelayMillis` | `0` | Input delay (ms). Type is integer. |
| `outputFileName` | `"adm3A-terminal.out"` | Output file. Type is string. |

### `88-pio`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `basePort` | — | Base port. Type is integer. |
| `boardType` | `"88-4PIO"` | Board. Values are `"88-PIO"`, `"88-4PIO"`. |
| `interruptVector` | `7` | Interrupt vector. Type is integer. |
| `piaCount` | `2` | Number of PIAs. Type is integer. |

### `88-ptr-ptp`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `inputFileName` | — | Reader tape image. Type is string. |
| `outputFileName` | — | Punch tape image. Type is string. |
| `dataPort` | — | Data I/O port. Type is integer. |
| `statusPort` | — | Status I/O port. Type is integer. |

### `88-hdsk`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `controllerType` | `"SIMH"` | Controller. Values are `"SIMH"`, `"MITS"`. |
| `image0 … image15` | — | Startup images for SIMH drives 0–15 or MITS slots 0–7. Type is string. |
| `sectorSize0 … sectorSize15` | `128` | SIMH sector size in bytes. Values are `128`, `256`, `512`, `1024`. |
| `sectorsPerTrack0 … sectorsPerTrack15` | `32` | SIMH sectors per track, 1–255. Type is integer. |
| `readOnly0 … readOnly7` | `false` | Write protection for MITS platter slots. Type is boolean. |

### `altair8800-frontpanel`

There are no plugin-specific configuration keys for headless operation.

### `as-z80`

There are no plugin-specific configuration keys for headless operation.

### `z80-cpu`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `frequency_khz` | `4000` | CPU frequency (kHz). Type is integer. |

### `simh-pseudo`

There are no plugin-specific configuration keys for headless operation.

### `88-mds`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `image0 … image15` | — | Startup image paths by drive. Type is string. |

### `vt100-terminal`

| Setting | Default | Purpose and accepted values |
| --- | --- | --- |
| `columns` | `80` | Columns. Type is integer. |
| `inputFileName` | `"vt100-terminal.in"` | Input file. Type is string. |
| `inputReadDelayMillis` | `0` | Input delay (ms). Type is integer. |
| `outputFileName` | `"vt100-terminal.out"` | Output file. Type is string. |
| `rows` | `24` | Rows. Type is integer. |
