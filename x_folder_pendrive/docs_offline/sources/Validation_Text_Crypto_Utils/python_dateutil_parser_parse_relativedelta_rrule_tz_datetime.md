# python-dateutil — parser parse relativedelta rrule tz datetime

- Category: Validation_Text_Crypto_Utils
- Library ID: /dateutil/dateutil
- Source: Context7 MCP

### Quick example: compute time until Easter with Friday 13th in August

Source: https://github.com/dateutil/dateutil/blob/master/README.rst

Demonstrates using dateutil's relativedelta, easter, rrule, and parser modules to find the next Easter after a year with a Friday 13th in August, and print the relative delta from today. The output shows the computed values.

```python
>>> from dateutil.relativedelta import *
>>> from dateutil.easter import *
>>> from dateutil.rrule import *
>>> from dateutil.parser import *
>>> from datetime import *
>>> now = parse("Sat Oct 11 17:13:46 UTC 2003")
>>> today = now.date()
>>> year = rrule(YEARLY,dtstart=now,bymonth=8,bymonthday=13,byweekday=FR)[0].year
>>> rdelta = relativedelta(easter(year), today)
>>> print("Today is: %s" % today)
Today is: 2003-10-11
>>> print("Year with next Aug 13th on a Friday is: %s" % year)
Year with next Aug 13th on a Friday is: 2004
>>> print("How far is the Easter of that year: %s" % rdelta)
How far is the Easter of that year: relativedelta(months=+6)
>>> print("And the Easter of that year is: %s" % (today+rdelta))
And the Easter of that year is: 2004-04-11
```

--------------------------------

### Parsing local tzname - Problem 1 test script

Source: https://github.com/dateutil/dateutil/blob/master/docs/exercises/index.rst

Test script for a function that parses datetime strings from the continental US, India, and Japan, returning timezone-aware datetimes with IANA timezones. The function should be implemented between the YOUR CODE comment blocks.

```python3
# --------- YOUR CODE -------------- #
from dateutil.parser import parse
from dateutil import tz

def parse_func_us_jp_ind():
    <<YOUR CODE HERE>>

# ---------------------------------- #

from dateutil import tz
from datetime import datetime


PARSE_TZ_TEST_DATETIMES = [
    datetime(2018, 1, 1, 12, 0),
    datetime(2018, 3, 20, 2, 0),
    datetime(2018, 5, 12, 3, 30),
    datetime(2014, 9, 1, 23)
]

PARSE_TZ_TEST_ZONES = [
    tz.gettz('America/New_York'),
    tz.gettz('America/Chicago'),
    tz.gettz('America/Denver'),
    tz.gettz('America/Los_Angeles'),
    tz.gettz('Asia/Kolkata'),
    tz.gettz('Asia/Tokyo'),
]

def test_parse():
    for tzi in PARSE_TZ_TEST_ZONES:
        for dt in PARSE_TZ_TEST_DATETIMES:
            dt_exp = dt.replace(tzinfo=tzi)
            dtstr = dt_exp.strftime('%Y-%m-%d %H:%M:%S %Z')

            dt_act = parse_func_us_jp_ind(dtstr)
            assert dt_act == dt_exp
            assert dt_act.tzinfo is dt_exp.tzinfo

if __name__ == "__main__":
    test_parse()
    print('Success!')
```

--------------------------------

### rrulestr resolves a TZID parameter to make DTSTART/EXDATE timezone-aware

Source: https://github.com/dateutil/dateutil/blob/master/src/dateutil/rrule.py

In _rrulestr._parse_date_value, a TZID= property parameter is resolved to a tzinfo via the tzids callable/mapping (defaulting to tz.gettz, but it can be a mapping derived from a tzical VTIMEZONE). The resulting tzinfo is attached to each parsed datetime, so a DTSTART (or EXDATE) parsed from an RFC string becomes timezone-aware and the resulting rrule iterates in that timezone. This is the core code answering how rrulestr handles a timezone-aware dtstart with tzical-provided zones.

