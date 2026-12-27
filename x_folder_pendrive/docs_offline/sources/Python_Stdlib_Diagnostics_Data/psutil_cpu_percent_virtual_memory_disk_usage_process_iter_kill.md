# psutil — cpu_percent virtual_memory disk_usage process_iter kill

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /giampaolo/psutil
- Source: Context7 MCP

### cpu_percent(interval=None)

Source: https://github.com/giampaolo/psutil/blob/master/docs/api.rst

Returns process CPU utilization as a percentage. Values can exceed 100.0 if the process runs multiple threads on different CPUs. The interval parameter controls whether the measurement is blocking or non-blocking.

```APIDOC
## cpu_percent(interval=None)

### Description
Returns process CPU utilization as a percentage. Values can exceed 100.0 if the process runs multiple threads on different CPUs. The interval parameter controls whether the measurement is blocking or non-blocking.

### Method
cpu_percent(interval=None)

### Parameters
- **interval** (float or None) - Optional. Expressed in seconds. If > 0.0, measures CPU times before and after the interval (blocking). If 0.0 or None, returns the utilization since the last call or module import, returning immediately.

### Response
#### Success Response
- **percentage** (float) - Process CPU utilization as a percentage.

### Request Example
```pycon
>>> import psutil
>>> p = psutil.Process()
>>> # blocking
>>> p.cpu_percent(interval=1)
2.0
>>> # non-blocking (percentage since last call)
>>> p.cpu_percent(interval=None)
2.9
```
```

--------------------------------

### System RAM via virtual_memory()

Source: https://github.com/giampaolo/psutil/blob/master/psutil/__init__.py

The public psutil.virtual_memory() function returns system RAM statistics (total, available, used, free, percent, ...) as a named tuple; it is now a soft-deprecated alias for memory_physical(), which on Windows is backed by GetPerformanceInfo().

```python
# DEPRECATED (soft)
def virtual_memory() -> smem:
    """SOFT-DEPRECATED alias for memory_physical()."""
    return memory_physical()
```

--------------------------------

### Disk functions: disk_partitions, disk_usage, disk_io_counters

Source: https://github.com/giampaolo/psutil/blob/master/docs/api-overview.rst

Quick reference for psutil disk-related functions on Linux. Shows typical output for disk_partitions(), disk_usage('/'), and disk_io_counters(perdisk=False).

```pycon
>>> import psutil
>>>
>>> psutil.disk_partitions()
[sdiskpart(device='/dev/sda1', mountpoint='/', fstype='ext4', opts='rw,nosuid'),
 sdiskpart(device='/dev/sda2', mountpoint='/home', fstype='ext', opts='rw')]
>>>
>>> psutil.disk_usage('/')
sdiskusage(total=21378641920, used=4809781248, free=15482871808, percent=22.5)
>>>
>>> psutil.disk_io_counters(perdisk=False)
sdiskio(read_count=719566,
        write_count=1082197,
        read_bytes=18626220032,
        write_bytes=24081764352,
        read_time=5023392,
        write_time=63199568,
        read_merged_count=619166,
        write_merged_count=812396,
        busy_time=4523412)
>>>

```

--------------------------------

### virtual_memory() and swap_memory() soft deprecated

Source: https://github.com/giampaolo/psutil/blob/master/docs/migration/8.0.rst

The virtual_memory() and swap_memory() functions are soft deprecated. Use memory_physical() and memory_swap() instead. The old names continue to work as soft deprecated aliases without warnings.

```APIDOC
### Description
Use `memory_physical()` and `memory_swap()` instead of the deprecated `virtual_memory()` and `swap_memory()` functions.

### Method
N/A (Python function)

### Endpoint
N/A

### Parameters
N/A

### Response
N/A

### Request Example
```python
# old
psutil.virtual_memory()
psutil.swap_memory()

# new
psutil.memory_physical()
psutil.memory_swap()
```
```

--------------------------------

### kill

Source: https://github.com/giampaolo/psutil/blob/master/docs/api.rst

#### kill()

Kill the current process by using `SIGKILL` signal, preemptively checking
whether PID has been reused. On UNIX this is the same as
`os.kill(pid, signal.SIGKILL)`. On Windows this is done by using
[TerminateProcess](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-terminateprocess).
