# polars — read_csv DataFrame LazyFrame filter group_by join write_parquet

- Category: Cloud_DB_DuckDB_LanceDB
- Library ID: /pola-rs/polars
- Source: Context7 MCP

### LazyFrame.join(other, on, how, left_on, ...)

Source: https://github.com/pola-rs/polars/blob/main/py-polars/docs/source/reference/lazyframe/modify_select.rst

Add a join operation to the Logical Plan.

```APIDOC
## LazyFrame.join(other, on, how, left_on, ...)

### Description
Add a join operation to the Logical Plan.

### Method
join

### Parameters
- **other** - Other LazyFrame to join with.
- **on** (optional) - Columns to join on.
- **how** (optional) - Type of join.
- **left_on** (optional) - Columns from left frame.

### Response
Returns a new LazyFrame with join operation.
```

--------------------------------

### LazyFrame.filter(*predicates, **constraints)

Source: https://github.com/pola-rs/polars/blob/main/py-polars/docs/source/reference/lazyframe/modify_select.rst

Filter rows in the LazyFrame based on a predicate expression.

```APIDOC
## LazyFrame.filter(*predicates, **constraints)

### Description
Filter rows in the LazyFrame based on a predicate expression.

### Method
filter

### Parameters
- **predicates** - Predicate expressions.
- **constraints** - Additional constraints.

### Response
Returns a new LazyFrame with filtered rows.
```

--------------------------------

### read_csv and group_by aggregations with a small DataFrame

Source: https://github.com/pola-rs/polars/blob/main/docs/source/src/python/user-guide/getting-started.py

From the official Python user-guide 'getting started' examples: creates a small DataFrame, writes it to CSV and reads it back with pl.read_csv, then demonstrates group_by aggregations with .agg (len/mean/max) over decade groups of the same data. Unrelated intermediate guide blocks (select/with_columns/filter) are elided with a '# ...' marker.

```python
# --8<-- [start:df]
import polars as pl
import datetime as dt

df = pl.DataFrame(
    {
        "name": ["Alice Archer", "Ben Brown", "Chloe Cooper", "Daniel Donovan"],
        "birthdate": [
            dt.date(1997, 1, 10),
            dt.date(1985, 2, 15),
            dt.date(1983, 3, 22),
            dt.date(1981, 4, 30),
        ],
        "weight": [57.9, 72.5, 53.6, 83.1],  # (kg)
        "height": [1.56, 1.77, 1.65, 1.75],  # (m)
    }
)

print(df)
# --8<-- [end:df]

# --8<-- [start:csv]
df.write_csv("docs/assets/data/output.csv")
df_csv = pl.read_csv("docs/assets/data/output.csv", try_parse_dates=True)
print(df_csv)
# --8<-- [end:csv]

# ...

# --8<-- [start:group_by]
result = df.group_by(
    (pl.col("birthdate").dt.year() // 10 * 10).alias("decade"),
    maintain_order=True,
).len()
print(result)
# --8<-- [end:group_by]

# --8<-- [start:group_by-agg]
result = df.group_by(
    (pl.col("birthdate").dt.year() // 10 * 10).alias("decade"),
    maintain_order=True,
).agg(
    pl.len().alias("sample_size"),
    pl.col("weight").mean().round(2).alias("avg_weight"),
    pl.col("height").max().alias("tallest"),
)
print(result)
# --8<-- [end:group_by-agg]
```

--------------------------------

### DataFrame.join(other, on, how, left_on, ...)

Source: https://github.com/pola-rs/polars/blob/main/py-polars/docs/source/reference/dataframe/modify_select.rst

Join in SQL-like fashion.

```APIDOC
## DataFrame.join(other, on, how, left_on, ...)

### Description
Join in SQL-like fashion.

### Method
join

### Parameters
- **other** - Other DataFrame to join with.
- **on** (optional) - Columns to join on.
- **how** (optional) - Type of join.
- **left_on** (optional) - Left columns to join on.
- **...** - Additional parameters.

### Response
- Returns a new joined DataFrame.
```

--------------------------------

### Writing and reading Parquet with a small DataFrame

Source: https://github.com/pola-rs/polars/blob/main/docs/source/src/python/user-guide/io/parquet.py

From the Python user-guide 'Parquet I/O' examples: shows reading a Parquet file into a DataFrame with pl.read_parquet, and writing a small DataFrame to a Parquet file with df.write_parquet. The '# ...' marks the docstring delimiter line elided between the two example blocks.

```python
# --8<-- [start:read]
df = pl.read_parquet("docs/assets/data/path.parquet")
# --8<-- [end:read]
# ...
# --8<-- [start:write]
df = pl.DataFrame({"foo": [1, 2, 3], "bar": [None, "bak", "baz"]})
df.write_parquet("docs/assets/data/path.parquet")
# --8<-- [end:write]
```
