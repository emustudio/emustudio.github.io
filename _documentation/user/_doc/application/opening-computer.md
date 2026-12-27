---
layout: default
title: Opening a virtual computer
nav_order: 3
parent: emuStudio Application
permalink: /application/opening-computer
---

{% include analytics.html category="Application" %}

# Opening a virtual computer

Choose a bundled virtual computer or one you configured. Its computer config file lists the plugins, their settings, and their connections. The chooser previews the computer schema before you open it.

Available virtual computers include [MITS Altair8800]({{ site.baseurl }}/altair8800/),
[ZX Spectrum]({{ site.baseurl }}/zxspectrum/),
[Space Invaders]({{ site.baseurl }}/spaceinvaders/),
[IBM PC/XT (5160)]({{ site.baseurl }}/ibmpcxt/),
[BrainDuck]({{ site.baseurl }}/brainduck/),
[RAM]({{ site.baseurl }}/ram/),
[RASP]({{ site.baseurl }}/rasp/), and
[SSEM]({{ site.baseurl }}/ssem/).

Running emuStudio without a virtual computer selection opens the **Open virtual computer** dialog. To select a virtual computer from
the command line, use `-cn NAME`, `-cf FILE`, or `-ci INDEX`; `-cl` lists the available names and indexes.

![Open virtual computer dialog with the MITS Altair8800 configuration selected]({{ site.baseurl }}/assets/application/open-virtual-computer.png){: style="max-width: 900px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Create new computer**. Enter a name, then place and connect plugins in the schema editor. |
| <span class="circle">2</span> | **Delete computer**. Delete the selected computer configuration after confirmation. |
| <span class="circle">3</span> | **Edit computer**. Change the selected virtual computer’s plugins, connections, and layout. |
| <span class="circle">4</span> | **Rename computer**. Change the selected computer configuration’s name. |
| <span class="circle">5</span> | **Save schema image**. Export the computer schema as a PNG image. |
| <span class="circle">6</span> | **Virtual computers**. Select a virtual computer to preview its computer schema. Double-click it or press Enter to open it. |
| <span class="circle">7</span> | **Plugin details**. Review what each plugin does, open its user documentation, and check plugin JAR paths and plugin settings below the schema preview. |
| <span class="circle">8</span> | **Open computer**. Load the selected virtual computer. |
| <span class="circle">9</span> | **Exit**. Close the chooser. |

The **Virtual computers** list on the left shows the virtual computers from the selected
[configuration root]({{ site.baseurl }}/application/configuration-file#configuration-and-plugin-roots).
Select a virtual computer to preview its computer schema on the right. Drag the divider to change the space available to the list and
preview.

The panel below the schema has a section for each plugin of the selected virtual computer. The section shows the plugin title and
description, a **User documentation** button when the plugin has documentation, and the plugin name, plugin JAR path, and plugin
settings. When emuStudio cannot load a plugin, its section explains why. The panel's divider adjusts the space shared with the
schema preview. Use **Edit computer** to change the computer configuration.

Click **Open computer**, double-click the selected entry, or press <kbd>Enter</kbd> to load it. **Exit** closes the dialog
without opening a virtual computer.
