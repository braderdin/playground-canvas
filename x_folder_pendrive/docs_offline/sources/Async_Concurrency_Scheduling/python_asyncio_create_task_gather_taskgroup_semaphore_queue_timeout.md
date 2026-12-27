# python — asyncio create_task gather TaskGroup Semaphore Queue timeout

- Category: Async_Concurrency_Scheduling
- Library ID: /python/cpython
- Source: Context7 MCP

### asyncio.TaskGroup.create_task

Source: https://github.com/python/cpython/blob/main/Doc/library/asyncio-task.rst

Create a task in this task group. The signature matches that of asyncio.create_task(). If the task group is inactive (e.g. not yet entered, already finished, or in the process of shutting down), we will close the given coro and raise RuntimeError.

```APIDOC
## asyncio.TaskGroup.create_task

### Description
Create a task in this task group. The signature matches that of `asyncio.create_task()`. If the task group is inactive (e.g. not yet entered, already finished, or in the process of shutting down), we will close the given `coro` and raise `RuntimeError`.

### Method
Method

### Endpoint
asyncio.TaskGroup.create_task(coro, *, name=None, context=None, eager_start=None, **kwargs)

### Parameters
- **coro** - Required - The coroutine to run as a task.
- **name** (str) - Optional - Name of the task.
- **context** - Optional - Context for the task.
- **eager_start** - Optional - Whether to start the task eagerly.
- **kwargs** - Optional - Additional keyword arguments passed to `loop.create_task()`.

### Version
Changed in version 3.13: Close the given coroutine if the task group is not active.
Changed in version 3.14: Passes on all *kwargs* to `loop.create_task()`.
```

--------------------------------

### Use asyncio.Semaphore with async with

Source: https://github.com/python/cpython/blob/main/Doc/library/asyncio-sync.rst

Preferred way to use a Semaphore. The async with statement automatically acquires and releases the semaphore.

```python
sem = asyncio.Semaphore(10)

# ... later
async with sem:
    # work with shared resource
```

--------------------------------

### asyncio.create_task

Source: https://github.com/python/cpython/blob/main/Doc/library/asyncio-task.rst

Wrap the coro coroutine into a Task and schedule its execution. Return the Task object. The task is executed in the loop returned by get_running_loop(), RuntimeError is raised if there is no running loop in current thread.

```APIDOC
## asyncio.create_task

### Description
Wrap the *coro* coroutine into a Task and schedule its execution. Return the Task object. The task is executed in the loop returned by get_running_loop(), RuntimeError is raised if there is no running loop in current thread.

### Method
Function

### Endpoint
asyncio.create_task(coro, *, name=None, context=None, eager_start=None, **kwargs)

### Parameters
- **coro** (coroutine) - Required - The coroutine to wrap into a Task.
- **name** (str) - Optional - The name of the task. Added in version 3.8.
- **context** (contextvars.Context) - Optional - A custom context for the coro to run in. The current context copy is created when no context is provided. Added in version 3.11.
- **eager_start** (bool) - Optional - If the task should execute eagerly during the call to create_task, or be scheduled later. If not passed, the mode set by loop.set_task_factory() will be used. Added in version 3.14.
- ****kwargs** - Optional - Additional keyword arguments passed through to the Task constructor or factory.

### Response
- **Task** - The Task object wrapping the coroutine.

### Request Example
```python3
background_tasks = set()

for i in range(10):
    task = asyncio.create_task(some_coro(param=i))

    # Add task to the set. This creates a strong reference.
    background_tasks.add(task)

    # To prevent keeping references to finished tasks forever,
    # make each task remove its own reference from the set after
    # completion:
    task.add_done_callback(background_tasks.discard)
```

### Response Example
```python3
async with asyncio.TaskGroup() as tg:
    for i in range(10):
        tg.create_task(some_coro(param=i))
```
```

--------------------------------

### Queues

Source: https://github.com/python/cpython/blob/main/Doc/library/asyncio-queue.rst

Note that methods of asyncio queues don’t have a *timeout* parameter;
use [`asyncio.timeout()`](asyncio-task.md#asyncio.timeout) to do queue operations with a timeout.

--------------------------------

### asyncio.wait_for

Source: https://github.com/python/cpython/blob/main/Doc/library/asyncio-task.rst

Wait for the fut awaitable to complete with a timeout. If a timeout occurs, it cancels fut and raises TimeoutError.

```APIDOC
## asyncio.wait_for

### Description
Wait for the *fut* awaitable to complete with a timeout. If a timeout occurs, it cancels *fut* and raises `TimeoutError`.

### Method
async function

### Endpoint
asyncio.wait_for(fut, timeout)

### Parameters
- **fut** (awaitable) - Required - The awaitable to wait for.
- **timeout** (None | float | int) - Required - Number of seconds to wait for. If `None`, block until the future completes.

### Response
- Returns the result of *fut* if it completes before the timeout.
- Raises `TimeoutError` if the timeout occurs.

### Request Example
```python3
async def eternity():
    # Sleep for one hour
    await asyncio.sleep(3600)
    print('yay!')

async def main():
    # Wait for at most 1 second
    try:
        await asyncio.wait_for(eternity(), timeout=1.0)
    except TimeoutError:
        print('timeout!')

asyncio.run(main())

# Expected output:
#
#     timeout!
```
```
