---
layout: default
title: Models and ROM setup
nav_order: 0
parent: ZX Spectrum
permalink: /zxspectrum/models
---

{% include analytics.html category="ZXSpectrum" %}

# Models and ROM setup

Each Spectrum virtual computer combines a model, a ROM set, and a set of devices. This page lists the bundled
computers and their ROM files, then shows how to install the ROMs. The later sections explain what each model family
changes: memory paging, screen modes, joysticks, and tape and disk loading.

## Bundled virtual computers

Every bundled computer has its own computer config file in `config/`. The bus plugin's `model` setting selects the
hardware profile, and the CPU's `frequency_khz` setting sets the clock.

| Virtual computer | Config file | `model` | ROM files in order | CPU clock |
| --- | --- | --- | --- | --- |
| Sinclair ZX Spectrum 16K | `ZxSpectrum16K.toml` | `ZX_SPECTRUM_16K` | `48.rom` | 3.5 MHz |
| Sinclair ZX Spectrum 48K Issue 2 | `ZxSpectrum48KIssue2.toml` | `ZX_SPECTRUM_48K_ISSUE_2` | `48.rom` | 3.5 MHz |
| Sinclair ZX Spectrum 48K Issue 3 | `ZxSpectrum48KIssue3.toml` | `ZX_SPECTRUM_48K_ISSUE_3` | `48.rom` | 3.5 MHz |
| Sinclair ZX Spectrum 48K NTSC | `ZxSpectrum48KNTSC.toml` | `ZX_SPECTRUM_48K_NTSC` | `48.rom` | 3.528 MHz |
| Sinclair ZX Spectrum+ | `ZxSpectrumPlus.toml` | `ZX_SPECTRUM_PLUS` | `48.rom` | 3.5 MHz |
| Sinclair ZX Spectrum 128K | `ZxSpectrum128K.toml` | `ZX_SPECTRUM_128K` | `128-0.rom`, `128-1.rom` | 3.547 MHz |
| Amstrad ZX Spectrum +2 | `ZxSpectrumPlus2.toml` | `ZX_SPECTRUM_PLUS_2` | `plus2-0.rom`, `plus2-1.rom` | 3.547 MHz |
| Amstrad ZX Spectrum +2A | `ZxSpectrumPlus2A.toml` | `ZX_SPECTRUM_PLUS_2A` | `plus2a-0.rom` to `plus2a-3.rom` | 3.547 MHz |
| Amstrad ZX Spectrum +2B | `ZxSpectrumPlus2B.toml` | `ZX_SPECTRUM_PLUS_2B` | `plus2a-0.rom` to `plus2a-3.rom` | 3.547 MHz |
| Amstrad ZX Spectrum +3 | `ZxSpectrumPlus3.toml` | `ZX_SPECTRUM_PLUS_3` | `plus3-0.rom` to `plus3-3.rom` | 3.547 MHz |
| Timex TC2048 | `TimexTC2048.toml` | `TIMEX_TC2048` | `tc2048.rom` | 3.5 MHz |
| Pentagon 128K (1991) | `Pentagon128K.toml` | `PENTAGON_128K` | `pentagon-0.rom`, `pentagon-1.rom`, plus `trdos.rom` | 3.584 MHz |
| Didaktik Gama ’89 | `DidaktikGama89.toml` | `DIDAKTIK_GAMA_89` | `dgama89.rom` | 3.5 MHz |
| ZX Spectrum 48K + AY | `ZxSpectrum48K.toml` | `ZX_SPECTRUM_48K` | `48.rom` | 3.5 MHz |

Every ROM file must be a raw 16 KiB image. Take all files for one model from the same ROM set, in the order shown.
On the 128K, ROM 0 is the 128K editor and ROM 1 is 48K BASIC. To run the Spanish 128K, use its editor bank as
ROM 0 and its BASIC bank as ROM 1. The Pentagon's `trdos.rom` belongs to the **Beta 128 Disk** device, not to the bus.

