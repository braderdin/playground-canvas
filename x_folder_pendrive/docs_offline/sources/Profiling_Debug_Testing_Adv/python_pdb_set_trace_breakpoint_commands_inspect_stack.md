# python — pdb set_trace breakpoint commands inspect stack

- Category: Profiling_Debug_Testing_Adv
- Library ID: /python/cpython
- Source: Context7 MCP

### pdb.set_trace(*, header=None, commands=None)

Source: https://github.com/python/cpython/blob/main/Doc/library/pdb.rst

Enter the debugger at the calling stack frame. This is useful to hard-code a breakpoint at a given point in a program, even if the code is not otherwise being debugged. If given, header is printed to the console just before debugging begins. The commands argument, if given, is a list of commands to execute when the debugger starts.

```APIDOC
## pdb.set_trace(*, header=None, commands=None)

### Description
Enter the debugger at the calling stack frame. This is useful to hard-code a breakpoint at a given point in a program, even if the code is not otherwise being debugged. If given, header is printed to the console just before debugging begins. The commands argument, if given, is a list of commands to execute when the debugger starts.

### Method
Function

### Endpoint
pdb.set_trace(*, header=None, commands=None)

### Parameters
- **header** (string) - Optional - Printed to the console just before debugging begins.
- **commands** (list) - Optional - A list of commands to execute when the debugger starts.
```

--------------------------------

### commands [bpnumber]

Source: https://github.com/python/cpython/blob/main/Doc/library/pdb.rst

Specify a list of commands for breakpoint number bpnumber. The commands themselves appear on the following lines. Type a line containing just 'end' to terminate the commands. With no bpnumber argument, commands refers to the most recently set breakpoint that still exists.

```APIDOC
## commands [bpnumber]

### Description
Specify a list of commands for breakpoint number bpnumber. The commands themselves appear on the following lines. Type a line containing just 'end' to terminate the commands. With no bpnumber argument, commands refers to the most recently set breakpoint that still exists.

### Method
pdb command

### Parameters
- **bpnumber** (integer) - Optional - The breakpoint number. If omitted, refers to the most recently set breakpoint.

### Example
```python3
(Pdb) commands 1
(com) p some_variable
(com) end
(Pdb)
```
```

--------------------------------

### Command-line interface > pdb.set_trace(, header=None, commands=None)

Source: https://github.com/python/cpython/blob/main/Doc/library/pdb.rst

Enter the debugger at the calling stack frame.  This is useful to hard-code
a breakpoint at a given point in a program, even if the code is not
otherwise being debugged (e.g. when an assertion fails).  If given,
*header* is printed to the console just before debugging begins.
The *commands* argument, if given, is a list of commands to execute
when the debugger starts.

Changed in version 3.7: The keyword-only argument *header*.

Changed in version 3.13: [`set_trace()`](#pdb.set_trace) will enter the debugger immediately, rather than
on the next line of code to be executed.

Added in version 3.14: The *commands* argument.

--------------------------------

### Set commands for a breakpoint in pdb

Source: https://github.com/python/cpython/blob/main/Doc/library/pdb.rst

Use the `commands` command to specify a list of commands for a breakpoint. The commands appear on following lines and are terminated by `end`. This example shows setting a print command for breakpoint 1.

```python
(Pdb) commands 1
(com) p some_variable
(com) end
(Pdb)
```

--------------------------------

### New, Improved, and Removed Modules

Source: https://github.com/python/cpython/blob/main/Doc/whatsnew/2.5.rst

The Python debugger provided by the [`pdb`](../library/pdb.md#module-pdb) module can now store lists of
commands to execute when a breakpoint is reached and execution stops.  Once
breakpoint #1 has been created, enter `commands 1` and enter a series of
commands to be executed, finishing the list with `end`.  The command list can
include commands that resume execution, such as `continue` or `next`.
(Contributed by Grégoire Dooms.)
