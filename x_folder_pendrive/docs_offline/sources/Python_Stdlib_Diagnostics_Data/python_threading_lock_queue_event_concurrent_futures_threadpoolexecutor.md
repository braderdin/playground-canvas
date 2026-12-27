# python — threading lock queue event concurrent.futures threadpoolexecutor

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /python/cpython
- Source: Context7 MCP

### concurrent.queue Queue.put and Queue.get (blocking producer/consumer)

Source: https://github.com/python/cpython/blob/main/Lib/queue.py

The canonical thread-safe producer/consumer handoff: put() blocks on the not_full condition when maxsize is reached, then enqueues the item and notifies not_empty; get() blocks on not_empty until an item is available, returns it FIFO, and notifies not_full. Both support the block/timeout variants used by worker threads.

```python
    def put(self, item, block=True, timeout=None):
        '''Put an item into the queue.

        If optional args 'block' is true and 'timeout' is None (the default),
        block if necessary until a free slot is available. If 'timeout' is
        a non-negative number, it blocks at most 'timeout' seconds and raises
        the Full exception if no free slot was available within that time.
        Otherwise ('block' is false), put an item on the queue if a free slot
        is immediately available, else raise the Full exception ('timeout'
        is ignored in that case).

        Raises ShutDown if the queue has been shut down.
        '''
        with self.not_full:
            if self.is_shutdown:
                raise ShutDown
            if self.maxsize > 0:
                if not block:
                    if self._qsize() >= self.maxsize:
                        raise Full
                elif timeout is None:
                    while self._qsize() >= self.maxsize:
                        self.not_full.wait()
                        if self.is_shutdown:
                            raise ShutDown
                elif timeout < 0:
                    raise ValueError("'timeout' must be a non-negative number")
                else:
                    endtime = time() + timeout
                    while self._qsize() >= self.maxsize:
                        remaining = endtime - time()
                        if remaining <= 0.0:
                            raise Full
                        self.not_full.wait(remaining)
                        if self.is_shutdown:
                            raise ShutDown
            self._put(item)
            self.unfinished_tasks += 1
            self.not_empty.notify()

    def get(self, block=True, timeout=None):
        '''Remove and return an item from the queue.

        If optional args 'block' is true and 'timeout' is None (the default),
        block if necessary until an item is available. If 'timeout' is
        a non-negative number, it blocks at most 'timeout' seconds and raises
        the Empty exception if no item was available within that time.
        Otherwise ('block' is false), return an item if one is immediately
        available, else raise the Empty exception ('timeout' is ignored
        in that case).

        Raises ShutDown if the queue has been shut down and is empty,
        or if the queue has been shut down immediately.
        '''
        with self.not_empty:
            if self.is_shutdown and not self._qsize():
                raise ShutDown
            if not block:
                if not self._qsize():
                    raise Empty
            elif timeout is None:
                while not self._qsize():
                    self.not_empty.wait()
                    if self.is_shutdown and not self._qsize():
                        raise ShutDown
            elif timeout < 0:
                raise ValueError("'timeout' must be a non-negative number")
            else:
                endtime = time() + timeout
                while not self._qsize():
                    remaining = endtime - time()
                    if remaining <= 0.0:
                        raise Empty
                    self.not_empty.wait(remaining)
                    if self.is_shutdown and not self._qsize():
                        raise ShutDown
            item = self._get()
            self.not_full.notify()
            return item
```

--------------------------------

### concurrent.futures.ThreadPoolExecutor

Source: https://github.com/python/cpython/blob/main/Doc/library/concurrent.futures.rst

An Executor subclass that uses a pool of at most max_workers threads to execute calls asynchronously. It manages worker threads and provides methods to submit tasks and manage the pool.

