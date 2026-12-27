# python — cProfile pstats SortKey Stats profile function

- Category: Profiling_Debug_Testing_Adv
- Library ID: /python/cpython
- Source: Context7 MCP

### Sort profile data using SortKey options

Source: https://github.com/python/cpython/blob/main/Doc/library/pstats.rst

Applies different sort keys such as cumulative time, internal function time, and function name to highlight performance aspects.

```python
from pstats import SortKey

# Functions that consume the most cumulative time
p.sort_stats(SortKey.CUMULATIVE).print_stats(10)

# Functions that consume the most time in their own code
p.sort_stats(SortKey.TIME).print_stats(10)

# Functions sorted by name
p.sort_stats(SortKey.NAME).print_stats()
```

--------------------------------

### pstats.SortKey

Source: https://github.com/python/cpython/blob/main/Doc/library/pstats.rst

An enumeration of valid sort keys used for sorting profile statistics via Stats.sort_stats(). Defines keys such as call counts, cumulative time, filenames, and internal execution time.

```APIDOC
### class pstats.SortKey

#### Description
An enumeration of valid sort keys for `Stats.sort_stats()`.

#### Enum Members
- `CALLS`: Sort by call count.
- `CUMULATIVE`: Sort by cumulative time.
- `FILENAME`: Sort by file name.
- `LINE`: Sort by line number.
- `NAME`: Sort by function name.
- `NFL`: Sort by name, then file, then line number (numeric line sort).
- `PCALLS`: Sort by primitive (non-recursive) call count.
- `STDNAME`: Sort by standard name (string-based line sort).
- `TIME`: Sort by internal time (time in function excluding subcalls).
```

--------------------------------

### Profile code manually using the Profile class

Source: https://github.com/python/cpython/blob/main/Doc/library/profiling.tracing.rst

Provides fine-grained control by explicitly enabling and disabling profiling around code blocks, then formatting and printing results with pstats.

```python3
import profiling.tracing
import pstats
from io import StringIO

pr = profiling.tracing.Profile()
pr.enable()
# ... code to profile ...
pr.disable()

# Print results
s = StringIO()
ps = pstats.Stats(pr, stream=s).sort_stats(pstats.SortKey.CUMULATIVE)
ps.print_stats()
print(s.getvalue())
```

--------------------------------

### Using Profile class to format profile results without writing to file

Source: https://github.com/python/cpython/blob/main/Doc/library/profile.rst

Directly using the Profile class allows formatting profile results without writing the profile data to a file. Enable profiling, run code, disable, then use pstats.Stats to print sorted statistics to a StringIO stream.

```python3
import profiling.tracing
import pstats
import io
from pstats import SortKey

pr = profiling.tracing.Profile()
pr.enable()
# ... do something ...
pr.disable()
s = io.StringIO()
sortby = SortKey.CUMULATIVE
ps = pstats.Stats(pr, stream=s).sort_stats(sortby)
ps.print_stats()
print(s.getvalue())
```

--------------------------------

### Sort by cumulative time and limit results

Source: https://github.com/python/cpython/blob/main/Doc/library/pstats.rst

Sorts profile data by SortKey.CUMULATIVE and restricts the printed output to the top 10 functions.

```python
from pstats import SortKey

p = pstats.Stats('profile_output.prof')
p.sort_stats(SortKey.CUMULATIVE).print_stats(10)
```
