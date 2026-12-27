# cloudflare-workers — d1 database prepare bind batch exec

- Category: Cloudflare_Edge_R2
- Library ID: /cloudflare/workers-sdk
- Source: Context7 MCP

### D1 prepared statements and batch in local Vitest testing

Source: https://github.com/cloudflare/workers-sdk/blob/main/fixtures/get-platform-proxy/tests/get-platform-proxy.env.test.ts

A Vitest test using a local D1 binding obtained via `getPlatformProxy`: `exec` creates the table, then `prepare(...).bind(...)` prepared statements are passed to `batch([...])` for bulk inserts, and `prepare(...).all()` reads the rows back — demonstrating prepared statements, batch and local (Vitest) testing together.

```typescript
	it("correctly obtains functioning D1 bindings", async ({ expect }) => {
		const { env, dispose } = await getPlatformProxy<Env>({
			configPath: wranglerConfigFilePath,
		});
		try {
			const { MY_D1 } = env;
			await MY_D1.exec(
				`CREATE TABLE IF NOT EXISTS users ( id integer PRIMARY KEY AUTOINCREMENT, name text NOT NULL )`
			);
			const stmt = MY_D1.prepare("insert into users (name) values (?1)");
			await MY_D1.batch([
				stmt.bind("userA"),
				stmt.bind("userB"),
				stmt.bind("userC"),
			]);
			const { results } = await MY_D1.prepare(
				"SELECT name FROM users LIMIT 5"
			).all();
			expect(results).toEqual([
				{ name: "userA" },
				{ name: "userB" },
				{ name: "userC" },
			]);
		} finally {
			await dispose();
		}
	});
```

--------------------------------

### D1 batch: prepared statements, bind, and mid-batch rollback

Source: https://github.com/cloudflare/workers-sdk/blob/main/packages/miniflare/test/plugins/d1/suite.ts

Test demonstrating the user-facing D1 API behind the query: `db.prepare()` builds a prepared statement, `.bind()` supplies positional parameters, and `db.batch()` runs them atomically. It explicitly verifies that when a statement fails mid-batch ("Check error mid-batch rolls-back entire batch"), the whole batch rolls back — the inserted rows (purple/blurple/cyan) are not persisted, which is the same rollback mechanism that applies when a statement fails, e.g. on a CHECK constraint violation.

```typescript
test("D1Database: batch", async ({ expect }) => {
	const { db, tableColours } = ctx;

	const insert = db.prepare(
		`INSERT INTO ${tableColours} (id, name, rgb) VALUES (?, ?, ?)`
	);
	const batchResults = await db.batch<Pick<ColourRow, "name">>([
		insert.bind(4, "yellow", 0xffff00),
		db.prepare(`SELECT name FROM ${tableColours}`),
	]);
	expect(batchResults.length).toBe(2);
	expect(batchResults[0].success).toBe(true);
	expect(batchResults[0].results).toEqual([]);
	expect(batchResults[1].success).toBe(true);
	const expectedResults = [
		{ name: "red" },
		{ name: "green" },
		{ name: "blue" },
		{ name: "yellow" },
	];
	expect(batchResults[1].results).toEqual(expectedResults);

	// Check error mid-batch rolls-back entire batch
	const badInsert = db.prepare(
		`PUT IN ${tableColours} (id, name, rgb) VALUES (?, ?, ?)`
	);
	await expect(
		throwCause(
			db.batch([
				insert.bind(5, "purple", 0xff00ff),
				badInsert.bind(6, "blurple", 0x5865f2),
				insert.bind(7, "cyan", 0x00ffff),
			])
		)
	).rejects.toThrow(/syntax error/);
	const result = await db
		.prepare(`SELECT name FROM ${tableColours}`)
		.all<Pick<ColourRow, "name">>();
	expect(result.results).toEqual(expectedResults);
});
```

--------------------------------

### D1 statements: prepare with all, bind, and first

Source: https://github.com/cloudflare/workers-sdk/blob/main/fixtures/vitest-plugin-examples/d1/src/utils.ts

D1 database query helpers showing the full statement pipeline: database.prepare(...).all<QueryResult>() to fetch all rows from a JOIN, and database.prepare(...).bind(slug).first<QueryResult>() to fetch a single row with a bound parameter. Directly answers the D1 prepare/bind/first/all-results pattern.

