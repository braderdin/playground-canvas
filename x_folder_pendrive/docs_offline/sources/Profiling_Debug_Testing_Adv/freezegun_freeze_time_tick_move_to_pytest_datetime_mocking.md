# freezegun — freeze_time tick move_to pytest datetime mocking

- Category: Profiling_Debug_Testing_Adv
- Library ID: /spulec/freezegun
- Source: Context7 MCP

### move_to() with string argument

Source: https://github.com/spulec/freezegun

move_to() accepts the same types as freeze_time: string, date, or datetime. Jumps the frozen time to the specified instant.

```python
@freeze_time("2012-01-14", as_arg=True)
def test(frozen_time):
    assert datetime.datetime.now() == datetime.datetime(2012, 1, 14)
    frozen_time.move_to("2014-02-12")
    assert datetime.datetime.now() == datetime.datetime(2014, 2, 12)
```

--------------------------------

### move_to: move to specific datetime

Source: https://github.com/spulec/freezegun/blob/master/README.rst

Use the frozen object's move_to() method to change the frozen time to a specific datetime. The parameter can be any valid freeze_time date (string, date, datetime).

```python
def test_move_to():
    initial_datetime = datetime.datetime(year=1, month=7, day=12,
                                        hour=15, minute=6, second=3)

    other_datetime = datetime.datetime(year=2, month=8, day=13,
                                        hour=14, minute=5, second=0)
    with freeze_time(initial_datetime) as frozen_datetime:
        assert frozen_datetime() == initial_datetime

        frozen_datetime.move_to(other_datetime)
        assert frozen_datetime() == other_datetime

        frozen_datetime.move_to(initial_datetime)
        assert frozen_datetime() == initial_datetime
```

```python
@freeze_time("2012-01-14", as_arg=True)
def test(frozen_time):
    assert datetime.datetime.now() == datetime.datetime(2012, 1, 14)
    frozen_time.move_to("2014-02-12")
    assert datetime.datetime.now() == datetime.datetime(2014, 2, 12)
```

--------------------------------

### Manual ticks with tick()

Source: https://github.com/spulec/freezegun

tick() advances the frozen time by one second by default, or by a specified number of seconds (int/float) or timedelta. Returns the new datetime (since 1.5.0).

```python
with freeze_time(initial_datetime) as frozen_datetime:
    frozen_datetime.tick()
    assert frozen_datetime() == initial_datetime + datetime.timedelta(seconds=1)

    frozen_datetime.tick(delta=datetime.timedelta(seconds=10))
    assert frozen_datetime() == initial_datetime + datetime.timedelta(seconds=11)

    frozen_datetime.tick(5)   # 5 seconds
```

--------------------------------

### FrozenDateTimeFactory.move_to

Source: https://github.com/spulec/freezegun

Moves the frozen date to the given target_datetime. Implemented as a delta tick, so the step width is the exact difference.

```APIDOC
## FrozenDateTimeFactory.move_to

### Description
Moves the frozen date to the given target_datetime. Implemented as a delta tick, so the step width is the exact difference.

### Method
Method

### Parameters
#### Parameters
- **target_datetime** (_Freezable) - Required - Destination; see [types.md](../types.md)

### Response
#### Success Response
- **return** (None) - No return value.

### Request Example
```python
with freeze_time("2012-01-14") as frozen:
    frozen.move_to("2014-02-12")
    assert datetime.datetime.now() == datetime.datetime(2014, 2, 12)
```
```

--------------------------------

### Guide: time factories — tick, move_to, and auto-ticking > Moving to a specific datetime

Source: https://github.com/spulec/freezegun

## Moving to a specific datetime

`move_to()` accepts anything `freeze_time(...)` accepts — string, `date`, or `datetime`:

```python
@freeze_time("2012-01-14", as_arg=True)
def test(frozen_time):
    assert datetime.datetime.now() == datetime.datetime(2012, 1, 14)
    frozen_time.move_to("2014-02-12")
    assert datetime.datetime.now() == datetime.datetime(2014, 2, 12)
```

Note the README's API listing documents `_freeze_time.move_to` as well; on the `_freeze_time` object it exists
through the factory returned by `start()`/`__enter__()`.
