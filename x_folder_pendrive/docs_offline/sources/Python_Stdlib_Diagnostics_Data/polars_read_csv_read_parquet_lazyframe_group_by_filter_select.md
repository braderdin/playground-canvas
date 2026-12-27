# polars — read_csv read_parquet lazyframe group_by filter select

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /pola-rs/polars
- Source: Context7 MCP

### LazyFrame.group_by(*by, maintain_order)

Source: https://github.com/pola-rs/polars/blob/main/py-polars/docs/source/reference/lazyframe/modify_select.rst

Start a group by operation.

```APIDOC
## LazyFrame.group_by(*by, maintain_order)

### Description
Start a group by operation.

### Method
group_by

### Parameters
- **by** - Columns to group by.
- **maintain_order** (optional) - Whether to maintain order.

### Response
Returns a GroupBy object.
```

--------------------------------

### LazyFrame.select(*exprs, **named_exprs)

Source: https://github.com/pola-rs/polars/blob/main/py-polars/docs/source/reference/lazyframe/modify_select.rst

Select columns from this LazyFrame.

```APIDOC
## LazyFrame.select(*exprs, **named_exprs)

### Description
Select columns from this LazyFrame.

### Method
select

### Parameters
- **exprs** - Expressions for selection.
- **named_exprs** - Named expressions.

### Response
Returns a new LazyFrame with selected columns.
```

--------------------------------

### Lazy query with DataFrame API: scan_parquet, filter, group_by, agg, sort, collect

Source: https://github.com/pola-rs/polars/blob/main/README.md

Use the DataFrame API to compose a lazy query that is optimized and runs in parallel. The example scans a Parquet file, filters shipped orders, groups by customer, aggregates total amount and order count, sorts descending, and collects the result.

```python
import polars as pl

df = (
    pl.scan_parquet("orders.parquet")
    .filter(pl.col("status") == "shipped")
    .group_by("customer_id")
    .agg(
        pl.col("amount").sum().alias("total"),
        pl.len().alias("n_orders"),
    )
    .sort("total", descending=True)
    .collect()
)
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

### read_parquet with column selection implemented via scan_parquet + collect

Source: https://github.com/pola-rs/polars/blob/main/py-polars/src/polars/io/parquet/functions.py

Shows how `read_parquet(..., columns=...)` defers to `scan_parquet`, applies the requested `columns` via `select` (by name or integer index), and then eagerly evaluates the lazy frame with `collect`, directly covering the read_parquet-columns / scan-parquet-and-collect parts of the query.

```python
    # For other inputs, defer to `scan_parquet`
    lf = scan_parquet(
        source,
        n_rows=n_rows,
        parallel=parallel,
        use_statistics=use_statistics,
        hive_partitioning=hive_partitioning,
        schema=schema,
        hive_schema=hive_schema,
        try_parse_hive_dates=try_parse_hive_dates,
        low_memory=low_memory,
        cache=False,
        storage_options=storage_options,
        credential_provider=credential_provider,
        glob=glob,
        include_file_paths=include_file_paths,
        missing_columns=missing_columns,
        decryption=decryption,
        _expand_paths=_expand_paths,
    )

    if columns is not None:
        if is_int_sequence(columns):
            lf = lf.select(F.nth(columns))
        else:
            lf = lf.select(columns)

    if row_index is not None:
        name, offset = row_index
        lf = lf.with_row_index(name, offset)

    return lf._collect_eager()
```
