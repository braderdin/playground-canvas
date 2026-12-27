# tomlkit — parse dumps document table preserving comments toml

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /python-poetry/tomlkit
- Source: Context7 MCP

### Edit value preserving trivia with parse and dumps

Source: https://github.com/python-poetry/tomlkit

Parses a TOML document, edits a value in place, and serializes it back. The comment and indentation on the edited line are preserved because trivia is re-emitted verbatim.

```python
from tomlkit import parse, dumps

doc = parse("""[database]
server = "192.168.1.1"   # primary host
ports = [ 8001, 8002 ]
""")

doc["database"]["server"] = "10.0.0.1"   # same position, same comment
print(dumps(doc))
# [database]
# server = "10.0.0.1"   # primary host
# ports = [ 8001, 8002 ]
```

--------------------------------

### Parse and edit TOML with tomlkit

Source: https://github.com/python-poetry/tomlkit

Parse a TOML string into a TOMLDocument that behaves like a dict. Editing preserves comments, whitespace, and key order; dumps serializes the document back to TOML.

```python
from tomlkit import dumps
from tomlkit import parse

content = """[table]
foo = "bar"  # String
"""

doc = parse(content)          # TOMLDocument — behaves like a dict
assert doc["table"]["foo"] == "bar"

doc["table"]["baz"] = 13      # editing preserves the original layout
doc.add(comment("new table")) # comments, whitespace and key order survive

print(dumps(doc))
# [table]
# foo = "bar"  # String
# baz = 13
```

--------------------------------

### Parsing TOML with tomlkit.parse and dumps

Source: https://github.com/python-poetry/tomlkit/blob/master/docs/quickstart.rst

Use tomlkit.parse (or loads) to parse a TOML string into a TOMLDocument that behaves like a standard dictionary. The document preserves the original formatting, so dumps(doc) returns the exact original string.

```python
>>> from tomlkit import dumps
>>> from tomlkit import parse  # you can also use loads

>>> content = """[table]
... foo = "bar"  # String
... """
>>> doc = parse(content)

# doc is a TOMLDocument instance that holds all the information
# about the TOML string.
# It behaves like a standard dictionary.

>>> assert doc["table"]["foo"] == "bar"

# The string generated from the document is exactly the same
# as the original string
>>> assert dumps(doc) == content
```

--------------------------------

### TOML Kit — Style-preserving TOML library for Python > Quick start

Source: https://github.com/python-poetry/tomlkit

## Quick start

```python
from tomlkit import dumps
from tomlkit import parse

content = """[table]
foo = "bar"  # String
"""

doc = parse(content)          # TOMLDocument — behaves like a dict
assert doc["table"]["foo"] == "bar"

doc["table"]["baz"] = 13      # editing preserves the original layout
doc.add(comment("new table")) # comments, whitespace and key order survive

print(dumps(doc))
# [table]
# foo = "bar"  # String
# baz = 13
```

--------------------------------

### Modifying TOML documents with tomlkit.table and item assignment

Source: https://github.com/python-poetry/tomlkit/blob/master/docs/quickstart.rst

Modify an existing TOML document by assigning values to keys, adding new tables with tomlkit.table, and removing tables with pop or del. The dumps output shows the updated document with preserved formatting.

```python
>>> from tomlkit import dumps
>>> from tomlkit import parse
>>> from tomlkit import table

>>> doc = parse("""[table]
... foo = "bar"  # String
... """)

>>> doc["table"]["baz"] = 13

>>> dumps(doc)
"""[table]
foo = "bar"  # String
baz = 13
"""

# Add a new table
>>> tab = table()
>>> tab.add("array", [1, 2, 3])

>>> doc["table2"] = tab

>>> dumps(doc)
"""[table]
foo = "bar"  # String
baz = 13

[table2]
array = [1, 2, 3]
"""

# Remove the newly added table
>>> doc.pop("table2")
# del doc["table2] is also possible
```