```typescript
export async function listPosts(env: Env): Promise<Post[]> {
	const database = env.DATABASE;
	if (!database) {
		throw new Error("DATABASE binding is required");
	}

	const results = await database
		.prepare(
			`
		SELECT slug, body, username, name, email
		FROM posts
		INNER JOIN users ON posts.author = users.username
		`
		)
		.all<QueryResult>();
	return results.results.map(queryResultToPost);
}

export async function readPost(env: Env, slug: string): Promise<Post | null> {
	const database = env.DATABASE;
	if (!database) {
		throw new Error("DATABASE binding is required");
	}

	const result = await database
		.prepare(
			`
		SELECT slug, body, username, name, email
		FROM posts
		INNER JOIN users ON posts.author = users.username
		WHERE slug = ?1
		`
		)
		.bind(slug)
		.first<QueryResult>();
	return result === null ? null : queryResultToPost(result);
}
```

--------------------------------

### D1 runs all batch queries in one atomic storage transaction

Source: https://github.com/cloudflare/workers-sdk/blob/main/packages/miniflare/src/workers/d1/database.worker.ts

Miniflare's local D1 implementation executes every statement in a batch inside a single SQLite storage transaction (`this.state.storage.transaction(...)`). If any query throws (e.g. a CHECK constraint violation, syntax error, or session bookmark failure), the D1Error escapes the transaction and SQLite rolls back every query in the batch, so batches commit atomically or not at all. The doc comment states this directly: "Runs all queries in one storage transaction."

```typescript
	/**
	 * Runs all queries in one storage transaction.
	 *
	 * @param queries The queries to run in order.
	 * @param format The format for the result rows.
	 * @param includeCommitToken Whether to get the current session bookmark.
	 * @returns The query results, and the session bookmark if requested.
	 */
	async #txn(
		queries: D1Query[],
		format: D1ResultsFormat,
		includeCommitToken: boolean
	): Promise<{ results: D1SuccessResponse[]; commitToken?: string }> {
		// SQLite rejects statements that are just comments, so filter them out.
		// Match remote D1, which also filters `--` comments at offset 0.
		queries = queries.filter(
			(query) => query.sql.replace(/^\s*--.*/gm, "").trim().length > 0
		);
		if (queries.length === 0) {
			const error = new Error("No SQL statements detected.");
			throw new D1Error(error);
		}

		try {
			// Roll back the queries if bookmark retrieval fails, so a catchable
			// D1_ERROR never reports these writes as failed after committing them.
			return await this.state.storage.transaction(async () => {
				const results = queries.map(this.#query.bind(this, format));
				// In local development, workerd stores a new bookmark each time one is
				// requested. Only sessions use bookmarks, so other requests skip this
				// write and read-only queries commit nothing, as in production D1.
				if (!includeCommitToken) {
					return { results };
				}
				let commitToken: string;
				try {
					commitToken = await this.state.storage.getCurrentBookmark();
				} catch (e) {
					const message = e instanceof Error ? e.message : String(e);
					throw new Error(`Failed to get session commit token: ${message}`, {
						cause: e,
					});
				}
				return { results, commitToken };
			});
		} catch (e) {
			throw new D1Error(e);
		}
	}
```

--------------------------------

### D1 supports SQLite's RETURNING clause

Source: https://github.com/cloudflare/workers-sdk/blob/main/packages/miniflare/test/plugins/d1/suite.ts

Test showing an `INSERT ... RETURNING *` prepared statement returns the inserted row (`results: [{ id: 4, name: "yellow", rgb: 16776960 }]`) alongside `changes: 1` and `last_row_id: 4`, confirming that D1's SQLite engine supports the RETURNING clause on write statements.

```typescript
	// Check with read/write statement
	result = await db
		.prepare(
			`INSERT INTO ${tableColours} (id, name, rgb) VALUES (?, ?, ?) RETURNING *`
		)
		.bind(4, "yellow", 0xffff00)
		.run();
	expect(result.meta.duration >= 0).toBe(true);
	expect(result).toEqual({
		results: [{ id: 4, name: "yellow", rgb: 16776960 }],
		success: true,
		meta: {
			changed_db: true,
			changes: 1,
			// Don't know duration, so just match on returned value asserted > 0
			duration: result.meta.duration,
			last_row_id: 4,
			served_by: "miniflare.db",
			served_by_primary: true,
			total_attempts: 1,
			timings: { sql_duration_ms: result.meta.duration },
			size_after: result.meta.size_after,
			rows_read: 2,
			rows_written: 1,
		},
	});
```
