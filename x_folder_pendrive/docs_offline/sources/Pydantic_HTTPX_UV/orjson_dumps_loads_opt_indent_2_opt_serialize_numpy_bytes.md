# orjson — dumps loads OPT_INDENT_2 OPT_SERIALIZE_NUMPY bytes

- Category: Pydantic_HTTPX_UV
- Library ID: /ijl/orjson
- Source: Context7 MCP

### orjson.OPT_INDENT_2

Source: https://github.com/ijl/orjson

Pretty-print output with an indent of two spaces (equivalent to `indent=2` in the standard library). Compatible with all other options.

```APIDOC
## `orjson.OPT_INDENT_2`

### Description
Pretty-print output with an indent of two spaces (equivalent to `indent=2` in the standard library). Compatible with all other options.

### Signature
```python
OPT_INDENT_2: int  # = 1
```
```

--------------------------------

### OPT_INDENT_2 option

Source: https://github.com/ijl/orjson/blob/master/README.md

Pretty-prints output with two-space indentation, equivalent to indent=2 in the standard library. The example shows compact and pretty output for the same data.

```python
>>> import orjson
>>> orjson.dumps({"a": "b", "c": {"d": True}, "e": [1, 2]})
b'{"a":"b","c":{"d":true},"e":[1,2]}'
>>> orjson.dumps(
    {"a": "b", "c": {"d": True}, "e": [1, 2]},
    option=orjson.OPT_INDENT_2
)
b'{\n  "a": "b",\n  "c": {\n    "d": true\n  },\n  "e": [\n    1,\n    2\n  ]\n}'
```

--------------------------------

### Quickstart: serialize and deserialize with orjson

Source: https://github.com/ijl/orjson/blob/master/README.md

Shows basic serialization with options (OPT_NAIVE_UTC and OPT_SERIALIZE_NUMPY) and deserialization. The output is a bytes object containing UTF-8. The example includes a numpy array and a datetime object.

```python
>>> import orjson, datetime, numpy
>>> data = {
    "type": "job",
    "created_at": datetime.datetime(1970, 1, 1),
    "status": "🆗",
    "payload": numpy.array([[1, 2], [3, 4]]),
}
>>> orjson.dumps(data, option=orjson.OPT_NAIVE_UTC | orjson.OPT_SERIALIZE_NUMPY)
b'{"type":"job","created_at":"1970-01-01T00:00:00+00:00","status":"\xf0\x9f\x86\x97","payload":[[1,2],[3,4]]}'
>>> orjson.loads(_)
{'type': 'job', 'created_at': '1970-01-01T00:00:00+00:00', 'status': '🆗', 'payload': [[1, 2], [3, 4]]}
```

--------------------------------

### orjson.OPT_* constants

Source: https://github.com/ijl/orjson

Integer bit flags for the option parameter of dumps(). Control output formatting and serialization behavior.

```APIDOC
## orjson.OPT_* constants

### Description
Integer bit flags for the option parameter of dumps(). Control output formatting and serialization behavior.

### Constants
- **OPT_APPEND_NEWLINE** - Append newline to output.
- **OPT_INDENT_2** - Indent output with 2 spaces.
- **OPT_NAIVE_UTC** - Serialize naive datetime as UTC.
- **OPT_NON_STR_KEYS** - Allow non-string keys.
- **OPT_OMIT_MICROSECONDS** - Omit microseconds from datetime.
- **OPT_PASSTHROUGH_DATACLASS** - Pass dataclass instances to default.
- **OPT_PASSTHROUGH_DATETIME** - Pass datetime instances to default.
- **OPT_PASSTHROUGH_SUBCLASS** - Pass subclasses to default.
- **OPT_SERIALIZE_DATACLASS** (deprecated) - Serialize dataclass instances.
- **OPT_SERIALIZE_NUMPY** - Serialize numpy arrays.
- **OPT_SERIALIZE_UUID** (deprecated) - Serialize UUID instances.
- **OPT_SORT_KEYS** - Sort keys.
- **OPT_STRICT_INTEGER** - Enforce strict integer serialization.
- **OPT_UTC_Z** - Use Z for UTC timezone.
```

--------------------------------

### orjson.dumps() with numpy

Source: https://github.com/ijl/orjson/blob/master/README.md

Serializes numpy.ndarray and individual numpy scalar types to JSON. Requires option=orjson.OPT_SERIALIZE_NUMPY. The array must be a contiguous C array and one of the supported datatypes.

```APIDOC
## orjson.dumps()

### Description
Serializes numpy.ndarray and individual numpy scalar types to JSON. Requires option=orjson.OPT_SERIALIZE_NUMPY. The array must be a contiguous C array and one of the supported datatypes.

### Method
orjson.dumps()

### Parameters
- **obj** (object) - Required - The object to serialize, e.g., numpy.ndarray or numpy scalar.
- **option** (int) - Optional - Must include orjson.OPT_SERIALIZE_NUMPY for numpy serialization. Other options like OPT_NAIVE_UTC and OPT_OMIT_MICROSECONDS affect datetime serialization.

### Response
Returns a bytes object containing the JSON serialization.

### Request Example
```python
>>> import orjson, numpy
>>> orjson.dumps(
        numpy.array([[1, 2, 3], [4, 5, 6]]),
        option=orjson.OPT_SERIALIZE_NUMPY,
)
b'[[1,2,3],[4,5,6]]'
```

### Request Example
```python
>>> import orjson, numpy
>>> orjson.dumps(
        numpy.datetime64("2021-01-01T00:00:00.172"),
        option=orjson.OPT_SERIALIZE_NUMPY,
)
b'"2021-01-01T00:00:00.172000"'
>>> orjson.dumps(
        numpy.datetime64("2021-01-01T00:00:00.172"),
        option=(
            orjson.OPT_SERIALIZE_NUMPY |
            orjson.OPT_NAIVE_UTC |
            orjson.OPT_OMIT_MICROSECONDS
        ),
)
b'"2021-01-01T00:00:00+00:00"'
```
```
