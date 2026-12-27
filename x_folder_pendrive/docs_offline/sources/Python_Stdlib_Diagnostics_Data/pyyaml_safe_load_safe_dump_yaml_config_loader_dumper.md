# pyyaml — safe_load safe_dump yaml config Loader Dumper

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

### SafeDumper

Source: https://github.com/yaml/pyyaml

The dumper used by yaml.safe_dump / yaml.safe_dump_all. It produces only basic YAML tags because it pairs SafeRepresenter with Resolver; any object without a registered representer raises RepresenterError.

```APIDOC
## SafeDumper

### Description
The dumper used by `yaml.safe_dump` / `yaml.safe_dump_all`. It produces only basic YAML tags because it pairs `SafeRepresenter` with `Resolver`; any object without a registered representer raises `RepresenterError`.

### Class Definition
```python
class SafeDumper(Emitter, Serializer, SafeRepresenter, Resolver):
```
```

--------------------------------

### SafeLoader

Source: https://github.com/yaml/pyyaml

A loader class that uses SafeConstructor and Resolver, supporting only basic YAML tags. It is safe for untrusted input and is passed to yaml.load and friends.

```APIDOC
## [CLASS] SafeLoader

### Description
A loader class that uses SafeConstructor and Resolver, supporting only basic YAML tags. It is safe for untrusted input and is passed to yaml.load and friends.

### Constructor
- **stream** (str, bytes, or file-like object) - Required - The YAML stream to load.

### Methods
Inherited from Reader, Scanner, Parser, Composer, Constructor, and Resolver mixins.

### Usage
```python
loader = yaml.loader.SafeLoader(stream)
# ... process ...
loader.dispose()
```
```

--------------------------------

### yaml.dump

Source: https://github.com/yaml/pyyaml

Serialize a Python object into a YAML stream. If stream is None, return the produced string instead. The Dumper argument defaults to the full Dumper class (which emits python/* tags), so pass SafeDumper explicitly for basic-tags output.

```APIDOC
## yaml.dump

### Description
Serialize a Python object into a YAML stream. If stream is None, return the produced string instead. The `Dumper` argument defaults to the full `Dumper` class (which emits `python/*` tags), so pass `SafeDumper` explicitly for basic-tags output.

### Method
dump

### Signature
```python
def dump(data, stream=None, Dumper=Dumper, **kwds):
```

### Parameters
- **data** (object) - Required - The Python object to serialize.
- **stream** (file-like) - Optional - Writable stream (`write` method); if None, the string is returned.
- **Dumper** (Dumper class) - Optional - `BaseDumper`, `SafeDumper`, `Dumper`, or a subclass.
- **kwds** - Optional - Forwarded to `dump_all`; see [Dumper options](../configuration.md).

### Response
Returns the YAML `str` (or `bytes` when `encoding` is set) if `stream is None`, otherwise `None`.

### Request Example
```python
import yaml
print(yaml.dump({'a': [1, 2]}, Dumper=yaml.SafeDumper))
```

```python
import yaml
from io import StringIO
buf = StringIO()
yaml.dump(data, buf, Dumper=yaml.Dumper, sort_keys=False, indent=4)
```
```

--------------------------------

### Dumpers (`yaml.dumper`, `yaml.cyaml`) > SafeDumper

Source: https://github.com/yaml/pyyaml

The dumper used by `yaml.safe_dump` / `yaml.safe_dump_all`. It produces only basic YAML
tags because it pairs `SafeRepresenter` with `Resolver`; any object without a registered
representer raises `RepresenterError`.
