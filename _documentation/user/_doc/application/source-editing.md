---
layout: default
title: Source editing
nav_order: 6
parent: emuStudio Application
permalink: /application/source-editing
---

{% include analytics.html category="Application" %}

# Source editing

Use **File** to manage source tabs and **Edit** to work in the focused source view. Choose a command for the current selection, or use the line and navigation commands at the caret.

The **Edit** menu provides column selection, text transformation, go-to-line, display, and split-view commands.
Commands act on the focused source view.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

![Edit menu with numbered controls for text editing, column selection, navigation, and editor views]({{ site.baseurl }}/assets/application/source-edit-menu.png){: style="max-width: 350px; width: 100%; height: auto;" }

{: .control-list .screenshot-controls}
| Mark | Explanation |
|:--:|:--|
| <span class="circle">1</span> | **Toggle comment**. Comment or uncomment the selected lines. |
| <span class="circle">2</span> | **Column Selection Mode**. Toggle rectangular selection in the active view. |
| <span class="circle">3</span> | **Go to line...**. Move the caret to a source position. |
| <span class="circle">4</span> | **Indentation...**. Set **Tab size** and choose tabs or spaces. |
| <span class="circle">5</span> | **Token colors...**. Set syntax highlighting colors. |
| <span class="circle">6</span> | **Soft wrap**. Wrap long lines in the focused view. |
| <span class="circle">7</span> | **Split view**. Open a second view. |

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

The [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal) has no such menu. Its editor has
buttons for files, undo, the clipboard, and search. See [Edit source code in a terminal]({{ site.baseurl
}}/application/main-window#edit-source-code-in-a-terminal).

</div>
</div>

## Files and tabs

The editor opens with an untitled tab. **File → New** creates a tab. **File → Open** opens a file or selects its
existing tab. Click **×** beside any tab's name to close that file. Use **File → Close tab** to close the active
file. An asterisk marks unsaved changes. Closing a modified tab offers save, discard, or cancel. Closing the last
file leaves a fresh untitled tab.

Save, Save As, and compilation use the focused source view. In a split, click the view you want to work on first.
Compilation saves all changed files, so included files are always up to date. Files which were never saved are skipped.
In a [project]({{ site.baseurl }}/application/projects), compilation translates the main file instead of the focused
one, and **File → Open** starts in the project folder.

Hold **Ctrl** (**Cmd** on macOS) and click an include path to open the file in a tab. The editor searches the
[same folders as the compiler]({{ site.baseurl }}/application/projects#include-search-order). Save the containing file
first so relative paths can be resolved.

The editor uses the Fira Code font. The toolbar's **Font zoom** control and **Ctrl+mouse wheel** change the active view's
font size; **Ctrl++** and **Ctrl+-** also zoom. Line numbers and compiler-provided syntax highlighting help identify
source positions. Undo/redo and cut/copy/paste are available in **Edit** and the toolbar; **Edit → Select All** selects
the entire document.

## Multiple selections and columns

Hold **Alt** and click to add carets. Typing, deletion, cut, and paste act on all selections in one undo step.
Arrow keys move all carets. **Escape** clears additional selections. Copy joins selections with newlines. When the
clipboard has one row per selection, paste inserts the corresponding row into each selection. Otherwise, paste
inserts the full clipboard text into each selection.

Choose **Edit → Column Selection Mode** to toggle the mode in the active editor view.
While the menu item is checked, drag or use **Shift+arrow keys** to create and extend a rectangle.
Toggle the mode off to return to regular selection. For a single rectangular selection, hold **Alt+Shift** and drag.
Typing into a column selection pads short lines to the selected column.

## Find and replace

Use the inline search bar to find or replace text in the active source view. See [Find and replace]({{ site.baseurl }}/application/find-replace) for controls, selection scope, and regular expression examples.

## Text and indentation

**Edit → Toggle comment** uses the active syntax's comment delimiter. In **Edit → Indentation...**, set
**Tab size** and choose whether to insert tabs or spaces.

## Navigation

Choose **Edit → Go to line...** and enter `line:column`, with both numbers starting at 1. The column is optional.

## Set breakpoints in the source code

After compiling and loading a program, click the margin beside a source line to add a breakpoint. Click it again to
remove the breakpoint. The breakpoint also appears in the
[debugger]({{ site.baseurl }}/application/debugger-analysis#set-and-clear-breakpoints).

The editor finds the address in the result of the last compilation, so compile again after changing the source. Lines
without code, such as comments, cannot have a breakpoint. The CPU must support breakpoints as well.

## Display and splits

Use **Edit → Soft wrap** to wrap long lines.
Choose **Edit → Token colors...**, select a token type on the left, and pick its color on the right. Choose **OK** to save changes
to all edited types or **Cancel** to discard them.

The virtual computer's compiler provides syntax highlighting and comment delimiters.
Display and indentation preferences are saved in application settings.

**Edit → Split view → Split current file** opens two views of one document; edits appear in both. **Split with another
file...** places two open files side by side. **Close split** restores the tab views. File operations use the focused
source view. Closing a file or opening another file also restores the tab views.

<div class="ui-tabs" markdown="1">
<div class="ui-tab" data-tab="Graphical" markdown="1">

![Two views of count.asm in the split source editor]({{ site.baseurl }}/assets/application/source-split-view.png){: style="max-width: 1100px; width: 100%;" }

</div>
<div class="ui-tab" data-tab="Terminal" markdown="1">

The [terminal version]({{ site.baseurl }}/application/main-window#work-in-a-terminal) has an editor with a single
view. To see two places of a file at once, use the graphical version.

</div>
</div>

## Keyboard shortcuts

| Action | Linux and Windows | macOS |
| --- | --- | --- |
| Close active file | **Ctrl+F4** | **Cmd+W** |
| Show inline Find / Replace | **Ctrl+F** / **Ctrl+R** | **Cmd+F** / **Cmd+R** |
| Next / previous match | **F3** / **Shift+F3** | **F3** / **Shift+F3** |
| Redo | **Ctrl+Shift+Z** | **Cmd+Shift+Z** |
| Delete current line | **Ctrl+Y** | **Cmd+Backspace** |
| Toggle comment | **Ctrl+/** or **Ctrl+NumPad /** | **Cmd+/** |
| Toggle Column Selection Mode | **Alt+Shift+Insert** | **Cmd+Shift+8** |
| Go to line / column | **Ctrl+G** | **Cmd+L** |

Hold **Alt** (Option on macOS) and click to add a caret, or hold **Alt+Shift** and drag to select a rectangle.
Press **Escape** to clear additional carets and marked occurrences. Use **Ctrl+mouse wheel**, **Ctrl++**, or **Ctrl+-**
to change the font size.
