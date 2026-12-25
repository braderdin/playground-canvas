# Reference: orm_drizzle_team_docs_cockroach_get_started_cockroach
> Source: https://orm.drizzle.team/docs/cockroach/get-started-cockroach.md | Category: Modern_Web_JS_Runners

# Drizzle <> CockroachDB

This guide assumes familiarity with:

- Database [connection basics](https://orm.drizzle.team/docs/cockroach/connect-overview) with Drizzle
- node-postgres [basics](https://node-postgres.com/)

Drizzle has native support for CockroachDB connections with the `node-postgres` driver.

#### Step 1 - Install packages

```shell
npm i drizzle-orm@rc pg
npm i -D drizzle-kit@rc @types/pg
```

#### Step 2 - Initialize the driver and make a query

**node-postgres**

```typescript
// Make sure to install the 'pg' package 
import { drizzle } from 'drizzle-orm/cockroach';

const db = drizzle(process.env.DATABASE_URL);
 
const result = await db.execute('select 1');
```

**node-postgres with config**

```typescript
// Make sure to install the 'pg' package 
import { drizzle } from 'drizzle-orm/cockroach';

// You can specify any property from the node-postgres connection options
const db = drizzle({ 
  connection: { 
    connectionString: process.env.DATABASE_URL,
    ssl: true
  }
});
 
const result = await db.execute('select 1');
```

If you need to provide your existing driver:

```typescript
// Make sure to install the 'pg' package 
import { drizzle } from "drizzle-orm/cockroach";
import { Pool } from "pg";

const pool = new Pool({
  connectionString: process.env.DATABASE_URL,
});
const db = drizzle({ client: pool });
 
const result = await db.execute('select 1');
```

#### What’s next?

**Manage schema**

[Drizzle Schema ](https://orm.drizzle.team/docs/cockroach/sql-schema-declaration)[CockroachDB data types ](https://orm.drizzle.team/docs/cockroach/column-types)[Indexes and Constraints ](https://orm.drizzle.team/docs/cockroach/indexes-constraints)[Sequences ](https://orm.drizzle.team/docs/cockroach/sequences)[Database Views ](https://orm.drizzle.team/docs/cockroach/views)[Database Schemas ](https://orm.drizzle.team/docs/cockroach/schemas)[Drizzle Relations](https://orm.drizzle.team/docs/cockroach/relations)

**Query data**

[Relational Queries ](https://orm.drizzle.team/docs/cockroach/rqb)[Select ](https://orm.drizzle.team/docs/cockroach/select)[Insert ](https://orm.drizzle.team/docs/cockroach/insert)[Update ](https://orm.drizzle.team/docs/cockroach/update)[Delete ](https://orm.drizzle.team/docs/cockroach/delete)[Filters ](https://orm.drizzle.team/docs/cockroach/operators)[Joins ](https://orm.drizzle.team/docs/cockroach/joins)[sql\`\` operator](https://orm.drizzle.team/docs/cockroach/sql)