```python
# ...
        for parm in parms:
            if parm.startswith("TZID="):
                try:
                    tzkey = rule_tzids[parm.split('TZID=')[-1]]
                except KeyError:
                    continue
                if tzids is None:
                    from . import tz
                    tzlookup = tz.gettz
                elif callable(tzids):
                    tzlookup = tzids
                else:
                    tzlookup = getattr(tzids, 'get', None)
                    if tzlookup is None:
                        msg = ('tzids must be a callable, mapping, or None, '
                               'not %s' % tzids)
                        raise ValueError(msg)

                TZID = tzlookup(tzkey)
                continue

            # RFC 5445 3.8.2.4: The VALUE parameter is optional, but may be found
            # only once.
            if parm not in {"VALUE=DATE-TIME", "VALUE=DATE"}:
                raise ValueError("unsupported parm: " + parm)
            else:
                if value_found:
                    msg = ("Duplicate value parameter found in: " + parm)
                    raise ValueError(msg)
                value_found = True

        for datestr in date_value.split(','):
            date = parser.parse(datestr, ignoretz=ignoretz, tzinfos=tzinfos)
            if TZID is not None:
                if date.tzinfo is None:
                    date = date.replace(tzinfo=TZID)
                else:
                    raise ValueError('DTSTART/EXDATE specifies multiple timezone')
            datevals.append(date)

        return datevals
```

--------------------------------

### Detecting the timezone boundary while parsing ISO time

Source: https://github.com/dateutil/dateutil/blob/master/src/dateutil/parser/isoparser.py

Inside _parse_isotime (called by isoparse), when the parser encounters a '+', '-', 'Z', or 'z' character while scanning the time portion, it treats the remainder of the string as an ISO 8601 timezone and parses it via _parse_tzstr, storing the resulting tzinfo as the last component before constructing the datetime.

```python
            if timestr[pos:pos + 1] in b'-+Zz':
                # Detect time zone boundary
                components[-1] = self._parse_tzstr(timestr[pos:])
                pos = len_str
                break
```

--------------------------------

### rrulestr token parsing (INTERVAL, WKST, BYSETPOS, BYMONTHDAY) and dtstart threading

Source: https://github.com/dateutil/dateutil/blob/master/src/dateutil/rrule.py

The _rrulestr class maps RRULE string tokens to rrule keyword arguments: INTERVAL and COUNT are parsed as ints, BYSETPOS/BYMONTHDAY (and other BY* lists) are split into int lists, and WKST is mapped to a weekday index via _weekday_map. _parse_rfc_rrule then builds the rrule from those kwargs, threading the dtstart argument (the default recurrence start when the string has no DTSTART) into rrule(dtstart=dtstart, ...).

```python
    _handle_INTERVAL = _handle_int
    _handle_COUNT = _handle_int
    _handle_BYSETPOS = _handle_int_list
    _handle_BYMONTH = _handle_int_list
    _handle_BYMONTHDAY = _handle_int_list
    _handle_BYYEARDAY = _handle_int_list
    _handle_BYEASTER = _handle_int_list
    _handle_BYWEEKNO = _handle_int_list
    _handle_BYHOUR = _handle_int_list
    _handle_BYMINUTE = _handle_int_list
    _handle_BYSECOND = _handle_int_list
# ...
    def _handle_WKST(self, rrkwargs, name, value, **kwargs):
        rrkwargs["wkst"] = self._weekday_map[value]
# ...
    def _parse_rfc_rrule(self, line,
                         dtstart=None,
                         cache=False,
                         ignoretz=False,
                         tzinfos=None):
        if line.find(':') != -1:
            name, value = line.split(':')
            if name != "RRULE":
                raise ValueError("unknown parameter name")
        else:
            value = line
        rrkwargs = {}
        for pair in value.split(';'):
            name, value = pair.split('=')
            name = name.upper()
            value = value.upper()
            try:
                getattr(self, "_handle_"+name)(rrkwargs, name, value,
                                               ignoretz=ignoretz,
                                               tzinfos=tzinfos)
            except AttributeError:
                raise ValueError("unknown parameter '%s'" % name)
            except (KeyError, ValueError):
                raise ValueError("invalid '%s': %s" % (name, value))
        return rrule(dtstart=dtstart, cache=cache, **rrkwargs)
```
