# pystray — Icon Menu MenuItem run detach system tray python

- Category: GUI_Desktop_Python
- Library ID: /moses-palmer/pystray
- Source: Context7 MCP

### Detached integration with another main loop

Source: https://github.com/moses-palmer/pystray/blob/master/_autodocs/api-reference/icon.md

Runs the icon detached, allowing integration with another toolkit's main loop (e.g., Qt or Tk).

```python
import pystray

icon = pystray.Icon('app', icon=image)
icon.run_detached()          # e.g. before entering a Qt/Tk mainloop
some_toolkit.mainloop()
icon.stop()
```

--------------------------------

### run_detached(setup=None)

Source: https://github.com/moses-palmer/pystray/blob/master/_autodocs/api-reference/icon.md

Prepares the icon for running the event loop detached, for integration with other libraries that need to own the main loop. Call before entering the other library's mainloop.

```APIDOC
## `run_detached(setup=None)`

### Description
Prepares the icon for running the event loop detached, for integration with other libraries that need to own the main loop. Call before entering the other library's mainloop.

### Signature
```python
def run_detached(self, setup=None):
```

### Source
`lib/pystray/_base.py:215`

### Parameters
| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `setup` | callable | no | `None` | Same semantics as in `run()`. |

### Per-backend behavior
- macOS: `_run_detached()` just calls `_mark_ready()`; the icon runs on the `NSApplication` main loop. Pass the application with `darwin_nsapplication=...` to integrate.
- GTK/AppIndicator: `_run_detached()` initialises and registers an `atexit` finalizer (`lib/pystray/_util/gtk.py:78-80`).
- Windows / Xorg: `_run_detached()` spawns `run()` in a `threading.Thread`.

### Throws
`NotImplementedError` — from the base implementation if a backend does not override `_run_detached` for the given preparations (all shipped backends override it; `pystray._base.Icon._run_detached` at `lib/pystray/_base.py:382` raises it).
```

--------------------------------

### Methods > `run_detached(setup=None)`

Source: https://github.com/moses-palmer/pystray/blob/master/_autodocs/api-reference/icon.md

Prepares the icon for running the event loop detached, for integration with
other libraries that need to own the main loop. Call before entering the other
library's mainloop.

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `setup` | callable | no | `None` | Same semantics as in `run()`. |

Per-backend behavior:

- macOS: `_run_detached()` just calls `_mark_ready()`; the icon runs on the
  `NSApplication` main loop. Pass the application with
  `darwin_nsapplication=...` to integrate.
- GTK/AppIndicator: `_run_detached()` initialises and registers an
  `atexit` finalizer (`lib/pystray/_util/gtk.py:78-80`).
- Windows / Xorg: `_run_detached()` spawns `run()` in a `threading.Thread`.

**Throws:** `NotImplementedError` — from the base implementation if a backend
does not override `_run_detached` for the given preparations (all shipped
backends override it; `pystray._base.Icon._run_detached` at
`lib/pystray/_base.py:382` raises it).

--------------------------------

### pystray.Menu

Source: https://github.com/moses-palmer/pystray/blob/master/docs/usage.rst

A menu can be attached to a system tray icon by passing an instance of pystray.Menu as the menu keyword argument. A menu consists of a list of menu items, optionally separated by menu separators.

```APIDOC
## pystray.Menu

### Description
A menu can be attached to a system tray icon by passing an instance of `pystray.Menu` as the `menu` keyword argument. A menu consists of a list of menu items, optionally separated by menu separators.

### Usage
Pass a `pystray.Menu` instance to the `menu` keyword argument of an `Icon` constructor.

### Parameters
- **menu** (pystray.Menu) - Required - The menu to attach to the icon.

### Notes
- Separators are intended to group menu items into logical groups. They will not be displayed as the first and last visible item, and adjacent separators will be hidden.
- Menus and menu items cannot be modified after creation. All attributes except for the menu item callbacks can be set to callables returning the current value. The sequence of menu items belonging to a menu can also be a callable returning the current sequence.

### Example
```python
from pystray import Icon as icon, Menu as menu, MenuItem as item

icon('test', create_image(), menu=menu(
    item('Item 1', lambda icon, item: 1),
    item('Item 2', lambda icon, item: 2)
)).run()
```
```

--------------------------------

### Run pystray icon mainloop in a separate thread

Source: https://github.com/moses-palmer/pystray/blob/master/docs/faq.rst

Use this snippet when run_detached is not strictly necessary (e.g., on non-macOS platforms) and you want to integrate with a framework that drives its own mainloop. It creates an icon and runs its mainloop in a separate thread, then runs the toolkit mainloop in the main thread. Note that on Linux, the xorg backend works with any toolkit in an X session, while GTK and AppIndicator backends require a GObject-based toolkit.

```python
import pystray
import threading
import some_toolkit

# Create the icon
icon = pystray.Icon(
    'test name',
    icon=create_icon())

# Run the icon mainloop in a separate thread
threading.Thread(target=icon.run).start()

# Run the toolkit mainlon in the main thread
some_toolkit.mainloop()
```
