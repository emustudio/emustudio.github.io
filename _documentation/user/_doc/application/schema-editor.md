---
layout: default
title: Computer schema
nav_order: 4
parent: emuStudio Application
permalink: /application/computer-schema
---

{% include analytics.html category="Application" %}

# Computer schema

Use the Schema Editor to choose a virtual computer's compiler, CPU, memory, and devices. The plugin library is on the
left, the canvas is in the center, and the selected plugin's settings and connections are on the right.

A computer schema shows the visual layout of a virtual computer’s plugins and their connections. Each box represents
a compiler, CPU, memory, or device plugin. Arrows show which plugins can access each other's contexts.

In the [Open virtual computer dialog]({{ site.baseurl }}/application/opening-computer), select a virtual computer and click
**Edit computer**, or click **Create new computer** to start a new computer configuration.

Use **Plugins** and **Details** to show or hide either side pane. Use **Fit** to see the whole schema, and **−** and
**+** to adjust the zoom. The **Grid** and spacing controls set snapping on the canvas.

## Place and move plugins

A virtual computer can have one compiler, one CPU, one memory plugin, and multiple devices. Search for a plugin by
name, purpose, or tag. Drag it onto the canvas, or select it and click where you want it.

Placing a compiler, CPU, or memory plugin replaces the existing plugin of that type and keeps its connections.
To replace a device, select it on the canvas, click **Replace plugin…**, choose a replacement, and click the canvas.
An unavailable plugin's box shows its JAR name. Its settings and connections stay available while you review or replace it.

With no drawing tool active, drag boxes to move them, or drag their borders to resize them. Drag across an empty area
to select several boxes and lines. Hold <kbd>Ctrl</kbd> or <kbd>Shift</kbd> and click boxes to extend a selection. Press <kbd>Delete</kbd>
to remove selected items. Press <kbd>Esc</kbd> to cancel an active tool.

Use **Save & Close** to keep schema changes. Closing the editor with the window's close button discards unsaved schema
changes; grid preferences are application settings and take effect immediately.

## Edit instance settings

Select a plugin on the canvas to open its settings. Edit a value in the table or use **Edit TOML…** for lists and
tables. **Add setting…** offers the declared keys that have no stored value. The editor displays existing
undeclared values as read-only and preserves them. **Save & Close** writes the edits to this instance in the
computer config file.

## Connect plugins

A connection grants the source plugin access to contexts published by the destination plugin. The arrow points from
the plugin requesting access to the plugin providing it. A bidirectional connection permits access in both directions.

![A bidirectional connection between the 8080 CPU and byte memory]({{ site.baseurl }}/assets/application/cpu-memory-connection.png)

The **Connections** section lists what the selected plugin needs. For a missing connection, preview a matching
provider on the canvas and choose **Apply connection**. If the schema has no match, **Find provider…** opens the
library for that requirement. A known mismatch stays visible with an explanation. An **Unverified** plugin remains
selectable. **Context match** confirms the declared context lookup. emuStudio checks I/O port ownership when the
computer starts.

You can wire plugins manually and save the schema when warnings remain.

1. Choose **Wire**. Turn on **Both directions** if both plugins need access.
2. Click the first plugin. A temporary line follows the pointer.
3. Click any intermediate points, then click the destination plugin. The connection appears in the schema.
4. Choose **Save & Close** to keep the connection. Press <kbd>Esc</kbd> to cancel an unfinished line.

With no drawing tool active, drag an intermediate point to move it. Drag a line segment to add another point, or
right-click an existing point to remove it.

### Keep tape roles stable

The bundled RAM and RASP computers bind each tape role to a specific device instance. You can reorder the devices
in the computer's TOML file and each tape keeps its role. The schema editor checks and saves these bindings.

To add a binding in a custom computer, edit the corresponding `[[connections]]` entry in its TOML file. For example,
on the RASP output connection with the tape at `from` and the CPU at `to`, add the following:

```toml
[[connections.context_bindings]]
requester = "to"
interface = "net.emustudio.plugins.device.abstracttape.api.AbstractTapeContext"
required_index = 1
provided_index = 0
```

`requester` identifies the CPU endpoint. Use `"from"` when the CPU is the connection's source. A connection must
be bidirectional for a requester at `to`. The `required_index` comes from the CPU's descriptor, and
`provided_index` comes from the tape's descriptor. Abstract tape uses provider index `0` for every instance.

| Computer | Required indexes |
| --- | --- |
| RAM | `0` storage, `1` input, `2` output |
| RASP | `0` input, `1` output |

Existing configurations without bindings continue to select tapes by device order.
