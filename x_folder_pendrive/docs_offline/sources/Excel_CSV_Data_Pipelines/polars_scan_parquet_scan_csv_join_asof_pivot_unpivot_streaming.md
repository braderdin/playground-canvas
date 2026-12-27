# polars — scan_parquet scan_csv join_asof pivot unpivot streaming

- Category: Excel_CSV_Data_Pipelines
- Library ID: /pola-rs/polars
- Source: Context7 MCP

### UNPIVOT

Source: https://github.com/pola-rs/polars/blob/main/py-polars/docs/source/reference/sql/clauses.rst

The UNPIVOT clause turns columns into rows. It gives, for each row and listed column, a row with the other columns, the column’s name (or its alias) in `<name>`, and its value in `<value>`. Rows whose value is null are left out, unless `UNPIVOT INCLUDE NULLS` is used.

```APIDOC
## UNPIVOT

### Description
Turns columns into rows. `<table> UNPIVOT (<value> FOR <name> IN (<columns>))` gives, for each row and listed column, a row with the other columns, the column’s name (or its alias) in `<name>`, and its value in `<value>`. Rows whose value is null are left out, unless `UNPIVOT INCLUDE NULLS` is used.

### Syntax
`<table> UNPIVOT (<value> FOR <name> IN (<columns>))`

### Parameters
- **value** (column name) - Required - The name of the column to hold the values.
- **name** (column name) - Required - The name of the column to hold the original column names.
- **columns** (list) - Required - The columns to unpivot.

### Example
```python
wide = pl.DataFrame(
  {
    "region": ["north", "south"],
    "q1": [10, 30],
    "q2": [20, None],
  }
)
pl.sql("""
  SELECT * FROM wide
  UNPIVOT (amount FOR quarter IN (q1, q2))
  ORDER BY region, quarter
""").collect()
# shape: (3, 3)
# ┌────────┬─────────┬────────┐
# │ region ┆ quarter ┆ amount │
# │ ---    ┆ ---     ┆ ---    │
# │ str    ┆ str     ┆ i64    │
# ╞════════╪═════════╪════════╡
# │ north  ┆ q1      ┆ 10     │
# │ north  ┆ q2      ┆ 20     │
# │ south  ┆ q1      ┆ 30     │
# └────────┴─────────┴────────┘
```
```

--------------------------------

### PIVOT

Source: https://github.com/pola-rs/polars/blob/main/py-polars/docs/source/reference/sql/clauses.rst

The PIVOT clause turns the values of a column into columns. It groups rows by the columns not read by PIVOT and creates a column for each specified value, applying the aggregate over rows where the pivot column matches that value. A NULL value matches NULL.

```APIDOC
## PIVOT

### Description
Turns the values of a column into columns. `<table> PIVOT (<aggregates> FOR <column> IN (<values>))` groups the rows by the columns of the table that the `PIVOT` doesn’t read, and gives a column per value with the aggregate over the rows of the group whose `<column>` has that value (a `NULL` value matches `NULL`).

A column is named by its value, or by the value’s alias. With an aliased aggregate, or more than one aggregate, it is named `<value>_<aggregate alias>` (or `<value>_<aggregate>` for an aggregate without an alias). The values must be given as a list.

### Syntax
`<table> PIVOT (<aggregates> FOR <column> IN (<values>))`

### Parameters
- **aggregates** (aggregate expression) - Required - The aggregate function(s) to apply.
- **column** (column name) - Required - The column whose values will become new columns.
- **values** (list) - Required - The list of values to pivot on.

### Example
```python
sales = pl.DataFrame(
  {
    "region": ["north", "north", "south", "south"],
    "quarter": ["q1", "q2", "q1", "q2"],
    "amount": [10, 20, 30, 40],
  }
)
pl.sql("""
  SELECT * FROM sales
  PIVOT (SUM(amount) FOR quarter IN ('q1', 'q2'))
  ORDER BY region
""").collect()
# shape: (2, 3)
# ┌────────┬─────┬─────┐
# │ region ┆ q1  ┆ q2  │
# │ ---    ┆ --- ┆ --- │
# │ str    ┆ i64 ┆ i64 │
# ╞════════╪═════╪═════╡
# │ north  ┆ 10  ┆ 20  │
# │ south  ┆ 30  ┆ 40  │
# └────────┴─────┴─────┘
```
```

--------------------------------

### scan_parquet

Source: https://github.com/pola-rs/polars/blob/main/py-polars/docs/source/reference/io.rst

Lazily read from a local or cloud-hosted parquet file (or files). This function creates a LazyFrame that scans a Parquet file when executed.

```APIDOC
## scan_parquet

### Description
Lazily read from a local or cloud-hosted parquet file (or files).

### Method
scan_parquet

### Endpoint
scan_parquet(source, *, n_rows=None, ...)

### Parameters
- **source** - Path to the Parquet file.
- **n_rows** (int, optional) - Number of rows to read.

### Response
Returns a LazyFrame.
```

--------------------------------

### scan_csv

Source: https://github.com/pola-rs/polars/blob/main/py-polars/docs/source/reference/io.rst

Lazily read from a CSV file or multiple files via glob patterns. This function returns a LazyFrame for lazy evaluation.

```APIDOC
## scan_csv

### Description
Lazily read from a CSV file or multiple files via glob patterns.

### Method
Function

### Endpoint
scan_csv(source, *, has_header=True, separator=',', ...)

### Parameters
- **source** - Required - Path or glob pattern.
- **has_header** (optional) - Whether the CSV has a header row.
- **separator** (optional) - Field separator.
- **...** - Additional parameters.
```

--------------------------------

### join_asof requires sorted inputs

Source: https://github.com/pola-rs/polars/blob/main/py-polars/src/polars/dataframe/frame.py

Directly answers "join_asof sorted inputs": the `DataFrame.join_asof` docstring states that both DataFrames must be sorted by the `on` key (within each `by` group, if specified), and its worked example sorts the right frame with `.sort("date")` before calling `population.join_asof(gdp, on="date", strategy="backward")`.

```python
        Perform an asof join.

        This is similar to a left-join except that we match on nearest key rather than
        equal keys.

        Both DataFrames must be sorted by the `on` key (within each `by` group, if
        specified).
        # ...
        >>> population = pl.DataFrame(
        ...     {
        ...         "date": [date(2016, 3, 1), date(2018, 8, 1), date(2019, 1, 1)],
        ...         "population": [82.19, 82.66, 83.12],
        ...     }
        ... ).sort("date")
        # ...
        >>> population.join_asof(gdp, on="date", strategy="backward")
```
