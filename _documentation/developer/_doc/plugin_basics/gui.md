---
layout: default
title: GUI
nav_order: 5
parent: Plugin basics
permalink: /plugin_basics/gui
---

{% include analytics.html category="developer" %}

# GUI

A plugin describes its windows with the package [`net.emustudio.emulib.ui`][ui]{:target="_blank"} and emuStudio draws
them. In the graphical user interface it draws them with Swing, and in a terminal it draws them with characters. The
plugin code is the same for both and does not use Swing or AWT.

This page starts with one window, then describes layout, threads, screens of devices, and dialogs.

## Make a window

Memories and devices can have one main window. Follow these steps to add it:

1. Return `true` from `isGuiSupported()`.
2. Create the window in `showGUI()` when it is called for the first time.
3. Call `show()` on the window every time. It opens the window, or brings it to the front.

The SSEM display does exactly this:

{:.code-example}
```java
@Override
public void showGUI() {
    if (window == null) {
        window = applicationApi.getGUI().window(getDescriptor().getTitle());
        crt.attach(window.textScreen(Crt.COLUMNS, Crt.ROWS).grow());
    }
    window.show();
}
```

emuStudio calls `showGUI()` when users open the device or the memory, and at the start of automation with a GUI. A closed
window keeps its widgets with their values, so the next `show()` opens it with the current content. emuStudio closes
windows of plugins together with the computer.

Do not depend on the window: the computer can run without it, and in automation without a GUI nobody calls `showGUI()`.

## Lay out widgets

A window is a container. Its methods add widgets and return them, and widgets return themselves from their setters, so
the calls chain. This is the main part of the window of the SSEM memory:

{:.code-example}
```java
this.window = applicationApi.getGUI().window(title);

Toolbar toolbar = window.toolbar();
toolbar.button("Load image", this::loadImage)
        .icon(MemoryWindow.class.getResource("icons/open-file.svg"))
        .shortcut(Key.ctrl('O'))
        .tooltip("Load a memory image (.bssem) and reset the CPU to its start");
toolbar.button("Dump", this::dump)
        .icon(MemoryWindow.class.getResource("icons/save.svg"))
        .shortcut(Key.ctrl('S'))
        .tooltip("Save the memory as a memory image (.bssem) or as text (.txt)");
toolbar.separator();
toolbar.button("Erase", memory::clear)
        .icon(MemoryWindow.class.getResource("icons/erase-memory.svg"))
        .tooltip("Set all bits to 0");

MemoryTableModel model = new MemoryTableModel(memory);
Table table = window.table(model).grow().tooltip("Double click or Enter on a bit inverts it");
table.onOpen(model::toggleBit);
memory.addMemoryListener((from, to) -> table.update());
```

There are no positions or sizes in pixels. A container puts widgets below each other, and free space belongs to widgets
marked with `grow()`. Other containers change the arrangement:

{:.table-responsive}
{:.table .table-stripped}
|---
| Container | Arrangement
|-|-
| `row()`, `column()` | Widgets next to each other, or below each other
|---
| `grid(columns)`, `tiles(columns)` | Widgets in a table with the given number of columns
|---
| `section(title)` | Group with a title
|---
| `tabs()`, `stack()` | More pages in one place, one of them visible
|---
| `splitRow()`, `splitColumn()` | Two parts with a movable divider
|---
| `scroll()` | Content which can be larger than the window
|---
| `toolbar()` | Buttons with icons
|===

Containers offer these widgets:

- `label`, `image`, `lamp`, and `progress` show something,
- `button`, `toggle`, `toggleButton`, `choice`, and `slider` react to a click,
- `textField`, `comboField`, `numberField`, and `textArea` accept text,
- `table` and `listBox` show many items,
- `textScreen` and `pixelScreen` are screens of emulated devices.

Icons are SVG files in the plugin JAR. Give each button a text even if it has an icon, because a terminal cannot show
icons.

### Show a table

A table asks its [TableModel][tableModel]{:target="_blank"} for the texts of visible cells. The model computes them from
the current data of the plugin and keeps no copy. The model of the SSEM memory reads the memory with `peekWord`, which
has no side effects:

{:.code-example}
```java
@Override
public String getText(int row, int column) {
    int word = memory.peekWord(row);
    switch (column) {
        case COLUMN_LINE:
            return String.format("%02d", row);
        case COLUMN_HEX:
            return Numbers.formatHex(word, 32);
        case COLUMN_DEC:
            return Numbers.formatSigned(word, 32);
        // ...
    }
}
```

When data change, call `table.update()`. The table then reads visible cells again, so the size of the memory does not
matter. If `isEditable` returns `true`, users can edit the cell, and the table passes the new text to `setText`. Throw
`IllegalArgumentException` if the text is wrong. Users see its message and the cell keeps the old text.

## Know your threads

Two rules cover all of the package:

- *Callbacks, table models, and `showGUI()` run on the UI thread.* They must be fast, because all windows wait for them.
  Start a thread for long work, such as reading a large file.
- *Methods of windows and widgets can be called from any thread.* They only remember the new state, and emuStudio draws
  it at most 60 times per second. A device can change a lamp for every byte it receives.

Methods with names such as `onOpen` or `onChange` set a callback. A widget has one callback of each kind, and another
call replaces it. Callbacks tell what users did: a change made by the plugin does not call them.

## Emulate a screen

Displays of emulated devices use one of two widgets.

**Text screen** is a grid of characters with colors, for terminals and text displays. The SSEM display has 32 × 16
characters, and draws two lines of the memory in each row with half blocks. `put` writes characters, `scroll` moves
rows, and `cursor` places the cursor. `font` sets a font of the original device.

**Pixel screen** is a picture of a given size. `draw` takes all pixels as an array of `0xRRGGBB` colors, once per frame
of the emulated display.

Both scale to the size of the window and accept keys with `onKey`. A [KeyListener][keyListener]{:target="_blank"} gets
presses and releases, so it can emulate a keyboard matrix. Return `true` for keys which the device used; the others keep
their usual meaning.

## Ask and inform the user

Use `applicationApi.getDialogs()` for messages, questions, and selection of files. Answers are `Optional`, empty when
users cancel the dialog:

{:.code-example}
```java
private void dump() {
    Dialogs dialogs = applicationApi.getDialogs();
    dialogs.saveFile(TITLE_DUMP, null, MemoryImage.DUMP_TYPES).ifPresent(file -> {
        try {
            image.dump(file);
        } catch (IOException e) {
            dialogs.showError("Cannot save " + file + ": " + e.getMessage(), TITLE_DUMP);
        }
    });
}
```

If these are not enough, build your own dialog with `getGUI().dialog(title)`. It has the same widgets as a window, and
its `show()` waits until users close it.

In automation nobody can answer. Messages go to the log, questions return `CANCEL` or an empty value at once, and your
own dialogs do not open.

[ui]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/ui/package-summary.html
[tableModel]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/ui/TableModel.html
[keyListener]: {{ site.baseurl }}/emulib_javadoc/net/emustudio/emulib/ui/KeyListener.html
