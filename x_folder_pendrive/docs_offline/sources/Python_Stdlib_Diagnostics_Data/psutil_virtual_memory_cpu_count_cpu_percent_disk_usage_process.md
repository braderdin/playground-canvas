# psutil — virtual_memory cpu_count cpu_percent disk_usage process

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /giampaolo/psutil
- Source: Context7 MCP

### disk_usage example

Source: https://github.com/giampaolo/psutil/blob/master/docs/api.rst

Returns disk usage statistics for the partition containing the given path. On UNIX, path must be within a mounted filesystem partition. UNIX reserves 5% of disk space for root, so percent may appear ~5% higher than expected.

```pycon
>>> import psutil
>>> psutil.disk_usage('/')
sdiskusage(total=21378641920, used=4809781248, free=15482871808, percent=22.5)
```

--------------------------------

### cpu_count() usage examples

Source: https://github.com/giampaolo/psutil/blob/master/docs/api.rst

Shows how to get logical and physical CPU counts with psutil.cpu_count(). On a system with 2 cores + Hyper Threading, logical count is 4 and physical count is 2. Unlike os.cpu_count(), it is not influenced by PYTHON_CPU_COUNT.

```pycon
>>> import psutil
>>> psutil.cpu_count()
4
>>> psutil.cpu_count(logical=False)
2
```

--------------------------------

### Windows disk usage (disk_usage)

Source: https://github.com/giampaolo/psutil/blob/master/psutil/_pswindows.py

Windows implementation of disk usage for a given path. Calls the C extension's disk_usage(), falls back to the parent directory when the path is not a directory, and returns total, used, free and percent usage as a named tuple.

```python
def disk_usage(path):
    """Return disk usage associated with path."""
    if isinstance(path, bytes):
        # XXX: do we want to use "strict"? Probably yes, in order
        # to fail immediately. After all we are accepting input here...
        path = path.decode(ENCODING, errors="strict")
    try:
        total, used, free = _psutil.disk_usage(path)
    except NotADirectoryError:
        if not os.path.isabs(path):
            path = os.path.join(os.getcwd(), path)
        total, used, free = _psutil.disk_usage(os.path.dirname(path))
    percent = usage_percent(used, total, round_=1)
    return ntp.sdiskusage(total, used, free, percent)
```

--------------------------------

### CPU functions: cpu_times, cpu_percent, cpu_count, cpu_stats, cpu_freq, getloadavg

Source: https://github.com/giampaolo/psutil/blob/master/docs/api-overview.rst

Quick reference for psutil CPU-related functions on Linux. Shows typical output for cpu_times(), cpu_percent(interval=1), cpu_percent(interval=1, percpu=True), cpu_times_percent(interval=1, percpu=False), cpu_count(), cpu_count(logical=False), cpu_stats(), cpu_freq(), and getloadavg(). Note getloadavg() is also available on Windows (emulated).

```pycon
>>> import psutil
>>>
>>> psutil.cpu_times()
scputimes(user=3961.46,
          system=2150.659,
          idle=16900.540,
          nice=169.729,
          iowait=629.59,
          irq=0.0,
          softirq=19.42,
          steal=0.0,
          guest=0,
          guest_nice=0.0)
>>>
>>> for x in range(3):
...     psutil.cpu_percent(interval=1)
...
4.0
5.9
3.8
>>>
>>> for x in range(3):
...     psutil.cpu_percent(interval=1, percpu=True)
...
[4.0, 6.9, 3.7, 9.2]
[7.0, 8.5, 2.4, 2.1]
[1.2, 9.0, 9.9, 7.2]
>>>
>>> for x in range(3):
...     psutil.cpu_times_percent(interval=1, percpu=False)
...
scputimes(user=1.5, system=0.5, idle=96.5, nice=0.0, iowait=1.5, irq=0.0, softirq=0.0, steal=0.0, guest=0.0, guest_nice=0.0)
scputimes(user=1.0, system=0.0, idle=99.0, nice=0.0, iowait=0.0, irq=0.0, softirq=0.0, steal=0.0, guest=0.0, guest_nice=0.0)
scputimes(user=2.0, system=0.0, idle=98.0, nice=0.0, iowait=0.0, irq=0.0, softirq=0.0, steal=0.0, guest=0.0, guest_nice=0.0)
>>>
>>> psutil.cpu_count()
4
>>> psutil.cpu_count(logical=False)
2
>>>
>>> psutil.cpu_stats()
scpustats(ctx_switches=20455687, interrupts=6598984, soft_interrupts=2134212, syscalls=0)
>>>
>>> psutil.cpu_freq()
scpufreq(current=931.42925, min=800.0, max=3500.0)
>>>
>>> psutil.getloadavg()  # also on Windows (emulated)
(3.14, 3.89, 4.67)
>>>

```

--------------------------------

### cpu_percent() usage examples

Source: https://github.com/giampaolo/psutil/blob/master/docs/api.rst

Shows blocking, non-blocking, and per-CPU usage of psutil.cpu_percent(). The first non-blocking call returns 0.0 and should be ignored; call with at least 0.1 seconds between calls for accuracy. Thread-safe since version 5.9.6.

```pycon
>>> import psutil
>>> # blocking
>>> psutil.cpu_percent(interval=1)
2.0
>>> # non-blocking (percentage since last call)
>>> psutil.cpu_percent(interval=None)
2.9
>>> # blocking, per-cpu
>>> psutil.cpu_percent(interval=1, percpu=True)
[4.0, 6.9, 3.7, 9.2]
>>>
```
