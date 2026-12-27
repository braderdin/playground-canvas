# loguru — logger add rotation retention catch format

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /delgan/loguru
- Source: Context7 MCP

### File rotation, retention, and compression

Source: https://github.com/delgan/loguru/blob/master/README.md

Configures file logging with rotation by size, time, or age; retention to clean up old files; and compression to save space. Each add() call registers a separate sink.

```python
logger.add("file_1.log", rotation="500 MB")    # Automatically rotate too big file
logger.add("file_2.log", rotation="12:00")     # New file is created each day at noon
logger.add("file_3.log", rotation="1 week")    # Once the file is too old, it's rotated

logger.add("file_X.log", retention="10 days")  # Cleanup after some time

logger.add("file_Y.log", compression="zip")    # Save some loved space
```

--------------------------------

### Configure logger handlers with remove() and add()

Source: https://github.com/delgan/loguru/blob/master/docs/resources/troubleshooting.rst

Remove the default handler and add custom handlers for console and file output with rotation. Configure once at the application entry point.

```python3
logger.remove()  # Remove the default handler.
logger.add(sys.stderr, format="{time} - {level} - {message}")  # Log to console with custom format.
logger.add("file.log", level="INFO", rotation="500 MB")  # Also log to a file, rotating every 500 MB.
```

--------------------------------

### Catch exceptions with @logger.catch decorator

Source: https://github.com/delgan/loguru/blob/master/docs/api/logger.rst

Decorator that catches exceptions in the wrapped function and logs them with traceback. The example shows the logged output for a ZeroDivisionError.

```pycon
>>> @logger.catch
... def f(x):
...     100 / x
...
>>> def g():
...     f(10)
...     f(0)
...
>>> g()
ERROR - An error has been caught in function 'g', process 'Main' (367), thread 'ch1' (1398):
Traceback (most recent call last):
  File "program.py", line 12, in <module>
    g()
    └ <function g at 0x7f225fe2bc80>
> File "program.py", line 10, in g
    f(0)
    └ <function f at 0x7f225fe2b9d8>
  File "program.py", line 6, in f
    100 / x
          └ 0
ZeroDivisionError: division by zero
```

--------------------------------

### Overview > Take the tour > Easier file logging with rotation / retention / compression

Source: https://github.com/delgan/loguru/blob/master/docs/overview.rst

### Easier file logging with rotation / retention / compression

If you want to send logged messages to a file, you just have to use a string path as the sink. It can be automatically timed too for convenience:

```python
logger.add("file_{time}.log")
```

It is also [easily configurable](https://loguru.readthedocs.io/en/stable/api/logger.html#file) if you need rotating logger, if you want to remove older logs, or if you wish to compress your files at closure.

```python
logger.add("file_1.log", rotation="500 MB")    # Automatically rotate too big file
logger.add("file_2.log", rotation="12:00")     # New file is created each day at noon
logger.add("file_3.log", rotation="1 week")    # Once the file is too old, it's rotated

logger.add("file_X.log", retention="10 days")  # Cleanup after some time

logger.add("file_Y.log", compression="zip")    # Save some loved space
```

--------------------------------

### The file sinks

Source: https://github.com/delgan/loguru/blob/master/docs/api/logger.rst

The `retention` occurs at rotation or at sink stop if rotation is `None`. Files
resulting from previous sessions or rotations are automatically collected from disk. A file
is selected if it matches the pattern `"root(.*).ext(.*)"`, where `root` and `ext` are
derived from `os.path.splitext()` applied to the configured sink path (possible time
fields are beforehand replaced with `.*`). Afterwards, the list is processed to determine
files to be retained. This parameter accepts:

- an `int` which indicates the number of log files to keep, while older files are deleted.
- a `datetime.timedelta` which specifies the maximum age of files to keep.
- a `str` for human-friendly parametrization of the maximum age of files to keep.
  Examples: `"1 week, 3 days"`, `"2 months"`, ...
- a [`callable`](https://docs.python.org/3/library/functions.html#callable) which will be invoked before the retention process. It should accept the
  list of log files as argument and process to whatever it wants (moving files, removing
  them, etc.).
