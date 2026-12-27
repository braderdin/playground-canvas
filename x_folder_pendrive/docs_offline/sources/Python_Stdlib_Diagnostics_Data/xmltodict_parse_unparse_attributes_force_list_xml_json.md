# xmltodict — parse unparse attributes force_list xml json

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /martinblech/xmltodict
- Source: Context7 MCP

### xmltodict.parse()

Source: https://github.com/martinblech/xmltodict/blob/master/README.md

Parses XML input into a Python dictionary. Accepts a string, file-like object, or generator of strings, with many options for namespace handling, attribute prefixes, and text processing.

```APIDOC
## xmltodict.parse()

### Description
Parses XML input into a Python dictionary.

### Parameters
- `xml_input` (string, file-like object, or generator of strings) - Required - XML input to parse.
- `encoding` (string) - Optional - Character encoding for the input XML.
- `expat` (module) - Optional - XML parser module to use.
- `process_namespaces` (boolean) - Optional - Expand XML namespaces if True.
- `namespace_separator` (string) - Optional - Separator between namespace URI and local name.
- `disable_entities` (boolean) - Optional - Disable entity parsing for security.
- `process_comments` (boolean) - Optional - Include XML comments if True. Comments can be preserved when enabled, but by default they are ignored. Multiple top-level comments may not be preserved in exact order.
- `xml_attribs` (boolean) - Optional - Include attributes in output dict (with `attr_prefix`).
- `attr_prefix` (string) - Optional - Prefix for XML attributes in the dict.
- `cdata_key` (string) - Optional - Key for text content in the dict.
- `force_cdata` (boolean, tuple, or callable) - Optional - Force text content to be wrapped as CDATA for specific elements. Can be a boolean (True/False), a tuple of element names to force CDATA for, or a callable function that receives (path, key, value) and returns True/False.
- `cdata_separator` (string) - Optional - Separator string to join multiple text nodes. This joins adjacent text nodes. For example, set to a space to avoid concatenation.
- `postprocessor` (callable) - Optional - Function to modify parsed items.
- `dict_constructor` (type) - Optional - Constructor for dictionaries (e.g., dict).
- `strip_whitespace` (boolean) - Optional - Remove leading/trailing whitespace in text nodes. Default is True; this trims whitespace in text nodes. Set to False to preserve whitespace exactly. When `process_comments=True`, this same flag also trims comment text; disable `strip_whitespace` if you need to preserve comment indentation or padding. If you preserve whitespace text nodes, avoid combining this with `unparse(..., pretty=True)`: the preserved text nodes and pretty-print indentation/newlines will both be emitted.
- `namespaces` (mapping) - Optional - Mapping of namespaces to prefixes, or None to keep full URIs.
- `force_list` (boolean, tuple, or callable) - Optional - Force list values for specific elements. Can be a boolean (True/False), a tuple of element names to force lists for, or a callable function that receives (path, key, value) and returns True/False. Useful for elements that may appear once or multiple times to ensure consistent list output.
- `item_depth` (integer) - Optional - Depth at which to call `item_callback`.
- `item_callback` (callable) - Optional - Function called on items at `item_depth`.
- `comment_key` (string) - Optional - Key used for XML comments when `process_comments=True`. Only used when `process_comments=True`. Comments can be preserved but multiple top-level comments may not retain order.

### Returns
A Python dictionary representing the parsed XML.
```

--------------------------------

### xmltodict — Technical Reference > Key behaviors

Source: https://github.com/martinblech/xmltodict

- **Attributes**: dictionary keys prefixed with `@` (configurable via `attr_prefix`) represent XML attributes; `#text` (configurable via `cdata_key`) represents character data.
- **Namespaces**: disabled by default (`process_namespaces=False`); when enabled, element names are prefixed with the namespace URI (`namespace_separator=':'`), and the `namespaces` mapping can collapse URIs to shorthand prefixes or drop them.
- **Streaming**: `parse(xml, item_depth=N, item_callback=fn)` calls `fn(path, item)` per item at depth `N` and returns `None`; returning a false-ish value aborts parsing with `ParsingInterrupted`.
- **Lists**: repeated elements become lists. `force_list` (bool, tuple of keys, or callable) forces single occurrences into one-element lists; `force_cdata` similarly forces `#text` wrapping.
- **Comments**: opt-in via `process_comments=True` (parse) with key `#comment`; on unparse, keys equal to `comment_key` are emitted as XML comments.
- **Security**: entity declarations are rejected by default (`disable_entities=True`) — an entity declaration makes `parse` raise `ValueError("entities are disabled")`. Element/attribute names are validated on unparse and reject illegal characters. An alternative parser module can be injected with `expat=` (e.g. `defusedexpat.pyexpat`).
- **Empty lists** are omitted on unparse: `{'a': []}` emits nothing; use `{'a': ['']}` for an explicit empty element.

--------------------------------

### xmltodict.parse with force_list

Source: https://github.com/martinblech/xmltodict/blob/master/README.md

Demonstrates how to use the force_list parameter of the xmltodict.parse function to selectively force list values for specific elements. The parameter accepts a tuple of element names, a boolean, or a callable for complex logic.

