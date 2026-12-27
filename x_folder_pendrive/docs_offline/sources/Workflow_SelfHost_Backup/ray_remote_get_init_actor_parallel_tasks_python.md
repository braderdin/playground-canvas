# ray — remote get init Actor parallel tasks python

- Category: Workflow_SelfHost_Backup
- Library ID: /ray-project/ray
- Source: Context7 MCP

### Python: Parallelize a class with Ray actors

Source: https://github.com/ray-project/ray/blob/master/doc/source/ray-overview/getting-started.md

Define a `Counter` class decorated with `@ray.remote` and instantiate it as actors. Call `increment` and `read` remotely, then print results with `ray.get`. Requires Ray Core installed and `ray.init()` called once.

```python
import ray
ray.init() # Only call this once.

@ray.remote
class Counter(object):
    def __init__(self):
        self.n = 0

    def increment(self):
        self.n += 1

    def read(self):
        return self.n

counters = [Counter.remote() for i in range(4)]
[c.increment.remote() for c in counters]
futures = [c.read.remote() for c in counters]
print(ray.get(futures)) # [1, 1, 1, 1]
```

--------------------------------

### Parallelize Python functions with Ray tasks

Source: https://github.com/ray-project/ray/blob/master/doc/source/ray-overview/getting-started.md

Initialize Ray with ray.init(), decorate a function with @ray.remote, and call it with .remote() to run it as a distributed task. The remote call returns a future (ObjectRef) that can be fetched with ray.get.

```python
import ray
ray.init()

@ray.remote
def f(x):
    return x * x

futures = [f.remote(i) for i in range(4)]
print(ray.get(futures)) # [0, 1, 4, 9]
```

--------------------------------

### Run Ray tasks in parallel with ray.init, .remote, and ray.get

Source: https://github.com/ray-project/ray/blob/master/doc/source/core/examples/gentle_walkthrough.ipynb

Initializes Ray, submits 8 tasks with .remote(), and retrieves results with ray.get(). The output shows the runtime and the returned data. If copying to a separate script, call ray.init() before timing to exclude cluster startup.

```python
ray.init(ignore_reinit_error=True)
start = time.time()
object_references = [
    retrieve_task.remote(item) for item in range(8)
]
data = ray.get(object_references)
print_runtime(data, start)
```

```text
Output:
2022-12-20 13:52:34,632	INFO worker.py:1529 -- Started a local Ray instance. View the dashboard at [1m[32m127.0.0.1:8265 [39m[22m

```

```text
Output:
Runtime: 0.71 seconds, data:
(0, 'Learning')
(1, 'Ray')
(2, 'Flexible')
(3, 'Distributed')
(4, 'Python')
(5, 'for')
(6, 'Machine')
(7, 'Learning')

```

--------------------------------

### Ray Core Quickstart > Core: Parallelizing Functions with Ray Tasks > Python

Source: https://github.com/ray-project/ray/blob/master/doc/source/ray-overview/getting-started.md

Import Ray and and initialize it with `ray.init()`.
Then decorate the function with ``@ray.remote`` to declare that you want to run this function remotely.
Lastly, call the function with ``.remote()`` instead of calling it normally.
This remote call yields a future, a Ray _object reference_, that you can then fetch with ``ray.get``.

--------------------------------

### Tip 1: Delay ray.get()

Source: https://github.com/ray-project/ray/blob/master/doc/source/core/tips-for-first-time.md

## Tip 1: Delay ray.get()

With Ray, the invocation of every remote operation, such as a task or an actor method, is asynchronous. The operation immediately returns a promise or future, which is essentially an object ref that identifies the operation's result. Asynchronous invocation is key to achieving parallelism, because the driver program can launch multiple operations in parallel. To get the results, call `ray.get()` on their object refs. This call blocks until the results are available. As a side effect, it also blocks the driver program from invoking other operations, which can hurt parallelism.

When you're new to Ray, it's natural to use `ray.get()` inadvertently. To illustrate this point, consider the following Python code, which calls the `do_some_work()` function four times. Each invocation takes around 1 second:
