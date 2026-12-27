# pyyaml — safe_load safe_dump yaml config python

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /yaml/pyyaml
- Source: Context7 MCP

### Load and dump YAML with safe_load and safe_dump

Source: https://github.com/yaml/pyyaml

Load a single YAML document from a string using safe_load, which resolves only basic YAML tags and is safe for untrusted input. Then dump a Python object back to YAML with safe_dump, which uses block style for mappings by default.

```python
import yaml

# Load a single document from a string. safe_load resolves only basic YAML tags
# and is safe for untrusted input.
data = yaml.safe_load("""
name: PyYAML
versions: [3.13, 3.14]
""")
print(data['name'])            # 'PyYAML'

# Dump a Python object back to YAML (block style for mappings by default).
print(yaml.safe_dump({'a': [1, 2, 3], 'b': True}))
```

--------------------------------

### yaml.safe_load

Source: https://github.com/yaml/pyyaml

Parse the first YAML document in a stream and produce the corresponding Python object. Resolve only basic YAML tags. This is known to be safe for untrusted input.

```APIDOC
## yaml.safe_load

### Description
Parse the first YAML document in a stream and produce the corresponding Python object. Resolve only basic YAML tags. This is known to be safe for untrusted input.

### Method
Function call

### Endpoint
`yaml.safe_load(stream)`

### Parameters
- **stream** (str / bytes / file-like) - Required - The YAML input.

### Response
Returns the constructed Python object of the first document, or `None` for an empty stream. Unknown or Python-specific tags raise `ConstructorError`.

### Request Example
```python
import yaml
cfg = yaml.safe_load(open('config.yml'))
```

```python
import yaml
try:
    yaml.safe_load("!!python/object/apply:os.system ['id']")
except yaml.ConstructorError as exc:
    print('tag rejected:', exc)
```
```

--------------------------------

### yaml.safe_dump

Source: https://github.com/yaml/pyyaml

Serialize one Python object producing only basic YAML tags.

```APIDOC
## yaml.safe_dump

### Description
Serialize one object producing only basic YAML tags.

### Function
`yaml.safe_dump(data, stream=None, **kwargs)`

### Parameters
- **data** - Required - The Python object to serialize.
- **stream** - Optional - The output stream; if None, returns a string.
- **kwargs** - Optional - Additional serialization options.

### Returns
- If stream is None, returns the YAML string; otherwise writes to stream.
```

--------------------------------

### PyYAML Reference > Quick start

Source: https://github.com/yaml/pyyaml

# Load a single document from a string. safe_load resolves only basic YAML tags
# and is safe for untrusted input.
data = yaml.safe_load("""
name: PyYAML
versions: [3.13, 3.14]
""")
print(data['name'])            # 'PyYAML'

# Dump a Python object back to YAML (block style for mappings by default).
print(yaml.safe_dump({'a': [1, 2, 3], 'b': True}))

--------------------------------

### safe_dump basic usage

Source: https://github.com/yaml/pyyaml

Example of yaml.safe_dump with a dictionary and sort_keys=True. Prints the YAML string to stdout.

```python
import yaml
print(yaml.safe_dump({'count': 3, 'ratio': 0.5}, sort_keys=True))
```
