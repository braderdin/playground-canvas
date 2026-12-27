# sqlparse — parse format split tokens identifiers sql python

- Category: Graphs_Math_FFI_SQL_Transpile
- Library ID: /andialbrecht/sqlparse
- Source: Context7 MCP

### Parse and inspect SQL statement tokens

Source: https://github.com/andialbrecht/sqlparse/blob/master/README.md

Parse a SQL statement and iterate over its tokens, printing token types and values. The output shows the token types and values.

```python
statement = sqlparse.parse("select id, name from users where active = 1")[0]

print(statement.get_type())
for token in statement.tokens:
    if not token.is_whitespace:
        print(f"{token.ttype or type(token).__name__!s:20} {token!s}")
```

```text
SELECT
Token.Keyword.DML    select
IdentifierList       id, name
Token.Keyword        from
Identifier           users
Where                where active = 1
```

--------------------------------

### Split SQL statements with sqlparse.split()

Source: https://github.com/andialbrecht/sqlparse/blob/master/docs/source/intro.rst

Splits a string containing one or more SQL statements into a list of single statements. The end of a statement is identified by a semicolon, but semicolons within constructs like BEGIN...END blocks are handled correctly.

```python
>>> import sqlparse
>>> sql = 'select * from foo; select * from bar;'
>>> sqlparse.split(sql)
['select * from foo;', 'select * from bar;']
```

--------------------------------

### split(sql, encoding=None, strip_semicolon=False)

Source: https://github.com/andialbrecht/sqlparse/blob/master/AGENTS.md

Splits a SQL string into individual statement strings. This is useful for separating multiple SQL statements in a single input.

```APIDOC
## split(sql, encoding=None, strip_semicolon=False)

### Description
Splits a SQL string into individual statement strings. This is useful for separating multiple SQL statements in a single input.

### Method
Function call

### Parameters
- **sql** (str) - Required - The SQL string to split.
- **encoding** (str) - Optional - The encoding of the SQL string.
- **strip_semicolon** (bool) - Optional - If True, strips trailing semicolons from each statement.

### Returns
- List of SQL statement strings.

### Example
```python
import sqlparse
statements = sqlparse.split('SELECT 1; SELECT 2;')
```
```

--------------------------------

### parse(sql, encoding=None)

Source: https://github.com/andialbrecht/sqlparse/blob/master/AGENTS.md

Parses a SQL string into a tuple of Statement objects. This is the primary entry point for parsing SQL text.

```APIDOC
## parse(sql, encoding=None)

### Description
Parses a SQL string into a tuple of `Statement` objects. This is the primary entry point for parsing SQL text.

### Method
Function call

### Parameters
- **sql** (str) - Required - The SQL string to parse.
- **encoding** (str) - Optional - The encoding of the SQL string.

### Returns
- Tuple of `Statement` objects representing the parsed SQL.

### Example
```python
import sqlparse
statements = sqlparse.parse('SELECT * FROM foo;')
```
```

--------------------------------

### Introduction > Getting Started

Source: https://github.com/andialbrecht/sqlparse/blob/master/docs/source/intro.rst

When using the `parse()` function a tuple of
`Statement` instances is returned:

```python
>>> sql = 'select * from "someschema"."mytable" where id = 1'
>>> parsed = sqlparse.parse(sql)
>>> parsed
(<Statement 'select...' at 0x9ad08ec>,)
```

Each item of the tuple is a single statement as identified by the above
mentioned `split()` function. So let’s grab the only element
from that list and have a look at the `tokens` attribute.
Sub-tokens are stored in this attribute.

```python
>>> stmt = parsed[0]  # grab the Statement object
>>> stmt.tokens
[<DML 'select' at 0x7f6b8c1b5f40>,
 <Whitespace ' ' at 0x7f6b8c1b5fa0>,
 <Wildcard '*' at 0x7f6b8c1b6000>,
 <Whitespace ' ' at 0x7f6b8c1b6060>,
 <Keyword 'from' at 0x7f6b8c1b60c0>,
 <Whitespace ' ' at 0x7f6b8c1b6120>,
 <Identifier '"somes...' at 0x7f6b8c1a89d0>,
 <Whitespace ' ' at 0x7f6b8c1b6180>,
 <Where 'where ...' at 0x7f6b8c1a8a40>]
```

Each object can be converted back to a string at any time:

```python
>>> str(stmt)
'select * from "someschema"."mytable" where id = 1'
>>> str(stmt.tokens[-1])  # or just the WHERE part
'where id = 1'
```

Details of the returned objects are described in [Analyzing the Parsed Statement](analyzing.md#analyze).
