# libsql-client — turso python client execute batch sync embedded replica

- Category: Cloudflare_Edge_R2
- Library ID: /tursodatabase/libsql-python
- Source: Context7 MCP

### Cursor.executescript() implementation

Source: https://github.com/tursodatabase/libsql-python/blob/main/src/lib.rs

Rust implementation of the DB-API executescript() method exposed on the Cursor pyclass; it runs the whole SQL script in one batch via the underlying libsql execute_batch API and returns the cursor, matching sqlite3 module behavior.

```rust
    fn executescript<'a>(
        self_: PyRef<'a, Self>,
        script: String,
    ) -> PyResult<pyo3::PyRef<'a, Self>> {
        rt().block_on(async {
            self_
                .conn
                .borrow()
                .as_ref()
                .unwrap()
                .execute_batch(&script)
                .await
        })
        .map_err(to_py_err)?;
        Ok(self_)
    }
```

--------------------------------

### Local > Running

Source: https://github.com/tursodatabase/libsql-python/blob/main/examples/sync/README.md

Execute the example:

```bash
TURSO_DATABASE_URL="..." TURSO_AUTH_TOKEN="..." python3 main.py
```

This will create a local database file that syncs with a remote database, insert some data, and query it.

--------------------------------

### Run main.py with TURSO_DATABASE_URL and TURSO_AUTH_TOKEN

Source: https://github.com/tursodatabase/libsql-python/blob/main/examples/sync/README.md

Execute the example script with environment variables for the remote database URL and authentication token. This creates a local database file that syncs with the remote database, inserts data, and queries it.

```bash
TURSO_DATABASE_URL="..." TURSO_AUTH_TOKEN="..." python3 main.py
```

--------------------------------

### Local

Source: https://github.com/tursodatabase/libsql-python/blob/main/examples/sync/README.md

This example demonstrates how to use libSQL with a synced database (local file synced with a remote database).

--------------------------------

### Local

Source: https://github.com/tursodatabase/libsql-python/blob/main/examples/batch/README.md

This example demonstrates how to use libSQL to execute a batch of SQL statements.
