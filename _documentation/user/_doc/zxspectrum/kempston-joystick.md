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
3. Click **Joystick** in the toolbar of the ULA window. The button stays pressed.
4. Click the picture of the Spectrum. The arrow keys move and <kbd>Space</kbd> fires. Hold two arrows to move diagonally.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 660px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/zxspectrum-ula-toolbar.png" alt="Toolbar of the ULA window. The joystick button is the last one on the left side">
</figure>

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **ZX Spectrum ULA**
in **Plugin windows** and press <kbd>Enter</kbd>. <kbd>F12</kbd> returns to the main screen. Press
<kbd>Shift</kbd>+<kbd>Tab</kbd> to reach the **Joystick** checkbox and <kbd>Enter</kbd> to change it.

<figure class="guide-screenshot" style="--screenshot-width: 1083px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/zxspectrum-ula-toolbar-terminal.png" alt="Bottom of the ULA window in the terminal version with the volume and the Joystick checkbox">
  <span class="circle" style="left: 37.95%; top: 42.24%;" aria-hidden="true">1</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Joystick**. Turn it on to use the arrow keys and <kbd>Space</kbd> as the joystick. |

</div>
</div>

Click **Joystick** again to use the keys for typing, for example in BASIC or in the menu of a game.

{: .note }
When the window loses the focus, the joystick returns to the middle. Click the picture of the Spectrum to continue.

## Kempston Joystick Window

The window shows the state of the joystick. Use it to check your keys or a gamepad. To open it:

1. Select the **Emulator** tab.
2. In **Peripheral devices**, select **Kempston Joystick**.
3. Click **Show device...**. The keys work also in this window: press an arrow and the joystick moves.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 380px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/kempston-joystick.png" alt="Window of the Kempston joystick with its picture and the assigned keys">
  <span class="circle" style="left: 88%; top: 14%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 61.36%; top: 85.93%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 85.5%; top: 95.5%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Joystick**. It moves with the keys and the gamepad. Its button lights when you fire. |
| <span class="circle">2</span> | **Keys**. The key of each direction and of fire. [Change them](#change-the-keys) in the settings. |
| <span class="circle">3</span> | **Always on top**. Keep the window above the other windows. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal), select **Kempston Joystick**
in **Plugin windows** and press <kbd>Enter</kbd>. <kbd>Esc</kbd> closes the window.

<figure class="guide-screenshot" style="--screenshot-width: 462px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/kempston-joystick-terminal.png" alt="Kempston joystick window in the terminal version with a lamp for each direction and the assigned keys">
  <span class="circle" style="left: 70.45%; top: 29.79%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 97.73%; top: 47.54%;" aria-hidden="true">2</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Joystick**. The lamp of a direction, or of **Fire**, lights while you hold it. |
| <span class="circle">2</span> | **Keys**. The key of each direction and of fire. [Change them](#change-the-keys) in the settings. |

</div>
</div>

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

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

<figure class="guide-screenshot" style="--screenshot-width: 676px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/kempston-joystick-settings.png" alt="Settings of the Kempston joystick with the keys of four directions and fire">
  <span class="circle" style="left: 24.88%; top: 51.14%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 51.5%; top: 23.71%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 48.69%; top: 63.15%;" aria-hidden="true">3</span>
  <span class="circle" style="left: 88.71%; top: 95.65%;" aria-hidden="true">4</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **Kempston Joystick** under **Devices**. |
| <span class="circle">2</span> | **Keys**. The key of each direction and of fire. Click a button to set another key. |
| <span class="circle">3</span> | **Window**. Keep the window above others, and open it with the computer. |
| <span class="circle">4</span> | **Save**. Save the settings to the computer configuration file. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

In the [terminal version]({{ site.baseurl }}/application/main-window#change-settings-in-a-terminal), choose
**Settings** on the main screen and select **Kempston Joystick** in the list.

<figure class="guide-screenshot" style="--screenshot-width: 894px">
  <img src="{{ site.baseurl }}/assets/zxspectrum/kempston-joystick-settings-terminal.png" alt="Settings dialog in the terminal version with Kempston Joystick selected and its settings on the right side">
  <span class="circle" style="left: 20.23%; top: 68.34%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 25.34%; top: 42.66%;" aria-hidden="true">2</span>
  <span class="circle" style="left: 81.71%; top: 83.01%;" aria-hidden="true">3</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Plugin**. Select **Kempston Joystick** under **Devices**. |
| <span class="circle">2</span> | **Keys**. The key of each direction and of fire. Choose a button and press another key. |
| <span class="circle">3</span> | **Save**. Save the settings to the computer configuration file. |

</div>
</div>

### Configuration file

The same settings are in the `settings` of the device `kempston-joystick` in the computer configuration file. The easiest way
to find the name of a key is to set it in the dialog:

|---
|Name | Type | Default value | Valid values | Description
|-|:-----|-|-|-
|`up_key` | `string` | `"Up"` | Name of a key | Up
|`down_key` | `string` | `"Down"` | Name of a key | Down
|`left_key` | `string` | `"Left"` | Name of a key | Left
|`right_key` | `string` | `"Right"` | Name of a key | Right
|`fire_key` | `string` | `"Space"` | Name of a key | Fire
|---

For example, these settings use the letters W, S, A, D, and leave <kbd>Space</kbd> for fire:

```toml
settings = { up_key = "W", down_key = "S", left_key = "A", right_key = "D" }
```
