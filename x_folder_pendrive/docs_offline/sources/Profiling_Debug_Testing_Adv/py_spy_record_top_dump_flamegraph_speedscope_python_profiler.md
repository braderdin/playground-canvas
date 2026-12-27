# py-spy — record top dump flamegraph speedscope python profiler

- Category: Profiling_Debug_Testing_Adv
- Library ID: /benfred/py-spy
- Source: Context7 MCP

### Record profile with py-spy record

Source: https://github.com/benfred/py-spy/blob/master/README.md

Generates a flame graph SVG of a running Python process by PID or by running a Python program. Use --format to change output format; see py-spy record --help for more options.

```bash
py-spy record -o profile.svg --pid 12345
# OR
py-spy record -o profile.svg -- python myprogram.py
```

--------------------------------

### py-spy CLI usage examples

Source: https://github.com/benfred/py-spy

Shows common invocations for recording flamegraphs, raw format, live top view, dump with locals and JSON, coredump analysis, and shell completions.

```bash
# record a flamegraph from a running process
py-spy record -o profile.svg --pid 12345
```

```bash
# record with a python program, raw format, 50 Hz, 30 seconds
py-spy record -f raw -r 50 -d 30 -- python myprogram.py
```

```bash
# live top view
py-spy top --pid 12345
```

```bash
# single dump with locals + JSON
py-spy dump -l -j --pid 12345
```

```bash
# coredump analysis (linux)
py-spy dump --core core.python.1234
```

```bash
# shell completions
py-spy completions bash
```

--------------------------------

### Usage > record

Source: https://github.com/benfred/py-spy/blob/master/README.md

### record

py-spy supports recording profiles to a file using the ```record``` command. For example, you can
generate a [flame graph](http://www.brendangregg.com/flamegraphs.html) of your python process by
going:

``` bash
py-spy record -o profile.svg --pid 12345
# OR
py-spy record -o profile.svg -- python myprogram.py
```

Which will generate an interactive SVG file looking like:

![flame graph](./images/flamegraph.svg)

You can change the file format to generate
[speedscope](https://github.com/jlfwong/speedscope) profiles or raw data with the ```--format``` parameter.
See ```py-spy record --help``` for information on other options including changing
the sampling rate, filtering to only include threads that hold the GIL, profiling native C extensions,
showing thread-ids, profiling subprocesses and more.

--------------------------------

### CLI usage examples

Source: https://github.com/benfred/py-spy

## CLI usage examples

```bash
# record a flamegraph from a running process
py-spy record -o profile.svg --pid 12345

# record with a python program, raw format, 50 Hz, 30 seconds
py-spy record -f raw -r 50 -d 30 -- python myprogram.py

# live top view
py-spy top --pid 12345

# single dump with locals + JSON
py-spy dump -l -j --pid 12345

# coredump analysis (linux)
py-spy dump --core core.python.1234

# shell completions
py-spy completions bash
```

--------------------------------

### Live top view with py-spy top

Source: https://github.com/benfred/py-spy/blob/master/README.md

Shows a live updating view of functions taking the most time, similar to Unix top. Use either a PID or a Python command.

```bash
py-spy top --pid 12345
# OR
py-spy top -- python myprogram.py
```
