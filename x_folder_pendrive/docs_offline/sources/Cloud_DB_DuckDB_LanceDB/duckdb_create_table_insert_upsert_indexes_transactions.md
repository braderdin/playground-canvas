# duckdb — create table insert upsert indexes transactions

- Category: Cloud_DB_DuckDB_LanceDB
- Library ID: /duckdb/duckdb-web
- Source: Context7 MCP

### Atomic transaction with BEGIN TRANSACTION and COMMIT in DuckDB

Source: https://github.com/duckdb/duckdb-web/blob/main/_posts/2024-09-25-changing-data-with-confidence-and-acid.md

Wrapping multiple inserts in a transaction ensures either all changes are persisted or none. The BEGIN TRANSACTION marks the start, and COMMIT persists the changes to disk.

```sql
CREATE TABLE customer (id INTEGER, name VARCHAR);
CREATE TABLE orders (customer_id INTEGER, item VARCHAR);

BEGIN TRANSACTION;
INSERT INTO customer VALUES (42, 'DuckLabs');
INSERT INTO orders VALUES (42, 'stale bread');
COMMIT;

SELECT * FROM orders;
```

```text
┌─────────────┬─────────────┐
│ customer_id │    item     │
│    int32    │   varchar   │
├─────────────┼─────────────┤
│          42 │ stale bread │
└─────────────┴─────────────┘
```

--------------------------------

### MERGE INTO with UPDATE and INSERT and RETURNING

Source: https://github.com/duckdb/duckdb-web/blob/main/_posts/2025-09-16-announcing-duckdb-140.md

MERGE INTO performs upserts without requiring a primary key. This example matches on item_id, updates existing rows, inserts new rows, and returns a summary of actions.

```sql
CREATE TABLE Stock(item_id INTEGER, balance INTEGER);
INSERT INTO Stock VALUES (10, 2200), (20, 1900);

WITH new_stocks(item_id, volume) AS (VALUES (20, 2200), (30, 1900))
    MERGE INTO Stock
        USING new_stocks USING (item_id)
    WHEN MATCHED
        THEN UPDATE SET balance = balance + volume
    WHEN NOT MATCHED
        THEN INSERT VALUES (new_stocks.item_id, new_stocks.volume)
    RETURNING merge_action, *;
```

```text
┌──────────────┬─────────┬─────────┐
│ merge_action │ item_id │ balance │
│   varchar    │  int32  │  int32  │
├──────────────┼─────────┼─────────┤
│ UPDATE       │      20 │    4100 │
│ INSERT       │      30 │    1900 │
└──────────────┴─────────┴─────────┘
```

--------------------------------

### Upsert with INSERT OR REPLACE into movies

Source: https://github.com/duckdb/duckdb-web/blob/main/_posts/2023-02-13-announcing-duckdb-070.md

Replaces the existing row with id 1 using SQLite-compatible INSERT OR REPLACE syntax. The FROM movies; statement shows the updated table contents.

```sql
INSERT OR REPLACE INTO movies VALUES (1, 'The Phantom Menace');
FROM movies;
```

--------------------------------

### Create a vector index, insert data, and run a filtered vector search with duckir

Source: https://github.com/duckdb/duckdb-web/blob/main/community_extensions/extensions/duckir.md

Create a table with a FLOAT[1536] embedding column and a DUCKIR_VSS index using the cosine metric. Insert data from a Hugging Face parquet dataset, then run a filtered vector search using array_cosine_distance and getvariable. The index updates alongside the table.

```sql
-- Create a table with an empty vector index
CREATE TABLE movies (
  title VARCHAR,
  genres VARCHAR[],
  rating DOUBLE,
  embedding FLOAT[1536]
);
CREATE INDEX movies_idx ON movies USING DUCKIR_VSS (embedding) WITH (metric = 'cosine');

-- Insert the data directly from Hugging Face. The index updates alongside the table.
INSERT INTO movies
  SELECT title, genres, imdb.rating, plot_embedding::FLOAT[1536]
  FROM 'hf://datasets/MongoDB/embedded_movies@~parquet/default/train/0000.parquet';

-- Run a filtered vector search. The filters are evaluated first, pushing down the predicates whenever possible.
SET VARIABLE q = (SELECT embedding FROM movies WHERE title = 'The Matrix');

SELECT title, genres, rating
FROM movies
WHERE list_contains(genres, 'Comedy') AND rating > 7
ORDER BY array_cosine_distance(embedding, getvariable('q'))
LIMIT 5;
```

--------------------------------

### New SQL Features

Source: https://github.com/duckdb/duckdb-web/blob/main/_posts/2023-02-13-announcing-duckdb-070.md

**Upsert Support.** [Upsert support](https://github.com/duckdb/duckdb/pull/5866) is added with this release using the `ON CONFLICT` clause, as well as the `SQLite` compatible `INSERT OR REPLACE`/`INSERT OR IGNORE` syntax.
