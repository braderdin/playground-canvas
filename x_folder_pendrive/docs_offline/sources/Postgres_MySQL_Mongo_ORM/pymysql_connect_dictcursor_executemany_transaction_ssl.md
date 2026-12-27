# pymysql — connect dictcursor executemany transaction ssl

- Category: Postgres_MySQL_Mongo_ORM
- Library ID: /pymysql/pymysql
- Source: Context7 MCP

### Connection transaction control: begin, commit, rollback

Source: https://github.com/pymysql/pymysql/blob/main/pymysql/connections.py

The Connection methods that manage transactions by sending BEGIN, COMMIT and ROLLBACK SQL commands (and the autocommit mode toggle). Directly answers the "transactions" part of the query.

```python
    def autocommit(self, value):
        self.autocommit_mode = bool(value)
        current = self.get_autocommit()
        if value != current:
            self._send_autocommit_mode()

    def get_autocommit(self):
        return bool(self.server_status & SERVER_STATUS.SERVER_STATUS_AUTOCOMMIT)

    def _read_ok_packet(self):
        pkt = self._read_packet()
        if not pkt.is_ok_packet():
            raise err.OperationalError(
                CR.CR_COMMANDS_OUT_OF_SYNC,
                "Command Out of Sync",
            )
        ok = OKPacketWrapper(pkt)
        self.server_status = ok.server_status
        return ok

    def _send_autocommit_mode(self):
        """Set whether or not to commit after every execute()."""
        self._execute_command(
            COMMAND.COM_QUERY, "SET AUTOCOMMIT = %s" % self.escape(self.autocommit_mode)
        )
        self._read_ok_packet()

    def begin(self):
        """Begin transaction."""
        self._execute_command(COMMAND.COM_QUERY, "BEGIN")
        self._read_ok_packet()

    def commit(self):
        """
        Commit changes to stable storage.

        See `Connection.commit() <https://www.python.org/dev/peps/pep-0249/#commit>`_
        in the specification.
        """
        self._execute_command(COMMAND.COM_QUERY, "COMMIT")
        self._read_ok_packet()

    def rollback(self):
        """
        Roll back the current transaction.

        See `Connection.rollback() <https://www.python.org/dev/peps/pep-0249/#rollback>`_
        in the specification.
        """
        self._execute_command(COMMAND.COM_QUERY, "ROLLBACK")
        self._read_ok_packet()
```

--------------------------------

### begin() / commit() / rollback()

Source: https://github.com/pymysql/pymysql

Transaction control methods. begin() starts a new transaction, commit() commits the current transaction, and rollback() rolls back the current transaction.

```APIDOC
## begin() / commit() / rollback()

### Description
Transaction control methods. `begin()` starts a new transaction, `commit()` commits the current transaction, and `rollback()` rolls back the current transaction.

### Method
Runtime method
```

--------------------------------

### SSL mode selection

Source: https://github.com/pymysql/pymysql

Describes how SSL/TLS mode is determined based on the provided SSL-related parameters. It explains the different modes (disabled, required, preferred) and the behavior when connecting to a server that does not support TLS.

```APIDOC
## SSL mode selection

### Description
Determines the SSL/TLS mode based on the provided SSL-related parameters. The mode can be disabled, required, or preferred, and affects whether TLS is used and whether the connection fails if the server does not support it.

### Parameters
- `ssl_disabled` (bool) - Optional - If True, no TLS is used.
- `ssl_ca`, `ssl_cert`, `ssl_key`, `ssl_verify_cert`, `ssl_verify_identity` - Optional - If any are set, REQUIRED mode is built from these options.
- `ssl` (dict) - Optional - If provided, REQUIRED mode is set and `client_flag` includes `CLIENT.SSL`.
- `verify_mode` (bool or string) - Optional - Accepts `"none"`, `"0"`, `"false"`, `"no"` for `CERT_NONE`; `"optional"` for `CERT_OPTIONAL`; `"required"`, `"1"`, `"true"`, `"yes"` for `CERT_REQUIRED`.

### Behavior
- If no SSL options are provided, PREFERRED mode is used: TLS is negotiated only if the server advertises `CLIENT.SSL`; otherwise plaintext is used.
- In REQUIRED mode against a non-TLS server, an `OperationalError` is raised with `CR.CR_SSL_CONNECTION_ERROR` and message "SSL is required but the server doesn't support it".
- The SSL context always disables `ssl.VERIFY_X509_STRICT` and `OP_NO_SSLv2`/`OP_NO_SSLv3`.
```

--------------------------------

### executemany

Source: https://github.com/pymysql/pymysql

### `executemany(self, query, args)` — `cursors.py:174`

| Parameter | Type | Description |
|-----------|------|---------|
| `query` | str | Query to execute, typically multi-row `INSERT`/`REPLACE ... VALUES` |
| `args` | tuple or list | Sequence of sequences or mappings used as parameters; empty → returns `None` |

If `RE_INSERT_VALUES` matches the query, builds a single batched statement by concatenating mogrified value tuples, splitting the statement into multiple `execute()` calls once accumulated size exceeds `self.max_stmt_length` (`self._do_execute_many`, `cursors.py:204`). Otherwise loops `self.execute(query, arg)` and returns the sum of rowcounts. Returns affected rows (int) for the batched path, `None` for empty `args`.

--------------------------------

### SSL mode selection

Source: https://github.com/pymysql/pymysql

### SSL mode selection (source `connections.py:297-323`)

- `ssl_disabled=True` → no TLS at all.
- Any of `ssl_ca`, `ssl_cert`, `ssl_key`, `ssl_verify_cert`, `ssl_verify_identity` set → **REQUIRED** mode built from those individual options (dict: `ca`, `check_hostname`, `verify_mode`, plus `cert`/`key`/`password` when given).
- `ssl` parameter given → **REQUIRED** mode (`self._ssl_required = True`), `client_flag |= CLIENT.SSL`.
- No SSL options at all → **PREFERRED** mode: `self.ssl = True`, `self._ssl_required = False`; TLS is negotiated only when the server advertises `CLIENT.SSL`; otherwise the connection silently falls back to plaintext.
- Required mode against a non-TLS server → `OperationalError(CR.CR_SSL_CONNECTION_ERROR, "SSL is required but the server doesn't support it")`.
- `verify_mode` accepts bool or strings: `"none"/"0"/"false"/"no"` → `CERT_NONE`; `"optional"` → `CERT_OPTIONAL`; `"required"/"1"/"true"/"yes"` → `CERT_REQUIRED`.
- The context always disables `ssl.VERIFY_X509_STRICT` (MySQL self-signed certs don't pass it on Python 3.13+) and `OP_NO_SSLv2`/`OP_NO_SSLv3`.
