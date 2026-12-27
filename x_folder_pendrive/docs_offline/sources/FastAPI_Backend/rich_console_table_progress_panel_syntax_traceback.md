# rich — console table progress panel syntax traceback

- Category: FastAPI_Backend
- Library ID: /textualize/rich
- Source: Context7 MCP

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

### rich.traceback.install

Source: https://github.com/textualize/rich/blob/main/docs/source/reference/traceback.rst

Install a rich traceback handler.

Once installed, any tracebacks will be printed with syntax highlighting and rich formatting.

* **Parameters:**
  * **console** ([*Console*](console.md#rich.console.Console) *|* *None* *,* *optional*) – Console to write exception to. Default uses internal Console instance.
  * **width** (*int* *|* *None* *,* *optional*) – Width (in characters) of traceback. Defaults to 100.
  * **code_width** (*int* *|* *None* *,* *optional*) – Code width (in characters) of traceback. Defaults to 88.
  * **extra_lines** (*int* *,* *optional*) – Extra lines of code. Defaults to 3.
  * **theme** (*str* *|* *None* *,* *optional*) – Pygments theme to use in traceback. Defaults to `None` which will pick
    a theme appropriate for the platform.
  * **word_wrap** (*bool* *,* *optional*) – Enable word wrapping of long lines. Defaults to False.
  * **show_locals** (*bool* *,* *optional*) – Enable display of local variables. Defaults to False.
  * **locals_max_length** (*int* *,* *optional*) – Maximum length of containers before abbreviating, or None for no abbreviation.
    Defaults to 10.
  * **locals_max_string** (*int* *,* *optional*) – Maximum length of string before truncating, or None to disable. Defaults to 80.
  * **locals_max_depth** (*int* *,* *optional*) – Maximum depths of locals before truncating, or None to disable. Defaults to None.
  * **locals_hide_dunder** (*bool* *,* *optional*) – Hide locals prefixed with double underscore. Defaults to True.
  * **locals_hide_sunder** (*bool* *,* *optional*) – Hide locals prefixed with single underscore. Defaults to False.
  * **locals_overflow** (*OverflowMethod* *,* *optional*) – How to handle overflowing locals, or None to disable. Defaults to None.
  * **indent_guides** (*bool* *,* *optional*) – Enable indent guides in code and locals. Defaults to True.
  * **suppress** (*Sequence* *[**str* *|* *ModuleType* *]*) – Optional sequence of modules or paths to exclude from traceback.
  * **max_frames** (*int*)
* **Returns:**
  The previous exception handler that was replaced.
* **Return type:**
  Callable

--------------------------------

### Panel(renderable, box=Box(...), title=None, title_align='center', subtitle=None, subtitle_align='center', safe_box=None, expand=True, style='none', border_style='none', width=None, height=None, padding=(0, 1), highlight=False)

Source: https://github.com/textualize/rich/blob/main/docs/source/reference/panel.rst

Creates a console renderable that draws a border around its contents. Use this constructor to create a Panel instance with customizable border, title, subtitle, and styling options.

```APIDOC
## Panel(renderable, box=Box(...), title=None, title_align='center', subtitle=None, subtitle_align='center', safe_box=None, expand=True, style='none', border_style='none', width=None, height=None, padding=(0, 1), highlight=False)

### Description
Creates a console renderable that draws a border around its contents.

### Parameters
- **renderable** (RenderableType) - Required - A console renderable object.
- **box** (Box) - Optional - A Box instance that defines the look of the border (see Box). Defaults to box.ROUNDED.
- **title** (TextType | None) - Optional - Optional title displayed in panel header. Defaults to None.
- **title_align** (AlignMethod) - Optional - Alignment of title. Defaults to "center".
- **subtitle** (TextType | None) - Optional - Optional subtitle displayed in panel footer. Defaults to None.
- **subtitle_align** (AlignMethod) - Optional - Alignment of subtitle. Defaults to "center".
- **safe_box** (bool) - Optional - Disable box characters that don't display on windows legacy terminal with raster fonts. Defaults to True.
- **expand** (bool) - Optional - If True the panel will stretch to fill the console width, otherwise it will be sized to fit the contents. Defaults to True.
- **style** (str) - Optional - The style of the panel (border and contents). Defaults to "none".
- **border_style** (str) - Optional - The style of the border. Defaults to "none".
- **width** (int | None) - Optional - Optional width of panel. Defaults to None to auto-detect.
- **height** (int | None) - Optional - Optional height of panel. Defaults to None to auto-detect.
- **padding** (PaddingDimensions | None) - Optional - Optional padding around renderable. Defaults to 0.
- **highlight** (bool) - Optional - Enable automatic highlighting of panel title (if str). Defaults to False.

### Example
```pycon
>>> console.print(Panel("Hello, World!"))
```
```

--------------------------------

### Progress > Customizing

Source: https://github.com/textualize/rich/blob/main/docs/source/progress.rst

If the [`Progress`](reference/progress.md#rich.progress.Progress) class doesn’t offer exactly what you need in terms of a progress display, you can override the [`get_renderables`](reference/progress.md#rich.progress.Progress.get_renderables) method. For example, the following class will render a [`Panel`](reference/panel.md#rich.panel.Panel) around the progress display:

```default
from rich.panel import Panel
from rich.progress import Progress

class MyProgress(Progress):
    def get_renderables(self):
        yield Panel(self.make_tasks_table(self.tasks))
```

--------------------------------

### Customize progress display by overriding get_renderables

Source: https://github.com/textualize/rich/blob/main/docs/source/progress.rst

Override get_renderables in a Progress subclass to wrap the progress table in a Panel. This example yields a Panel containing the tasks table.

```python
from rich.panel import Panel
from rich.progress import Progress

class MyProgress(Progress):
    def get_renderables(self):
        yield Panel(self.make_tasks_table(self.tasks))
```
