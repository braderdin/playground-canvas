# python — signal SIGINT SIGTERM atexit register graceful shutdown

- Category: IDE_Python_Stdlib_Deep
- Library ID: /python/cpython
- Source: Context7 MCP

### Set signal handlers for SIGINT and SIGTERM with loop.add_signal_handler()

Source: https://github.com/python/cpython/blob/main/Doc/library/asyncio-eventloop.rst

Register handlers for SIGINT and SIGTERM using loop.add_signal_handler(). This example only works on Unix.

```python
import asyncio
import functools
import os
import signal

def ask_exit(signame, loop):
    print("got signal %s: exit" % signame)
    loop.stop()

async def main():
    loop = asyncio.get_running_loop()

    for signame in {'SIGINT', 'SIGTERM'}:
        loop.add_signal_handler(
            getattr(signal, signame),
            functools.partial(ask_exit, signame, loop))

    await asyncio.sleep(3600)

print("Event loop running for 1 hour, press Ctrl+C to interrupt.")
print(f"pid {os.getpid()}: send SIGINT or SIGTERM to exit.")

asyncio.run(main())
```

--------------------------------

### Examples > Set signal handlers for SIGINT and SIGTERM

Source: https://github.com/python/cpython/blob/main/Doc/library/asyncio-eventloop.rst

(This `signal` example only works on Unix.)

Register handlers for signals [`SIGINT`](signal.md#signal.SIGINT) and [`SIGTERM`](signal.md#signal.SIGTERM)
using the [`loop.add_signal_handler()`](#asyncio.loop.add_signal_handler) method:

--------------------------------

### Note on Signal Handlers and Exceptions

Source: https://github.com/python/cpython/blob/main/Doc/library/signal.rst

For many programs, especially those that merely want to exit on
[`KeyboardInterrupt`](../builtins/exceptions.md#KeyboardInterrupt), this is not a problem, but applications that are
complex or require high reliability should avoid raising exceptions from signal
handlers. They should also avoid catching [`KeyboardInterrupt`](../builtins/exceptions.md#KeyboardInterrupt) as a means
of gracefully shutting down.  Instead, they should install their own
[`SIGINT`](#signal.SIGINT) handler. Below is an example of an HTTP server that avoids
[`KeyboardInterrupt`](../builtins/exceptions.md#KeyboardInterrupt):

--------------------------------

### HTTP server avoiding KeyboardInterrupt with a custom SIGINT handler

Source: https://github.com/python/cpython/blob/main/Doc/library/signal.rst

Installs a SIGINT handler that writes to a socketpair, letting the server loop exit cleanly instead of catching KeyboardInterrupt. Use this pattern for applications that require high reliability.

```python
import signal
import socket
from selectors import DefaultSelector, EVENT_READ
from http.server import HTTPServer, SimpleHTTPRequestHandler

interrupt_read, interrupt_write = socket.socketpair()

def handler(signum, frame):
    print('Signal handler called with signal', signum)
    interrupt_write.send(b'\0')
signal.signal(signal.SIGINT, handler)

def serve_forever(httpd):
    sel = DefaultSelector()
    sel.register(interrupt_read, EVENT_READ)
    sel.register(httpd, EVENT_READ)

    while True:
        for key, _ in sel.select():
            if key.fileobj == interrupt_read:
                interrupt_read.recv(1)
                return
            if key.fileobj == httpd:
                httpd.handle_request()

print("Serving on port 8000")
httpd = HTTPServer(('', 8000), SimpleHTTPRequestHandler)
serve_forever(httpd)
print("Shutdown...")
```

--------------------------------

### signal.signal(): Windows console-signal support, main-thread restriction, and installation of the minimal C handler

Source: https://github.com/python/cpython/blob/main/Modules/signalmodule.c

signal.signal() validates on Windows that only console-supported signals (SIGABRT, SIGBREAK aka CTRL_BREAK_EVENT, SIGFPE, SIGILL, SIGINT, SIGSEGV, SIGTERM) can be handled, restricts handler installation to the main thread of the main interpreter, and maps any Python callable (for SIGTERM/SIGINT) to the minimal flag-setting C handler signal_handler instead of SIG_IGN/SIG_DFL.

```c
#ifdef MS_WINDOWS
    /* Validate that signalnum is one of the allowable signals */
    switch (signalnum) {
        case SIGABRT: break;
#ifdef SIGBREAK
        /* Issue #10003: SIGBREAK is not documented as permitted, but works
           and corresponds to CTRL_BREAK_EVENT. */
        case SIGBREAK: break;
#endif
        case SIGFPE: break;
        case SIGILL: break;
        case SIGINT: break;
        case SIGSEGV: break;
        case SIGTERM: break;
        default:
            PyErr_SetString(PyExc_ValueError, "invalid signal value");
            return NULL;
    }
#endif

    PyThreadState *tstate = _PyThreadState_GET();
    if (!_Py_ThreadCanHandleSignals(tstate->interp)) {
        _PyErr_SetString(tstate, PyExc_ValueError,
                         "signal only works in main thread "
                         "of the main interpreter");
        return NULL;
    }
    if (signalnum < 1 || signalnum >= Py_NSIG) {
        _PyErr_SetString(tstate, PyExc_ValueError,
                         "signal number out of range");
        return NULL;
    }
    if (PyCallable_Check(handler)) {
        func = signal_handler;
    } else if (compare_handler(handler, modstate->ignore_handler)) {
        func = SIG_IGN;
    } else if (compare_handler(handler, modstate->default_handler)) {
        func = SIG_DFL;
    } else {
        _PyErr_SetString(tstate, PyExc_TypeError,
                         "signal handler must be signal.SIG_IGN, "
                         "signal.SIG_DFL, or a callable object");
        return NULL;
    }

    /* Check for pending signals before changing signal handler */
    if (_PyErr_CheckSignalsTstate(tstate)) {
        return NULL;
    }
    if (PyOS_setsig(signalnum, func) == SIG_ERR) {
        PyErr_SetFromErrno(PyExc_OSError);
        return NULL;
    }
```
