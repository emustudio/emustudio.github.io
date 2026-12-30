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
computers and their ROM files, then shows how to use other ROMs. The later sections explain what each model family
changes: memory paging, screen modes, joysticks, and tape and disk loading.

## Bundled virtual computers

Every bundled computer has its own computer configuration file in `config/`. The `model` setting of the bus selects the
hardware, and the `frequency_khz` setting of the CPU sets the clock.

| Virtual computer | Config file | `model` | ROM files in order | CPU clock |
| --- | --- | --- | --- | --- |
| Sinclair ZX Spectrum 16K | `ZxSpectrum16K.toml` | `ZX_SPECTRUM_16K` | `48.rom` | 3.5 MHz |
| Sinclair ZX Spectrum 48K Issue 2 | `ZxSpectrum48KIssue2.toml` | `ZX_SPECTRUM_48K_ISSUE_2` | `48.rom` | 3.5 MHz |
| Sinclair ZX Spectrum 48K Issue 3 | `ZxSpectrum48KIssue3.toml` | `ZX_SPECTRUM_48K_ISSUE_3` | `48.rom` | 3.5 MHz |
| Sinclair ZX Spectrum 48K NTSC | `ZxSpectrum48KNTSC.toml` | `ZX_SPECTRUM_48K_NTSC` | `48.rom` | 3.528 MHz |
| Sinclair ZX Spectrum+ | `ZxSpectrumPlus.toml` | `ZX_SPECTRUM_PLUS` | `48.rom` | 3.5 MHz |
| ZX Spectrum 48K + AY | `ZxSpectrum48K.toml` | `ZX_SPECTRUM_48K` | `48.rom` | 3.5 MHz |
| Sinclair ZX Spectrum 128K | `ZxSpectrum128K.toml` | `ZX_SPECTRUM_128K` | `128-0.rom`, `128-1.rom` | 3.5469 MHz |
| Amstrad ZX Spectrum +2 | `ZxSpectrumPlus2.toml` | `ZX_SPECTRUM_PLUS_2` | `plus2-0.rom`, `plus2-1.rom` | 3.5469 MHz |
| Amstrad ZX Spectrum +2A | `ZxSpectrumPlus2A.toml` | `ZX_SPECTRUM_PLUS_2A` | `plus3-0.rom` to `plus3-3.rom` | 3.5469 MHz |
| Amstrad ZX Spectrum +2B | `ZxSpectrumPlus2B.toml` | `ZX_SPECTRUM_PLUS_2B` | `plus3-0.rom` to `plus3-3.rom` | 3.5469 MHz |
| Amstrad ZX Spectrum +3 | `ZxSpectrumPlus3.toml` | `ZX_SPECTRUM_PLUS_3` | `plus3-0.rom` to `plus3-3.rom` | 3.5469 MHz |
| Timex TC2048 | `TimexTC2048.toml` | `TIMEX_TC2048` | `opense-basic/opense.rom` | 3.5 MHz |
| Didaktik Gama ’89 | `DidaktikGama89.toml` | `DIDAKTIK_GAMA_89` | `opense-basic/opense.rom` | 3.5 MHz |
| Pentagon 128K (1991) | `Pentagon128K.toml` | `PENTAGON_128K` | Your own: `pentagon-0.rom`, `pentagon-1.rom`, and `trdos.rom` | 3.584 MHz |

The ROM files are in `media/zx-spectrum/`, except the Pentagon ones, which belong to `media/pentagon-128k/`. Amstrad
allows the distribution of the Sinclair and Amstrad ROMs with emulators; the terms are in
`media/zx-spectrum/ROMS-LICENSE.txt`.

{: .note }
The bundled computers don't emulate printer, serial, or MIDI hardware. On the +2A, +2B, and +3, reads from the
printer port `0x0FFD` return `0xFE`, which reports an idle printer.

<span id="install-rom-files"></span>

## Choose ROM files {#choose-rom-files-in-the-computer-editor}

