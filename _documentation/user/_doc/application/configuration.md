---
layout: default
title: Settings and config files
nav_order: 2
parent: emuStudio Application
permalink: /application/configuration-file
---

{% include analytics.html category="Application" %}

# Settings and config files

Use `emuStudio.toml` for application settings and the computer config files in `config/` for individual virtual computers. Set the configuration and plugin roots when you need a separate profile or plugin installation.

This page first describes where the files are. The next sections explain the [computer config file](#computer-config-files)
and the [settings renamed or removed in version 0.52](#renamed-and-removed-settings). The last section lists the
[application settings](#application-settings).

emuStudio reads `emuStudio.toml` at startup. The schema and source editors save their preferences to that file.

The Windows installer copies application settings and computer config files to your account. The macOS installer
copies them to every account on the Mac. The Flatpak copies them after each install or update. Each copy adds missing files and keeps the files you changed.

| Package | Default settings folder |
|---|---|
| Windows installer | `%APPDATA%\emuStudio` |
| macOS installer | `~/Library/Application Support/emuStudio` |
| Linux Flatpak | `~/.var/app/net.emustudio.emuStudio/config/emustudio` |
| Linux portable archive | `emuStudio/lib/app` in the unpacked folder |

If the settings folder is missing, for example for a Mac account created after installation, emuStudio uses the
settings bundled with the application. Install emuStudio again to copy the files to that account. The ZIP and TAR releases without bundled Java use the settings in the unpacked folder.

## Configuration and plugin roots

Set separate roots for application settings and plugins to use portable profiles or read-only installations.

| Root | Command-line option | Environment variable | Contents |
|---|---|---|---|
| Configuration | `--config-dir DIR` | `EMUSTUDIO_CONFIG_DIR` | `emuStudio.toml` and computer config files in `config/` |
| Plugins | `--plugins-dir DIR` | `EMUSTUDIO_PLUGINS_DIR` | `compiler/`, `cpu/`, `memory/`, and `device/` plugin directories |

For each root, the command-line option takes precedence over its environment variable. By default, emuStudio uses the
settings folder above and loads plugins from the package. Relative plugin paths in a computer configuration resolve
below the plugin root. You can also use these options after `automation`.

## Computer config files

Each virtual computer has its own [TOML](https://toml.io/) file in `config/`. The
[schema editor]({{ site.baseurl }}/application/computer-schema) and the settings windows write this file for you. Edit it in a
text editor for settings that have no window, or when you use only the terminal version. Close the computer first, so
emuStudio does not overwrite your changes.

The following subsections describe the tables of the file, its lists, window options, and connections. The last one explains
where breakpoints and watches are.

### Tables of the file

This is a part of the computer *Random Access Machine (RAM)*, with a tape that reads its input from a file:

```toml
name = "Random Access Machine (RAM)"
description = "Abstract machine for studying algorithms."
documentationUrl = "https://www.emustudio.net/documentation/user/ram/"

[CPU]
path = "ram-cpu.jar"
name = "ram-cpu"
id = "e0e2e308-eee2-414e-90e5-b69caea2b032"
type = "CPU"

[[DEVICE]]
path = "abstract-tape.jar"
name = "abstract-tape"
id = "57389401-fdf7-4bcd-8a66-f936332273bf"
type = "DEVICE"
showAtStartup = true

[DEVICE.settings]
input_file = "ram-input.txt"

[[connections]]
from = "57389401-fdf7-4bcd-8a66-f936332273bf"
to = "e0e2e308-eee2-414e-90e5-b69caea2b032"
bidirectional = true
points = []
to_port = "input"
```

| Table or key | Content |
|---|---|
| `name` | Name of the computer. |
| `description`, `documentationUrl` | Optional text and web page of the computer, which you can edit in the schema editor. |
| `[COMPILER]`, `[CPU]`, `[MEMORY]` | The compiler, CPU, and memory. A computer has at most one of each. |
| `[[DEVICE]]` | One device. Repeat the table for each device. |
| `[COMPILER.settings]`, `[CPU.settings]`, `[MEMORY.settings]`, `[DEVICE.settings]` | Settings of the plugin. `[DEVICE.settings]` belongs to the closest `[[DEVICE]]` above it. |
| `[[connections]]` | One [connection](#connections) between two plugins. |

The page of each plugin lists its settings with their types and default values. An omitted setting has its default value.
emuStudio ignores a setting that the plugin does not know, and writes a warning to the
[log]({{ site.baseurl }}/application/logging).

### Lists

A setting with several values is a list in square brackets. When a plugin has more lists, the values at the same position
belong together. For example, these settings of the memory load the first file at address `0` and the second one at `0x100`:

```toml
[MEMORY.settings]
images = ["monitor.bin", "program.bin"]
image_addresses = [0, 0x100]
```

### Window options

Each plugin with a window has two options. They are in the table of the plugin itself, not in its `settings`:

| Option | Type | Default value | Description |
|---|---|---|---|
| `alwaysOnTop` | `boolean` | `false` | Keep the window above other windows. |
| `showAtStartup` | `boolean` | `false` | Open the window when the computer opens. |

You can also change them in **Emulation → Settings...** when you select the plugin.

### Connections

A connection joins two plugins, which are identified by their `id`:

| Key | Type | Description |
|---|---|---|
| `from`, `to` | `string` | `id` of the plugin at each end. The plugin in `from` can use the plugin in `to`. |
| `bidirectional` | `boolean` | With `true`, the plugin in `to` can use the plugin in `from` too. |
| `points` | list of `string` | Bends of the line in the schema. |
| `from_port`, `to_port` | `string` | Context ID at each end, for a plugin that offers more contexts. An omitted key means `"default"`. |

For example, the RAM CPU tells its tapes apart by the IDs `input`, `output`, and `storage`. To set the IDs without editing
the file, use the [schema editor]({{ site.baseurl }}/application/computer-schema).

### Breakpoints, watches, and annotations

The computer config file does not contain breakpoints, watches, or annotations. emuStudio saves them for each computer to a
file with the same name in `config/debugger/`, and restores them when you open the computer. To turn this off, clear
**Emulation → Save breakpoints, watches and annotations**. Automation does not use them.

To move annotations to another computer, see
[Save annotations to a file]({{ '/application/debugger-analysis#save-annotations-to-a-file' | relative_url }}).

## Renamed and removed settings

Version 0.52 changed the names of most plugin settings. Settings with the old names have no effect, so a computer config file
from version 0.50 or older opens with default values. This section shows how to update such a file, and then lists the
changes by plugin.

### Update an old computer config file

1. Start from the computer config file bundled with version 0.52, not from the old one. Copy only the values that you
   changed.
2. Rename the settings according to the tables below. Values with a number at the end of the name, such as `image0` and
   `image1`, become a [list](#lists).
3. Move `alwaysOnTop` and the option that opens the window at startup from `settings` to the
   [table of the plugin](#window-options).
4. Check relative paths of ROMs, disk images, tape images, and sound samples. They now start in the `media/` directory of
   the emuStudio installation.
5. Open the computer. The log has a warning for each setting that emuStudio does not know.

{: .note}
emuStudio replaces the plugins `88-dcdd.jar` and `88-mds.jar` with `88-floppy.jar` when it opens an old file. It also sets
`controller_type = "MDS"` for the 88-MDS, and renames `controllerType` of the 88-HDSK. Rename the other settings yourself.

### Changes in all plugins

| Version 0.50 | Version 0.52 |
|---|---|
| `alwaysOnTop` in `settings` | `alwaysOnTop` in the [table of the plugin](#window-options) |
| `showAtStartup`, `showGuiAtStartup` in `settings` | `showAtStartup` in the [table of the plugin](#window-options) |

### Changes in memories and CPUs

`N` stands for a number from 0.

| Plugin | Version 0.50 | Version 0.52 |
|---|---|---|
| `byte-mem` | `memorySize`, `size` (number) | `size` (string, such as `"64K"`) |
| `byte-mem` | `banksCount` | `banks` |
| `byte-mem` | `commonBoundary` | `common_boundary` |
| `byte-mem` | `imageNameN`, `imageAddressN`, `imageBankN` | Lists `images`, `image_addresses`, `image_banks` |
| `byte-mem` | `ROMfromN`, `ROMtoN` | Lists `rom_starts`, `rom_ends` |
| `ram-mem` | `imageName0` | `image` |
| `rasp-mem`, `ssem-mem` | `imageName0` | `image` |
| `rasp-mem`, `ssem-mem` | `dataFileName` | `input_file` |
| `rasp-mem`, `ssem-mem` | `dataAddress` | `input_address` |
| `ssem-cpu` | `snapshotFileName` | `output_file` |

### Changes in Altair 8800 devices

`N` stands for a number from 0.

| Plugin | Version 0.50 | Version 0.52 |
|---|---|---|
| `88-dcdd`, now `88-floppy` | `port1CPU`, `port2CPU`, `port3CPU` | `status_port`, `control_port`, `data_port` |
| `88-dcdd`, now `88-floppy` | `imageN`, `sectorSizeN`, `sectorsPerTrackN` | Lists `images`, `sector_sizes`, `sectors_per_track` |
| `88-dcdd`, now `88-floppy` | `interruptsSupported`, `interruptVector` | `interrupts_supported`, `interrupt_vector` |
| `88-dcdd`, now `88-floppy` | `imageMounted` | Removed |
| `88-mds`, now `88-floppy` | `imageN` | List `images` |
| `88-hdsk` | `controllerType` | `controller_type` |
| `88-hdsk` | `imageN`, `readOnlyN`, `sectorSizeN`, `sectorsPerTrackN` | Lists `images`, `read_only`, `sector_sizes`, `sectors_per_track` |
| `88-pio` | `boardType`, `basePort`, `piaCount`, `interruptVector` | `board_type`, `base_port`, `pia_count`, `interrupt_vector` |
| `88-ptr-ptp` | `readerFileName`, `punchFileName` | `input_file`, `output_file` |
| `88-sio` | `statusPorts`, `dataPorts` (text with commas) | `status_ports`, `data_ports` (lists of numbers) |
| `88-sio` | `clearInputBit8`, `clearOutputBit8` | `clear_input_bit8`, `clear_output_bit8` |
| `88-sio` | `inputToUpperCase` | `input_to_upper_case` |
| `88-sio` | `mapDeleteChar`, `mapBackspaceChar` | `map_delete_char`, `map_backspace_char`, with values in lower case, such as `"backspace"` |
| `88-sio` | `interruptsSupported`, `inputInterruptVector`, `outputInterruptVector` | `interrupts_supported`, `input_interrupt_vector`, `output_interrupt_vector` |
| `adm3A-terminal` | `inputFileName`, `outputFileName`, `halfDuplex` | `input_file`, `output_file`, `half_duplex` |
| `adm3A-terminal` | `inputReadDelayMillis`, `deviceIndex` | Removed |

### Changes in other devices

| Plugin | Version 0.50 | Version 0.52 |
|---|---|---|
| `abstract-tape` | `inputFileName`, `outputFileName` | `input_file`, `output_file` |
| `audio-ay3_8910-chip` | `audioFileName` | `audio_file` |
| `audio-ay3_8910-chip` | `portWiring` (list of four texts) | `port_wiring` with the name of a machine, or `"custom"` with `select_port`, `data_port`, `read_ports`, and `port_mask` |
| `audiotape-player` | `inputFileName` | `input_file` |
| `audiotape-player` | `automationEvents` | `automation_events` |
| `spaceinvaders-display` | `controlsFileName`, `audioFileName`, `screenFileName` | `input_file`, `audio_file`, `screen_file` |
| `spaceinvaders-display` | `colorOverlay`, `soundEnabled`, `soundSamplesDirectory` | `color_overlay`, `sound_enabled`, `sound_samples_directory` |
| `spaceinvaders-display` | `scale` | Removed |
| `vt100-terminal` | `inputFileName`, `outputFileName` | `input_file`, `output_file` |
| `vt100-terminal` | `inputReadDelayMillis` | Removed |
| `zxspectrum-ula` | `audioFileName`, `screenFileName` | `audio_file`, `screen_file` |

A setting that is not in these tables has the same name in both versions.

## Application settings

These keys are at the top level of `emuStudio.toml`. The first table has the general ones, and the subsection below has
those of the source editor.

| Application setting | Possible values | Default value | Description |
|---|---|---|---|
| `useSchemaGrid` | `true` / `false` | `true` | Show the grid and snap placement and movement to it in the schema editor. |
| `schemaGridGap` | positive integer | `20` | Grid spacing in pixels; the editor's **Grid spacing** field offers values from `5` to `250`. |
| `theme` | `"LIGHT"`, `"DARK"` | `"LIGHT"` | Set from [**View → Theme**]({{ '/application/main-window#change-the-theme' | relative_url }}). Unsupported values use `"LIGHT"`. |
| `saveDebuggerState` | `true` / `false` | `true` | Save [breakpoints, watches, and annotations](#breakpoints-watches-and-annotations) of each computer. Set from **Emulation → Save breakpoints, watches and annotations**. |
| `reopenLastProject` | `true` / `false` | `true` | Open the last [project]({{ site.baseurl }}/application/projects) at startup. Set from **Project → Reopen last project at startup**. |
| `lastProject` | path | none | `project.emu` of the last project. **Close Project** removes it. |

### Source editor preferences

Use **Edit → Indentation...** to set **Tab size** and choose tabs or spaces. Use **Edit → Soft wrap**
to wrap long lines in the focused view. New source views and later sessions use the saved preferences.

| Application setting | Possible values | Default value | Description |
|---|---|---|---|
| `editorTabSize` | from `1` to `16` | `4` | Indentation width and displayed tab width. |
| `editorSpaces` | `true` / `false` | `true` | Insert spaces instead of tab characters when indenting. |
| `editorWrap` | `true` / `false` | `false` | Wrap long lines in the source view. |

See [Source editing]({{ site.baseurl }}/application/source-editing) for the full command guide.

#### Token colors

**Edit → Token colors...** saves changed colors to top-level keys in `emuStudio.toml` when you choose
**OK**. Values are signed 32-bit ARGB integers. Custom colors apply in both themes. Omit a key to use the active
theme's default color. The table shows the Light defaults in RGB hex.

| Token category | Application setting | Light default |
|---|---|---|
| Reserved words | `tokenColorReserved` | <span aria-hidden="true" style="display: inline-block; width: 1em; height: 1em; box-sizing: border-box; border: 1px solid currentColor; vertical-align: middle; background-color: #000000">&nbsp;</span> (`#000000`) |
| Identifiers | `tokenColorIdentifier` | <span aria-hidden="true" style="display: inline-block; width: 1em; height: 1em; box-sizing: border-box; border: 1px solid currentColor; vertical-align: middle; background-color: #000000">&nbsp;</span> (`#000000`) |
| Labels / definitions | `tokenColorLabel` | <span aria-hidden="true" style="display: inline-block; width: 1em; height: 1em; box-sizing: border-box; border: 1px solid currentColor; vertical-align: middle; background-color: #008080">&nbsp;</span> (`#008080`) |
| Directives / blocks | `tokenColorPreprocessor` | <span aria-hidden="true" style="display: inline-block; width: 1em; height: 1em; box-sizing: border-box; border: 1px solid currentColor; vertical-align: middle; background-color: #505050">&nbsp;</span> (`#505050`) |
| Comments | `tokenColorComment` | <span aria-hidden="true" style="display: inline-block; width: 1em; height: 1em; box-sizing: border-box; border: 1px solid currentColor; vertical-align: middle; background-color: #008000">&nbsp;</span> (`#008000`) |
| Literals | `tokenColorLiteral` | <span aria-hidden="true" style="display: inline-block; width: 1em; height: 1em; box-sizing: border-box; border: 1px solid currentColor; vertical-align: middle; background-color: #000080">&nbsp;</span> (`#000080`) |
| Registers | `tokenColorRegister` | <span aria-hidden="true" style="display: inline-block; width: 1em; height: 1em; box-sizing: border-box; border: 1px solid currentColor; vertical-align: middle; background-color: #800000">&nbsp;</span> (`#800000`) |
| Operators | `tokenColorOperator` | <span aria-hidden="true" style="display: inline-block; width: 1em; height: 1em; box-sizing: border-box; border: 1px solid currentColor; vertical-align: middle; background-color: #000080">&nbsp;</span> (`#000080`) |
| Separators | `tokenColorSeparator` | <span aria-hidden="true" style="display: inline-block; width: 1em; height: 1em; box-sizing: border-box; border: 1px solid currentColor; vertical-align: middle; background-color: #000000">&nbsp;</span> (`#000000`) |
| Errors | `tokenColorError` | <span aria-hidden="true" style="display: inline-block; width: 1em; height: 1em; box-sizing: border-box; border: 1px solid currentColor; vertical-align: middle; background-color: #FF0000">&nbsp;</span> (`#FF0000`) |
