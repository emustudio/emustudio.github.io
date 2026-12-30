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
the command line, use `-cn NAME`, `-cf FILE`, or `-ci INDEX`. `-cl` lists the available names and indexes.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

![Open virtual computer dialog with the MITS Altair8800 configuration selected]({{ site.baseurl }}/assets/application/open-virtual-computer.png){: style="max-width: 900px; width: 100%; height: auto;" }

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Create new computer...**. Enter a name, then place and connect plugins in the schema editor. |
| <span class="circle">2</span> | **Delete computer**. Delete the selected computer configuration after confirmation. |
| <span class="circle">3</span> | **Edit computer...**. Change the selected virtual computer’s plugins, connections, and layout. |
| <span class="circle">4</span> | **Rename computer...**. Change the selected computer configuration’s name. |
| <span class="circle">5</span> | **Save schema image...**. Export the computer schema as a PNG image. |
| <span class="circle">6</span> | **Virtual computers**. Select a virtual computer to preview it. Double-click it or press <kbd>Enter</kbd> to open it. |
| <span class="circle">7</span> | **Computer schema**. See how the plugins are connected. Hold <kbd>Ctrl</kbd> and turn the mouse wheel to zoom. |
| <span class="circle">8</span> | **Fit the computer schema**. Zoom to see the whole schema (<kbd>Ctrl+0</kbd>). |
| <span class="circle">9</span> | **Computer details**. Read about the computer, open its user documentation, and check the settings of its plugins. |
| <span class="circle">10</span> | **Exit**. Close the dialog without opening a virtual computer. |
| <span class="circle">11</span> | **Open**. Open the selected virtual computer. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

The [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal) offers only the list of computers.
To create, edit, or rename a computer, use the graphical version or edit its [configuration file]({{ site.baseurl
}}/application/configuration-file).

<figure class="guide-screenshot" style="--screenshot-width: 372px">
  <img src="{{ site.baseurl }}/assets/application/open-computer-terminal.png" alt="Open computer dialog of the terminal version with the list of virtual computers">
  <span class="circle" style="left: 44.5%; top: 36.9%;" aria-hidden="true">1</span>
  <span class="circle" style="left: 65.7%; top: 93.7%;" aria-hidden="true">2</span>
</figure>

{: .list .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Virtual computers**. Select a computer with the arrow keys and press <kbd>Enter</kbd> to open it. |
| <span class="circle">2</span> | **Cancel**. Close emuStudio without opening a computer. <kbd>Esc</kbd> does the same. |

</div>
</div>

The **Virtual computers** list shows the virtual computers from the selected
[configuration root]({{ site.baseurl }}/application/configuration-file#configuration-and-plugin-roots).

The details below the schema start with the name and description of the virtual computer. **User documentation** opens
its guide in a web browser when the computer config file has a link. A table for each plugin follows, with its name,
file, and plugin settings. Drag the dividers to change the space for the list, schema, and details.

To change what you see here, click **Edit computer...** and continue with the
[schema editor]({{ site.baseurl }}/application/computer-schema).
