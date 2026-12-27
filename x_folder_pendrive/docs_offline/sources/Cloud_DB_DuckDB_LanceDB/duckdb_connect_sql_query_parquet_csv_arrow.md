# duckdb — connect sql query parquet csv arrow

- Category: Cloud_DB_DuckDB_LanceDB
- Library ID: /duckdb/duckdb-web
- Source: Context7 MCP

### Query CSV and Parquet files directly with FROM

Source: https://github.com/duckdb/duckdb-web/blob/main/_posts/2024-12-05-csv-files-dethroning-parquet-or-not.md

Use these statements to query CSV or Parquet files directly when DuckDB auto-detects all options. Both formats can be queried without manual configuration in simple cases.

```sql
FROM 'path/to/file.csv';
FROM 'path/to/file.parquet';
```

--------------------------------

### Import Data into DuckDB-Wasm from Arrow, CSV, JSON, Parquet, and SQL

Source: https://github.com/duckdb/duckdb-web/blob/main/_posts/2021-10-29-duckdb-wasm.md

Shows various methods to load data into DuckDB-Wasm: from Arrow tables, vectors, and IPC streams; from CSV and JSON files with typed options; from Parquet files via file handles or URLs; and via SQL queries with direct URLs or INSERT statements. Use these examples to choose the appropriate import method for your data source.

```typescript
// Data can be inserted from an existing arrow.Table
await c.insertArrowTable(existingTable, { name: "arrow_table" });
// ..., from Arrow vectors
await c.insertArrowVectors({
    col1: arrow.Int32Vector.from([1, 2]),
    col2: arrow.Utf8Vector.from(["foo", "bar"]),
}, {
    name: "arrow_vectors"
});
// ..., from a raw Arrow IPC stream
const c = await db.connect();
const streamResponse = await fetch(`someapi`);
const streamReader = streamResponse.body.getReader();
const streamInserts = [];
while (true) {
    const { value, done } = await streamReader.read();
    if (done) break;
    streamInserts.push(c.insertArrowFromIPCStream(value, { name: "streamed" }));
}
await Promise.all(streamInserts);

// ..., from CSV files
// (interchangeable: registerFile{Text,Buffer,URL,Handle})
await db.registerFileText(`data.csv`, "1|foo\n2|bar\n");
// ... with typed insert options
await db.importCSVFromPath('data.csv', {
    schema: 'main',
    name: 'foo',
    detect: false,
    header: false,
    delimiter: '|',
    columns: {
        col1: new arrow.Int32(),
        col2: new arrow.Utf8(),
    }
});

// ..., from JSON documents in row-major format
await db.registerFileText("rows.json", `[
    { "col1": 1, "col2": "foo" },
    { "col1": 2, "col2": "bar" },
]`);
// ... or column-major format
await db.registerFileText("columns.json", `{
    "col1": [1, 2],
    "col2": ["foo", "bar"]
}`);
// ... with typed insert options
await db.importJSONFromPath('rows.json', { name: 'rows' });
await db.importJSONFromPath('columns.json', { name: 'columns' });

// ..., from Parquet files
const pickedFile: File = letUserPickFile();
await db.registerFileHandle("local.parquet", pickedFile);
await db.registerFileURL("remote.parquet", "https://origin/remote.parquet");

// ..., by specifying URLs in the SQL text
await c.query(`
    CREATE TABLE direct AS
        SELECT * FROM 'https://origin/remote.parquet'
`);
// ..., or by executing raw insert statements
await c.query(`INSERT INTO existing_table
    VALUES (1, "foo"), (2, "bar")`);
```

--------------------------------

### Query Arrow Table via Replacement Scans in Python

Source: https://github.com/duckdb/duckdb-web/blob/main/_posts/2021-12-03-duck-arrow.md

Use replacement scans to query an Arrow table directly with SQL and fetch results as an Arrow table.

```python
# Reads Parquet File to an Arrow Table
arrow_table = pq.read_table('integers.parquet')

# Gets Database Connection
con = duckdb.connect()

# we can run a SQL query on this and print the result
print(con.execute('SELECT sum(data) FROM arrow_table WHERE data > 50').fetchone())

# Transforms Query Result from DuckDB to Arrow Table
# We can directly read the arrow object through DuckDB's replacement scans.
con.execute("SELECT * FROM arrow_table").fetch_arrow_table()
```

--------------------------------

### Stream Arrow query results with DuckDB fetch_record_batch

Source: https://github.com/duckdb/duckdb-web/blob/main/_posts/2021-12-03-duck-arrow.md

Use DuckDB to query a partitioned Parquet dataset and stream results as Arrow record batches. The query filters on total_amount and year, and fetch_record_batch() returns a reader that yields chunks. Iterate until an empty batch is returned.

```python
# DuckDB
# Open dataset using year, month folder partition
nyc = ds.dataset('nyc-taxi/', partitioning=["year", "month"])

# Get database connection
con = duckdb.connect()

# Run query that selects part of the data
query = con.execute("SELECT total_amount, passenger_count, year FROM nyc where total_amount > 100 and year > 2014")

# Create Record Batch Reader from Query Result.
# "fetch_record_batch()" also accepts an extra parameter related to the desired produced chunk size.
record_batch_reader = query.fetch_record_batch()

# Retrieve all batch chunks
chunk = record_batch_reader.read_next_batch()
while len(chunk) > 0:
    chunk = record_batch_reader.read_next_batch()
```

--------------------------------

### Run SQL Query on Parquet File with DuckDB Python

Source: https://github.com/duckdb/duckdb-web/blob/main/_posts/2021-06-25-querying-parquet.md

Execute a SQL query directly on a Parquet file using DuckDB's Python API. The query counts rows with pickup_at between April 15 and 20, 2019.

```python
import duckdb

print(duckdb.query('''
   SELECT count(*)
   FROM 'taxi_2019_04.parquet'
   WHERE pickup_at BETWEEN '2019-04-15' AND '2019-04-20'
   ''').fetchall())
```
