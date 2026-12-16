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

Each computer configuration is stored in its own computer config file in `config/`. Manage its plugins and connections with the
[Open virtual computer dialog]({{ site.baseurl }}/application/opening-computer) or the
[schema editor]({{ site.baseurl }}/application/computer-schema).

Computer config files also store watch expressions, breakpoints, and user annotations in `[debugger]`. Copy the
computer config file to carry these settings to another installation. See
[Debugger inspection]({{ '/application/debugger-analysis#keep-debugger-settings-with-the-computer' | relative_url }})
to learn which controls update them.

## Application settings

| Application setting | Possible values | Default value | Description |
|---|---|---|---|
| `useSchemaGrid` | `true` / `false` | `true` | Show the grid and snap placement and movement to it in the schema editor. |
| `schemaGridGap` | positive integer | `20` | Grid spacing in pixels; the editor's slider offers values from `5` to `100`. |
| `theme` | `"LIGHT"`, `"DARK"` | `"LIGHT"` | Set from [**View → Theme**]({{ '/application/main-window#change-the-theme' | relative_url }}). Unsupported values use `"LIGHT"`. |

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
