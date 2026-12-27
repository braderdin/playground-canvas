# psycopg — psycopg3 connect AsyncConnection row_factory pool copy execute

- Category: Cloud_DB_DuckDB_LanceDB
- Library ID: /psycopg/psycopg
- Source: Context7 MCP

### AsyncConnectionPool usage with async/await

Source: https://github.com/psycopg/psycopg/blob/master/docs/advanced/pool.rst

Use AsyncConnectionPool for async applications. The async context managers and await keywords are required for pool and connection operations.

```python
async with AsyncConnectionPool(...) as pool:
    async with pool.connection() as conn:
        await conn.execute("SELECT something FROM somewhere ...")

        async with conn.cursor() as cur:
            await cur.execute("SELECT something else...")
```

--------------------------------

### AsyncConnectionPool()

Source: https://github.com/psycopg/psycopg/blob/master/docs/api/pool.rst

Constructor for the AsyncConnectionPool class. It creates an asynchronous connection pool that returns AsyncConnection instances, with parameters for connection string, connection class, callbacks, and more.

```APIDOC
## AsyncConnectionPool()

### Description
Constructor for the AsyncConnectionPool class. It creates an asynchronous connection pool that returns AsyncConnection instances, with parameters for connection string, connection class, callbacks, and more.

### Parameters
- **conninfo** (`str` or `Callable[[], str]` or `async Callable[[], str]`) - The connection string. It can be an async function too.
- **connection_class** (`type`, default: `~psycopg.AsyncConnection`) - The class of the connections to serve. It should be an `AsyncConnection` subclass.
- **kwargs** (`dict[str, Any]` or `Callable[[], dict[str, Any]]` or `async Callable[[], dict[str, Any]]`) - Extra arguments to pass to `connect()`. It can be an async function too.
- **check** (`async Callable[[Connection], None]`) - A callback to check that a connection is working correctly when obtained from the pool.
- **configure** (`async Callable[[AsyncConnection], None]`) - A callback to configure a connection after creation.
- **reset** (`async Callable[[AsyncConnection], None]`) - A callback to reset a connection after it has been returned to the pool.
- **reconnect_failed** (`Callable[[AsyncConnectionPool], None]` or `async Callable[[AsyncConnectionPool], None]`) - Callback invoked if an attempt to create a new connection fails for more than `reconnect_timeout` seconds.

### Notes
- Versionchanged 3.2: added `check` parameter to the constructor.
- Versionchanged 3.2: The `reconnect_failed` parameter can be `async`.
- Versionchanged 3.3: added `close_returns` parameter to the constructor.
- Versionchanged 3.3: `conninfo` and `kwargs` can be callable (sync or async).
- Warning: Opening an async pool in the constructor (using `open=True` on init) will become an error in a future pool version. Currently, `open=True` is the default; in a future version, the default will be changed to `False`. Specify `open=False` and use explicit `await pool.open()` or the context manager.

### Example
```python
pool = AsyncConnectionPool(..., open=False)
await pool.open()
```

```python
async with AsyncConnectionPool(..., open=False) as pool:
    ...
```
```

--------------------------------

### Asynchronous copy support

Source: https://github.com/psycopg/psycopg/blob/master/docs/basic/copy.rst

Asynchronous operations are supported using the same patterns as above, using
the objects obtained by an AsyncConnection. For instance, if !f is an
object supporting an asynchronous !read() method returning `COPY` data,
a fully-async copy operation could be:

```python
async with cursor.copy("COPY data FROM STDIN") as copy:
    while data := await f.read():
        await copy.write(data)
```

The AsyncCopy object documentation describes the signature of the
asynchronous methods and the differences from its sync Copy counterpart.

#### SEE ALSO
See [Asynchronous operations](../advanced/async.md#async) for further info about using async objects.

--------------------------------

### Asynchronous Copy with AsyncConnection

Source: https://github.com/psycopg/psycopg/blob/master/docs/basic/copy.rst

Demonstrates a fully-async copy operation using an AsyncConnection and an object with an async read() method. The example shows writing data in blocks to a COPY FROM STDIN operation.

```APIDOC
```python
async with cursor.copy("COPY data FROM STDIN") as copy:
    while data := await f.read():
        await copy.write(data)
```
```

--------------------------------

### Asynchronous copy with AsyncCopy.write

Source: https://github.com/psycopg/psycopg/blob/master/docs/basic/copy.rst

Use this pattern for fully-async COPY operations with an AsyncConnection. The example assumes f is an object with an async read() method returning COPY data. The async with block manages the copy lifecycle.

```python
async with cursor.copy("COPY data FROM STDIN") as copy:
    while data := await f.read():
        await copy.write(data)
```
