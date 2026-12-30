---
layout: default
title: Computer schema
nav_order: 4
parent: emuStudio Application
permalink: /application/computer-schema
---

{% include analytics.html category="Application" %}

# Computer schema

A computer schema shows the plugins of a virtual computer and their connections. Each box is a compiler, CPU, memory, or
device plugin. Arrows show which plugins use each other's contexts.

This page first describes the Schema Editor window. The next sections show how to place plugins, change their settings,
and connect them. The last section assigns abstract tapes to their roles in the RAM and RASP computers.

## Open the Schema Editor

1. Open the [Open virtual computer dialog]({{ site.baseurl }}/application/opening-computer).
2. Select a virtual computer and click **Edit computer**, or click **Create new computer** and enter a name.
   The Schema Editor opens.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

![Schema Editor with the RAM computer and the selected RAM CPU]({{ site.baseurl }}/assets/application/computer-schema-editor.png)

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

The [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal) has no schema editor. Create the
computer in the graphical version, or edit its [configuration file]({{ site.baseurl }}/application/configuration-file)
in a text editor. Both versions open the same computers.

</div>
</div>

The window has three parts:

- **Plugins** on the left is the library of plugins you can place.
- **Computer schema** in the center is the canvas. Its toolbar has tools for connecting and deleting, the grid, and the zoom.
- The right side shows the settings and connections of the selected plugin. If no plugin is selected, it shows
  the **Description** and **Documentation URL** of the computer, and you can edit both.

Hold the pointer over a toolbar button to see what it does. The **−** and **+** buttons in the headings collapse and
expand the side panes.

Click **Save & Close** to keep your changes. The editor writes them to the computer config file.

{: .warning}
Closing the window in any other way discards your changes without asking. Only the grid settings are kept, because they
belong to the application.

## Place and move plugins

A virtual computer can have one compiler, one CPU, one memory, and any number of devices.

To place a plugin:

1. Find it in **Plugins**. **Search plugins** looks in the names, descriptions, types, and categories.
2. Drag the plugin onto the canvas, or click it and then click a place on the canvas. Its box appears there.

A new compiler, CPU, or memory replaces the old one and takes over its connections. To replace a device, delete the old one,
place the new one, and connect it again.

To arrange the schema, make sure no tool is active in the toolbar. Then use the mouse and keyboard:

| Action | Result |
| --- | --- |
| Drag a box | Moves the plugin |
| Drag the border of a box | Resizes the box |
| Drag across an empty area | Selects the boxes and lines inside |
| <kbd>Ctrl</kbd> or <kbd>Shift</kbd> and click | Adds an item to the selection |
| <kbd>Delete</kbd> | Deletes the selected items |
| <kbd>Esc</kbd> | Turns off the active tool |

## Edit plugin settings

Select a plugin on the canvas. The **Settings** table on the right lists its settings. A setting without a stored value
shows its default.

- To change a value, edit it in the table.
- To return to the default, select the setting and click **Remove**.
- To change a list, or to see all settings in one window, click **Edit…**. Double-clicking the plugin's box opens the same
  window.

The settings belong to this one plugin in this computer. Another computer with the same plugin keeps its own values.

## Connect plugins

A connection lets one plugin use the contexts of another. The arrow points from the plugin that uses a context to
the plugin that provides it. A connection in both directions has an arrow at each end.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

![A bidirectional connection between the 8080 CPU and byte memory]({{ site.baseurl }}/assets/application/cpu-memory-connection.png)

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

The [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal) has no schema editor. In the
[configuration file]({{ site.baseurl }}/application/configuration-file), each connection is one `[[connections]]` table.
For a connection in both directions, set `bidirectional = true`.

</div>
</div>

To connect two plugins:

1. If both plugins use each other, turn on **New connections go in both directions** in the toolbar.
2. Click **Draw a connection** in the toolbar.
3. Click the plugin that uses the context. A line follows the pointer.
4. Optionally, click empty places on the canvas to lead the line around other boxes.
5. Click the plugin that provides the context. The connection appears and the tool turns off.

Two plugins can have only one connection. To switch it between one and both directions later, select one of the plugins and use **Both?** in
the **Connections** table.

To change the shape of a line, drag it to add a point. Drag a point to move it, or right-click the point to remove it.

### Fix connection problems

A plugin with a problem has a **!** badge on its box. Select the plugin and read the messages below the **Connections**
table. For example, *Registers is not connected* on the RAM CPU means that the storage tape is missing.

You can save a schema with problems, but the computer might not open until you fix them.

### Set connection IDs

Some plugins use several connections of the same kind. Connection IDs tell them apart. Each end of a connection has an ID,
and most connections keep `default` at both ends. The canvas shows any other ID beside the line.

To set an ID:

1. Double-click the connection line. The **Connection** dialog shows the ID at each plugin.
2. Choose an ID that the plugin offers, or type it. An ID starts with a lowercase letter and has up to 32 lowercase
   letters, digits, or hyphens.
3. Click **OK**. The ID appears beside the line.

You can also edit the IDs under **From port** and **To port** in the **Connections** table.

## Assign tape roles in RAM and RASP

The RAM and RASP computers use several abstract tapes. The CPU finds each tape by the connection ID at the CPU's end.
The order of the tapes in the config file doesn't matter.

| Computer | Tape | ID at the CPU |
| --- | --- | --- |
| RAM | Registers (storage) | `storage` |
| RAM | Input tape | `input` |
| RAM | Output tape | `output` |
| RASP | Input tape | `input` |
| RASP | Output tape | `output` |

The bundled computers already have these IDs. In your own computer, connect each tape with the CPU in both directions and
[set the ID](#set-connection-ids) at the CPU. Keep `default` at the tape.

In the computer config file, the IDs are the `from_port` and `to_port` keys of a connection. A missing key means `default`.
In this example, the CPU is at the `to` end, so its ID is in `to_port`:

```toml
[[connections]]
from = "ID of the tape"
to = "ID of the CPU"
to_port = "input"
bidirectional = true
points = []
```

{: .warning}
Without these IDs, the computer doesn't open. The error message names the missing ID, for example `storage`.
