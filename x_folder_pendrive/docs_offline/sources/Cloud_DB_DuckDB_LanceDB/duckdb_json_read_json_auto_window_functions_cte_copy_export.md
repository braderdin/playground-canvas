# duckdb — json read_json_auto window functions cte copy export

- Category: Cloud_DB_DuckDB_LanceDB
- Library ID: /duckdb/duckdb-web
- Source: Context7 MCP

### Read JSON file with read_json_auto

Source: https://github.com/duckdb/duckdb-web/blob/main/_posts/2023-02-13-announcing-duckdb-070.md

Use read_json_auto to automatically infer the schema from a JSON file. Supports new-line delimited JSON and regular JSON.

```sql
FROM 'data/json/with_list.json';
```

--------------------------------

### Write NDJSON with COPY to 'todos2.json'

Source: https://github.com/duckdb/duckdb-web/blob/main/_posts/2023-03-03-json.md

Writes the contents of 'todos.json' to 'todos2.json' in newline-delimited JSON format. DuckDB infers the JSON format from the .json suffix.

```sql
COPY (SELECT * FROM 'todos.json') to 'todos2.json';
```

--------------------------------

### Announcing DuckDB 0.7.0 > Data Ingestion/Export Improvements

Source: https://github.com/duckdb/duckdb-web/blob/main/_posts/2023-02-13-announcing-duckdb-070.md

**JSON Ingestion.** This version introduces the [`read_json` and `read_json_auto`](https://github.com/duckdb/duckdb/pull/5992) methods. These can be used to ingest JSON files into a tabular format. Similar to `read_csv`, the `read_json` method requires a schema to be specified, while the `read_json_auto` automatically infers the schema of the JSON from the file using sampling. Both [new-line delimited JSON](https://github.com/ndjson/ndjson-spec) and regular JSON are supported.

--------------------------------

### Filter window function results with a CTE and WHERE

Source: https://github.com/duckdb/duckdb-web/blob/main/_posts/2025-02-10-window-catchup.md

Use a Common Table Expression (CTE) to compute a window function and then filter its results with WHERE. This is the original approach before the QUALIFY clause was introduced.

```sql
-- Find the third fastest times in each event
WITH windowed AS (
    SELECT
        event,
        athlete,
        time,
        row_number() OVER w AS r
    FROM results
    WINDOW w AS (
        PARTITION BY event
        ORDER BY time
    )
)
SELECT event, athlete, time
FROM windowed
WHERE r = 3;
```

--------------------------------

### `QUALIFY` Clause

Source: https://github.com/duckdb/duckdb-web/blob/main/_posts/2025-02-10-window-catchup.md

When windowing was introduced, it added another layer of computation:
window functions are computed _after_ aggregates.
That is great, but then how do you filter the results of an `OVER` function?
Originally, you had to put the query in a Common Table Expression (or CTE)
which is defined by a `WITH` clause:
