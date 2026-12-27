# anyio — create_task_group move_on_after fail_after lock capacity limiter

- Category: Async_Concurrency_Scheduling
- Library ID: /agronholm/anyio
- Source: Context7 MCP

### CapacityLimiter

Source: https://github.com/agronholm/anyio/blob/master/docs/synchronization.rst

Capacity limiters are like semaphores except that a single borrower (the current task by default) can only hold a single token at a time. It is also possible to borrow a token on behalf of any arbitrary object, so long as that object is hashable.

```APIDOC
## CapacityLimiter

### Description
Capacity limiters are like semaphores except that a single borrower (the current task by default) can only hold a single token at a time. It is also possible to borrow a token on behalf of any arbitrary object, so long as that object is hashable.

### Properties
- **total_tokens** (int) - The number of total tokens available for tasks to acquire. If the value is higher than the previous one, it will automatically wake up the appropriate number of waiting tasks.

### Example
```python
from anyio import CapacityLimiter, create_task_group, run, sleep


async def use_resource(tasknum: int, limiter: CapacityLimiter) -> None:
    async with limiter:
        print(f"Task number {tasknum} is now working with the shared resource")
        await sleep(1)


async def main() -> None:
    limiter = CapacityLimiter(2)
    async with create_task_group() as tg:
        for num in range(10):
            tg.start_soon(use_resource, num, limiter)


run(main)
```
```

--------------------------------

### Lock

Source: https://github.com/agronholm/anyio/blob/master/docs/synchronization.rst

Locks are used to guard shared resources to ensure sole access to a single task at once. They function much like semaphores with a maximum value of 1, except that only the task that acquired the lock is allowed to release it.

```APIDOC
## Lock

### Description
Locks are used to guard shared resources to ensure sole access to a single task at once. They function much like semaphores with a maximum value of 1, except that only the task that acquired the lock is allowed to release it.

### Usage
Use as an async context manager to acquire and release the lock.

### Example
```python
from anyio import Lock, create_task_group, run, sleep


async def use_resource(tasknum: int, lock: Lock) -> None:
    async with lock:
        print("Task number", tasknum, "is now working with the shared resource")
        await sleep(1)


async def main() -> None:
    lock = Lock()
    async with create_task_group() as tg:
        for num in range(4):
            tg.start_soon(use_resource, num, lock)


run(main)
```
```

--------------------------------

### CapacityLimiter usage example

Source: https://github.com/agronholm/anyio/blob/master/docs/synchronization.rst

Use a CapacityLimiter to limit concurrent access to a shared resource. The limiter is initialized with 2 tokens, and tasks acquire a token via 'async with limiter'. The example runs 10 tasks concurrently, each sleeping for 1 second while holding the token.

```python
from anyio import CapacityLimiter, create_task_group, run, sleep


async def use_resource(tasknum: int, limiter: CapacityLimiter) -> None:
    async with limiter:
        print(f"Task number {tasknum} is now working with the shared resource")
        await sleep(1)


async def main() -> None:
    limiter = CapacityLimiter(2)
    async with create_task_group() as tg:
        for num in range(10):
            tg.start_soon(use_resource, num, limiter)


run(main)
```

--------------------------------

### Using move_on_after for timeouts

Source: https://github.com/agronholm/anyio/blob/master/docs/cancellation.rst

Shows how to use anyio.move_on_after as a synchronous context manager to set a timeout. On timeout, the context block exits prematurely and the cancelled_caught property becomes True. The code prints 'Starting sleep', then after the timeout exits the scope and prints the cancelled_caught value.

```python
from anyio import create_task_group, move_on_after, run, sleep


async def main() -> None:
    async with create_task_group() as tg:
        with move_on_after(1) as scope:
            print("Starting sleep")
            await sleep(2)
            print("This should never be printed")

        # The cancelled_caught property will be True if timeout was reached
        print("Exited cancel scope, cancelled =", scope.cancelled_caught)


run(main)
```

--------------------------------

### Using AnyIO Lock to Guard Shared Resource

Source: https://github.com/agronholm/anyio/blob/master/docs/synchronization.rst

Example of using AnyIO's Lock to ensure sole access to a shared resource. Only the task that acquired the lock can release it. The code creates a lock, starts four tasks in a task group, and each task acquires the lock before printing and sleeping.

```python
from anyio import Lock, create_task_group, run, sleep


async def use_resource(tasknum: int, lock: Lock) -> None:
    async with lock:
        print("Task number", tasknum, "is now working with the shared resource")
        await sleep(1)


async def main() -> None:
    lock = Lock()
    async with create_task_group() as tg:
        for num in range(4):
            tg.start_soon(use_resource, num, lock)


run(main)
```
