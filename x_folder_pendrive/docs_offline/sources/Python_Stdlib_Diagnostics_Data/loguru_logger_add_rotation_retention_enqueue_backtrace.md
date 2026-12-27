# loguru — logger add rotation retention enqueue backtrace

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /delgan/loguru
- Source: Context7 MCP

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

--------------------------------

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

### The file sinks

Source: https://github.com/delgan/loguru/blob/master/docs/api/logger.rst

The `rotation` check is made before logging each message. If there is already an existing
file with the same name that the file to be created, then the existing file is renamed by
appending the date to its basename to prevent file overwriting. This parameter accepts:

- an `int` which specifies the (approximate) maximum file size in bytes before the current
  log file is closed and a new one is started.
- a `datetime.timedelta` which indicates the frequency of each new rotation.
- a `datetime.time` which specifies the hour when the daily rotation should occur.
- a `str` for human-friendly parametrization of one of the previously enumerated types.
  Examples: `"100 MB"`, `"0.5 GB"`, `"1 month 2 weeks"`, `"4 days"`, `"10h"`,
  `"monthly"`, `"18:00"`, `"sunday"`, `"w0"`, `"monday at 12:00"`, ...
- a [`callable`](https://docs.python.org/3/library/functions.html#callable) which will be invoked before logging. It should accept two arguments: the
  logged message and the file object, and it should return `True` if the rotation should
  happen now, `False` otherwise.

--------------------------------

### Enable backtrace and diagnose for detailed exceptions

Source: https://github.com/delgan/loguru/blob/master/README.md

Configure the logger to include full stack traces with variable values. Note that diagnose=True is the default and may leak sensitive data in production.

```python
logger.add("out.log", backtrace=True, diagnose=True)

def func(a, b):
    return a / b

def nested(c):
    try:
        func(5, c)
    except ZeroDivisionError:
        logger.exception("What?!")

nested(0)
```

```none
2018-07-17 01:38:43.975 | ERROR    | __main__:nested:10 - What?!
Traceback (most recent call last):

  File "test.py", line 12, in <module>
    nested(0)
    └ <function nested at 0x7f5c755322f0>

> File "test.py", line 8, in nested
    func(5, c)
    │       └ 0
    └ <function func at 0x7f5c79fc2e18>

  File "test.py", line 4, in func
    return a / b
           │   └ 0
           └ 5

ZeroDivisionError: division by zero
```

--------------------------------

### Log exception with backtrace and diagnose

Source: https://github.com/delgan/loguru/blob/master/docs/overview.rst

Configures a sink with backtrace=True and diagnose=True to display full stack traces including variable values. Caution: diagnose=True is default and may leak sensitive data in production. The example shows a ZeroDivisionError being logged with logger.exception. This feature does not work on the default Python REPL due to unavailable frame data.

```python
# Caution, "diagnose=True" is the default and may leak sensitive data in prod
logger.add("out.log", backtrace=True, diagnose=True)

def func(a, b):
    return a / b

def nested(c):
    try:
        func(5, c)
    except ZeroDivisionError:
        logger.exception("What?!")

nested(0)
```

```none
2018-07-17 01:38:43.975 | ERROR    | __main__:nested:10 - What?!
Traceback (most recent call last):

  File "test.py", line 12, in <module>
    nested(0)
    └ <function nested at 0x7f5c755322f0>

> File "test.py", line 8, in nested
    func(5, c)
    │       └ 0
    └ <function func at 0x7f5c79fc2e18>

  File "test.py", line 4, in func
    return a / b
           │   └ 0
           └ 5

ZeroDivisionError: division by zero
```
