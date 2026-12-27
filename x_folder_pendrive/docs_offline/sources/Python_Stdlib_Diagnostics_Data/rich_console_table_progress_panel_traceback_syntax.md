# rich — Console Table Progress Panel Traceback syntax

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /textualize/rich
- Source: Context7 MCP

### Traceback class

Source: https://github.com/textualize/rich/blob/main/docs/source/reference/traceback.rst

A Console renderable that renders a traceback. It can be constructed with various options to control the display of the traceback, such as width, code width, extra lines, theme, word wrap, local variables, and suppression.

```APIDOC
## Traceback class

### Description
A Console renderable that renders a traceback. It can be constructed with various options to control the display of the traceback, such as width, code width, extra lines, theme, word wrap, local variables, and suppression.

### Constructor
`Traceback(trace=None, width=100, code_width=88, extra_lines=3, theme=None, word_wrap=False, show_locals=False, locals_max_length=10, locals_max_string=80, locals_max_depth=None, locals_hide_dunder=True, locals_hide_sunder=False, locals_overlow=None, indent_guides=True, suppress=(), max_frames=100)`

### Parameters
- **trace** (Trace, optional) – A Trace object produced from extract. Defaults to None, which uses the last exception.
- **width** (int | None, optional) – Number of characters used to traceback. Defaults to 100.
- **code_width** (int | None, optional) – Number of code characters used to traceback. Defaults to 88.
- **extra_lines** (int, optional) – Additional lines of code to render. Defaults to 3.
- **theme** (str, optional) – Override pygments theme used in traceback.
- **word_wrap** (bool, optional) – Enable word wrapping of long lines. Defaults to False.
- **show_locals** (bool, optional) – Enable display of local variables. Defaults to False.
- **indent_guides** (bool, optional) – Enable indent guides in code and locals. Defaults to True.
- **locals_max_length** (int, optional) – Maximum length of containers before abbreviating, or None for no abbreviation. Defaults to 10.
- **locals_max_string** (int, optional) – Maximum length of string before truncating, or None to disable. Defaults to 80.
- **locals_max_depth** (int, optional) – Maximum depths of locals before truncating, or None to disable. Defaults to None.
- **locals_hide_dunder** (bool, optional) – Hide locals prefixed with double underscore. Defaults to True.
- **locals_hide_sunder** (bool, optional) – Hide locals prefixed with single underscore. Defaults to False.
- **locals_overflow** (OverflowMethod, optional) – How to handle overflowing locals, or None to disable. Defaults to None.
- **suppress** (Sequence[str | ModuleType]) – Optional sequence of modules or paths to exclude from traceback.
- **max_frames** (int) – Maximum number of frames to show in a traceback, 0 for no maximum. Defaults to 100.
- **locals_overlow** (Literal['fold', 'crop', 'ellipsis', 'ignore'] | None) – (Note: This parameter appears to be a typo in the source; likely intended as locals_overflow.)
```

--------------------------------

### Print traceback with print_exception

Source: https://github.com/textualize/rich/blob/main/docs/source/traceback.rst

Use Console.print_exception() to print a traceback for the current exception. The show_locals=True parameter displays the value of local variables for each frame.

```default
from rich.console import Console
console = Console()

try:
    do_something()
except Exception:
    console.print_exception(show_locals=True)
```

--------------------------------

### Traceback > Printing tracebacks

Source: https://github.com/textualize/rich/blob/main/docs/source/traceback.rst