{: .note }
The bundled computers don't emulate printer, serial, or MIDI hardware. On the +2A, +2B, and +3, reads from the
printer port `0x0FFD` return `0xFE`, which reports an idle printer.

## Install ROM files

You can install ROMs in two ways. The quickest is to copy files with the default names into the directory where you
start emuStudio. To keep the ROMs elsewhere, set their paths in the computer editor or in the computer config file.

### Choose ROM files in the computer editor

1. In **Open virtual computer**, select the model and click **Edit computer**.
2. Select **Spectrum Bus**. Under **Settings**, select the **ROM 0 (16 KiB)** row, click **Browse…**, and choose the
   first ROM file. Repeat for each other ROM row.
3. For the Pentagon, also select **Beta 128 Disk** and choose its **TR-DOS ROM**.
4. Click **Save & Close**, then **Open computer**.

The computer opens with the new ROMs. If a file is missing or has the wrong size, emuStudio shows an error instead;
see [Fix ROM errors](#fix-rom-errors).

![The Spectrum 128K computer editor with ROM fields under the Spectrum Bus device]({{ site.baseurl }}/assets/zxspectrum/spectrum-model-rom-settings.png){: style="max-width: 100%; height: auto;" }

<span id="set-rom-paths-in-toml"></span>

### Set ROM paths in the computer config file

Open the model's file in `config/` and find the device named `zxspectrum-bus`. Change its `rom0FileName` to
`rom3FileName` values, and keep its `model` value. This line sets the ROMs of a Sinclair 128K kept in a `roms`
directory:

{:.code-example}
```toml
settings = { model = "ZX_SPECTRUM_128K", rom0FileName = "roms/128-0.rom", rom1FileName = "roms/128-1.rom" }
```

For the Pentagon, also set `romFileName` in the device named `zxspectrum-beta128`. Relative paths start from the
directory where you start emuStudio, and absolute paths also work. Open the computer from the startup dialog, or
run `./emuStudio -cf config/ZxSpectrum128K.toml` from the installation directory with your model's file name.

{: .warning }
Changing `model` alone doesn't turn one computer into another. The CPU clock comes from `frequency_khz` in the
same file, and the RAM size from `memorySize` in `byte-mem`. Start from the bundled file for the model you want.

### Fix ROM errors

emuStudio checks the ROM files when you open the computer. Each message names the problem:

| Message | Fix |
| --- | --- |
| *Model*: choose a file for ROM *N* in the computer editor. | Set the missing ROM row in the **Spectrum Bus** settings. |
| Cannot read ROM *N*: *path* | Check the path. Relative paths start from the directory where you start emuStudio. |
| ROM *N* must contain exactly 16 KiB: *path* | Use a raw 16,384-byte ROM image. Split a combined 32 KiB or 64 KiB file into 16 KiB banks first. |
| *Model* needs at least *N* bytes of backing RAM. | Set `memorySize` in `byte-mem` to the value for the model; see [Memory "byte-mem"]({{ site.baseurl }}/zxspectrum/byte-mem#configuration). |

## Map memory on each model

All models put ROM at `0x0000`–`0x3FFF` and RAM above it. They differ in how many 16 KiB RAM banks exist, how a
program switches them, and which banks share cycles with the display. This table summarizes the differences, and
the subsections explain each scheme.

| Family | Models | RAM banks | Paging ports | Contended RAM |
| --- | --- | --- | --- | --- |
| 48K | 16K, 48K Issue 2 and 3, 48K NTSC, Spectrum+, 48K + AY | 1 or 3 | None | `0x4000`–`0x7FFF` |
| 128K | 128K, +2 | 8 | `0x7FFD` | Odd banks |
| Amstrad | +2A, +2B, +3 | 8 | `0x7FFD`, `0x1FFD` | Banks 4–7 |
| Timex | TC2048 | 3 | `0xF4` | `0x4000`–`0x7FFF` |
| Pentagon | Pentagon 128K | 8 | `0x7FFD` | None |
| Didaktik | Gama ’89 | 5 | 8255 port C | `0x4000`–`0x7FFF` |

The [Spectrum Bus page]({{ site.baseurl }}/zxspectrum/zxspectrum-bus#memory-contention) explains contention and lists
the timing of each model.

### 48K and 16K models

The 48K maps one ROM and three RAM banks with no paging. The 16K has only the first RAM bank, so reads from
`0x8000`–`0xFFFF` return `0xFF` and writes there are lost.

| Address | Contents |
| --- | --- |
| `0x0000`–`0x3FFF` | ROM |
| `0x4000`–`0x7FFF` | RAM bank 0, including the screen at `0x4000` |
| `0x8000`–`0xBFFF` | RAM bank 1 (48K only) |
| `0xC000`–`0xFFFF` | RAM bank 2 (48K only) |

### 128K, +2, and Pentagon paging

These models fix bank 5 at `0x4000` and bank 2 at `0x8000`. Writes to port `0x7FFD` choose the bank at `0xC000`,
the ROM, and the screen. All three models decode the port when address bits A15 and A1 are both 0.

| Bits of `0x7FFD` | Effect |
| --- | --- |
| 0–2 | RAM bank 0–7 at `0xC000` |
| 3 | Display bank 7 instead of bank 5, the shadow screen |
| 4 | ROM 1 (48K BASIC) instead of ROM 0 (128K editor) |
| 5 | Lock paging until the next reset |

On the 128K and +2, the odd banks 1, 3, 5, and 7 are contended. The Pentagon has no contention.

### +2A, +2B, and +3 paging

The Amstrad models add port `0x1FFD` to the 128K scheme. They decode `0x7FFD` when A15 is 0, A14 is 1, and A1 is 0,
and `0x1FFD` when A15–A12 are `0001` and A1 is 0. The lock bit in `0x7FFD` also locks `0x1FFD`.

| Bits of `0x1FFD` | Effect |
| --- | --- |
| 0 | All-RAM mode, which replaces the ROM with RAM |
| 1–2 | In all-RAM mode, the bank map shown below |
| 2 | In normal mode, the high bit of the ROM number; `0x7FFD` bit 4 is the low bit |
| 3 | Disk motor on the +3 |

In normal mode, ROM 0 is the 128K editor, ROM 1 the syntax checker, ROM 2 +3DOS, and ROM 3 48K BASIC.
In all-RAM mode, bits 1–2 select one of four maps:

| Bits 2–1 | `0x0000` | `0x4000` | `0x8000` | `0xC000` |
| --- | --- | --- | --- | --- |
| `00` | Bank 0 | Bank 1 | Bank 2 | Bank 3 |
| `01` | Bank 4 | Bank 5 | Bank 6 | Bank 7 |
| `10` | Bank 4 | Bank 5 | Bank 6 | Bank 3 |
| `11` | Bank 4 | Bank 7 | Bank 6 | Bank 3 |

Banks 4–7 are contended on these models.

### Timex TC2048 memory and screen modes

The TC2048 has 48 KiB of RAM laid out like the 48K. Port `0xF4` selects 8 KiB chunks from the cartridge and
expansion space instead: each set bit maps one chunk, from bit 0 for `0x0000` to bit 7 for `0xE000`. No cartridge
is fitted, so mapped chunks read `0xFF` and ignore writes.

Port `0xFF` selects the screen mode. Programs can read the port back.

| Bits of `0xFF` | Effect |
| --- | --- |
| 0–2 | `000` standard screen, `001` second screen at `0x6000`, `010` hi-colour with one attribute byte per 8×1 cell from `0x6000`, `110` 512×192 two-colour hi-res |
| 3–5 | Hi-res paper colour; ink uses the complementary colour |
| 6 | Turn off the frame interrupt |

The display doubles its width to show the 512-pixel mode, so standard modes look the same as on a 48K.

### Pentagon 128K and TR-DOS

The Pentagon pages memory like the 128K but has no contention and a 320-line frame. The Beta 128 interface pages the
TR-DOS ROM in over `0x0000`–`0x3FFF` when the CPU runs code at `0x3D00`–`0x3DFF` while 48K BASIC is selected. It
pages the ROM out when the CPU runs code at `0x4000` or above. To start TR-DOS, choose **TR-DOS** from the start menu. The
[Beta 128 Disk page]({{ site.baseurl }}/zxspectrum/zxspectrum-beta128) covers TRD images.

### Didaktik Gama ’89 memory

The Gama ’89 has 80 KiB of RAM. Bank 0 sits at `0x4000`, and the upper 32 KiB switch between banks 1–2 and banks 3–4.
An 8255 parallel interface handles both the switch and the joysticks. Bit 0 of its port C selects the upper banks.
Address bits A5–A6 select the 8255 register when the low address byte matches `0x1F` under mask `0x9F`: port A at
`0x1F`, port B at `0x3F`, port C at `0x5F`, and the control register at `0x7F`.

## Use the built-in joysticks

Several models have joystick hardware on the main board. In emuStudio, the arrow keys and <kbd>Space</kbd> act as
that joystick when you select it in the display toolbar.

| Model | Toolbar choices | What the game reads |
| --- | --- | --- |
| Timex TC2048 | **Keyboard**, **Kempston** | Kempston bits on any port with A5 = 0 |
| Pentagon 128K | **Keyboard**, **Kempston** | Kempston bits on port `0x1F` while the TR-DOS ROM is not active |
| +2, +2A, +2B, +3 | **Keyboard**, **Joystick 1**, **Joystick 2** | Sinclair joystick keys: 6–0 for joystick 1, 1–5 for joystick 2 |
| Didaktik Gama ’89 | **Keyboard**, **Joystick 1**, **Joystick 2** | 8255 port A for joystick 1, port B for joystick 2 |
| ZX Spectrum 48K + AY | **Enable joystick** toggle | The separate [`kempston-joystick`]({{ site.baseurl }}/zxspectrum/kempston-joystick) device |

The other models have no joystick hardware. To use a built-in joystick:

1. Open the **Spectrum ULA** display and click it.
2. In the display toolbar, select the joystick that the game expects.
3. Use the arrow keys to move and <kbd>Space</kbd> to fire.

The game responds to the arrow keys. Select **Keyboard** to give the arrow keys and <kbd>Space</kbd> back to the
Spectrum keyboard.

![The Amstrad ZX Spectrum +2A display toolbar with Joystick 1 selected]({{ site.baseurl }}/assets/zxspectrum/spectrum-sinclair-joystick.png){: style="max-width: 100%; height: auto;" }

## Run tape and disk software

Spectrum software comes on tape or disk images. Tapes work on every model. Disk images need the +3 for DSK files or
the Pentagon for TRD files.

To load a tape:

1. Open **Spectrum ULA** from **Emulator → Peripheral devices → Show device…** and click **Run**.
2. In [**Tape Player**]({{ site.baseurl }}/zxspectrum/audiotape-player), choose the TAP or TZX file.
3. Start the loader. On 48K-style models, type `LOAD ""`. On the 128K and +2, choose **Tape Loader** from the start
   menu; on the +2A, +2B, and +3, choose **Loader**.
4. Click **Play** in **Tape Player**.

The border flashes while the program loads, and the program starts when the tape ends. The
[tape loading walkthrough]({{ site.baseurl }}/zxspectrum/software#loading-software-from-tape) shows the key sequence
for `LOAD ""`, and [Kontrabant]({{ site.baseurl }}/zxspectrum/software#kontrabant) is a complete example.

For disks, follow the device pages instead:

- On the +3, [mount a DSK image]({{ site.baseurl }}/zxspectrum/zxspectrum-plus3-disk#mount-and-load-a-disk) and
  choose **Loader**.
- On the Pentagon, [mount a TRD image]({{ site.baseurl }}/zxspectrum/zxspectrum-beta128#mount-a-trd-image-and-start-tr-dos)
  and choose **TR-DOS**.

{: .tip }
Match the software to the model. A 16K program must fit in 16 KiB, NTSC software expects the shorter 60 Hz frame,
and most 128K software needs the AY chip and paged memory.
