# asyncpg — create_pool fetch fetchrow execute transaction json

- Category: Cloud_DB_DuckDB_LanceDB
- Library ID: /magicstack/asyncpg
- Source: Context7 MCP

### Pool.fetchrow

Source: https://github.com/magicstack/asyncpg/blob/master/_autodocs/api-reference/pool.md

Fetches a single row from a query, delegating to Connection.fetchrow.

```APIDOC
## [Pool.fetchrow]

### Description
Fetches a single row from a query, delegating to `Connection.fetchrow`.

### Method
async def fetchrow(self, query, *args, timeout=None, record_class=None)

### Parameters
- **query** - Required - The query to execute.
- **args** - Optional - Query arguments.
- **timeout** (float) - Optional - Timeout in seconds.
- **record_class** - Optional - Custom record class.

### Returns
The fetched record or None.
```

--------------------------------

### transaction(*, isolation=None, readonly=False, deferrable=False)

Source: https://github.com/magicstack/asyncpg/blob/master/_autodocs/api-reference/connection.md

Creates a `Transaction` object; does not start it.

```APIDOC
## `transaction(*, isolation=None, readonly=False, deferrable=False)`

### Description
Creates a `Transaction` object; does not start it. `isolation` may be `'serializable'`, `'repeatable_read'`, `'read_uncommitted'`, `'read_committed'` (or `None`, deferring to the server). Raises `InterfaceError` when the connection is closed.

### Method
`transaction`

### Parameters
#### Keyword Arguments
- **isolation** (str or None) - Optional - Transaction isolation level.
- **readonly** (bool) - Optional - Whether the transaction is read-only.
- **deferrable** (bool) - Optional - Whether the transaction is deferrable.

### Returns
- **Transaction** - A `Transaction` object.

### Example
```python
async with conn.transaction(isolation='serializable', readonly=True):
    await conn.execute("UPDATE accounts SET balance = balance - 100 WHERE id = 1")
```
```

--------------------------------

### Pool.fetch

Source: https://github.com/magicstack/asyncpg/blob/master/_autodocs/api-reference/pool.md

Fetches all rows from a query, delegating to Connection.fetch.

```APIDOC
## [Pool.fetch]

### Description
Fetches all rows from a query, delegating to `Connection.fetch`.

### Method
async def fetch(self, query, *args, timeout=None, record_class=None) -> list

### Parameters
- **query** - Required - The query to execute.
- **args** - Optional - Query arguments.
- **timeout** (float) - Optional - Timeout in seconds.
- **record_class** - Optional - Custom record class.

### Returns
- **list** - List of records.

### Example
```python
rows = await pool.fetch('SELECT * FROM users WHERE id = $1', 42)
```
```

--------------------------------

### Delegating query methods

Source: https://github.com/magicstack/asyncpg/blob/master/_autodocs/api-reference/pool.md

### Delegating query methods

`Pool` mirrors the query API of `Connection`, acquiring a connection for the
duration of the call:

| Signature | Line | Delegates to |
|---|---|---|
| `async def execute(self, query: str, *args, timeout: typing.Optional[float]=None) -> str` | 584 | `Connection.execute` |
| `async def executemany(self, command: str, args, *, timeout: typing.Optional[float]=None)` | 601 | `Connection.executemany` |
| `async def fetch(self, query, *args, timeout=None, record_class=None) -> list` | 620 | `Connection.fetch` |
| `async def fetchval(self, query, *args, column=0, timeout=None)` | 643 | `Connection.fetchval` |
| `async def fetchrow(self, query, *args, timeout=None, record_class=None)` | 657 | `Connection.fetchrow` |
| `async def fetchmany(self, query, args, *, timeout=None, record_class=None)` | 674 | `Connection.fetchmany` |
| `async def copy_from_table(self, table_name, *, output, columns=None, schema_name=None, timeout=None, format=None, oids=None, delimiter=None, null=None, header=None, quote=None, escape=None, force_quote=None, encoding=None)` | 690 | `Connection.copy_from_table` |
| `async def copy_from_query(self, query, *args, output, timeout=None, format=None, oids=None, delimiter=None, null=None, header=None, quote=None, escape=None, force_quote=None, encoding=None)` | 735 | `Connection.copy_from_query` |
| `async def copy_to_table(self, table_name, *, source, columns=None, schema_name=None, timeout=None, format=None, oids=None, freeze=None, delimiter=None, null=None, header=None, quote=None, escape=None, force_quote=None, force_not_null=None, force_null=None, encoding=None, where=None)` | 777 | `Connection.copy_to_table` |
| `async def copy_records_to_table(self, table_name, *, records, columns=None, schema_name=None, timeout=None, where=None)` | 830 | `Connection.copy_records_to_table` |

--------------------------------

### Basic create_pool() usage with async with

Source: https://github.com/magicstack/asyncpg/blob/master/_autodocs/api-reference/pool.md

Basic usage of create_pool() with an async context manager. The pool is entered and awaited, then fetch and acquire are used. Note that asyncio.run(main()) is used but asyncio is not imported in the snippet.

```python
import asyncpg

async def main():
    async with asyncpg.create_pool(
            user='postgres', command_timeout=60,
            min_size=5, max_size=20) as pool:
        await pool.fetch('SELECT 1')

        async with pool.acquire() as con:
            await con.execute('SELECT 1')

asyncio.run(main())
```
