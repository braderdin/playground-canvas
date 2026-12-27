# @libsql/client — turso javascript typescript createClient execute batch

- Category: Cloudflare_Edge_R2
- Library ID: /tursodatabase/libsql-client-ts
- Source: Context7 MCP

### Quickstart with Embedded Replicas and Turso

Source: https://github.com/tursodatabase/libsql-client-ts/blob/main/packages/libsql-client/README.md

Creates a client with a local file sync from Turso, then executes a batch write and a read query.

```ts
import { createClient } from "@libsql/client";

export const turso = createClient({
    url: "file:local.db",
    syncUrl: process.env.TURSO_DATABASE_URL,
    authToken: process.env.TURSO_AUTH_TOKEN,
    syncInterval: 60000,
});

await turso.batch(
    [
        "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT)",
        {
            sql: "INSERT INTO users(name) VALUES (?)",
            args: ["Iku"],
        },
    ],
    "write",
);

await turso.execute({
    sql: "SELECT * FROM users WHERE id = ?",
    args: [1],
});
```

--------------------------------

### Example usage of createClient and Client methods

Source: https://github.com/tursodatabase/libsql-client-ts/blob/main/_autodocs/api-reference/core-api.md

Shows how to create a client for a local database and use execute with both overloads, batch with explicit transaction mode, and close. The batch operation is atomic and rejects with LibsqlError or LibsqlBatchError on failure.

```typescript
import { createClient } from "@libsql/client";

const client = createClient({ url: "file:local.db" });

// overload 1: statement object with positional args
const rs = await client.execute({
    sql: "SELECT * FROM books WHERE author = ?",
    args: ["Jane Austen"],
});

// overload 2: sql string + args
const rs2 = await client.execute("SELECT * FROM books WHERE id = ?", [42]);

console.log(rs.rows[0], rs.rowsAffected, rs.lastInsertRowid);

// atomic batch with explicit transaction mode
try {
    const results = await client.batch(
        [
            "DELETE FROM books WHERE name LIKE '%Crusoe'",
            {
                sql: "INSERT INTO books (name, author) VALUES (?, ?)",
                args: ["First Impressions", "Jane Austen"],
            },
        ],
        "write",
    );
} catch (e) {
    // e is LibsqlError or LibsqlBatchError
}

client.close();
```

--------------------------------

### Example — embedded replica with periodic sync

Source: https://github.com/tursodatabase/libsql-client-ts/blob/main/_autodocs/api-reference/client.md

Sets up an embedded replica with a local file URL, a syncUrl to the remote Turso database, and a syncInterval of 60000 ms (README quickstart value). Uses batch with "write" mode to create a table and insert a row, then executes a select and closes the client.

```ts
import { createClient } from "@libsql/client";

export const turso = createClient({
    url: "file:local.db",
    syncUrl: process.env.TURSO_DATABASE_URL,
    authToken: process.env.TURSO_AUTH_TOKEN,
    syncInterval: 60000, // README quickstart value
});

await turso.batch(
    [
        "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT)",
        { sql: "INSERT INTO users(name) VALUES (?)", args: ["Iku"] },
    ],
    "write",
);

const result = await turso.execute({ sql: "SELECT * FROM users WHERE id = ?", args: [1] });
turso.close();
```

--------------------------------

### HTTP client with custom fetch and error handling

Source: https://github.com/tursodatabase/libsql-client-ts/blob/main/_autodocs/api-reference/client-http.md

Example of creating an HTTP client with a custom fetch implementation and concurrency limit. Demonstrates batch execution with tuple form, error handling for LibsqlBatchError and LibsqlError, and an interactive transaction with commit and close.

```TypeScript
import { createClient, LibsqlError, LibsqlBatchError } from "@libsql/client/http";

const client = createClient({
    url: "https://db.example.com",
    authToken: process.env.TURSO_AUTH_TOKEN,
    fetch: (input, init) => fetch(input, init), // override the fetch implementation
    concurrency: 30,
});

try {
    const rss = await client.batch(
        [
            "INSERT INTO logs (msg) VALUES ('hello')",
            ["INSERT INTO logs (msg) VALUES (?)", ["world"]], // tuple form
        ],
        "write",
    );
    console.log(rss[1].lastInsertRowid);
} catch (e) {
    if (e instanceof LibsqlBatchError) {
        console.error(`statement ${e.statementIndex} failed: ${e.code}`);
    } else if (e instanceof LibsqlError) {
        console.error(e.code); // e.g. SQLITE_CONSTRAINT from the server
    }
}

// interactive transaction
const txn = await client.transaction("write");
try {
    await txn.execute("INSERT INTO logs (msg) VALUES ('inside')");
    await txn.commit();
} finally {
    txn.close();
}

client.close();
```

--------------------------------

### createClient(config: Config): Client

Source: https://github.com/tursodatabase/libsql-client-ts/blob/main/_autodocs/api-reference/client.md

Creates a new client instance based on the URL scheme in the provided configuration. The client is used to execute SQL statements against a local file, remote HTTP/WebSocket, or embedded replica database.

```APIDOC
## createClient(config: Config): Client

### Description
Creates a new client instance based on the URL scheme in the provided configuration. The client is used to execute SQL statements against a local file, remote HTTP/WebSocket, or embedded replica database.

### Method
Function

### Signature
```ts
export function createClient(config: Config): Client
```

### Parameters
- **config** (Config) - Required - Client configuration; must contain at least `url`.

### Returns
Returns a `Client` implementation selected by URL scheme.

### Dispatch Logic
- `ws`/`wss` → `WsClient`
- `http`/`https` → `HttpClient`
- everything else (`file`) → `Sqlite3Client`

### Throws
- Underlying transport's errors (see errors.md for full catalog)
- `TypeError` if `config` is not an object

### Example — local file database
```ts
import { createClient } from "@libsql/client";

const client = createClient({ url: "file:local.db" });
const rs = await client.execute("SELECT 1 AS ok");
console.log(rs.rows[0].ok); // 1
client.close();
```

### Example — remote Turso database with error handling
```ts
import { createClient, LibsqlError } from "@libsql/client";

const client = createClient({
    url: process.env.TURSO_DATABASE_URL || "libsql://db.example.com",
    authToken: process.env.TURSO_AUTH_TOKEN,
    concurrency: 10,       // limit parallel requests (default 20)
    intMode: "bigint",     // read SQLite integers as bigint
});

try {
    const rs = await client.execute({
        sql: "SELECT id, name FROM users WHERE id = ?",
        args: [1],
    });
    console.log(rs.rows);
} catch (e) {
    if (e instanceof LibsqlError) {
        console.error(`code=${e.code} msg=${e.message}`);
    }
} finally {
    client.close();
}
```

### Example — embedded replica with periodic sync
```ts
import { createClient } from "@libsql/client";

export const turso = createClient({
    url: "file:local.db",
    syncUrl: process.env.TURSO_DATABASE_URL,
    authToken: process.env.TURSO_AUTH_TOKEN,
    syncInterval: 60000, // README quickstart value
});

await turso.batch(
    [
        "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT)",
        { sql: "INSERT INTO users(name) VALUES (?)", args: ["Iku"] },
    ],
    "write",
);

const result = await turso.execute({ sql: "SELECT * FROM users WHERE id = ?", args: [1] });
turso.close();
```
```
