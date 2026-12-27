# pywebview — create_window js_api evaluate_js events desktop

- Category: IDE_Web_Editor_Desktop
- Library ID: /r0x0r/pywebview
- Source: Context7 MCP

### webview.Window > window.evaluate_js

Source: https://github.com/r0x0r/pywebview/blob/master/docs/api/README.md

### window.evaluate_js

``` python
window.evaluate_js(script, callback=None)
```

Execute Javascript code. `evaluate_js` cannot be called from Javascript, even if the window is reachable through `js_api`. The last evaluated expression is returned. If callback function is supplied, then promises are resolved and the callback function is called with the result as a parameter. Javascript types are converted to Python types, eg. JS objects to dicts, arrays to lists, undefined to None. DOM nodes are serialized using custom serialization. Functions are omitted and circular references are converted to the `[Circular Reference]` string literal. `webview.error.JavascriptException` is thrown if executed codes raises an error. The callback can be an `async` function. Coroutines run on the event loop passed to `webview.start(event_loop=...)`, or on one started automatically.
r-strings is a recommended way to load Javascript. Note that the `evaluate_js` employs `eval`, which will fail if `unsafe-eval` CSP is set. Alternatively you may use `window.run_js(code)` that executes Javascript code as is without returning a result.

--------------------------------

### webview.create_window

Source: https://github.com/r0x0r/pywebview/blob/master/docs/api/README.md

* `js_api` - Expose a python object to the Javascript domain of the current `pywebview` window. Methods of the `js_api` object can be invoked from Javascript by calling `window.pywebview.api.<methodname>(<parameters>)` functions. Exposed function return a promise that return once function returns. Only basic Python objects (like int, str, dict, ...) can be returned to Javascript. Methods can be `async`; the promise resolves to the coroutine's result. Coroutines run on the event loop passed to `webview.start(event_loop=...)`, or on one started automatically.

--------------------------------

### window.evaluate_js

Source: https://github.com/r0x0r/pywebview/blob/master/docs/api/README.md

Execute Javascript code. evaluate_js cannot be called from Javascript, even if the window is reachable through js_api. The last evaluated expression is returned. If callback function is supplied, then promises are resolved and the callback function is called with the result as a parameter. Javascript types are converted to Python types, eg. JS objects to dicts, arrays to lists, undefined to None. DOM nodes are serialized using custom serialization. Functions are omitted and circular references are converted to the [Circular Reference] string literal. webview.error.JavascriptException is thrown if executed codes raises an error. The callback can be an async function. Coroutines run on the event loop passed to webview.start(event_loop=...), or on one started automatically. r-strings is a recommended way to load Javascript. Note that the evaluate_js employs eval, which will fail if unsafe-eval CSP is set. Alternatively you may use window.run_js(code) that executes Javascript code as is without returning a result.

```APIDOC
## window.evaluate_js

### Description
Execute Javascript code. evaluate_js cannot be called from Javascript, even if the window is reachable through js_api. The last evaluated expression is returned. If callback function is supplied, then promises are resolved and the callback function is called with the result as a parameter. Javascript types are converted to Python types, eg. JS objects to dicts, arrays to lists, undefined to None. DOM nodes are serialized using custom serialization. Functions are omitted and circular references are converted to the [Circular Reference] string literal. webview.error.JavascriptException is thrown if executed codes raises an error. The callback can be an async function. Coroutines run on the event loop passed to webview.start(event_loop=...), or on one started automatically. r-strings is a recommended way to load Javascript. Note that the evaluate_js employs eval, which will fail if unsafe-eval CSP is set. Alternatively you may use window.run_js(code) that executes Javascript code as is without returning a result.

### Method
Method call

### Endpoint
window.evaluate_js(script, callback=None)

### Parameters
#### Request Body
- **script** (string) - Required - The Javascript code to execute.
- **callback** (function) - Optional - A callback function to receive the result. If supplied, promises are resolved and the callback is called with the result.

### Response
Returns the last evaluated expression, converted to Python types. Raises webview.error.JavascriptException if the code raises an error.
```

--------------------------------

### Subscribing to window events: resized, moved, closing

Source: https://github.com/r0x0r/pywebview/blob/master/examples/events.py

Demonstrates subscribing to window.events.closed, window.events.closing, window.events.resized (width, height) and window.events.moved (x, y), among others, using the += syntax. This directly answers 'window events resized moved closing'.

```python
"""Subscribe and unsubscribe to pywebview events."""

import webview


def on_before_show(window):
    print('Native window object', window.native)


def on_closed():
    print('pywebview window is closed')


def on_closing():
    print('pywebview window is closing')


def on_initialized(renderer):
    # return False to cancel initialization
    print(f'GUI is initialized with renderer: {renderer}')


def on_shown():
    print('pywebview window shown')


def on_minimized():
    print('pywebview window minimized')


def on_restored():
    print('pywebview window restored')


def on_maximized():
    print('pywebview window maximized')


def on_resized(width, height):
    print(f'pywebview window is resized. new dimensions are {width} x {height}')


# you can supply optional window argument to access the window object event was triggered on
def on_loaded(window):
    print('DOM is ready')

    # unsubscribe event listener
    window.events.loaded -= on_loaded
    window.load_url('https://pywebview.flowrl.com/hello')


def on_moved(x, y):
    print(f'pywebview window is moved. new coordinates are x: {x}, y: {y}')


# Application events are not bound to a window and receive no window argument
def on_started():
    print('application has started')


def on_quitting():
    # return False to keep the application running
    print('application is quitting')


if __name__ == '__main__':
    window = webview.create_window(
        'Simple browser', 'https://pywebview.flowrl.com/', confirm_close=True
    )

    window.events.closed += on_closed
    window.events.closing += on_closing
    window.events.before_show += on_before_show
    window.events.initialized += on_initialized
    window.events.shown += on_shown
    window.events.loaded += on_loaded
    window.events.minimized += on_minimized
    window.events.maximized += on_maximized
    window.events.restored += on_restored
    window.events.resized += on_resized
    window.events.moved += on_moved

    webview.events.started += on_started
    webview.events.quitting += on_quitting

    webview.start()
```

--------------------------------

### Run Python from Javascript > `js_api`

Source: https://github.com/r0x0r/pywebview/blob/master/docs/guide/interdomain.md

Pass an object to `create_window`. Its public methods are exposed. Names that start with an underscore are not exposed.

- Methods and attributes with a name that starts with an underscore (`_name`) are never exposed. Use this for helpers and internal state.
- Nested objects are exposed as nested objects, for example `pywebview.api.files.read()`. Set `_serializable = False` on a class to hide it.
- Nesting is limited to `webview.settings['JS_API_MAX_DEPTH']` levels. The default is 10.
