# bun — run test build serve sqlite

- Category: Modern_Web_JS_Runners
- Library ID: /oven-sh/bun
- Source: Context7 MCP

### Build and run tests with debug build

Source: https://github.com/oven-sh/bun/blob/main/CLAUDE.md

Use `bun bd` to create a debug build and run tests. Never use `bun test` directly as it won't include your changes. Do not set a timeout when running `bun bd`.

```shell
bun bd test foo.test.ts                    # debug build + quiet debug logs
```

```shell
bun run build test foo.test.ts             # debug build
```

```shell
bun run build:release -p 'Bun.version'     # release build
```

```shell
bun run build:local run script.ts          # debug build with local WebKit
```

--------------------------------

### Compile TypeScript with embedded SQLite database using bun build --compile

Source: https://github.com/oven-sh/bun/blob/main/docs/compiler/executables.mdx

Run this command to compile the TypeScript file into a standalone executable. The database file must exist on disk when you run bun build --compile.

```bash
bun build --compile ./index.ts --outfile mycli
```

--------------------------------

### Starting and stopping a test service around tests

Source: https://github.com/oven-sh/bun/blob/main/test/js/web/fetch/fetch.test.ts

Shows the lifecycle for running a service alongside bun test: a startServer() helper launches a serve() service on port 0 for tests to hit, afterEach() stops it after every test, and afterAll() tears down the fixture HTTP/HTTPS servers once the test file finishes.

```typescript
let server: Server<undefined>;
function startServer({ fetch, ...options }: ServeOptions) {
  server = serve({
    idleTimeout: 0,
    ...options,
    fetch,
    port: 0,
  } as ServeOptions);
  return server;
}
// ...
afterEach(() => {
  server?.stop?.(true);
});
```

--------------------------------

### Bun fullstack server with HTML imports, SQLite, and API routes

Source: https://github.com/oven-sh/bun/blob/main/docs/bundler/fullstack.mdx

Use this server.ts to serve HTML imports and REST API routes backed by bun:sqlite. It enables HMR and console logging when NODE_ENV is not production and --hot or --watch is passed. The database file app.db and users table are created on startup.

```typescript
import { serve } from "bun";
import { Database } from "bun:sqlite";
import homepage from "./public/index.html";
import dashboard from "./public/dashboard.html";

const isDevelopment =
  process.env.NODE_ENV !== "production" && process.execArgv.some(flag => flag === "--hot" || flag === "--watch");

// Initialize database
const db = new Database("app.db");
db.run(`
  CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
  )
`);

const server = serve({
  routes: {
    // Frontend routes
    "/": homepage,
    "/dashboard": dashboard,

    // API routes
    "/api/users": {
      async GET() {
        const users = db.query("SELECT * FROM users").all();
        return Response.json(users);
      },

      async POST(req) {
        const { name, email } = await req.json();

        try {
          const result = db.query("INSERT INTO users (name, email) VALUES (?, ?) RETURNING *").get(name, email);

          return Response.json(result, { status: 201 });
        } catch (error) {
          return Response.json({ error: "Email already exists" }, { status: 400 });
        }
      },
    },

    "/api/users/:id": {
      async GET(req) {
        const { id } = req.params;
        const user = db.query("SELECT * FROM users WHERE id = ?").get(id);

        if (!user) {
          return Response.json({ error: "User not found" }, { status: 404 });
        }

        return Response.json(user);
      },

      async DELETE(req) {
        const { id } = req.params;
        const result = db.query("DELETE FROM users WHERE id = ?").run(id);

        if (result.changes === 0) {
          return Response.json({ error: "User not found" }, { status: 404 });
        }

        return new Response(null, { status: 204 });
      },
    },

    // Health check endpoint
    "/api/health": {
      GET() {
        return Response.json({
          status: "ok",
          timestamp: new Date().toISOString(),
        });
      },
    },
  },

  development: isDevelopment && {
    hmr: true,
    console: true,
  },

  // Fallback for unmatched routes
  fetch(req) {
    return new Response("Not Found", { status: 404 });
  },
});

console.log(`🚀 Server running on ${server.url}`);
```

--------------------------------

### Run bun-types test without building

Source: https://github.com/oven-sh/bun/blob/main/CLAUDE.md

Edits to TypeScript type declarations do not require a build. Run this test directly with system Bun as an explicit exception to the 'never use `bun test` directly' rule.

```shell
bun test test/integration/bun-types/bun-types.test.ts
```
