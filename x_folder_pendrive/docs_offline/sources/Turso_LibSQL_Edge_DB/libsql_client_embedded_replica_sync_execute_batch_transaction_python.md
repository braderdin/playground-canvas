# libsql-client — embedded replica sync execute batch transaction python

- Category: Turso_LibSQL_Edge_DB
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

### Connection.isolation_level

Source: https://github.com/tursodatabase/libsql-python/blob/main/docs/api.md

Transaction handling mode configuration. If set to "DEFERRED", "IMMEDIATE", or "EXCLUSIVE", transactions begin implicitly but need to be committed manually. If set to None, the database is in auto-commit mode.

```APIDOC
## Connection.isolation_level

### Description
Transaction handling mode configuration. If set to "DEFERRED", "IMMEDIATE", or "EXCLUSIVE", transactions begin implicitly but need to be committed manually. If set to None, the database is in auto-commit mode.
```

--------------------------------

### Connection commit/rollback/execute transaction control

Source: https://github.com/tursodatabase/libsql-python/blob/main/src/lib.rs

The Connection methods that control transactions: commit() and rollback() run COMMIT/ROLLBACK SQL through the async libsql core connection when not in autocommit mode, and execute() runs each statement on the async runtime via the shared execute() helper. The Python API itself is blocking; transactions are driven over the async core with rt().block_on().

```rust
    fn commit(self_: PyRef<'_, Self>) -> PyResult<()> {
        // TODO: Switch to libSQL transaction API
        if !self_.conn.borrow().as_ref().unwrap().is_autocommit() {
            rt().block_on(async {
                self_
                    .conn
                    .borrow()
                    .as_ref()
                    .unwrap()
                    .execute("COMMIT", ())
                    .await
            })
            .map_err(to_py_err)?;
        }
        Ok(())
    }

    fn rollback(self_: PyRef<'_, Self>) -> PyResult<()> {
        // TODO: Switch to libSQL transaction API
        if !self_.conn.borrow().as_ref().unwrap().is_autocommit() {
            rt().block_on(async {
                self_
                    .conn
                    .borrow()
                    .as_ref()
                    .unwrap()
                    .execute("ROLLBACK", ())
                    .await
            })
            .map_err(to_py_err)?;
        }
        Ok(())
    }

    #[pyo3(signature = (sql, parameters=None))]
    fn execute(
        self_: PyRef<'_, Self>,
        sql: String,
        parameters: Option<ListOrTuple<'_>>,
    ) -> PyResult<Cursor> {
        let cursor = Connection::cursor(&self_)?;
        rt().block_on(async { execute(&cursor, sql, parameters).await })?;
        Ok(cursor)
    }
```

--------------------------------

### Connection.commit()

Source: https://github.com/tursodatabase/libsql-python/blob/main/docs/api.md

Commits the current transaction and starts a new one.

```APIDOC
## Connection.commit()

### Description
Commits the current transaction and starts a new one.
```

--------------------------------

### Connection objects > isolation_level

Source: https://github.com/tursodatabase/libsql-python/blob/main/docs/api.md

Transaction handling mode configuration. If `isolation_level` is set to `"DEFERRED"`, `"IMMEDIATE"`, or `"EXCLUSIVE"`, transactions begin implicitly, but need to be committed manually. If `isolation_level` is set to `None`, then database is in auto-commit mode, executing each statement in its own transaction.
