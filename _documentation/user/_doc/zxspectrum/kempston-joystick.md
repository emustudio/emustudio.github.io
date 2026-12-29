---
layout: default
title: Device "kempston-joystick"
nav_order: 10
parent: ZX Spectrum
permalink: /zxspectrum/kempston-joystick
---

{% include analytics.html category="ZXSpectrum" %}

# Kempston Joystick

The Kempston interface was the most common joystick add-on for the 48K Spectrum. Games read it from the port `0x1F` (31). The
`kempston-joystick` plugin adds it to **ZX Spectrum 48K + AY**. This page shows how to play with the keyboard or a gamepad,
how to check the joystick, and how to change its keys. The plugin provides:

- **Keyboard**. The arrow keys and <kbd>Space</kbd> work as the joystick.
- **Gamepad on Linux**. The first readable `/dev/input/js*` device works together with the keyboard.
- **Your own keys**. Any key can be a direction or fire.
- **Picture of the joystick**. A window shows what the game sees.

Other models have joysticks on the main board and do not need this plugin; see
[Use the built-in joysticks]({{ site.baseurl }}/zxspectrum/models#use-the-built-in-joysticks).

![Kempston joystick interface for the ZX Spectrum]({{ site.baseurl }}/assets/zxspectrum/kempston-interface.jpg)

*Kempston joystick interface. [Photo by StuartBrady](https://commons.wikimedia.org/wiki/File:Kempston_joystick_interface.jpeg)
(public domain).*

## Original manuals

The Kempston interface had no separate manual. These references cover the Spectrum and its joystick ports:

- [Sinclair ZX Spectrum BASIC Programming manual](https://www.worldofspectrum.net/ZXBasicManual/index.html)
- [Sinclair and Amstrad user guides and service manuals](https://worldofspectrum.org/faq/resources/documents.htm)
- [ZX Spectrum model, bus, timing, and peripheral reference](https://sinclair.wiki.zxnet.co.uk/wiki/ZX_Spectrum)

## Play with the keyboard

The keys move the joystick only when you switch it on in the ULA window. To play:

1. Open the [ULA window]({{ site.baseurl }}/zxspectrum/zxspectrum-ula#display-window) and load a game with Kempston
   support.
2. Choose **Kempston** in the menu of the game.
3. Click **Joystick** in the toolbar of the ULA window (mark **5**). The button stays pressed.
4. Click the picture of the Spectrum. The arrow keys move and <kbd>Space</kbd> fires. Hold two arrows to move diagonally.

![Toolbar of the ULA window with the joystick button marked 5]({{ site.baseurl }}/assets/zxspectrum/zxspectrum-ula-toolbar.png){: style="max-width: 660px; width: 100%; height: auto;" }

Click **Joystick** again to use the keys for typing, for example in BASIC or in the menu of a game.

{: .note }
When the window loses the focus, the joystick returns to the middle. Click the picture of the Spectrum to continue.

## Kempston Joystick Window

The window shows the state of the joystick. Use it to check your keys or a gamepad. To open it:

1. Select the **Emulator** tab.
2. In **Peripheral devices**, select **Kempston Joystick**.
3. Click **Show device...**. The keys work also in this window: press an arrow and the joystick moves.

![Window of the Kempston joystick with its picture and the assigned keys]({{ site.baseurl }}/assets/zxspectrum/kempston-joystick.png){: style="max-width: 380px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Joystick**. It moves with the keys and the gamepad. Its button lights when you fire. |
| <span class="circle">2</span> | **Keys**. The key of each direction and of fire. [Change them](#change-the-keys) in the settings. |
| <span class="circle">3</span> | **Always on top**. Keep the window above the other windows. |

## Play with a gamepad on Linux

A gamepad works together with the keyboard, and the game sees both. To use one:

1. Connect the gamepad. Linux must provide it as a readable device, for example `/dev/input/js0`.
2. Open the **Kempston Joystick** window and move the gamepad. The picture moves too.
3. Choose **Kempston** in the game and click **Joystick** in the ULA window.
4. Keep the focus in the ULA window. The first two axes move and the first button fires.

emuStudio uses the first device that it can read. You can connect the gamepad at any time.

{: .note }
The support of gamepads has not been tested with a real one yet.

## Check the joystick in BASIC

BASIC reads the joystick by `IN 31`, so it shows the same value as a game sees. The program waits two seconds, so that you
have time to move the joystick:

1. Type `PAUSE 100: PRINT IN 31`. Press <kbd>M</kbd> for `PAUSE`, <kbd>Ctrl</kbd>+<kbd>Z</kbd> for the colon, and
   <kbd>P</kbd> for `PRINT`. For `IN`, press <kbd>Shift</kbd>+<kbd>Ctrl</kbd>, release both keys, and press
   <kbd>Ctrl</kbd>+<kbd>I</kbd>.
2. Click **Joystick** in the ULA window and then click the picture.
3. Press <kbd>Enter</kbd>, then hold an arrow until a number appears.

The number tells which controls are active:

| Control | Value |
|---|---|
| None | 0 |
| Right | 1 |
| Left | 2 |
| Down | 4 |
| Up | 8 |
| Fire | 16 |

The values add together. For example, up with fire gives 24.

## Configuration

The settings assign keys of your keyboard to the joystick. The changes take effect when you open the computer next time.

<span id="change-the-keys"></span>

### Change the keys

1. Choose **Emulation → Settings...** and select **Kempston Joystick**.
2. Click the button with a key, then press the new key. The button shows its name.
3. Click **Save** and open the computer again. The **Kempston Joystick** window shows the new keys.

![Settings of the Kempston joystick with the keys of four directions and fire]({{ site.baseurl }}/assets/zxspectrum/kempston-joystick-settings.png){: style="max-width: 764px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **Kempston Joystick** under **Devices**. |
| <span class="circle">2</span> | **Keys**. The key of each direction and of fire. Click a button to set another key. |
| <span class="circle">3</span> | **Window**. Keep the window above others, and open it with the computer. |
| <span class="circle">4</span> | **Save**. Save the settings to the computer configuration file. |

### Configuration file

The same settings are in the `settings` of the device `kempston-joystick` in the computer configuration file. The easiest way
to find the name of a key is to set it in the dialog:

|---
|Name | Default value | Valid values | Description
|-|-|-|-
|`up_key` | `"Up"` | Name of a key | Up
|`down_key` | `"Down"` | Name of a key | Down
|`left_key` | `"Left"` | Name of a key | Left
|`right_key` | `"Right"` | Name of a key | Right
|`fire_key` | `"Space"` | Name of a key | Fire
|---

For example, these settings use the letters W, S, A, D, and leave <kbd>Space</kbd> for fire:

```toml
settings = { up_key = "W", down_key = "S", left_key = "A", right_key = "D" }
```
