---
layout: default
title: Device "kempston-joystick"
nav_order: 10
parent: ZX Spectrum
permalink: /zxspectrum/kempston-joystick
---

{% include analytics.html category="ZXSpectrum" %}

# Kempston Joystick

The Kempston interface was the most common joystick add-on for the 48K Spectrum. Games read it from port `0x1F`
(`31`). The `kempston-joystick` plugin adds it to **ZX Spectrum 48K + AY** and provides:

- **Keyboard play.** The arrow keys and <kbd>Space</kbd> act as the joystick by default.
- **Gamepad play on Linux.** The first readable `/dev/input/js*` device works alongside the keyboard.
- **Configurable keys.** Assign any key to each direction and to fire.

Other models have joystick hardware on the main board, so they don't use this plugin. See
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

The joystick takes over the bound keys only while you enable it in the display toolbar. To play:

1. Open the [Spectrum ULA display]({{ site.baseurl }}/zxspectrum/zxspectrum-ula#display-window) and load a game
   that supports Kempston.
2. Select **Kempston** in the game's control menu.
3. Click the joystick button in the display toolbar (mark **4**). Its tooltip changes from **Enable joystick** to
   **Disable joystick**.
4. With the display focused, use the arrow keys to move and <kbd>Space</kbd> to fire. Hold two directions to move
   diagonally.

![Spectrum display toolbar with the joystick button marked 4]({{ site.baseurl }}/assets/zxspectrum/zxspectrum-ula-toolbar.png){: style="max-width: 151px; width: 100%; height: auto;" }

Click **Disable joystick** to return the keys to the Spectrum keyboard for BASIC or game menus.

{: .note }
Moving focus away from the display releases all held directions. Joystick input resumes when the display gets focus
again.

## Play with a gamepad on Linux

A gamepad works together with the keyboard; the game sees both. To use one:

1. Connect the gamepad. Linux must expose it as a readable joystick device, such as `/dev/input/js0`.
2. Select **Kempston** in the game and enable the joystick in the display toolbar.
3. Keep the display focused. The first two axes move the joystick and the first button fires.

emuStudio uses the first readable `js` device it finds.

{: .warning }
Gamepad support hasn't been tested with physical controllers yet.

## Check input in BASIC

A BASIC `IN` reads the interface directly, so it confirms which controls the game sees:

1. With the joystick disabled, type `PRINT IN 31` in Sinclair BASIC.
2. Enable the joystick and hold the control you want to check.
3. Press <kbd>Enter</kbd>.

The screen shows the reading:

| Control | Value |
|---|---|
| None | `0` |
| Right | `1` |
| Left | `2` |
| Down | `4` |
| Up | `8` |
| Fire | `16` |

Held controls add together. For example, up and fire give `24`.

## Configuration

The settings assign host keys to the five joystick controls.

<span id="change-the-keys"></span>

### Change the keys

1. In **Emulator → Peripheral devices**, select **Kempston** and click **Show settings…**. The **Kempston Joystick
   Settings** dialog opens.
2. Select a field, then press the key to assign to it.
3. Click **OK**.

The new keys work immediately. Click **Cancel** to keep the old keys.

<figure class="guide-screenshot" style="--screenshot-width: 450px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/kempston-joystick-settings.png" alt="Kempston Joystick Settings with the arrow keys and Space assigned">
  <span class="circle" style="left: 14%; top: 31%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 14%; top: 79%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 63%; top: 92%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
| --- | --- |
| <span class="circle">1</span> | **Right**, **Left**, **Down**, and **Up**. Select a field and press the key for that direction. |
| <span class="circle">2</span> | **Fire**. Select the field and press the fire key. |
| <span class="circle">3</span> | **OK**. Save the keys. |

### Computer config file settings

The dialog stores the keys in the `kempston-joystick` settings of `config/ZxSpectrum48K.toml`. You can also edit
them there before opening the computer. The values are Java key codes; this example shows the defaults:

```toml
[DEVICE.settings]
rightKey = 39
leftKey = 37
downKey = 40
upKey = 38
fireKey = 32
```

| Setting | Default | Description |
| --- | --- | --- |
| `downKey` | `40` | Down key (Java key code). Type is integer. |
| `fireKey` | `32` | Fire key (Java key code). Type is integer. |
| `leftKey` | `37` | Left key (Java key code). Type is integer. |
| `rightKey` | `39` | Right key (Java key code). Type is integer. |
| `upKey` | `38` | Up key (Java key code). Type is integer. |
