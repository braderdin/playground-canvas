# drizzle-orm — libsql turso schema select insert migrate typescript

- Category: Turso_LibSQL_Edge_DB
- Library ID: /drizzle-team/drizzle-orm-docs
- Source: Context7 MCP

### Perform CRUD operations in src/index.ts

Source: https://github.com/drizzle-team/drizzle-orm-docs/blob/main/src/mdx/get-started/sqlite/QueryTursoUpdated.mdx

Connect to Turso using drizzle-orm/libsql and execute insert, select, update, and delete queries on usersTable.

```typescript
import 'dotenv/config';
import { eq } from 'drizzle-orm';
import { drizzle } from 'drizzle-orm/libsql';
import { usersTable } from './db/schema';

async function main() {
  const db = drizzle({ 
    connection: {
        url: process.env.TURSO_DATABASE_URL!, 
        authToken: process.env.TURSO_AUTH_TOKEN!
    }
  });

  const user: typeof usersTable.$inferInsert = {
    name: 'John',
    age: 30,
    email: 'john@example.com',
    phone: '123-456-7890',
  };

  await db.insert(usersTable).values(user);
  console.log('New user created!')

  const users = await db.select().from(usersTable);
  console.log('Getting all users from the database: ', users)
  /*
  const users: {
    id: number;
    name: string;
    age: number;
    email: string;
    phone: string | null;
  }[]
  */

  await db
    .update(usersTable)
    .set({
      age: 31,
    })
    .where(eq(usersTable.email, user.email));
  console.log('User info updated!')

  await db.delete(usersTable).where(eq(usersTable.email, user.email));
  console.log('User deleted!')
}

main();
```

--------------------------------

### Configure Turso dbCredentials with authToken

Source: https://github.com/drizzle-team/drizzle-orm-docs/blob/main/src/content/docs/drizzle-config-file.mdx

Set `dbCredentials` for the `turso` dialect with a remote `url` and `authToken`. For a local database, use `:memory:` or a `file:` prefixed path required by libsql.

```typescript
import { defineConfig } from 'drizzle-kit'

export default defineConfig({
  dialect: "turso",
  dbCredentials: {
    url: "libsql://acme.turso.io" // remote Turso database url
    authToken: "...",

    // or if you need local db

    url: ":memory:", // inmemory database
    // or
    url: "file:sqlite.db", // file: prefix is required by libsql
  }
});
```

--------------------------------

### Insert, select, update, and delete users with a new phone field in src/index.ts

Source: https://github.com/drizzle-team/drizzle-orm-docs/blob/main/src/content/docs/get-started/turso-database-existing.mdx

Runs a full CRUD cycle against a Turso database using the drizzle-orm/tursodatabase/database driver. The inserted user includes the new phone field, and the select output shows phone typed as string | null. Requires the usersTable schema from ./db/schema and dotenv configuration.

```typescript
import 'dotenv/config';
import { eq } from 'drizzle-orm';
import { drizzle } from 'drizzle-orm/tursodatabase/database';
import { usersTable } from './db/schema';

async function main() {
  const db = drizzle();

  const user: typeof usersTable.$inferInsert = {
    name: 'John',
    age: 30,
    email: 'john@example.com',
    phone: '123-456-7890',
  };

  await db.insert(usersTable).values(user);
  console.log('New user created!')

  const users = await db.select().from(usersTable);
  console.log('Getting all users from the database: ', users)
  /*
  const users: {
    id: number;
    name: string;
    age: number;
    email: string;
    phone: string | null;
  }[]
  */

  await db
    .update(usersTable)
    .set({
      age: 31,
    })
    .where(eq(usersTable.email, user.email));
  console.log('User info updated!')

  await db.delete(usersTable).where(eq(usersTable.email, user.email));
  console.log('User deleted!')
}

main();
```

--------------------------------

### Make a query with Drizzle and libsql

Source: https://github.com/drizzle-team/drizzle-orm-docs/blob/main/src/content/docs/sqlite/connect-turso.mdx

Defines a `users` sqliteTable and runs `db.select().from(users)`. Requires DATABASE_URL and DATABASE_AUTH_TOKEN environment variables.

```typescript
import { drizzle } from 'drizzle-orm/libsql';
import * as s from 'drizzle-orm/sqlite-core';

const db = drizzle({ connection: {
  url: process.env.DATABASE_URL, 
  authToken: process.env.DATABASE_AUTH_TOKEN 
}});

const users = s.sqliteTable("users", {
  id: s.integer(),
  name: s.text(),
})

const result = await db.select().from(users);
```

--------------------------------

### Initialize Drizzle with libsql default import

Source: https://github.com/drizzle-team/drizzle-orm-docs/blob/main/src/content/docs/get-started/turso-existing.mdx

Use the default `drizzle-orm/libsql` import. It automatically selects the node or web module based on the bundler target.

```typescript
import { drizzle } from 'drizzle-orm/libsql';

const db = drizzle({ connection: {
  url: process.env.DATABASE_URL, 
  authToken: process.env.DATABASE_AUTH_TOKEN 
}});
```