All computers except the Pentagon start without any setup. Change the ROMs when you want another version of BASIC, an
original Timex or Didaktik ROM, or a diagnostic ROM. You can do it in two ways: in the settings, or in the computer
configuration file. Three rules apply to both:

- Every file is a raw image of 16,384 bytes.
- The files of one computer come from the same ROM set, in the order of their pages. On the 128K, page 0 is the 128K
  editor and page 1 is 48K BASIC.
- Relative paths start in the `media/` directory. Absolute paths work too.

### Change the ROMs in the settings

1. Open the computer and choose **Emulation → Settings...**.
2. Select **ZX Spectrum bus** under **Devices**.
3. In **ROM pages**, select a file and click **Edit...** to replace it. Keep the number of files.
4. Click **Save**.
5. Start emuStudio again and open the computer. It starts with the new ROMs.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 676px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/spectrum-model-rom-settings.png" alt="Settings of the ZX Spectrum bus of the Spectrum 128K, with the model, two ROM pages, and the timing of the ULA">
  <span class="circle" style="left: 23.92%; top: 39.96%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 37.6%; top: 26.92%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 42.63%; top: 33.44%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 47.29%; top: 77.85%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 88.71%; top: 95.65%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **ZX Spectrum bus** under **Devices**. |
| <span class="circle">2</span> | **Model**. Keep the model of the bundled computer. |
| <span class="circle">3</span> | **ROM pages**. The ROM files in the order of pages. |
| <span class="circle">4</span> | **Timing of the ULA**. Keep `model`. See [Frame timing]({{ site.baseurl }}/zxspectrum/zxspectrum-bus#frame-timing). |
| <span class="circle">5</span> | **Save**. Save the settings to the computer configuration file. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#change-settings-in-a-terminal), choose
**Settings** on the main screen and select **ZX Spectrum bus** in the list.

<figure class="guide-screenshot" style="--screenshot-width: 894px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/spectrum-model-rom-settings-terminal.png" alt="Settings dialog in the terminal version with ZX Spectrum bus selected and its settings on the right side">
  <span class="circle" style="left: 18.22%; top: 37.97%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 25.34%; top: 40.98%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 25.34%; top: 50%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 25.34%; top: 71.04%;" aria-hidden="true">4</span>
  <span class="circle" style="left: 81.71%; top: 86.08%;" aria-hidden="true">5</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **ZX Spectrum bus** under **Devices**. |
| <span class="circle">2</span> | **Model**. Keep the model of the bundled computer. |
| <span class="circle">3</span> | **ROM pages**. The ROM files in the order of pages. |
| <span class="circle">4</span> | **Timing of the ULA**. Keep `model`. See [Frame timing]({{ site.baseurl }}/zxspectrum/zxspectrum-bus#frame-timing). |
| <span class="circle">5</span> | **Save**. Save the settings to the computer configuration file. |

</div>
</div>

{: .warning }
Changing **Model** alone does not turn one computer into another. The CPU clock, the banks of the memory, and the
devices are separate settings. Open the bundled computer with the model you want.

### Change the ROMs in the configuration file {#set-rom-paths-in-toml}

1. Open the file of the computer in `config/` and find the device named `zxspectrum-bus`.
2. Change the paths in `roms` and keep the value of `model`.

This line sets the ROMs of a Sinclair 128K kept in `media/my-roms/`:

{:.code-example}
```toml
settings = { model = "ZX_SPECTRUM_128K", roms = ["my-roms/128-0.rom", "my-roms/128-1.rom"] }
```

3. Open the computer from the startup dialog, or run
   `./emuStudio -cf config/ZxSpectrum128K.toml` in the installation directory.

### Use original Timex and Didaktik ROMs

The TC2048 and the Gama ’89 start with OpenSE BASIC. If you have the original ROM, put it in `media/` and set `roms`:

| Virtual computer | File | `roms` |
| --- | --- | --- |
| Timex TC2048 | `media/timex-tc2048/tc2048.rom` | `["timex-tc2048/tc2048.rom"]` |
| Didaktik Gama ’89 | `media/didaktik-gama/dgama89.rom` | `["didaktik-gama/dgama89.rom"]` |

### Use OpenSE BASIC on other models

[OpenSE BASIC](https://zxdesign.itch.io/opense){:target="_blank"} by Andrew Owen is a free replacement of the 48K
ROM. It is in `media/zx-spectrum/opense-basic/`. Models with more ROM pages need the file `opense-stub.rom` in the other
pages, and then they start directly in BASIC. In the following values, each file name starts with
`zx-spectrum/opense-basic/`:

| Models | Files in `roms` |
| --- | --- |
| 16K, 48K, Spectrum+ | `opense.rom` |
| 128K, +2 | `opense-stub.rom`, `opense.rom` |
| +2A, +2B, +3 | `opense-stub.rom`, `opense.rom`, `opense-stub.rom`, `opense.rom` |

{: .note }
In OpenSE BASIC, you type commands letter by letter, for example `load ""`. In Sinclair BASIC, one key enters the whole
command.

### Install the Pentagon ROMs

The Pentagon needs three files that emuStudio cannot include. Use files that you have permission to use:

1. Copy the 128K editor ROM to `media/pentagon-128k/` as `pentagon-0.rom` and the 48K BASIC ROM as `pentagon-1.rom`.
2. Copy the TR-DOS ROM as `trdos.rom`. It belongs to the **Beta 128 Disk Interface** device, not to the bus.
3. Open **Pentagon 128K (1991)** and click **Run emulation**. The start menu of the Pentagon has the item **TR-DOS**.

### Fix ROM errors

emuStudio checks the ROM files when you open the computer. Each message names the problem:

| Message | Fix |
| --- | --- |
| Cannot read ROM file *path* | Check the path in **ROM pages**. Relative paths start in `media/`. |
| ROM file *path* must have 16384 bytes | Use a raw image of one page. Split a file of 32 KiB or 64 KiB into pages first. |
| *Model* needs *N* ROM file(s) in setting `roms`, but there are *M* | Add or remove files in **ROM pages**. |
| *Model* needs the byte memory with settings `banks = 2` and `common_boundary = 65536` | Set both in **Byte memory**; see [Set the memory for a model]({{ site.baseurl }}/zxspectrum/byte-mem#set-the-ram-size). |

After the first two errors, the computer opens anyway, but the page reads `FFh` and the Spectrum does not start. Fix the
path in **Emulation → Settings...**, save it, and start emuStudio again. The other two errors stop the computer from
opening, so fix them in the configuration file. In automation, every error stops the start.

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

The [bus page]({{ site.baseurl }}/zxspectrum/zxspectrum-bus#memory-contention) explains contention and lists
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

The TC2048 has 48 KiB of RAM at the same addresses as the 48K. Port `0xF4` selects 8 KiB chunks from the cartridge and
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
[Beta 128 page]({{ site.baseurl }}/zxspectrum/zxspectrum-beta128) covers TRD images.

### Didaktik Gama ’89 memory

The Gama ’89 has 80 KiB of RAM. Bank 0 is at `0x4000`, and the upper 32 KiB switch between banks 1–2 and banks 3–4.
An 8255 parallel interface handles both the switch and the joysticks. Bit 0 of its port C selects the upper banks.
Address bits A5–A6 select the 8255 register when the low address byte matches `0x1F` under mask `0x9F`: port A at
`0x1F`, port B at `0x3F`, port C at `0x5F`, and the control register at `0x7F`.

## Use the built-in joysticks

Several models have joystick hardware on the main board. In emuStudio, the arrow keys and <kbd>Space</kbd> act as
that joystick when you select it in the toolbar of the display.

| Model | Toolbar choices | What the game reads |
| --- | --- | --- |
| Timex TC2048 | **Keyboard**, **Kempston** | Kempston bits on any port with A5 = 0 |
| Pentagon 128K | **Keyboard**, **Kempston** | Kempston bits on port `0x1F` while the TR-DOS ROM is not active |
| +2, +2A, +2B, +3 | **Keyboard**, **Joystick 1**, **Joystick 2** | Sinclair joystick keys: 6–0 for joystick 1, 1–5 for joystick 2 |
| Didaktik Gama ’89 | **Keyboard**, **Joystick 1**, **Joystick 2** | 8255 port A for joystick 1, port B for joystick 2 |
| ZX Spectrum 48K + AY | **Joystick** button | The separate [`kempston-joystick`]({{ site.baseurl }}/zxspectrum/kempston-joystick) device |

The other models have no joystick hardware. To use a built-in joystick:

1. Open the **ZX Spectrum ULA** window.
2. In its toolbar, select the joystick that the game expects.
   The keyboard focus returns to the display.
3. Use the arrow keys to move and <kbd>Space</kbd> to fire.

The game responds to the arrow keys. Select **Keyboard** to give the arrow keys and <kbd>Space</kbd> back to the
Spectrum keyboard.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 300px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/spectrum-sinclair-joystick.png" alt="Toolbar of the display of the Amstrad ZX Spectrum +2 with Joystick 1 selected">
</figure>

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **ZX Spectrum ULA**
in **Plugin windows** and press <kbd>Enter</kbd>. <kbd>F12</kbd> returns to the main screen. Press
<kbd>Shift</kbd>+<kbd>Tab</kbd> to reach the list below the picture, <kbd>Enter</kbd> to open it, and the arrow keys
to choose a joystick.

<figure class="guide-screenshot" style="--screenshot-width: 1173px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/spectrum-sinclair-joystick-terminal.png" alt="Bottom of the ULA window of the ZX Spectrum +2 in the terminal version with the volume and the list of joysticks">
  <span class="circle" style="left: 35.04%; top: 30.9%;" aria-hidden="true">1</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Joystick**. Choose **Keyboard**, **Joystick 1**, or **Joystick 2**. |

</div>
</div>

## Run tape and disk software

Spectrum software comes on tape or disk images. Tapes work on every model. Disk images need the +3 for DSK files or
the Pentagon for TRD files.

To load a tape:

1. In the **Emulator** tab, open **ZX Spectrum ULA** and **Audio tape player** with
   **Peripheral devices → Show device...**, then click **Run emulation**.
2. In [**Audio tape player**]({{ site.baseurl }}/zxspectrum/audiotape-player), choose the directory with your tapes and
   double-click a TAP or TZX file.
3. Start the loader. On 48K-style models, type `LOAD ""`. On the 128K and +2, choose **Tape Loader** from the start
   menu; on the +2A, +2B, and +3, choose **Loader**.
4. Click **Play** in the tape player.

The border flashes while the program loads, and the program starts when it is complete. The
[tape loading walkthrough]({{ site.baseurl }}/zxspectrum/software#loading-software-from-tape) shows the key sequence
for `LOAD ""`, and [Kontrabant]({{ site.baseurl }}/zxspectrum/software#kontrabant) is a complete example.

{: .warning }
A reset of the computer ejects the tape. If you click **Reset emulation**, load the tape again.

For disks, follow the device pages instead:

- On the +3, [mount a DSK image]({{ site.baseurl }}/zxspectrum/zxspectrum-plus3-disk#mount-and-load-a-disk) and
  choose **Loader**.
- On the Pentagon, [mount a TRD image]({{ site.baseurl }}/zxspectrum/zxspectrum-beta128#mount-a-trd-image-and-start-tr-dos)
  and choose **TR-DOS**.

{: .tip }
Match the software to the model. A 16K program must fit in 16 KiB, NTSC software expects the shorter 60 Hz frame,
and most 128K software needs the AY chip and paged memory.
