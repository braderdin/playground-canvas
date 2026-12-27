# psycopg — connection pool dict_row copy async transaction

- Category: Postgres_MySQL_Mongo_ORM
- Library ID: /psycopg/psycopg
- Source: Context7 MCP

### connection

Source: https://github.com/psycopg/psycopg/blob/master/docs/api/pool.rst

Async context manager that yields a connection from the pool. The connection is automatically returned to the pool when the block exits.

```APIDOC
## connection

### Description
Async context manager that yields a connection from the pool. The connection is automatically returned to the pool when the block exits.

### Example
```python
async with my_pool.connection() as conn:
    await conn.execute(...)
# the connection is now back in the pool
```
```

--------------------------------

### Async transaction context manager usage

Source: https://github.com/psycopg/psycopg/blob/master/docs/api/connections.rst

Must be called as async with conn.transaction() as tx: to use the transaction context manager returned by Connection.transaction().

```python
async with conn.transaction() as tx:
    ...
```

--------------------------------

### Pool connection() context manager: getconn/putconn combined with transaction commit/rollback

Source: https://github.com/psycopg/psycopg/blob/master/psycopg_pool/psycopg_pool/pool.py

Directly answers the 'transactions pool getconn putconn' part of the query. This is the recommended way to run a transaction on a pooled connection: `connection()` calls `getconn()` to obtain a connection, enters `with conn:` so the normal connection context behaviour commits the transaction on success or rolls back on error, then always returns the connection to the pool with `putconn()` even on exceptions.

```python
    @contextmanager
    def connection(self, timeout: float | None = None) -> Iterator[CT]:
        """Context manager to obtain a connection from the pool.

        Return the connection immediately if available, otherwise wait up to
        *timeout* or `self.timeout` seconds and throw `PoolTimeout` if a
        connection is not available in time.

        Upon context exit, return the connection to the pool. Apply the normal
        :ref:`connection context behaviour <with-connection>` (commit/rollback
        the transaction in case of success/error). If the connection is no longer
        in a working state, replace it with a new one.
        """
        conn = self.getconn(timeout=timeout)
        try:
            t0 = monotonic()
            with conn:
                yield conn
        finally:
            self.putconn(conn)
            t1 = monotonic()
            self._stats.incr(self._USAGE_MS, int(1000.0 * (t1 - t0)))
```

--------------------------------

### Connection pools > Basic connection pool usage

Source: https://github.com/psycopg/psycopg/blob/master/docs/advanced/pool.rst

If instead of threads your application uses async code you can use the
AsyncConnectionPool and use the !async and !await keywords with
the methods requiring them:

```default
async with AsyncConnectionPool(...) as pool:
    async with pool.connection() as conn:
        await conn.execute("SELECT something FROM somewhere ...")

        async with conn.cursor() as cur:
            await cur.execute("SELECT something else...")
```

--------------------------------

### Using COPY TO and COPY FROM

Source: https://github.com/psycopg/psycopg/blob/master/docs/basic/copy.rst

Psycopg allows you to operate with the [PostgreSQL COPY protocol](https://www.postgresql.org/docs/current/sql-copy.html).
`COPY` is one of the most efficient ways to load data into the database
(and to modify it, with some SQL creativity).

Copy is supported using the Cursor.copy() method, passing it a query of the
form `COPY ... FROM STDIN` or `COPY ... TO STDOUT`, and managing the
resulting Copy object in a !with block:

```python
with cursor.copy("COPY table_name (col1, col2) FROM STDIN") as copy:
    # pass data to the 'copy' object using write()/write_row()
```

You can compose a COPY statement dynamically by using objects from the
psycopg.sql module:

```python
with cursor.copy(
    sql.SQL("COPY {} TO STDOUT").format(sql.Identifier("table_name"))
) as copy:
    # read data from the 'copy' object using read()/read_row()
```

#### Versionchanged
Changed in version 3.1: You can also pass parameters to !copy(), like in ~Cursor.execute():

```python
with cur.copy("COPY (SELECT * FROM table_name LIMIT %s) TO STDOUT", (3,)) as copy:
    # expect no more than three records
```

The connection is subject to the usual transaction behaviour, so, unless the
connection is in autocommit, at the end of the COPY operation you will still
have to commit the pending changes and you can still roll them back. See
[Transactions management](transactions.md#transactions) for details.
