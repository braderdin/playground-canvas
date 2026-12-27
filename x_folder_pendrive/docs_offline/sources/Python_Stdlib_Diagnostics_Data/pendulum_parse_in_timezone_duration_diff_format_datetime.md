# pendulum — parse in_timezone duration diff format datetime

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /python-pendulum/pendulum
- Source: Context7 MCP

### in_timezone() / in_tz()

Source: https://github.com/python-pendulum/pendulum/blob/master/docs/docs/fluent_helpers.md

Converts the time to the specified timezone, returning a new instance with the converted time.

```APIDOC
## in_timezone() / in_tz()

### Description
Converts the time to the specified timezone, returning a new instance with the converted time.

### Method
in_timezone() / in_tz()

### Parameters
- **tz** (string) - Required - Timezone to convert to

### Response
Returns a new instance with the time converted to the specified timezone.

### Request Example
```python
>>> dt = dt.in_tz('Europe/Paris')
>>> print(dt)
'2013-03-31T04:30:00+02:00'

>>> dt = dt.in_tz('Europe/Paris').in_tz('UTC')
>>> print(dt)
'2013-03-31T02:30:00+00:00'
```
```

--------------------------------

### Using diff() to get total difference in various units

Source: https://github.com/python-pendulum/pendulum/blob/master/docs/docs/difference.md

The diff() method returns an Interval representing the total duration between two DateTime instances. All values are truncated, not rounded. The first parameter is the DateTime to compare to (defaults to now()), and the second optional parameter indicates whether to return the absolute value (default True) or a relative value with a negative sign if the passed date is less than the current instance.

```python
>>> import pendulum

>>> dt_ottawa = pendulum.datetime(2000, 1, 1, tz='America/Toronto')
>>> dt_vancouver = pendulum.datetime(2000, 1, 1, tz='America/Vancouver')

>>> dt_ottawa.diff(dt_vancouver).in_hours()
3
>>> dt_ottawa.diff(dt_vancouver, False).in_hours()
3
>>> dt_vancouver.diff(dt_ottawa, False).in_hours()
-3

>>> dt = pendulum.datetime(2012, 1, 31, 0)
>>> dt.diff(dt.add(months=1)).in_days()
29
>>> dt.diff(dt.subtract(months=1), False).in_days()
-31

>>> dt = pendulum.datetime(2012, 4, 30, 0)
>>> dt.diff(dt.add(months=1)).in_days()
30
>>> dt.diff(dt.add(weeks=1)).in_days()
7

>>> dt = pendulum.datetime(2012, 1, 1, 0)
>>> dt.diff(dt.add(seconds=59)).in_minutes()
0
>>> dt.diff(dt.add(seconds=60)).in_minutes()
1
>>> dt.diff(dt.add(seconds=119)).in_minutes()
1
>>> dt.diff(dt.add(seconds=120)).in_minutes()
2
```

--------------------------------

### pendulum.parse()

Source: https://github.com/python-pendulum/pendulum/blob/master/docs/docs/parsing.md

Parses a datetime string in RFC 3339, ISO 8601, or other common formats. Supports optional timezone specification and strict mode control.

```APIDOC
## pendulum.parse()

### Description
Parses a datetime string in RFC 3339, ISO 8601, or other common formats. Supports optional timezone specification and strict mode control.

### Method
Function call

### Signature
`pendulum.parse(string, tz=None, strict=True, exact=False)`

### Parameters
- **string** (str) - Required - The datetime string to parse.
- **tz** (str) - Optional - Timezone name (e.g., 'Europe/Paris') to set the timezone of the parsed datetime.
- **strict** (bool) - Optional - If True (default), raises an exception for non-standard strings; if False, falls back to the dateutil parser.
- **exact** (bool) - Optional - If True, returns the exact type (Date, Time, etc.) represented by the string.

### Response
Returns a Pendulum datetime instance (or Date/Time if exact=True). Raises ParserError for unparseable strings in strict mode.

### Request Example
```python
>>> import pendulum
>>> dt = pendulum.parse('1975-05-21T22:00:00')
>>> print(dt)
'1975-05-21T22:00:00+00:00'

>>> dt = pendulum.parse('1975-05-21T22:00:00', tz='Europe/Paris')
>>> print(dt)
'1975-05-21T22:00:00+01:00'

>>> dt = pendulum.parse('1975-05-21 22:00:00')

>>> dt = pendulum.parse('31-01-01')
Traceback (most recent call last):
...
ParserError: Unable to parse string [31-01-01]

>>> dt = pendulum.parse('31-01-01', strict=False)
>>> print(dt)
'2031-01-01T00:00:00+00:00'

>>> pendulum.parse('2012-05-03', exact=True)
Date(2012, 05, 03)

>>> pendulum.parse('12:04:23', exact=True)
Time(12, 04, 23)
```
```

--------------------------------

### Switching timezones with in_timezone() and in_tz()

Source: https://github.com/python-pendulum/pendulum/blob/master/docs/docs/timezones.md

Shows how to change the timezone of a DateTime instance using the in_timezone() method or its alias in_tz().

```python
>>> in_paris = pendulum.datetime(2016, 8, 7, 22, 24, 30, tz='Europe/Paris')
'2016-08-07T22:24:30+02:00'
>>> in_paris.in_timezone('America/New_York')
'2016-08-07T16:24:30-04:00'
>>> in_paris.in_tz('Asia/Tokyo')
'2016-08-08T05:24:30+09:00'
```

--------------------------------

### Difference

Source: https://github.com/python-pendulum/pendulum/blob/master/docs/docs/difference.md

The `diff()` method returns an [Interval](#interval) instance that represents the total duration
between two `DateTime` instances. This interval can be then expressed in various units.
These interval methods always return *the total difference expressed* in the specified time requested.
All values are truncated and not rounded.

The `diff()` method has a default first parameter which is the `DateTime` instance to compare to,
or `None` if you want to use `now()`.
The 2nd parameter is optional and indicates if you want the return value to be the absolute value
or a relative value that might have a `-` (negative) sign if the passed in date
is less than the current instance.
This will default to `True`, return the absolute value.
