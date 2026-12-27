# python — pathlib subprocess argparse json asyncio

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /python/cpython
- Source: Context7 MCP

### asyncio.create_subprocess_exec

Source: https://github.com/python/cpython/blob/main/Doc/library/asyncio-subprocess.rst

Create a subprocess. The limit argument sets the buffer limit for StreamReader wrappers for stdout and stderr (if subprocess.PIPE is passed to stdout and stderr arguments). Return a Process instance.

```APIDOC
## async asyncio.create_subprocess_exec(program, *args, stdin=None, stdout=None, stderr=None, limit=65536, **kwds)

### Description
Create a subprocess. The *limit* argument sets the buffer limit for StreamReader wrappers for stdout and stderr (if subprocess.PIPE is passed to stdout and stderr arguments). Return a Process instance.

### Method
async function

### Endpoint
asyncio.create_subprocess_exec

### Parameters
- **program** (str) - Required - The program to execute.
- ***args** - Optional - Additional arguments for the program.
- **stdin** - Optional - Standard input. Default is None.
- **stdout** - Optional - Standard output. Default is None.
- **stderr** - Optional - Standard error. Default is None.
- **limit** (int) - Optional - Buffer limit for StreamReader wrappers. Default is 65536.
- ****kwds** - Optional - Additional keyword arguments. See loop.subprocess_exec() for other parameters.

### Response
Returns a Process instance.

### Notes
If the process object is garbage collected while the process is still running, the child process will be killed.

Changed in version 3.10: Removed the *loop* parameter.
```

--------------------------------

### gzip-compressed JSON stream analysis driven by argparse (check-html-ids tool)

Source: https://github.com/python/cpython/blob/main/Doc/tools/check-html-ids.py

The main() of the standard CPython Doc-checking tool shows the full pattern asked about: argparse defines a CLI with subcommands and pathlib Path-typed arguments, then gzip.open() is used in text mode with json.dump()/json.load() to write and re-read large gzip-compressed JSON archives stream-wise (collect/check HTML id sets).

```python
    parser = argparse.ArgumentParser()
    parser.add_argument(
        '-v',
        '--verbose',
        action='store_true',
        help='print out more information',
    )
    subparsers = parser.add_subparsers(dest='command', required=True)

    collect = subparsers.add_parser(
        'collect', help='collect IDs from a set of HTML files'
    )
    collect.add_argument(
        'htmldir', type=Path, help='directory with HTML documentation'
    )
    collect.add_argument(
        '-o',
        '--outfile',
        help='File to save the result in; default <htmldir>/html-ids.json.gz',
    )

    check = subparsers.add_parser('check', help='check two archives of IDs')
    check.add_argument(
        'baseline_file', type=Path, help='file with baseline IDs'
    )
    check.add_argument('checked_file', type=Path, help='file with checked IDs')
    check.add_argument(
        '-x',
        '--exclude-file',
        type=Path,
        help='file with IDs to exclude from the check',
    )

    args = parser.parse_args(argv[1:])
# ...
    if args.command == 'collect':
        ids = gather_ids(args.htmldir, verbose_print=verbose_print)
        if args.outfile is None:
            args.outfile = args.htmldir / 'html-ids.json.gz'
        with gzip.open(args.outfile, 'wt', encoding='utf-8') as zfile:
            json.dump({'ids_by_page': ids}, zfile)

    if args.command == 'check':
        with gzip.open(args.baseline_file) as zfile:
            baseline = json.load(zfile)['ids_by_page']
        with gzip.open(args.checked_file) as zfile:
            checked = json.load(zfile)['ids_by_page']
```

--------------------------------

### asyncio.subprocess.Process

Source: https://github.com/python/cpython/blob/main/Doc/library/asyncio-subprocess.rst

A class that wraps OS processes created by create_subprocess_exec() and create_subprocess_shell(). It provides a high-level API for communicating with subprocesses and watching for their completion, similar to subprocess.Popen but with asynchronous methods.

```APIDOC
## class asyncio.subprocess.Process

### Description
An object that wraps OS processes created by the `create_subprocess_exec()` and `create_subprocess_shell()` functions. This class is designed to have a similar API to the `subprocess.Popen` class, but with notable differences: it does not have a `poll()` method; the `communicate()` and `wait()` methods don't have a *timeout* parameter (use `asyncio.timeout()` instead); `Process.wait()` is asynchronous; and the *universal_newlines* parameter is not supported. This class is not thread safe.

### Methods

#### async wait()

Wait for the child process to terminate. Set and return the `returncode` attribute.

**Note:** This method can deadlock when using `stdout=PIPE` or `stderr=PIPE` and the child process generates so much output that it blocks waiting for the OS pipe buffer to accept more data. Use the `communicate()` method when using pipes to avoid this condition.

#### async communicate(input=None)

Interact with process:

1. send data to *stdin* (if *input* is not `None`);
2. closes *stdin*;
3. read data from *stdout* and *stderr*, until EOF is reached;
4. wait for process to terminate.

The optional *input* argument is the data (`bytes` object) that will be sent to the child process.

Return a tuple `(stdout_data, stderr_data)`.

If either `BrokenPipeError` or `ConnectionResetError` exception is raised when writing *input* into *stdin*, the exception is ignored. This condition occurs when the process exits before all data are written into *stdin*.

If it is desired to send data to the process' *stdin*, the process needs to be created with `stdin=PIPE`. Similarly, to get anything other than `None` in the result tuple, the process has to be created with `stdout=PIPE` and/or `stderr=PIPE` arguments.

Note, that the data read is buffered in memory, so do not use this method if the data size is large or unlimited.

If this coroutine is cancelled (for example, when a timeout is set with `asyncio.timeout()`), the output that was already read is not lost: call `communicate()` again to read the remaining output and get the complete data:

```python3
try:
    async with asyncio.timeout(5.0):
        stdout, stderr = await proc.communicate()
