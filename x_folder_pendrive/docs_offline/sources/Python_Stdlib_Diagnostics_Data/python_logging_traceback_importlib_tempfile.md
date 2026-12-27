# python — logging traceback importlib tempfile

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /python/cpython
- Source: Context7 MCP

### Log an exception with logging.exception()

Source: https://github.com/python/cpython/blob/main/Doc/whatsnew/2.3.rst

Use logging.exception() inside an except block to record the most recent traceback. The output includes the error message and the traceback.

```python
def f():
    try:    1/0
    except: logging.exception('Problem recorded')

f()
```

```python
ERROR:root:Problem recorded
Traceback (most recent call last):
  File "t.py", line 6, in f
    1/0
ZeroDivisionError: integer division or modulo by zero
```

--------------------------------

### _call_with_frames_removed: how tracebacks of executed module code are handled

Source: https://github.com/python/cpython/blob/main/Lib/importlib/_bootstrap.py

This helper is what exec_module wraps its exec() call in; its docstring explains the traceback-relevant behavior: import.c's remove_importlib_frames strips sequences of importlib frames that end with a call to this function, so when you run a module's code object the traceback shows the module frames rather than importlib internals (relevant to controlling/interpreting traceback output and tracebacklimit).

```python
def _call_with_frames_removed(f, *args, **kwds):
    """remove_importlib_frames in import.c will always remove sequences
    of importlib frames that end with a call to this function

    Use it instead of a normal call in places where including the importlib
    frames introduces unwanted noise into the traceback (e.g. when executing
    module code)
    """
    return f(*args, **kwds)
```

--------------------------------

### Pass an exception instance as exc_info to logging methods

Source: https://github.com/python/cpython/blob/main/Doc/whatsnew/3.5.rst

All logging methods now accept exception instances as the exc_info argument, in addition to booleans and exception tuples. The logged message includes the exception traceback.

```python3
>>> import logging
>>> try:
...     1/0
... except ZeroDivisionError as ex:
...     logging.error('exception', exc_info=ex)
ERROR:root:exception
```

--------------------------------

### log_exception(exc_info)

Source: https://github.com/python/cpython/blob/main/Doc/library/wsgiref.rst

Logs an exception tuple to the server log stream. The default implementation writes the traceback to the wsgi.errors stream and flushes it.

```APIDOC
### Method Signature
`log_exception(exc_info)`

### Description
Log the `exc_info` tuple in the server log. The default implementation writes the traceback to the request's `wsgi.errors` stream and flushes it.

### Parameters
- **exc_info** (tuple) - A `(type, value, traceback)` exception tuple.
```

--------------------------------

### traceback.TracebackException.print

Source: https://github.com/python/cpython/blob/main/Doc/library/traceback.rst

Print to file (default sys.stderr) the exception information returned by format().

```APIDOC
## traceback.TracebackException.print

### Description
Print to *file* (default `sys.stderr`) the exception information returned by `format()`.

### Method
Instance method

### Parameters
- **file** - Optional - The file to print to. Defaults to `sys.stderr`.
- **chain** (bool) - Optional - If not `True`, `__cause__` and `__context__` will not be formatted.
```
