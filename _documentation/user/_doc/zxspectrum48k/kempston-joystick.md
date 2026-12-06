---
layout: default
title: Kempston Joystick
nav_order: 10
parent: ZX Spectrum 48K
permalink: /zxspectrum48k/kempston-joystick
---

{% include analytics.html category="ZXSpectrum48K" %}

# Kempston Joystick

**ZX Spectrum 48K + AY** includes a Kempston Joystick. Play compatible games with your keyboard or a gamepad on Linux.

## Play with the keyboard

1. Open the [Spectrum display]({{ site.baseurl }}/zxspectrum48k/zxspectrum-ula#display-window) and load a game that supports Kempston.
2. Select **Kempston** in the game's control menu.
3. Click the joystick icon on the display toolbar (marked **4** below). Its tooltip changes from **Enable joystick** to **Disable joystick**.
4. With the display focused, use the **arrow keys** to move and **Space** to fire. Hold two directions to move diagonally.

![Spectrum display toolbar with the joystick button marked 4]({{ site.baseurl }}/assets/zxspectrum48k/zxspectrum-ula-toolbar.png){: style="max-width: 151px; width: 100%; height: auto;" }

Click **Disable joystick** to return the bound keys to the Spectrum keyboard for BASIC or game menus.
Moving focus away from the display clears held joystick input. Joystick control resumes when the display regains focus.

## Change the keys

1. In **Emulator → Peripheral devices**, select **Kempston Joystick** and click **Show settings…**.
2. In **Kempston Joystick Settings**, select a field and press the key to assign to it.
3. Click **OK** to save the bindings.

![Kempston Joystick Settings with the arrow keys and Space assigned]({{ site.baseurl }}/assets/zxspectrum48k/kempston-joystick-settings.png){: style="max-width: 274px; width: 100%; height: auto;" }

You can also edit the `[DEVICE.settings]` table for `kempston-joystick` in `config/ZxSpectrum48K.toml` before opening the
computer. The values are Java key codes. This example shows the defaults.

```toml
[DEVICE.settings]
rightKey = 39
leftKey = 37
downKey = 40
upKey = 38
fireKey = 32
```

## Play with a gamepad on Linux

1. Connect a gamepad. Linux must expose it as a readable joystick device such as `/dev/input/js0`.
2. Select **Kempston** in the game and enable the joystick on the display toolbar.
3. Keep the display focused. Use the controller's first two axes for horizontal and vertical movement and its first button to fire.

emuStudio automatically uses the first readable joystick device. Physical gamepads have yet to be verified.

## Check input in BASIC

Enter `PRINT IN 31` in Sinclair BASIC with the joystick disabled. Before pressing Enter, enable the joystick and hold
the control you want to check. The reading is `0` at rest, `1` for right, `2` for left, `4` for down, `8` for up, and
`16` for fire. Held controls add together. For example, up and fire give `24`.
