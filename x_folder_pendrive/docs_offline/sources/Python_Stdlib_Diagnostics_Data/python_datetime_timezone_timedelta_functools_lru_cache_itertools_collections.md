# python — datetime timezone timedelta functools lru_cache itertools collections

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /python/cpython
- Source: Context7 MCP

### datetime.timezone(offset)

Source: https://github.com/python/cpython/blob/main/Doc/library/datetime.rst

The timezone class is a subclass of tzinfo, each instance of which represents a time zone defined by a fixed offset from UTC. The offset argument must be a timedelta object representing the difference between local time and UTC, strictly between -timedelta(hours=24) and timedelta(hours=24). The optional name argument is a string used as the value returned by tzname().

```APIDOC
## datetime.timezone(offset)

### Description
The timezone class is a subclass of tzinfo, each instance of which represents a time zone defined by a fixed offset from UTC. The offset argument must be a timedelta object representing the difference between local time and UTC, strictly between -timedelta(hours=24) and timedelta(hours=24). The optional name argument is a string used as the value returned by tzname().

### Method
Constructor

### Endpoint
datetime.timezone(offset)

### Parameters
- **offset** (timedelta) - Required - The difference between local time and UTC. Must be strictly between -timedelta(hours=24) and timedelta(hours=24), otherwise ValueError is raised.
- **name** (str) - Optional - If specified, used as the value returned by tzname().

### Version Added
Added in version 3.2.

### Version Changed
Changed in version 3.7: The UTC offset is not restricted to a whole number of minutes.
```

--------------------------------

### timezone objects > *class* datetime.timezone(offset)

Source: https://github.com/python/cpython/blob/main/Doc/library/datetime.rst

### *class* datetime.timezone(offset)

The *offset* argument must be specified as a [`timedelta`](#datetime.timedelta)
object representing the difference between the local time and UTC. It must
be strictly between `-timedelta(hours=24)` and
`timedelta(hours=24)`, otherwise [`ValueError`](../builtins/exceptions.md#ValueError) is raised.

The *name* argument is optional. If specified it must be a string that
will be used as the value returned by the [`datetime.tzname()`](#datetime.datetime.tzname) method.

#### Versionadded
Added in version 3.2.

#### Versionchanged
Changed in version 3.7: The UTC offset is not restricted to a whole number of minutes.

--------------------------------

### Create timezone-aware datetime objects with datetime.timezone.utc

Source: https://github.com/python/cpython/blob/main/Doc/whatsnew/3.2.rst

Use the new datetime.timezone type to create timezone-aware datetime objects with a fixed UTC offset. The example shows getting the current time with dt.datetime.now(dt.timezone.utc) and parsing a string with a UTC offset using dt.datetime.strptime.

```python3
>>> import datetime as dt

>>> dt.datetime.now(dt.timezone.utc)
datetime.datetime(2010, 12, 8, 21, 4, 2, 923754, tzinfo=datetime.timezone.utc)

>>> dt.datetime.strptime("01/01/2000 12:00 +0000", "%m/%d/%Y %H:%M %z")
datetime.datetime(2000, 1, 1, 12, 0, tzinfo=datetime.timezone.utc)
```

--------------------------------

### timezone objects > timezone.utc

Source: https://github.com/python/cpython/blob/main/Doc/library/datetime.rst

Class attributes:

#### timezone.utc

The UTC time zone, `timezone(timedelta(0))`.

--------------------------------

### timezone.utc

Source: https://github.com/python/cpython/blob/main/Doc/library/datetime.rst

The UTC time zone, timezone(timedelta(0)).

```APIDOC
## timezone.utc

### Description
The UTC time zone, timezone(timedelta(0)).

### Type
timezone
```