except TimeoutError:
    proc.kill()
    stdout, stderr = await proc.communicate()
```

Passing *input* after a previous `communicate()` call was cancelled raises `ValueError`; pass `input=None` to continue the communication, the original *input* is used.

**Changed in version 3.12:** *stdin* gets closed when `input=None` too.
```

--------------------------------

### argparse subcommands (add_subparsers) CLI using pathlib

Source: https://github.com/python/cpython/blob/main/Tools/peg_generator/pegen/__main__.py

From Tools/peg_generator/pegen/__main__.py: the pegen command-line tool uses argparse.add_subparsers() to create 'c' and 'python' subcommands, each registering its own options (pathlib.Path-typed positional arguments and defaults). This is a real, verbatim example of a standard-library-cli built with argparse subcommands plus pathlib.

```python
subparsers = argparser.add_subparsers(help="target language for the generated code")

c_parser = subparsers.add_parser("c", help="Generate C code for inclusion into CPython")
c_parser.set_defaults(func=generate_c_code)
c_parser.add_argument("grammar_filename", type=pathlib.Path, help="Grammar description")
c_parser.add_argument("tokens_filename", type=pathlib.Path, help="Tokens description")
```

--------------------------------

### loop.subprocess_exec

Source: https://github.com/python/cpython/blob/main/Doc/library/asyncio-eventloop.rst

Create a subprocess from one or more string arguments. This method is similar to subprocess.Popen but takes multiple string arguments instead of a list. It returns a pair of (transport, protocol).

```APIDOC
## loop.subprocess_exec

### Description
Create a subprocess from one or more string arguments specified by *args*. The first string specifies the program executable, and the remaining strings specify the arguments. This is similar to the standard library `subprocess.Popen` class called with `shell=False` and the list of strings passed as the first argument; however, where `Popen` takes a single argument which is list of strings, *subprocess_exec* takes multiple string arguments.

### Method
async loop.subprocess_exec

### Parameters
#### Path Parameters
None

#### Query Parameters
None

#### Request Body
- **protocol_factory** (callable) - Required - A callable returning a subclass of the `asyncio.SubprocessProtocol` class.
- **\*args** (list of str or bytes) - Required - The first string specifies the program executable, and the remaining strings specify the arguments. Strings must be `str` or `bytes` encoded to the filesystem encoding.
- **stdin** (file-like object, int, subprocess.PIPE, None, or subprocess.DEVNULL) - Optional - Default is `subprocess.PIPE`. Can be a file-like object, an existing file descriptor (positive integer), `subprocess.PIPE` (creates a new pipe), `None` (inherits the file descriptor from this process), or `subprocess.DEVNULL` (uses `os.devnull`).
- **stdout** (file-like object, subprocess.PIPE, None, or subprocess.DEVNULL) - Optional - Default is `subprocess.PIPE`. Can be a file-like object, `subprocess.PIPE` (creates a new pipe), `None` (inherits the file descriptor from this process), or `subprocess.DEVNULL` (uses `os.devnull`).
- **stderr** (file-like object, subprocess.PIPE, None, subprocess.DEVNULL, or subprocess.STDOUT) - Optional - Default is `subprocess.PIPE`. Can be a file-like object, `subprocess.PIPE` (creates a new pipe), `None` (inherits the file descriptor from this process), `subprocess.DEVNULL` (uses `os.devnull`), or `subprocess.STDOUT` (connects standard error to standard output).
- **\*\*kwargs** - Optional - All other keyword arguments are passed to `subprocess.Popen` without interpretation, except for *bufsize*, *universal_newlines*, *shell*, *text*, *encoding* and *errors*, which should not be specified at all.

### Response
#### Success Response
Returns a pair of `(transport, protocol)`, where *transport* conforms to the `asyncio.SubprocessTransport` base class and *protocol* is an object instantiated by the *protocol_factory*.

### Notes
- If a file-like object passed as *stdin*, *stdout* or *stderr* represents a pipe, then the other side of this pipe should be registered with `connect_write_pipe()` or `connect_read_pipe()` for use with the event loop.
- If the transport is closed or is garbage collected, the child process is killed if it is still running.
- On Windows, the default event loop `ProactorEventLoop` supports subprocesses, whereas `SelectorEventLoop` does not.
```
