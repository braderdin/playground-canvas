# duckdb — attach sqlite read_csv_auto export parquet sql

- Category: Excel_CSV_Data_Pipelines
- Library ID: /duckdb/duckdb-web
- Source: Context7 MCP

### Attach SQLite database with ATTACH and query sakila.film

Source: https://github.com/duckdb/duckdb-web/blob/main/_posts/2024-01-26-multi-database-support-in-duckdb.md

Use the ATTACH statement with TYPE sqlite to attach a SQLite database file. After attaching, query it like a DuckDB database.

```sql
ATTACH 'sakila.db' AS sakila (TYPE sqlite);
SELECT title, release_year, length FROM sakila.film LIMIT 5;
```

```text
┌──────────────────┬──────────────┬────────┐
│      title       │ release_year │ length │
│     varchar      │   varchar    │ int64  │
├──────────────────┼──────────────┼────────┤
│ ACADEMY DINOSAUR │ 2006         │     86 │
│ ACE GOLDFINGER   │ 2006         │     48 │
│ ADAPTATION HOLES │ 2006         │     50 │
│ AFFAIR PREJUDICE │ 2006         │    117 │
│ AFRICAN EGG      │ 2006         │    130 │
└──────────────────┴──────────────┴────────┘
```

--------------------------------

### Load a remote CSV into DuckDB with read_csv_auto

Source: https://github.com/duckdb/duckdb-web/blob/main/_posts/2023-04-21-swift.md

Use this SQL command after downloading the CSV locally. DuckDB's read_csv_auto automatically infers the table schema, making the data immediately available for analysis.

```sql
CREATE TABLE exoplanets AS
    SELECT * FROM read_csv_auto('downloaded_exoplanets.csv');
```

--------------------------------

### Export database to Parquet format

Source: https://github.com/duckdb/duckdb-web/blob/main/_posts/2024-11-29-duckdb-tricks-part-3.md

Exports the entire database to a directory named 'railway' in Parquet format. This creates a single Parquet file for each table.

```sql
EXPORT DATABASE 'railway' (FORMAT parquet);
```

--------------------------------

### Use FROM inside COPY to export Parquet

Source: https://github.com/duckdb/duckdb-web/blob/main/_posts/2023-08-23-even-friendlier-sql.md

The FROM clause can be used directly inside COPY to export a table to Parquet without a SELECT statement.

```sql
COPY (FROM trek_facts) TO 'phaser_filled_facts.parquet';
```

--------------------------------

### Attach SQLite, Postgres, and MySQL Databases in DuckDB

Source: https://github.com/duckdb/duckdb-web/blob/main/_posts/2024-01-26-multi-database-support-in-duckdb.md

Attach a SQLite, Postgres, and MySQL database simultaneously using the ATTACH statement with connection strings. This enables querying and moving data across all three attached databases.

```sql
ATTACH 'sqlite:sakila.db' AS sqlite;
ATTACH 'postgres:dbname=postgresscanner' AS postgres;
ATTACH 'mysql:user=root database=mysqlscanner' AS mysql;
```
