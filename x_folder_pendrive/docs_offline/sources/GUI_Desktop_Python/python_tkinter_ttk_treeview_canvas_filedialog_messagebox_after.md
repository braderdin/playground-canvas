# python — tkinter ttk Treeview Canvas filedialog messagebox after

- Category: GUI_Desktop_Python
- Library ID: /python/cpython
- Source: Context7 MCP

### tkinter.filedialog.Open(master=None, **options)

Source: https://github.com/python/cpython/blob/main/Doc/library/tkinter.dialogs.rst

Class providing a native dialog window for loading files.

```APIDOC
## class tkinter.filedialog.Open(master=None, **options)

### Description
Provides a native dialog window for loading files.

### Parameters
- **master** - Optional - Master widget / window.
- **parent** - Optional - The window to place the dialog on top of.
- **title** (str) - Optional - The title of the window.
- **initialdir** (str) - Optional - The directory that the dialog starts in.
- **initialfile** (str) - Optional - The file selected upon opening of the dialog.
- **filetypes** (sequence) - Optional - A sequence of (label, pattern) tuples, '*' wildcard is allowed.
- **defaultextension** (str) - Optional - Default extension to append to file.
- **multiple** (bool) - Optional - When true, selection of multiple items is allowed.
```

--------------------------------

### tkinter.messagebox.Message(master=None, **options)

Source: https://github.com/python/cpython/blob/main/Doc/library/tkinter.messagebox.rst

Creates a modal message window with an application-specified message, icon, and button set. It supports display options and returning the symbolic button selection.

```APIDOC
## tkinter.messagebox.Message(master=None, **options)

### Description
Create a message window with an application-specified message, an icon and a set of buttons. Each of the buttons in the message window is identified by a unique symbolic name.

### Parameters
- **master** (optional) - Parent widget.
- **command** (optional) - Specifies the function to invoke when the user closes the dialog (macOS only). The button name clicked is passed as argument.
- **default** (optional) - Gives the symbolic name of the default button for this message window.
- **detail** (optional) - Specifies an auxiliary message beneath the main message.
- **icon** (optional) - Specifies an icon to display (default: INFO icon).
- **message** (optional) - Specifies the message to display in this message box (default: empty string).
- **parent** (optional) - Makes the specified window the logical parent of the message box.
- **title** (optional) - Specifies a string to display as the title of the message box (ignored on macOS).
- **type** (optional) - Arranges for a predefined set of buttons to be displayed.

### Methods
- **show(**options)** - Display a message window and wait for the user to select one of the buttons. Returns the symbolic name of the selected button.
```

--------------------------------

### ttk.Treeview

Source: https://github.com/python/cpython/blob/main/Doc/library/tkinter.ttk.rst

The ttk.Treeview widget displays a hierarchical collection of items. Each item has a textual label, an optional image, and an optional list of data values. The data values are displayed in successive columns after the tree label.

```APIDOC
## ttk.Treeview

### Description
The ttk.Treeview widget displays a hierarchical collection of items. Each item has a textual label, an optional image, and an optional list of data values. The data values are displayed in successive columns after the tree label.

The order in which data values are displayed may be controlled by setting the widget option `displaycolumns`. The tree widget can also display column headings. Columns may be accessed by number or symbolic names listed in the widget option columns. See Column Identifiers.

Each item is identified by a unique name. The widget will generate item IDs if they are not supplied by the caller. There is a distinguished root item, named `{}`. The root item itself is not displayed; its children appear at the top level of the hierarchy.

Each item also has a list of tags, which can be used to associate event bindings with individual items and control the appearance of the item.

The Treeview widget supports horizontal and vertical scrolling, according to the options described in Scrollable Widget Options and the methods Treeview.xview() and Treeview.yview().
```

--------------------------------

### tkinter.filedialog.FileDialog

Source: https://github.com/python/cpython/blob/main/Doc/library/tkinter.dialogs.rst

Create a basic file selection dialog following the classic Motif file selection layout.

```APIDOC
## class tkinter.filedialog.FileDialog(master, title=None, *, use_ttk=True)

### Description
Create a basic file selection dialog. Its layout – a filter entry, side-by-side directory and file lists, and a selection entry – follows the classic Motif file selection dialog. When `use_ttk` is true (the default), the dialog is built from themed `tkinter.ttk` widgets; when false, from classic `tkinter` widgets.

### Constructor Parameters
- **master** - Parent widget.
- **title** (optional) - Dialog window title.
- **use_ttk** (bool, optional) - Whether to build the dialog using themed `tkinter.ttk` widgets (default: `True`).

### Methods

#### cancel_command(event=None)
Trigger the termination of the dialog window.

#### dirs_double_event(event)
Event handler for double-click event on directory.

#### dirs_select_event(event)
Event handler for click event on directory.

#### files_double_event(event)
Event handler for double-click event on file.

#### files_select_event(event)
Event handler for single-click event on file.

#### filter_command(event=None)
Filter the files by directory.

#### get_filter()
Retrieve the file filter currently in use.

#### get_selection()
Retrieve the currently selected item.

#### go(dir_or_file=os.curdir, pattern='*', default='', key=None)
Render dialog and start event loop.

#### ok_event(event)
Exit dialog returning current selection.

#### ok_command()
Called when the user confirms the current selection. The base implementation accepts the selection and closes the dialog.

#### quit(how=None)
Exit dialog returning filename, if any.

#### set_filter(dir, pat)
Set the file filter.

#### set_selection(file)
Update the current file selection to `file`.
```

--------------------------------

### tkinter.filedialog.SaveAs(master=None, **options)

Source: https://github.com/python/cpython/blob/main/Doc/library/tkinter.dialogs.rst

Class providing a native dialog window for saving files.

```APIDOC
## class tkinter.filedialog.SaveAs(master=None, **options)

### Description
Provides a native dialog window for saving files.

### Parameters
- **master** - Optional - Master widget / window.
- **parent** - Optional - The window to place the dialog on top of.
- **title** (str) - Optional - The title of the window.
- **initialdir** (str) - Optional - The directory that the dialog starts in.
- **initialfile** (str) - Optional - The file selected upon opening of the dialog.
- **filetypes** (sequence) - Optional - A sequence of (label, pattern) tuples, '*' wildcard is allowed.
- **defaultextension** (str) - Optional - Default extension to append to file.
- **multiple** (bool) - Optional - When true, selection of multiple items is allowed.
```