```APIDOC
## xmltodict.parse

### Description
Parses an XML string into a Python dictionary. The `force_list` parameter can be used to selectively force list values for specific elements.

### Method
Function call

### Parameters
#### Function Parameters
- **xml** (str) - Required - The XML string to parse.
- **force_list** (tuple, bool, or callable) - Optional - Specifies which elements should be returned as lists. Can be a tuple of element names, `True` for all elements, or a callable `(path, key, value) -> bool`.

### Response
#### Success Response
- Returns a dictionary representing the parsed XML.

### Request Example
```python
>>> xml = '<a><b>data1</b><b>data2</b><c>data3</c></a>'
>>> # Force lists only for 'b' elements
>>> xmltodict.parse(xml, force_list=('b',))
{'a': {'b': ['data1', 'data2'], 'c': 'data3'}}

>>> # Force lists for all elements (original behavior)
>>> xmltodict.parse(xml, force_list=True)
{'a': [{'b': ['data1', 'data2'], 'c': ['data3']}]}

>>> # Use a callable for complex logic
>>> def should_force_list(path, key, value):
...     return key in ['b'] and isinstance(value, str)
>>> xmltodict.parse(xml, force_list=should_force_list)
{'a': {'b': ['data1', 'data2'], 'c': 'data3'}}
```
```

--------------------------------

### Selective force_list with tuple, True, and callable

Source: https://github.com/martinblech/xmltodict/blob/master/README.md

Shows three ways to use force_list: a tuple of element names, True for all elements, and a callable for complex logic. The callable receives (path, key, value) and returns a boolean. Outputs show which elements become lists.

```python
>>> xml = '<a><b>data1</b><b>data2</b><c>data3</c></a>'
>>> # Force lists only for 'b' elements
>>> xmltodict.parse(xml, force_list=('b',))
{'a': {'b': ['data1', 'data2'], 'c': 'data3'}}

>>> # Force lists for all elements (original behavior)
>>> xmltodict.parse(xml, force_list=True)
{'a': [{'b': ['data1', 'data2'], 'c': ['data3']}]}

>>> # Use a callable for complex logic
>>> def should_force_list(path, key, value):
...     return key in ['b'] and isinstance(value, str)
>>> xmltodict.parse(xml, force_list=should_force_list)
{'a': {'b': ['data1', 'data2'], 'c': 'data3'}}
```

--------------------------------

### parse()

Source: https://github.com/martinblech/xmltodict

Parses an XML string or file-like object into an ordered dictionary. All configuration options are passed as keyword arguments.

```APIDOC
## parse()

### Description
Parses an XML string or file-like object into an ordered dictionary. All configuration options are passed as keyword arguments.

### Parameters
#### Keyword Arguments
- **encoding** (str | None) - Optional - Input encoding. A `str` input is encoded with `encoding or 'utf-8'`; otherwise passed to `expat.ParserCreate`.
- **expat** (module) - Optional - expat module used to create the low-level parser (swap for `defusedexpat.pyexpat` to harden).
- **process_namespaces** (bool) - Optional - Expand namespaces: names become `URI:local`. When `False`, the `namespace_separator` is forced to `None` for the parser.
- **namespace_separator** (str) - Optional - Separator between namespace URI/prefix and local name (parse).
- **disable_entities** (bool) - Optional - Reject entity declarations; an entity declaration raises `ValueError("entities are disabled")`.
- **process_comments** (bool) - Optional - Capture comments under `comment_key`.
- **xml_attribs** (bool) - Optional - Keep attributes in the output (prefixed with `attr_prefix`); `False` drops them.
- **attr_prefix** (str) - Optional - Prefix for attribute keys.
- **cdata_key** (str) - Optional - Key for character data stored alongside children/attrs.
- **force_cdata** (bool | tuple[str] | callable) - Optional - Wrap text in `cdata_key` for the given elements: boolean (all), tuple of names, or callable `(path, key, value) -> bool`.
- **cdata_separator** (str) - Optional - String joining adjacent text nodes.
- **postprocessor** (callable | None) - Optional - `(path, key, value) -> (key, value)` applied to attrs and data; `None` return drops the data.
- **dict_constructor** (type) - Optional - Callable building all dictionaries (also used for `namespace_declarations`).
- **strip_whitespace** (bool) - Optional - Trim text nodes (whitespace-only → dropped); `False` preserves whitespace exactly, including inside comments.
- **namespaces** (Mapping[str, str | None] | None) - Optional - Maps namespace URIs to shorthand prefixes; `None` prefix collapses the URI (used with `process_namespaces=True`).
- **force_list** (bool | tuple[str] | callable) - Optional - Force single occurrences into lists: boolean, tuple of keys, or callable `(path, key, value) -> bool`. Applied after `postprocessor`.
- **item_depth** (int) - Optional - Streaming depth; `0` returns the root dict.
- **item_callback** (callable) - Optional - `(path, item) -> bool` per streamed item; false-ish aborts with `ParsingInterrupted`.
- **comment_key** (str) - Optional - Key for comments when `process_comments=True`.

### Response
#### Success Response
Returns an ordered dictionary representing the parsed XML.
```
