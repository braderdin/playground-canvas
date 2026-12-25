# Reference: orm_drizzle_team_docs_get_started_gel
> Source: https://orm.drizzle.team/docs/get-started-gel.md | Category: Modern_Web_JS_Runners

# Drizzle <> Gel

This guide assumes familiarity with:

- Database [connection basics](https://orm.drizzle.team/docs/connect-overview) with Drizzle
- gel-js [basics](https://github.com/geldata/gel-js)

Drizzle has native support for Gel connections with the `gel-js` client.

#### Step 1 - Install packages

```shell
npm i drizzle-orm@rc gel
npm i -D drizzle-kit@rc
```

#### Step 2 - Initialize the driver and make a query

**gel**

```typescript
// Make sure to install the 'gel' package 
import { drizzle } from 'drizzle-orm/gel';

const db = drizzle(process.env.DATABASE_URL);
 
const result = await db.execute('select 1');
```

**gel with config**

```typescript
// Make sure to install the 'gel' package
import { drizzle } from "drizzle-orm/gel";

// You can specify any property from the gel connection options
const db = drizzle({
  connection: {
    dsn: process.env.DATABASE_URL,
    tlsSecurity: "default",
  },
});

const result = await db.execute("select 1");
```

If you need to provide your existing driver:

```typescript
// Make sure to install the 'gel' package 
import { drizzle } from "drizzle-orm/gel";
import { createClient } from "gel";

const gelClient = createClient();
const db = drizzle({ client: gelClient });

const result = await db.execute('select 1');
```

#### What’s next?

**Manage schema**

[Drizzle Schema ](https://orm.drizzle.team/docs/sql-schema-declaration)[PostgreSQL data types ](https://orm.drizzle.team/docs/column-types)[Indexes and Constraints ](https://orm.drizzle.team/docs/indexes-constraints)[Database Views ](https://orm.drizzle.team/docs/views)[Database Schemas ](https://orm.drizzle.team/docs/schemas)[Sequences ](https://orm.drizzle.team/docs/sequences)[Extensions](https://orm.drizzle.team/docs/extensions)

**Query data**

[Relational Queries ](https://orm.drizzle.team/docs/rqb)[Select ](https://orm.drizzle.team/docs/select)[Insert ](https://orm.drizzle.team/docs/insert)[Update ](https://orm.drizzle.team/docs/update)[Delete ](https://orm.drizzle.team/docs/delete)[Filters ](https://orm.drizzle.team/docs/operators)[Joins ](https://orm.drizzle.team/docs/joins)[sql\`\` operator](https://orm.drizzle.team/docs/sql)
