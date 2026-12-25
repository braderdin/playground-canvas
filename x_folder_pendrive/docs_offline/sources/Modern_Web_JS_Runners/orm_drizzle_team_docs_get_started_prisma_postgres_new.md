# Reference: orm_drizzle_team_docs_get_started_prisma_postgres_new
> Source: https://orm.drizzle.team/docs/get-started/prisma-postgres-new.md | Category: Modern_Web_JS_Runners

# Get Started with Drizzle and Prisma Postgres

This guide assumes familiarity with:

- **dotenv** - package for managing environment variables - [read here](https://www.npmjs.com/package/dotenv)
- **tsx** - package for running TypeScript files - [read here](https://tsx.hirok.io/)
- **Prisma Postgres** - managed PostgreSQL database by Prisma - [read here](https://www.prisma.io/docs/postgres)

Prisma Postgres is a managed PostgreSQL database that you connect to over TLS with a regular connection string.

#### Basic file structure

This is the basic file structure of the project. In the `src/db` directory, we have table definition in `schema.ts`. In `drizzle` folder there are sql migration file and snapshots.

```
📦 <project root>
 ├ 📂 drizzle
 ├ 📂 src
 │   ├ 📂 db
 │   │  └ 📜 schema.ts
 │   └ 📜 index.ts
 ├ 📜 .env
 ├ 📜 drizzle.config.ts
 ├ 📜 package.json
 └ 📜 tsconfig.json
```

#### Step 1 - Install packages

```shell
npm i drizzle-orm@rc dotenv
npm i -D drizzle-kit@rc tsx
```

#### Step 2 - Setup connection variables

Create a `.env` file in the root of your project and add your database connection variable:

```
DATABASE_URL="postgres://<user>:<password>@db.prisma.io:5432/postgres?sslmode=require"
```

> **Tips**
>
> If you don’t have a database yet, run `npx create-db@latest --env .env`. It creates a temporary Prisma Postgres database and writes `DATABASE_URL` to your `.env` file, see the [create-db documentation](https://www.prisma.io/docs/postgres/npx-create-db). For an existing database, copy the direct connection string from the [Prisma Console](https://console.prisma.io/).

#### Step 3 - Connect Drizzle ORM to the database

Create a `index.ts` file in the `src` directory and initialize the connection:

**Connection URL**

```typescript
import 'dotenv/config';
import { drizzle } from 'drizzle-orm/postgres';

const db = drizzle(process.env.DATABASE_URL!);
```

**With existing pool**

```typescript
import 'dotenv/config';
import { drizzle, createPool } from 'drizzle-orm/postgres';

const pool = createPool(process.env.DATABASE_URL!);
const db = drizzle({ client: pool });
```

> **Connection hosts**
>
> Prisma Postgres exposes the same database on two hosts:
>
> - **`db.prisma.io`** - Direct connection to PostgreSQL. Use it for Drizzle Kit commands and for long-running servers.
> - **`pooled.db.prisma.io`** - Connection via the [connection pooler](https://www.prisma.io/docs/postgres/database/connection-pooling) in transaction mode. Recommended for serverless and edge environments that open many short-lived connections. Drizzle detects it and turns off prepared statements.

#### Step 4 - Create a table

Create a `schema.ts` file in the `src/db` directory and declare your table:

`src/db/schema.ts`

```typescript
import { integer, pgTable, varchar } from "drizzle-orm/pg-core";

export const usersTable = pgTable("users", {
  id: integer().primaryKey().generatedAlwaysAsIdentity(),
  name: varchar({ length: 255 }).notNull(),
  age: integer().notNull(),
  email: varchar({ length: 255 }).notNull().unique(),
});
```

#### Step 5 - Setup Drizzle config file

**Drizzle config** - a configuration file that is used by [Drizzle Kit](https://orm.drizzle.team/docs/kit-overview) and contains all the information about your database connection, migration folder and schema files.

Create a `drizzle.config.ts` file in the root of your project and add the following content:

`drizzle.config.ts`

```typescript
import 'dotenv/config';
import { defineConfig } from 'drizzle-kit';

export default defineConfig({
  out: './drizzle',
  schema: './src/db/schema.ts',
  dialect: 'postgresql',
  schemaFilter: ['public'],
  dbCredentials: {
    url: process.env.DATABASE_URL!,
  },
});
```

> **IMPORTANT**
>
> Every Prisma Postgres database has a `ppg` schema that belongs to the platform. Drizzle Kit manages all schemas by default, so without [`schemaFilter`](https://orm.drizzle.team/docs/drizzle-config-file#schemafilter) the `drizzle-kit push` command asks you to confirm dropping `ppg`. Keep `schemaFilter` limited to the schemas you own.

#### Step 6 - Applying changes to the database

You can directly apply changes to your database using the `drizzle-kit push` command. This is a convenient method for quickly testing new schema designs or modifications in a local development environment, allowing for rapid iterations without the need to manage migration files:

```bash
npx drizzle-kit push
```

Read more about the push command in [documentation](https://orm.drizzle.team/docs/drizzle-kit-push).

> **Tips**
>
> Alternatively, you can generate migrations using the `drizzle-kit generate` command and then apply them using the `drizzle-kit migrate` command:
>
> Generate migrations:
>
> ```bash
> npx drizzle-kit generate
> ```
>
> Apply migrations:
>
> ```bash
> npx drizzle-kit migrate
> ```
>
> Read more about migration process in [documentation](https://orm.drizzle.team/docs/kit-overview).

#### Step 7 - Seed and Query the database

Let’s **update** the `src/index.ts` file with queries to create, read, update, and delete users

`src/index.ts`

```typescript
import 'dotenv/config';
import { drizzle } from 'drizzle-orm/postgres';
import { eq } from 'drizzle-orm';
import { usersTable } from './db/schema';
  
const db = drizzle(process.env.DATABASE_URL!);

async function main() {
  const user: typeof usersTable.$inferInsert = {
    name: 'John',
    age: 30,
    email: 'john@example.com',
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

main().finally(() => db.$client.end());
```

#### Step 8 - Run index.ts file

To run any TypeScript files, you have several options, but let’s stick with one: using `tsx`

You’ve already installed `tsx`, so we can run our queries now

**Run `index.ts` script**

```shell
npx tsx src/index.ts
```

> **Tips**
>
> We suggest using `bun` to run TypeScript files. With `bun`, such scripts can be executed without issues or additional settings, regardless of whether your project is configured with CommonJS (CJS), ECMAScript Modules (ESM), or any other module format. To run a script with `bun`, use the following command:
>
> ```bash
> bun src/index.ts
> ```
>
> If you don’t have bun installed, check the [Bun installation docs](https://bun.sh/docs/installation#installing)
