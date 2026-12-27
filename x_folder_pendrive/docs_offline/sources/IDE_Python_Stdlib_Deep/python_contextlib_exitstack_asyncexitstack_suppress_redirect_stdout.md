# python — contextlib ExitStack AsyncExitStack suppress redirect_stdout

- Category: IDE_Python_Stdlib_Deep
- Library ID: /python/cpython
- Source: Context7 MCP

### contextlib.redirect_stdout(new_target)

Source: https://github.com/python/cpython/blob/main/Doc/library/contextlib.rst

Context manager for temporarily redirecting `sys.stdout` to another file object. This tool adds flexibility to existing functions or classes whose output is hardwired to `sys.stdout`.

```APIDOC
## contextlib.redirect_stdout(new_target)

### Description
Context manager for temporarily redirecting `sys.stdout` to another file object. This tool adds flexibility to existing functions or classes whose output is hardwired to `sys.stdout`.

### Method
contextlib.redirect_stdout

### Parameters
- **new_target** (file object) - Required - The new target for `sys.stdout`.

### Examples

```python3
with redirect_stdout(io.StringIO()) as f:
    help(pow)
s = f.getvalue()
```

```python3
with open('help.txt', 'w') as f:
    with redirect_stdout(f):
        help(pow)
```

```python3
with redirect_stdout(sys.stderr):
    help(pow)
```

### Version Notes
- Added in version 3.4.
```

--------------------------------

### contextlib.suppress: issubclass-based exception suppression with ExceptionGroup support

Source: https://github.com/python/cpython/blob/main/Lib/contextlib.py

The __exit__ of contextlib.suppress: it suppresses an exception only if the exception type is a subclass (via issubclass, per the documented semantics) of one of the supplied exceptions; if the raised exception is a BaseExceptionGroup it splits the group so matching subgroup exceptions are swallowed and the non-matching remainder is re-raised, returning False otherwise so the exception propagates.

```python
class suppress(AbstractContextManager):
    """Context manager to suppress specified exceptions

    After the exception is suppressed, execution proceeds with the next
    statement following the with statement.

         with suppress(FileNotFoundError):
             os.remove(somefile)
         # Execution still resumes here if the file was already removed
    """

    def __init__(self, *exceptions):
        self._exceptions = exceptions

    def __enter__(self):
        pass

    def __exit__(self, exctype, excinst, exctb):
        # Unlike isinstance and issubclass, CPython exception handling
        # currently only looks at the concrete type hierarchy (ignoring
        # the instance and subclass checking hooks). While Guido considers
        # that a bug rather than a feature, it's a fairly hard one to fix
        # due to various internal implementation details. suppress provides
        # the simpler issubclass based semantics, rather than trying to
        # exactly reproduce the limitations of the CPython interpreter.
        #
        # See http://bugs.python.org/issue12029 for more details
        if exctype is None:
            return
        if issubclass(exctype, self._exceptions):
            return True
        if issubclass(exctype, BaseExceptionGroup):
            match, rest = excinst.split(self._exceptions)
            if rest is None:
                return True
            raise rest
        return False
```

--------------------------------

### Reentrant context manager using redirect_stdout

Source: https://github.com/python/cpython/blob/main/Doc/library/contextlib.rst

redirect_stdout is reentrant: the same instance can be used in nested with statements. Output inside the nested blocks is written to the stream instead of stdout.

```python3
>>> from contextlib import redirect_stdout
>>> from io import StringIO
>>> stream = StringIO()
>>> write_to_stream = redirect_stdout(stream)
>>> with write_to_stream:
...     print("This is written to the stream rather than stdout")
...     with write_to_stream:
...         print("This is also written to the stream")
...
>>> print("This is written directly to stdout")
This is written directly to stdout
>>> print(stream.getvalue())
This is written to the stream rather than stdout
This is also written to the stream
```

--------------------------------

### contextlib.ExitStack

Source: https://github.com/python/cpython/blob/main/Doc/library/contextlib.rst

A context manager designed to make it easy to programmatically combine other context managers and cleanup functions, especially those that are optional or otherwise driven by input data. Each instance maintains a stack of registered callbacks that are called in reverse order when the instance is closed.

```APIDOC
## contextlib.ExitStack

### Description
A context manager that is designed to make it easy to programmatically combine other context managers and cleanup functions, especially those that are optional or otherwise driven by input data.

### Method
Class

### Parameters
None

### Response
None

### Example
```python3
with ExitStack() as stack:
    files = [stack.enter_context(open(fname)) for fname in filenames]
    # All opened files will automatically be closed at the end of
    # the with statement, even if attempts to open files later
    # in the list raise an exception
```

### Version Notes
- Added in version 3.3.
```

--------------------------------

### Redirect help() output to sys.stderr with redirect_stdout

Source: https://github.com/python/cpython/blob/main/Doc/library/contextlib.rst

Redirect sys.stdout to sys.stderr to send help(pow) output to the standard error stream.

```python3
with redirect_stdout(sys.stderr):
    help(pow)
```
