# python — multiprocessing Pool Process Queue Lock Pipe

- Category: IDE_Python_Stdlib_Deep
- Library ID: /python/cpython
- Source: Context7 MCP

### multiprocessing.Lock

Source: https://github.com/python/cpython/blob/main/Doc/library/multiprocessing.rst

A non-recursive lock object: a close analog of threading.Lock. Once a process or thread has acquired a lock, subsequent attempts to acquire it from any process or thread will block until it is released; any process or thread may release it. Instantiating this class may set the global start method.

```APIDOC
## multiprocessing.Lock

### Description
A non-recursive lock object: a close analog of threading.Lock. Once a process or thread has acquired a lock, subsequent attempts to acquire it from any process or thread will block until it is released; any process or thread may release it. Instantiating this class may set the global start method.

### Method
Class constructor

### Endpoint
multiprocessing.Lock

### Parameters
None

### Response
Returns a Lock object.
```

--------------------------------

### Exchange objects between processes using Pipe

Source: https://github.com/python/cpython/blob/main/Doc/library/multiprocessing.rst

The `Pipe()` function returns a pair of connection objects connected by a duplex pipe. Data in a pipe may become corrupted if two processes or threads try to read from or write to the same end at the same time.

```python
from multiprocessing import Process, Pipe

def f(conn):
    conn.send([42, None, 'hello'])
    conn.close()

if __name__ == '__main__':
    parent_conn, child_conn = Pipe()
    p = Process(target=f, args=(child_conn,))
    p.start()
    print(parent_conn.recv())   # prints "[42, None, 'hello']"
    p.join()
```

--------------------------------

### multiprocessing.Queue()

Source: https://github.com/python/cpython/blob/main/Doc/library/multiprocessing.rst

Returns a process shared queue implemented using a pipe and a few locks/semaphores. When a process first puts an item on the queue a feeder thread is started which transfers objects from a buffer into the pipe. Instantiating this class may set the global start method.

```APIDOC
## multiprocessing.Queue()

### Description
Returns a process shared queue implemented using a pipe and a few locks/semaphores. When a process first puts an item on the queue a feeder thread is started which transfers objects from a buffer into the pipe. Instantiating this class may set the global start method.

### Method
Constructor

### Endpoint
multiprocessing.Queue()

### Parameters
None

### Response
Returns a Queue object.
```

--------------------------------

### multiprocessing.pool.Pool

Source: https://github.com/python/cpython/blob/main/Doc/library/multiprocessing.rst

A process pool object which controls a pool of worker processes to which jobs can be submitted. It supports asynchronous results with timeouts and callbacks and has a parallel map implementation.

```APIDOC
## multiprocessing.pool.Pool

### Description
A process pool object which controls a pool of worker processes to which jobs can be submitted. It supports asynchronous results with timeouts and callbacks and has a parallel map implementation.

### Method
Constructor

### Parameters
- **processes** (int or None) - Optional - The number of worker processes to use. If None, the number returned by os.process_cpu_count() is used.
- **initializer** (callable or None) - Optional - If not None, each worker process will call initializer(*initargs) when it starts.
- **initargs** (tuple) - Optional - Arguments for the initializer.
- **maxtasksperchild** (int or None) - Optional - The number of tasks a worker process can complete before it will exit and be replaced with a fresh worker process. Default is None.
- **context** (context object or None) - Optional - The context used for starting the worker processes. If None, calling this function will have the side effect of setting the current global start method if it has not been set already.

### Notes
- Pool objects have internal resources that need to be properly managed by using the pool as a context manager or by calling close() and terminate() manually.
- It is not correct to rely on the garbage collector to destroy the pool.
- Worker processes within a Pool typically live for the complete duration of the Pool’s work queue.

### Version Changes
- Changed in version 3.2: Added the maxtasksperchild parameter.
- Changed in version 3.4: Added the context parameter.
- Changed in version 3.13: processes uses os.process_cpu_count() by default, instead of os.cpu_count().
```

--------------------------------

### Multiprocessing worker pool with task and result queues

Source: https://github.com/python/cpython/blob/main/Doc/library/multiprocessing.rst

Demonstrates a worker pool using Process, Queue, and current_process. Workers consume tasks from a task queue and put results into a done queue. Requires freeze_support() when running on Windows.

```python
import time
import random

from multiprocessing import Process, Queue, current_process, freeze_support

#
# Function run by worker processes
#

def worker(input, output):
    for func, args in iter(input.get, 'STOP'):
        result = calculate(func, args)
        output.put(result)

#
# Function used to calculate result
#

def calculate(func, args):
    result = func(*args)
    return '%s says that %s%s = %s' % \
        (current_process().name, func.__name__, args, result)

#
# Functions referenced by tasks
#

def mul(a, b):
    time.sleep(0.5*random.random())
    return a * b

def plus(a, b):
    time.sleep(0.5*random.random())
    return a + b

#
#
#

def test():
    NUMBER_OF_PROCESSES = 4
    TASKS1 = [(mul, (i, 7)) for i in range(20)]
    TASKS2 = [(plus, (i, 8)) for i in range(10)]

    # Create queues
    task_queue = Queue()
    done_queue = Queue()

    # Submit tasks
    for task in TASKS1:
        task_queue.put(task)

    # Start worker processes
    for i in range(NUMBER_OF_PROCESSES):
        Process(target=worker, args=(task_queue, done_queue)).start()

    # Get and print results
    print('Unordered results:')
    for i in range(len(TASKS1)):
        print('\t', done_queue.get())

    # Add more tasks using `put()`
    for task in TASKS2:
        task_queue.put(task)

    # Get and print some more results
    for i in range(len(TASKS2)):
        print('\t', done_queue.get())

    # Tell child processes to stop
    for i in range(NUMBER_OF_PROCESSES):
        task_queue.put('STOP')


if __name__ == '__main__':
    freeze_support()
    test()
```
