# sqlite-utils — Database table insert_all upsert enable_fts query

- Category: SQLite_Database
- Library ID: /simonw/sqlite-utils
- Source: Context7 MCP

### enable_fts(columns, fts_version='FTS5', tokenize=None, create_triggers=False, replace=False)

Source: https://github.com/simonw/sqlite-utils/blob/main/docs/python-api.rst

Enables full-text search on a table for the specified columns. Optionally configures FTS version, tokenizer, triggers, and replacement behavior.

```APIDOC
## enable_fts(columns, fts_version='FTS5', tokenize=None, create_triggers=False, replace=False)

### Description
Enables full-text search on a table for the specified columns. Optionally configures FTS version, tokenizer, triggers, and replacement behavior.

### Parameters
- **columns** (array of strings) - Required - Columns to include in the full-text index.
- **fts_version** (string) - Optional - FTS version to use, defaults to 'FTS5'. Use 'FTS4' for FTS4.
- **tokenize** (string) - Optional - Tokenizer to use, e.g. 'porter' for Porter stemming.
- **create_triggers** (bool) - Optional - If True, creates database triggers to automatically update the full-text index.
- **replace** (bool) - Optional - If True, replaces an existing FTS table with new settings.

### Example
```python
db.table("dogs").enable_fts(["name", "twitter"])
```
```

--------------------------------

### db.table("dogs").upsert_all()

Source: https://github.com/simonw/sqlite-utils/blob/main/docs/python-api.rst

Upserts multiple records into a table, behaving like insert_all() but performing upserts instead. Each record must include a value for each primary key column.

```APIDOC
## [METHOD] upsert_all

### Description
Upserts multiple records into a table, behaving like insert_all() but performing upserts instead.

### Method
upsert_all

### Endpoint
Table.upsert_all(records, pk=None, column_order=None)

### Parameters
#### Request Body
- **records** (list of dict) - Required - The records to upsert, each must include a value for each primary key column.
- **pk** (str or list) - Optional - The primary key column(s) to match on. Required if the table may not exist.
- **column_order** (tuple) - Optional - The order of columns to use when creating the table. Required if the table may not exist.

### Response
#### Success Response
No explicit response documented.
```

--------------------------------

### Enable FTS with automatic triggers using create_triggers=True

Source: https://github.com/simonw/sqlite-utils/blob/main/docs/python-api.rst

Set create_triggers=True to automatically update the full-text index via database triggers, avoiding manual populate_fts() calls.

```python
db.table("dogs").enable_fts(["name", "twitter"], create_triggers=True)
```

--------------------------------

### table.insert_all()

Source: https://github.com/simonw/sqlite-utils/blob/main/docs/python-api.rst

Efficiently inserts multiple records into a table. Automatically detects column types from the first batch of 100 items. Supports iterators, generators, and various options like ignore, truncate, and analyze.

```APIDOC
## table.insert_all()

### Description
Efficiently inserts multiple records into a table. Automatically detects column types from the first batch of 100 items. Supports iterators, generators, and various options like ignore, truncate, and analyze.

### Method
Python method

### Endpoint
`table.insert_all(records, pk=None, column_order=None, alter=False, batch_size=100, ignore=False, truncate=False, analyze=False)`

### Parameters
- **records** (iterable) - Required - An iterable of dictionaries, lists, or tuples. If lists/tuples, the first item must be column names.
- **pk** (string) - Optional - Primary key column name.
- **column_order** (tuple) - Optional - Order of columns in the table.
- **alter** (boolean) - Optional - If True, adds new columns for additional fields in later batches; otherwise raises sqlite3.OperationalError.
- **batch_size** (integer) - Optional - Number of rows to commit per batch. Default is 100.
- **ignore** (boolean) - Optional - If True, skips inserting records with existing primary keys.
- **truncate** (boolean) - Optional - If True, deletes all existing rows before inserting.
- **analyze** (boolean) - Optional - If True, runs ANALYZE after inserting.

### Response
No return value. Raises sqlite3.OperationalError if alter=False and new columns appear in later batches.

### Request Example
```python
db.table("dogs").insert_all([{
    "id": 1,
    "name": "Cleo",
    "twitter": "cleopaws",
    "age": 3,
    "is_good_dog": True,
}, {
    "id": 2,
    "name": "Marnie",
    "twitter": "MarnieTheDog",
    "age": 16,
    "is_good_dog": True,
}], pk="id", column_order=("id", "twitter", "name"))
```

### Request Example (with batch_size)
```python
db.table("big_table").insert_all(({
    "id": 1,
    "name": "Name {}".format(i),
} for i in range(10000)), batch_size=1000)
```
```

--------------------------------

### Enable full-text search with sqlite-utils enable-fts

Source: https://github.com/simonw/sqlite-utils/blob/main/docs/cli.rst

Enables SQLite full-text search on a table and columns using FTS5 by default. Use --fts4 to use FTS4 instead.

```bash
sqlite-utils enable-fts mydb.db documents title summary
```
