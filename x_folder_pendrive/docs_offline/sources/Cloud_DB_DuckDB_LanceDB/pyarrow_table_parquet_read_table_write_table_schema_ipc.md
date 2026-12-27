# pyarrow — Table parquet read_table write_table schema ipc

- Category: Cloud_DB_DuckDB_LanceDB
- Library ID: /websites/arrow_apache
- Source: Context7 MCP

### Tabular File Formats > Parquet Files

Source: https://arrow.apache.org/docs/11.0/python/api/formats.html

## Parquet Files

| `ParquetDataset`(\[path\_or\_paths, filesystem, ...\]) | Encapsulates details of reading a complete Parquet dataset possibly consisting of multiple files and partitions in subdirectories. |
| --- | --- |
| `ParquetFile`(source, \*\[, metadata, ...\]) | Reader interface for a single Parquet file. |
| `ParquetWriter`(where, schema\[, filesystem, ...\]) | Class for incrementally building a Parquet file for Arrow tables. |
| `read_table`(source, \*\[, columns, ...\]) | Read a Table from Parquet format |
| `read_metadata`(where\[, memory\_map, ...\]) | Read FileMetaData from footer of a single Parquet file. |
| `read_pandas`(source\[, columns\]) | Read a Table from Parquet format, also reading DataFrame index values if known in the file metadata |
| `read_schema`(where\[, memory\_map, ...\]) | Read effective Arrow schema from Parquet file metadata. |
| `write_metadata`(schema, where\[, ...\]) | Write metadata-only Parquet file from schema. |
| `write_table`(table, where\[, row\_group\_size, ...\]) | Write a Table to Parquet format. |
| `write_to_dataset`(table, root\_path\[, ...\]) | Wrapper around dataset.write\_dataset (when use\_legacy\_dataset=False) or parquet.write\_table (when use\_legacy\_dataset=True) for writing a Table to Parquet format by partitions. |

--------------------------------

### Reading and Writing Single Files

Source: https://arrow.apache.org/docs/12.0/python/parquet.html

We write this to Parquet format with `write_table`:

```
In [7]: import pyarrow.parquet as pq

In [8]: pq.write_table(table, 'example.parquet')
```

This creates a single Parquet file. In practice, a Parquet dataset may consist of many files in many directories. We can read a single file back with `read_table`:

```
In [9]: table2 = pq.read_table('example.parquet')

In [10]: table2.to_pandas()
Out[10]: 
   one  two  three
a -1.0  foo   True
b  NaN  bar  False
c  2.5  baz   True
```

--------------------------------

### read_table()

Source: https://arrow.apache.org/docs/12.0/python/parquet.html

Reads a Parquet file into a pyarrow.Table object. Can read a subset of columns for faster performance and supports memory mapping.

```APIDOC
## read_table()

### Description
Reads a Parquet file into a pyarrow.Table object. Can read a subset of columns for faster performance and supports memory mapping.

### Method
read_table()

### Parameters
#### Parameters
- **source** (str, pathlib.Path, or file-like object) - Required - Source of the Parquet file.
- **columns** (list of str) - Optional - Subset of columns to read.
- **memory_map** (bool) - Optional - Whether to use memory mapping. May improve performance on some systems.

### Example
```python
import pyarrow.parquet as pq
table2 = pq.read_table('example.parquet')
```
```

--------------------------------

### read_table (Parquet)

Source: https://arrow.apache.org/docs/11.0/python/api/formats.html

Read a Table from Parquet format. This function reads a Parquet file and returns a pyarrow Table.

```APIDOC
## read_table (Parquet)

### Description
Read a Table from Parquet format.

### Function Signature
`read_table(source, *[, columns, use_threads, memory_map, ...])`

### Parameters
- **source** (str or file-like) - Required - The path or file-like object to read from.
- **columns** (list, optional) - Columns to read.
- **use_threads** (bool, optional) - Whether to use multiple threads.
- **memory_map** (bool, optional) - Whether to memory-map the file.

### Returns
- **Table** - A pyarrow.Table read from the Parquet file.
```

--------------------------------

### write_table

Source: https://arrow.apache.org/docs/12.0/python/parquet.html

Writes a single table to a Parquet file. Can be used to write individual files of a partitioned dataset. Supports collecting metadata via the metadata_collector keyword.

```APIDOC
## write_table

### Description
Writes a single table to a Parquet file. Can be used to write individual files of a partitioned dataset. Supports collecting metadata via the metadata_collector keyword.

### Method
Function call

### Parameters
#### Function Parameters
- **table** - Required - The table to write.
- **where** (string) - Required - Path to write the Parquet file.
- **metadata_collector** (list) - Optional - List to collect FileMetaData of the written file.

### Response
No return value.

### Request Example
```python
metadata_collector = []
pq.write_table(
    table1, root_path / "year=2017/data1.parquet",
    metadata_collector=metadata_collector
)
```
```
