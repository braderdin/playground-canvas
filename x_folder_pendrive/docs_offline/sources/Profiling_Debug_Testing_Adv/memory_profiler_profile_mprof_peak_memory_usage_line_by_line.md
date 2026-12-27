# memory-profiler — profile mprof peak memory usage line by line

- Category: Profiling_Debug_Testing_Adv
- Library ID: /pythonprofilers/memory_profiler
- Source: Context7 MCP

### Memory Profiler > Usage > line-by-line memory usage

Source: https://github.com/pythonprofilers/memory_profiler/blob/master/README.rst

Execute the code passing the option ``-m memory_profiler`` to the
python interpreter to load the memory_profiler module and print to
stdout the line-by-line analysis. If the file name was example.py,
this would result in::

    $ python -m memory_profiler example.py

Output will follow::

    Line #    Mem usage    Increment  Occurrences   Line Contents
    ============================================================
         3   38.816 MiB   38.816 MiB           1   @profile
         4                                         def my_func():
         5   46.492 MiB    7.676 MiB           1       a = [1] * (10 ** 6)
         6  199.117 MiB  152.625 MiB           1       b = [2] * (2 * 10 ** 7)
         7   46.629 MiB -152.488 MiB           1       del b
         8   46.629 MiB    0.000 MiB           1       return a


The first column represents the line number of the code that has been
profiled, the second column (*Mem usage*) the memory usage of the
Python interpreter after that line has been executed. The third column
(*Increment*) represents the difference in memory of the current line
with respect to the last one. The fourth column (*Occurrences*) shows
the number of times that profiler has executed each line. The last column
(*Line Contents*) prints the code that has been profiled.

--------------------------------

### Run memory_profiler from command line

Source: https://github.com/pythonprofilers/memory_profiler/wiki/Usage

Execute the profiled script with the `-m memory_profiler` option to load the module and print the line-by-line analysis to stdout.

```bash
$ python -m memory_profiler example.py
```

--------------------------------

### Using %mprun in line mode

Source: https://github.com/pythonprofilers/memory_profiler/blob/master/README.rst

Runs line-by-line memory profiling on a function defined in a file using the -f parameter.

```python
In [1]: from example import my_func, my_func_2

In [2]: %mprun -f my_func my_func()
```

--------------------------------

### Example output of memory_profiler

Source: https://github.com/pythonprofilers/memory_profiler/wiki/Usage

Shows the line-by-line memory usage report. Columns: line number, memory usage after execution, increment, occurrences, and line contents.

```text
Line #    Mem usage    Increment  Occurences   Line Contents
============================================================
	 3   38.816 MiB   38.816 MiB           1   @profile
	 4                                         def my_func():
	 5   46.492 MiB    7.676 MiB           1       a = [1] * (10 ** 6)
	 6  199.117 MiB  152.625 MiB           1       b = [2] * (2 * 10 ** 7)
	 7   46.629 MiB -152.488 MiB           1       del b
	 8   46.629 MiB    0.000 MiB           1       return a
```

--------------------------------

### mprof CLI commands

Source: https://github.com/pythonprofilers/memory_profiler/blob/master/_autodocs/index.md

Command-line usage: run the module profiler, record and plot memory usage, list/remove/clean profiles.

```bash
python -m memory_profiler example.py
mprof run python app.py && mprof plot -f -s
mprof list && mprof peak && mprof rm 0 && mprof clean
```