```APIDOC
## concurrent.futures.ThreadPoolExecutor

### Description
An `Executor` subclass that uses a pool of at most *max_workers* threads to execute calls asynchronously. All threads enqueued to `ThreadPoolExecutor` will be joined before the interpreter can exit. Note that the exit handler which does this is executed *before* any exit handlers added using `atexit`. This means exceptions in the main thread must be caught and handled in order to signal threads to exit gracefully. For this reason, it is recommended that `ThreadPoolExecutor` not be used for long-running tasks.

### Constructor
```python
class concurrent.futures.ThreadPoolExecutor(max_workers=None, thread_name_prefix='', initializer=None, initargs=(), **ctxkwargs)
```

### Parameters
- **max_workers** (int) - Optional - The maximum number of threads to use. If `None` or not given, it defaults to `min(32, (os.process_cpu_count() or 1) + 4)` (since 3.13).
- **thread_name_prefix** (str) - Optional - Prefix for worker thread names (since 3.6).
- **initializer** (callable) - Optional - A callable called at the start of each worker thread (since 3.7).
- **initargs** (tuple) - Optional - Arguments passed to the initializer (since 3.7).
- **ctxkwargs** (dict) - Optional - Additional keyword arguments passed to `prepare_context()` (since 3.14).

### Methods
- **submit(fn, *args, **kwargs)** - Submits a callable to be executed with the given arguments. Returns a `Future` object.
- **map(func, *iterables, timeout=None, chunksize=1)** - Returns an iterator that yields results in the order they were submitted.
- **shutdown(wait=True, *, cancel_futures=False)** - Signals the executor to free any resources when the currently pending futures are done executing.

### Class Methods
- **prepare_context(initializer, initargs)** - Setting up the necessary context for creating worker instances in a pool-based executor (for example, in a concurrent environment like threads or interpreters). Added in version 3.14.

### Version Changes
- Changed in version 3.5: If *max_workers* is `None` or not given, it will default to the number of processors on the machine, multiplied by `5`.
- Changed in version 3.6: Added the *thread_name_prefix* parameter.
- Changed in version 3.7: Added the *initializer* and *initargs* arguments.
- Changed in version 3.8: Default value of *max_workers* is changed to `min(32, os.cpu_count() + 4)`.
- Changed in version 3.13: Default value of *max_workers* is changed to `min(32, (os.process_cpu_count() or 1) + 4)`.
- Changed in version 3.14: Added *ctxkwargs* to pass additional arguments to `prepare_context()` class method.

### Example
```python
import time
def wait_on_b():
    time.sleep(5)
    print(b.result())  # b will never complete because it is waiting on a.
    return 5

def wait_on_a():
    time.sleep(5)
    print(a.result())  # a will never complete because it is waiting on b.
    return 6

executor = ThreadPoolExecutor(max_workers=2)
a = executor.submit(wait_on_b)
b = executor.submit(wait_on_a)
```

```python
def wait_on_future():
    f = executor.submit(pow, 5, 2)
    # This will never complete because there is only one worker thread and
    # it is executing this function.
    print(f.result())

executor = ThreadPoolExecutor(max_workers=1)
future = executor.submit(wait_on_future)
# Note: calling future.result() would also cause a deadlock because
# the single worker thread is already waiting for wait_on_future().
```
```

--------------------------------

### queue module: thread-safe Queue for exchanging data between threads

Source: https://github.com/python/cpython/blob/main/Doc/library/queue.rst

The queue module documentation states that Queue implements multi-producer, multi-consumer queues that are especially useful in threaded programming because information can be exchanged safely between multiple threads, with the Queue class implementing all the required locking semantics.

```restructuredtext
The :mod:`!queue` module implements multi-producer, multi-consumer queues.
It is especially useful in threaded programming when information must be
exchanged safely between multiple threads.  The :class:`Queue` class in this
module implements all the required locking semantics.
```

--------------------------------

### ThreadPoolExecutor > *class* concurrent.futures.ThreadPoolExecutor(max_workers=None, thread_name_prefix='', initializer=None, initargs=(), **ctxkwargs)

Source: https://github.com/python/cpython/blob/main/Doc/library/concurrent.futures.rst

An `Executor` subclass that uses a pool of at most *max_workers*
threads to execute calls asynchronously.

--------------------------------

### Threads > How do I parcel out work among a bunch of worker threads?

Source: https://github.com/python/cpython/blob/main/Doc/faq/library.rst

The easiest way is to use the [`concurrent.futures`](../library/concurrent.futures.md#module-concurrent.futures) module,
especially the [`ThreadPoolExecutor`](../library/concurrent.futures.md#concurrent.futures.ThreadPoolExecutor) class.

Or, if you want fine control over the dispatching algorithm, you can write
your own logic manually.  Use the [`queue`](../library/queue.md#module-queue) module to create a queue
containing a list of jobs.  The [`Queue`](../library/queue.md#queue.Queue) class maintains a
list of objects and has a `.put(obj)` method that adds items to the queue and
a `.get()` method to return them.  The class will take care of the locking
necessary to ensure that each job is handed out exactly once.

Here’s a trivial example:

When run, this will produce the following output:

Consult the module’s documentation for more details; the [`Queue`](../library/queue.md#queue.Queue)
class provides a featureful interface.