The [`print_exception()`](reference/console.md#rich.console.Console.print_exception) method will print a traceback for the current exception being handled. Here’s an example:

default
from rich.console import Console
console = Console()

try:
    do_something()
except Exception:
    console.print_exception(show_locals=True)


The `show_locals=True` parameter causes Rich to display the value of local variables for each frame of the traceback.

See [exception.py](https://github.com/willmcgugan/rich/blob/master/examples/exception.py) for a larger example.

--------------------------------

### rich.traceback.install

Source: https://github.com/textualize/rich/blob/main/docs/source/reference/traceback.rst

Installs a rich traceback handler. Once installed, any tracebacks will be printed with syntax highlighting and rich formatting.

```APIDOC
## rich.traceback.install

### Description
Installs a rich traceback handler. Once installed, any tracebacks will be printed with syntax highlighting and rich formatting.

### Method
function

### Signature
`install(console=None, width=100, code_width=88, extra_lines=3, theme=None, word_wrap=False, show_locals=False, locals_max_length=10, locals_max_string=80, locals_max_depth=None, locals_hide_dunder=True, locals_hide_sunder=None, locals_overflow=None, indent_guides=True, suppress=(), max_frames=100)`

### Parameters
- **console** (Console | None, optional) - Optional - Console to write exception to. Default uses internal Console instance.
- **width** (int | None, optional) - Optional - Width (in characters) of traceback. Defaults to 100.
- **code_width** (int | None, optional) - Optional - Code width (in characters) of traceback. Defaults to 88.
- **extra_lines** (int, optional) - Optional - Extra lines of code. Defaults to 3.
- **theme** (str | None, optional) - Optional - Pygments theme to use in traceback. Defaults to `None` which will pick a theme appropriate for the platform.
- **word_wrap** (bool, optional) - Optional - Enable word wrapping of long lines. Defaults to False.
- **show_locals** (bool, optional) - Optional - Enable display of local variables. Defaults to False.
- **locals_max_length** (int, optional) - Optional - Maximum length of containers before abbreviating, or None for no abbreviation. Defaults to 10.
- **locals_max_string** (int, optional) - Optional - Maximum length of string before truncating, or None to disable. Defaults to 80.
- **locals_max_depth** (int, optional) - Optional - Maximum depths of locals before truncating, or None to disable. Defaults to None.
- **locals_hide_dunder** (bool, optional) - Optional - Hide locals prefixed with double underscore. Defaults to True.
- **locals_hide_sunder** (bool, optional) - Optional - Hide locals prefixed with single underscore. Defaults to False.
- **locals_overflow** (OverflowMethod, optional) - Optional - How to handle overflowing locals, or None to disable. Defaults to None.
- **indent_guides** (bool, optional) - Optional - Enable indent guides in code and locals. Defaults to True.
- **suppress** (Sequence[str | ModuleType]) - Optional - Optional sequence of modules or paths to exclude from traceback.
- **max_frames** (int) - Optional - Maximum number of frames to show in a traceback, 0 for no maximum. Defaults to 100.

### Returns
The previous exception handler that was replaced.

### Return Type
Callable
```

--------------------------------

### Traceback.from_exception

Source: https://github.com/textualize/rich/blob/main/docs/source/reference/traceback.rst

Creates a Traceback instance from exception information. This class method allows you to construct a rich traceback object that can be printed with syntax highlighting and formatting.

```APIDOC
## Traceback.from_exception

### Description
Creates a Traceback instance from exception information.

### Method
classmethod

### Signature
`from_exception(exc_type, exc_value, traceback, width=100, code_width=88, extra_lines=3, theme=None, word_wrap=False, show_locals=False, locals_max_length=10, locals_max_string=80, locals_max_depth=None, locals_hide_dunder=True, locals_hide_sunder=False, locals_overflow=None, indent_guides=True, suppress=(), max_frames=100)`

### Parameters
- **exc_type** (type[BaseException]) - Required - Exception type.
- **exc_value** (BaseException) - Required - Exception value.
- **traceback** (TracebackType) - Required - Python Traceback object.
- **width** (int | None, optional) - Optional - Number of characters used to traceback. Defaults to 100.
- **code_width** (int | None, optional) - Optional - Number of code characters used to traceback. Defaults to 88.
- **extra_lines** (int, optional) - Optional - Additional lines of code to render. Defaults to 3.
- **theme** (str, optional) - Optional - Override pygments theme used in traceback.
- **word_wrap** (bool, optional) - Optional - Enable word wrapping of long lines. Defaults to False.
- **show_locals** (bool, optional) - Optional - Enable display of local variables. Defaults to False.
- **indent_guides** (bool, optional) - Optional - Enable indent guides in code and locals. Defaults to True.
- **locals_max_length** (int, optional) - Optional - Maximum length of containers before abbreviating, or None for no abbreviation. Defaults to 10.
- **locals_max_depth** (int, optional) - Optional - Maximum depths of locals before truncating, or None to disable. Defaults to None.
- **locals_max_string** (int, optional) - Optional - Maximum length of string before truncating, or None to disable. Defaults to 80.
- **locals_hide_dunder** (bool, optional) - Optional - Hide locals prefixed with double underscore. Defaults to True.
- **locals_hide_sunder** (bool, optional) - Optional - Hide locals prefixed with single underscore. Defaults to False.
- **locals_overflow** (OverflowMethod, optional) - Optional - How to handle overflowing locals, or None to disable. Defaults to None.
- **suppress** (Iterable[str | ModuleType]) - Optional - Optional sequence of modules or paths to exclude from traceback.
- **max_frames** (int) - Optional - Maximum number of frames to show in a traceback, 0 for no maximum. Defaults to 100.

### Returns
A Traceback instance that may be printed.

### Return Type
Traceback
```
