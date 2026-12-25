# Reference: orm_drizzle_team_docs_cockroach_overview
> Source: https://orm.drizzle.team/docs/cockroach/overview.md | Category: Modern_Web_JS_Runners

# Drizzle ORM

Drizzle ORM is a headless TypeScript ORM with a head. 🐲

> Drizzle is a good friend who’s there for you when necessary and doesn’t bother when you need some space.

It looks and feels simple, performs on day *1000* of your project,\
lets you do things your way, and is there when you need it.

**It’s the only ORM with both [relational](https://orm.drizzle.team/docs/cockroach/rqb) and [SQL-like](https://orm.drizzle.team/docs/cockroach/select) query APIs**, providing you the best of both worlds when it comes to accessing your relational data. Drizzle is lightweight, performant, typesafe, non-lactose, gluten-free, sober, flexible and **serverless-ready by design**. Drizzle is not just a library, it’s an experience. 🤩

[![Drizzle bestofjs](https://orm.drizzle.team/_astro/bestofjs.Dmfq7AUp_ZbFda5.webp)](https://bestofjs.org/projects/drizzle-orm)

## Headless ORM?

First and foremost, Drizzle is a library and a collection of complementary opt-in tools.

**ORM** stands for *object relational mapping*, and developers tend to call Django-like or Spring-like tools an ORM. We truly believe it’s a misconception based on legacy nomenclature, and we call them **data frameworks**.

> **WARNING**
>
> With data frameworks you have to build projects **around them** and not **with them**.

**Drizzle** lets you build your project the way you want, without interfering with your project or structure.

Using Drizzle you can define and manage database schemas in TypeScript, access your data in a SQL-like or relational way, and take advantage of opt-in tools to push your developer experience *through the roof*. 🤯

## Why SQL-like?

**If you know SQL, you know Drizzle.**

Other ORMs and data frameworks tend to deviate/abstract you away from SQL, which leads to a double learning curve: needing to know both SQL and the framework’s API.

Drizzle is the opposite. We embrace SQL and built Drizzle to be SQL-like at its core, so you can have zero to no learning curve and access to the full power of SQL.

We bring all the familiar **[SQL schema](https://orm.drizzle.team/docs/cockroach/sql-schema-declaration)**, **[queries](https://orm.drizzle.team/docs/cockroach/select)**, **[automatic migrations](https://orm.drizzle.team/docs/cockroach/migrations)** and **[one more thing](https://orm.drizzle.team/docs/cockroach/rqb)**. ✨

**index.ts**

```typescript
// Access your data
await db
	.select()
	.from(countries)
	.leftJoin(cities, eq(cities.countryId, countries.id))
	.where(eq(countries.id, 10))
```

**schema.ts**

```typescript
// manage your schema
export const countries = cockroachTable('countries', {
  id: int4().primaryKey(),
  name: varchar({ length: 256 }),
});

export const cities = cockroachTable('cities', {
  id: int4().primaryKey(),
  name: varchar({ length: 256 }),
  countryId: int4('country_id').references(() => countries.id),
});
```

**migration.sql**

```sql
-- generate migrations
CREATE TABLE "countries" (
	"id" int4 PRIMARY KEY,
	"name" varchar(256)
);

CREATE TABLE "cities" (
	"id" int4 PRIMARY KEY,
	"name" varchar(256),
	"country_id" int4
);

ALTER TABLE "cities" ADD CONSTRAINT "cities_country_id_countries_id_fkey" FOREIGN KEY ("country_id") REFERENCES "countries"("id");
```

## Why not SQL-like?

We’re always striving for a perfectly balanced solution, and while SQL-like does cover 100% of the needs, there are certain common scenarios where you can query data in a better way.

We’ve built the **[Queries API](https://orm.drizzle.team/docs/cockroach/rqb)** for you, so you can fetch relational nested data from the database in the most convenient and performant way, and never think about joins and data mapping.

**Drizzle always outputs exactly 1 SQL query.** Feel free to use it with serverless databases and never worry about performance or roundtrip costs!

```ts
const result = await db._query.users.findMany({
	with: {
		posts: true
	},
});
```

## Serverless?

> The best part is no part. **Drizzle has exactly 0 dependencies!**

![Drizzle is slim an Serverless ready](https://orm.drizzle.team/_astro/drizzle31kb.6Mn-oJyX_HovKG.webp)

Drizzle ORM is dialect-specific, slim, performant and serverless-ready **by design**.

We’ve spent a lot of time to make sure you have best-in-class SQL dialect support, including Postgres, MySQL, and others.

Drizzle operates natively through industry-standard database drivers. We support all major **[PostgreSQL](https://orm.drizzle.team/docs/get-started-postgresql)**, **[MySQL](https://orm.drizzle.team/docs/mysql/get-started-mysql)**, **[SQLite](https://orm.drizzle.team/docs/sqlite/get-started-sqlite)**, **[SingleStore](https://orm.drizzle.team/docs/singlestore/get-started-singlestore)**, **[MSSQL](https://orm.drizzle.team/docs/mssql/get-started-mssql)** or **[CockroachDB](https://orm.drizzle.team/docs/cockroach/get-started-cockroach)** drivers out there, and we’re adding new ones **[really fast](https://twitter.com/DrizzleORM/status/1653082492742647811?s=20)**.

## Welcome on board!

More and more companies are adopting Drizzle in production, experiencing immense benefits in both DX and performance.

**We’re always there to help, so don’t hesitate to reach out. We’ll gladly assist you in your Drizzle journey!**

We have an outstanding **[Discord community](https://driz.link/discord)** and welcome all builders to our **[Twitter](https://twitter.com/drizzleorm)**.

Now go build something awesome with Drizzle and your **[PostgreSQL](https://orm.drizzle.team/docs/get-started-postgresql)**, **[MySQL](https://orm.drizzle.team/docs/mysql/get-started-mysql)**, **[SQLite](https://orm.drizzle.team/docs/sqlite/get-started-sqlite)**, **[MSSQL](https://orm.drizzle.team/docs/mssql/get-started-mssql)** or **[CockroachDB](https://orm.drizzle.team/docs/cockroach/get-started-cockroach)** database. 🚀

### Video Showcase

[1:37:39](https://driz.link/yt/vyU5mJGCJMw)

[![Full Drizzle Course for Beginners](https://orm.drizzle.team/_astro/maxresdefault_Flrg8.webp)](https://driz.link/yt/vyU5mJGCJMw)

[Full Drizzle Course for Beginners](https://driz.link/yt/vyU5mJGCJMw)

[Code Genix](https://driz.link/yt/vyU5mJGCJMw)

[56:09](https://driz.link/yt/7-NZ0MlPpJA)

[![Learn Drizzle In 60 Minutes](https://orm.drizzle.team/_astro/maxresdefault_ZXaANh.webp)](https://driz.link/yt/7-NZ0MlPpJA)

[Learn Drizzle In 60 Minutes](https://driz.link/yt/7-NZ0MlPpJA)

[Web Dev Simplified](https://driz.link/yt/7-NZ0MlPpJA)

[2:55](https://driz.link/yt/i_mAHOhpBSA)

[![Drizzle ORM in 100 Seconds](https://orm.drizzle.team/_astro/maxresdefault_1IAjQi.webp)](https://driz.link/yt/i_mAHOhpBSA)

[Drizzle ORM in 100 Seconds](https://driz.link/yt/i_mAHOhpBSA)

[Fireship](https://driz.link/yt/i_mAHOhpBSA)

[14:00](https://driz.link/yt/hIYNOiZXQ7Y)

[![Learn Drizzle ORM in 13 mins (crash course)](https://orm.drizzle.team/_astro/maxresdefault_Z1LhvCW.webp)](https://driz.link/yt/hIYNOiZXQ7Y)

[Learn Drizzle ORM in 13 mins (crash course)](https://driz.link/yt/hIYNOiZXQ7Y)

[Neon](https://driz.link/yt/hIYNOiZXQ7Y)

[38:08](https://driz.link/yt/4ZhtoOFKFP8)

[![Easiest Database Setup in Next.js\&nbsp;14 with Turso\&nbsp;&\&nbsp;Drizzle](https://orm.drizzle.team/_astro/maxresdefault_1ch89j.webp)](https://driz.link/yt/4ZhtoOFKFP8)

[Easiest Database Setup in Next.js 14 with Turso & Drizzle](https://driz.link/yt/4ZhtoOFKFP8)

[Sam Meech-Ward](https://driz.link/yt/4ZhtoOFKFP8)

[5:46:28](https://driz.link/yt/NfVELsEZFsA)

[![Next.js Project with Vercel, Neon, Drizzle, TailwindCSS, FlowBite and more!](https://orm.drizzle.team/_astro/maxresdefault_ZzpHwV.webp)](https://driz.link/yt/NfVELsEZFsA)

[Next.js Project with Vercel, Neon, Drizzle, TailwindCSS, FlowBite and more!](https://driz.link/yt/NfVELsEZFsA)

[CodingEntrepreneurs](https://driz.link/yt/NfVELsEZFsA)

[5:46](https://driz.link/yt/_SLxGYzv6jo)

[![I Have A New Favorite Database\&nbsp;Tool](https://orm.drizzle.team/_astro/maxresdefault_1Ph37J.webp)](https://driz.link/yt/_SLxGYzv6jo)

[I Have A New Favorite Database Tool](https://driz.link/yt/_SLxGYzv6jo)

[Theo - t3.gg](https://driz.link/yt/_SLxGYzv6jo)

[33:52](https://driz.link/yt/Qo-RXkSwOtc)

[![Drizzle ORM First impressions - migrations, relations, queries!](https://orm.drizzle.team/_astro/maxresdefault_ZnYJjg.webp)](https://driz.link/yt/Qo-RXkSwOtc)

[Drizzle ORM First impressions - migrations, relations, queries!](https://driz.link/yt/Qo-RXkSwOtc)

[Marius Espejo](https://driz.link/yt/Qo-RXkSwOtc)

[9:00](https://driz.link/yt/yXNEqyvA0OY)

[![I want to learn Drizzle ORM, so I'm starting another next14 project](https://orm.drizzle.team/_astro/maxresdefault_Z8E2G8.webp)](https://driz.link/yt/yXNEqyvA0OY)

[I want to learn Drizzle ORM, so I'm starting another next14 project](https://driz.link/yt/yXNEqyvA0OY)

[Web Dev Cody](https://driz.link/yt/yXNEqyvA0OY)

[5:18](https://driz.link/yt/h7vVhR-dFYo)

[![Picking an ORM is Getting Harder...](https://orm.drizzle.team/_astro/maxresdefault_1pBipj.webp)](https://driz.link/yt/h7vVhR-dFYo)

[Picking an ORM is Getting Harder...](https://driz.link/yt/h7vVhR-dFYo)

[Ben Davis](https://driz.link/yt/h7vVhR-dFYo)

[8:49](https://driz.link/yt/8met6WTk0mQ)

[![This New Database Tool is a Game-Changer](https://orm.drizzle.team/_astro/maxresdefault_16GSus.webp)](https://driz.link/yt/8met6WTk0mQ)

[This New Database Tool is a Game-Changer](https://driz.link/yt/8met6WTk0mQ)

[Josh tried coding](https://driz.link/yt/8met6WTk0mQ)

[4:23](https://driz.link/yt/woWW1T9DXEY)

[![My Favorite Database Tool Just Got EVEN Better](https://orm.drizzle.team/_astro/maxresdefault_1g3COj.webp)](https://driz.link/yt/woWW1T9DXEY)

[My Favorite Database Tool Just Got EVEN Better](https://driz.link/yt/woWW1T9DXEY)

[Josh tried coding](https://driz.link/yt/woWW1T9DXEY)

[11:41:46](https://driz.link/yt/A3l6YYkXzzg)

[![SaaS Notion Clone with Realtime cursors, Nextjs 13, Stripe, Drizzle ORM, Tailwind, Supabase, Sockets](https://orm.drizzle.team/_astro/maxresdefault_Z1CWWBF.webp)](https://driz.link/yt/A3l6YYkXzzg)

[SaaS Notion Clone with Realtime cursors, Nextjs 13, Stripe, Drizzle ORM, Tailwind, Supabase, Sockets](https://driz.link/yt/A3l6YYkXzzg)

[Web Prodigies](https://driz.link/yt/A3l6YYkXzzg)

[12:18](https://driz.link/yt/EQfaw5bDE1s)

[![SvelteKit + Drizzle Code Breakdown](https://orm.drizzle.team/_astro/maxresdefault_Z2kX63V.webp)](https://driz.link/yt/EQfaw5bDE1s)

[SvelteKit + Drizzle Code Breakdown](https://driz.link/yt/EQfaw5bDE1s)

[Ben Davis](https://driz.link/yt/EQfaw5bDE1s)

[2:01:29](https://driz.link/yt/b6VhN_HHDiQ)

[![Build a Multi-Tenanted, Role-Based Access Control System](https://orm.drizzle.team/_astro/maxresdefault_ZCuDLy.webp)](https://driz.link/yt/b6VhN_HHDiQ)

[Build a Multi-Tenanted, Role-Based Access Control System](https://driz.link/yt/b6VhN_HHDiQ)

[TomDoesTech](https://driz.link/yt/b6VhN_HHDiQ)

[1:07:41](https://driz.link/yt/VQFjyEa8vGE)

[![Learning Drizzle ORM and working on a next14 project](https://orm.drizzle.team/_astro/maxresdefault_1Cz7X3.webp)](https://driz.link/yt/VQFjyEa8vGE)

[Learning Drizzle ORM and working on a next14 project](https://driz.link/yt/VQFjyEa8vGE)

[Web Dev Cody](https://driz.link/yt/VQFjyEa8vGE)

[6:01](https://driz.link/yt/5G0upg4sxgE)

[![This Trick Makes My Favorite Database Tool Even Better](https://orm.drizzle.team/_astro/maxresdefault_2wOvIR.webp)](https://driz.link/yt/5G0upg4sxgE)

[This Trick Makes My Favorite Database Tool Even Better](https://driz.link/yt/5G0upg4sxgE)

[Josh tried coding](https://driz.link/yt/5G0upg4sxgE)

[26:29](https://driz.link/yt/-JnEuvPmt-Q)

[![Effortless Auth in Next.js 14: Use Auth.js & Drizzle ORM for Secure Login](https://orm.drizzle.team/_astro/maxresdefault_24MpkI.webp)](https://driz.link/yt/-JnEuvPmt-Q)

[Effortless Auth in Next.js 14: Use Auth.js & Drizzle ORM for Secure Login](https://driz.link/yt/-JnEuvPmt-Q)

[Sam Meech-Ward](https://driz.link/yt/-JnEuvPmt-Q)
