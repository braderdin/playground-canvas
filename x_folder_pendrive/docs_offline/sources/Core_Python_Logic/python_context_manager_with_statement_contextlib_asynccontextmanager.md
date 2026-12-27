# python — context manager with statement contextlib asynccontextmanager

- Category: Core_Python_Logic
- Library ID: /python/cpython
- Source: Context7 MCP

### @contextlib.asynccontextmanager

Source: https://github.com/python/cpython/blob/main/Doc/library/contextlib.rst

A decorator that creates an asynchronous context manager from an asynchronous generator function, without needing to create a class or separate __aenter__() and __aexit__() methods. It must be applied to an asynchronous generator function. Context managers defined with @asynccontextmanager can be used either as decorators or with async with statements.

```APIDOC
## @contextlib.asynccontextmanager

### Description
Similar to @contextmanager, but creates an asynchronous context manager. This function is a decorator that can be used to define a factory function for async with statement asynchronous context managers, without needing to create a class or separate __aenter__() and __aexit__() methods. It must be applied to an asynchronous generator function.

### Method
Decorator

### Parameters
- **func** (asynchronous generator function) - Required - The asynchronous generator function to be decorated.

### Response
Returns an asynchronous context manager.

### Request Example
```python3
from contextlib import asynccontextmanager

@asynccontextmanager
async def get_connection():
    conn = await acquire_db_connection()
    try:
        yield conn
    finally:
        await release_db_connection(conn)

async def get_all_users():
    async with get_connection() as conn:
        return conn.query('SELECT ...')
```

### Additional Example
```python3
import time
from contextlib import asynccontextmanager

@asynccontextmanager
async def timeit():
    now = time.monotonic()
    try:
        yield
    finally:
        print(f'it took {time.monotonic() - now}s to run')

@timeit()
async def main():
    # ... async code ...
```

### Version Notes
- Added in version 3.7.
- Changed in version 3.10: Async context managers created with @asynccontextmanager can be used as decorators.
```

--------------------------------

### @contextlib.asynccontextmanager

Source: https://github.com/python/cpython/blob/main/Doc/library/contextlib.rst

This function is a [decorator](../glossary.md#term-decorator) that can be used to define a factory
function for [`async with`](../reference/compound_stmts.md#async-with) statement asynchronous context managers,
without needing to create a class or separate [`__aenter__()`](../reference/datamodel.md#object.__aenter__) and
[`__aexit__()`](../reference/datamodel.md#object.__aexit__) methods. It must be applied to an [asynchronous
generator](../glossary.md#term-asynchronous-generator) function.

--------------------------------

### @contextlib.contextmanager

Source: https://github.com/python/cpython/blob/main/Doc/library/contextlib.rst

A decorator that can be used to define a factory function for with statement context managers, without needing to create a class or separate __enter__() and __exit__() methods. The decorated function must return a generator-iterator that yields exactly one value.

```APIDOC
## @contextlib.contextmanager

### Description
This function is a decorator that can be used to define a factory function for `with` statement context managers, without needing to create a class or separate `__enter__()` and `__exit__()` methods. The function being decorated must return a generator-iterator when called. This iterator must yield exactly one value, which will be bound to the targets in the `with` statement's `as` clause, if any.

### Method
Decorator

### Endpoint
contextlib.contextmanager

### Parameters
None

### Response
Returns a context manager that can be used in `with` statements or as a decorator.

### Example
```python3
from contextlib import contextmanager

@contextmanager
def managed_resource(*args, **kwds):
    # Code to acquire resource, e.g.:
    resource = acquire_resource(*args, **kwds)
    try:
        yield resource
    finally:
        # Code to release resource, e.g.:
        release_resource(resource)
```

The function can then be used like this:

```python3
>>> with managed_resource(timeout=3600) as resource:
...     # Resource is released at the end of this block,
...     # even if code in the block raises an exception
```

### Version
Changed in version 3.2: Use of `ContextDecorator`.
```

--------------------------------

### @contextlib.asynccontextmanager

Source: https://github.com/python/cpython/blob/main/Doc/library/contextlib.rst

Context managers defined with [`@asynccontextmanager`](#contextlib.asynccontextmanager) can be used
either as decorators or with [`async with`](../reference/compound_stmts.md#async-with) statements:

--------------------------------

### @contextlib.asynccontextmanager

Source: https://github.com/python/cpython/blob/main/Doc/library/contextlib.rst

Similar to [`@contextmanager`](#contextlib.contextmanager), but creates an
[asynchronous context manager](../reference/datamodel.md#async-context-managers).
