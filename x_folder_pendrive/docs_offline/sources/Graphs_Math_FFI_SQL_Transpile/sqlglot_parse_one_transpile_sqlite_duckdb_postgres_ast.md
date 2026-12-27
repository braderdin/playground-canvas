# sqlglot — parse_one transpile sqlite duckdb postgres ast

- Category: Graphs_Math_FFI_SQL_Transpile
- Library ID: /tobymao/sqlglot
- Source: Context7 MCP

### parse_one(sql, read=None, dialect=None, into=None, **opts)

Source: https://github.com/tobymao/sqlglot

Parses a SQL string into a single syntax tree. Supports parsing into a specific expression type via the `into` parameter. Raises ParseError when no expression is parsed or on syntax errors depending on error level.

```APIDOC
## `parse_one(sql, read=None, dialect=None, into=None, **opts)`

### Description
Parses a SQL string into a single syntax tree. If more than one statement is parsed, a `Block` expression containing all parsed trees is returned. Supports parsing into a specific `Expr` type via the `into` parameter.

### Parameters
- **sql** (str) - Required - The SQL code string to parse.
- **read** (DialectType) - Optional - Source dialect.
- **dialect** (DialectType) - Optional - Alias for `read`.
- **into** (exp.IntoType (`Type[Expr] \| Collection[Type[Expr]]`)) - Optional - The `Expr` type to parse into (e.g. `sqlglot.exp.DataType`). When a collection is given, the parser tries each type in order.
- **\*\*opts** (ParserNoDialectArgs) - Optional - Other `Parser` options.

### Returns
`Expr` — a single syntax tree; if more than one statement is parsed, a `Block` expression containing all parsed trees.

### Throws
- `sqlglot.errors.ParseError` - `No expression was parsed from '{sql}'` — raised when parsing yields no expressions (including with `ErrorLevel.IGNORE`).
- `sqlglot.errors.ParseError` - syntax errors, when `error_level` is `IMMEDIATE` (default) or `RAISE`.
- `ValueError` - unknown dialect name.

### Request Example
```python
import sqlglot
from sqlglot.expressions import DataType

expression = sqlglot.parse_one("SELECT x FROM tbl", dialect="spark")

# Parsing into a specific type:
dtype = sqlglot.parse_one("VARCHAR(255)", into=DataType)
print(dtype.sql())  # VARCHAR(255)
```

### Error Handling Example
```python
from sqlglot import parse_one
from sqlglot.errors import ParseError

try:
    parse_one("SELECT (1 + 2")
except ParseError as e:
    print(e)            # full message with highlighted SQL
    print(e.errors)     # [{'description': ..., 'line': 1, 'col': 13, ...}]
```
```

--------------------------------

### FAQ

Source: https://github.com/tobymao/sqlglot/blob/main/README.md

**The generated SQL is not in the correct dialect!**

The target dialect must also be specified explicitly. For example, to transpile a query from Spark SQL to DuckDB, do `parse_one(sql, dialect="spark").sql(dialect="duckdb")`, or `transpile(sql, read="spark", write="duckdb")`.

--------------------------------

### `transpile`

Source: https://github.com/tobymao/sqlglot

**Examples**:

```python
import sqlglot

# Spark -> DuckDB
print(sqlglot.transpile("SELECT CAST(x AS INT)", read="spark", write="duckdb"))
# ['SELECT CAST(x AS INTEGER)']

# Prettify without changing dialect (identity=True):
print(sqlglot.transpile("SELECT a,b FROM t", pretty=True))
# ['SELECT\n  a,\n  b\nFROM t']
```

--------------------------------

### Nodes of the tree

Source: https://github.com/tobymao/sqlglot/blob/main/posts/ast_primer.md

> [!NOTE]
> SQLGlot can parse and generate SQL for many different dialects. However, there is only a single set of Expression types for all dialects. We like to say that the AST can represent the _superset_ of all dialects.
>
> Sometimes, SQLGlot will parse SQL from a dialect into Expression types you didn't expect:
>
> ```python
> ast = parse_one("SELECT NOW()", dialect="postgres")
>
> repr(ast)
> # Select(
> #   expressions=[
> #     CurrentTimestamp()])
> ```
>
> This is because SQLGlot tries to converge dialects on a standard AST. This means you can often write one piece of code that handles multiple dialects.

--------------------------------

### Parse SQL into an AST with parse_one

Source: https://github.com/tobymao/sqlglot/blob/main/posts/ast_primer.md

Parses a SELECT statement into a SQLGlot AST using parse_one. The resulting AST can be inspected with Python's repr function.

```python
from sqlglot import parse_one

ast = parse_one("SELECT a FROM (SELECT a FROM x) AS x")
```
