# json-repair — repair_json loads return_objects malformed llm json

- Category: LLM_Prompting_Structured_JSON
- Library ID: /mangiucugna/json_repair
- Source: Context7 MCP

### Use repair_json with return_objects=True

Source: https://github.com/mangiucugna/json_repair/blob/main/README.md

Decode JSON directly to a Python object using repair_json with return_objects=True.

```python
import json_repair

decoded_object = json_repair.repair_json(json_string, return_objects=True)
```

--------------------------------

### loads

Source: https://github.com/mangiucugna/json_repair

Loads a JSON string and repairs it if necessary, similar to json.loads(). It is a wrapper around the repair_json() function with return_objects=True. Returns the repaired JSON object, or a tuple with the repair log when logging is enabled.

```APIDOC
## `loads`

### Description
This function works like `json.loads()` except that it will fix your JSON in the process. It is a wrapper around the `repair_json()` function with `return_objects=True`.

### Signature
```python
def loads(  # noqa: PLR0917
    json_str: str,
    skip_json_loads: bool = False,
    logging: bool = False,
    stream_stable: bool = False,
    strict: bool = False,
    schema: Any | None = None,
    schema_repair_mode: Literal["standard", "salvage"] = "standard",
) -> JSONReturnType | tuple[JSONReturnType, list[dict[str, str]]] | str:
```

### Parameters
| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| json_str | `str` | — | The JSON string to load and repair. |
| skip_json_loads | `bool` | `False` | Skip the built-in `json.loads()` validation fast path. |
| logging | `bool` | `False` | If True, return a tuple of the repaired JSON and the repair log. |
| stream_stable | `bool` | `False` | Keep repair results stable for accumulated streaming JSON. |
| strict | `bool` | `False` | Surface structural problems as `ValueError` instead of repairing them. |
| schema | `Any \| None` | `None` | JSON Schema dict, boolean schema, or Pydantic v2 model guiding repairs. |
| schema_repair_mode | `Literal["standard", "salvage"]` | `"standard"` | Schema repair mode; `"salvage"` requires `schema`. |

### Returns
The repaired JSON object, or a tuple of the repaired JSON object and repair log when `logging=True`.

### Raises
`ValueError` for invalid options, strict-mode structural failures, or schema failures (same as `repair_json`).

### Request Example
```python
import json_repair

decoded_object = json_repair.loads('{"users":[{"name":"Ada","role":"admin",}],"ok":true')
# {'users': [{'name': 'Ada', 'role': 'admin'}], 'ok': True}

try:
    json_repair.loads('{"a": 1, "a": 2}', strict=True)
except ValueError as exc:
    print(f"strict mode rejected duplicate keys: {exc}")
```
```

--------------------------------

### Quick start: repair and load invalid JSON

Source: https://github.com/mangiucugna/json_repair

Shows the primary usage of json_repair: loads() returns a Python object, repair_json() returns a repaired JSON string. The library first tries standard json.loads() and only runs the repair parser on failure; use skip_json_loads=True only when input is known invalid.

```python
import json_repair

bad_json = '{"users":[{"name":"Ada","role":"admin",}],"ok":true'
decoded_object = json_repair.loads(bad_json)
# {'users': [{'name': 'Ada', 'role': 'admin'}], 'ok': True}

good_json_string = json_repair.repair_json(bad_json)
# '{"users": [{"name": "Ada", "role": "admin"}], "ok": true}'
```

--------------------------------

### Repair malformed JSON with json_repair.loads

Source: https://github.com/mangiucugna/json_repair/blob/main/README.md

Use json_repair.loads() as a drop-in fallback for json.loads() to repair malformed JSON from LLMs, APIs, logs, or user input. The example repairs missing quotes, commas, brackets, and trailing commas, returning a valid Python object.

```python
import json_repair

bad_json = '{"users":[{"name":"Ada","role":"admin",}],"ok":true'
decoded_object = json_repair.loads(bad_json)

# {'users': [{'name': 'Ada', 'role': 'admin'}], 'ok': True}
```

--------------------------------

### Basic repair_json usage

Source: https://github.com/mangiucugna/json_repair

Shows the simplest calls: repairing a JSON string and returning a decoded object. The first returns a JSON string, the second returns a Python dict when return_objects=True.

```python
from json_repair import repair_json

good_json_string = repair_json('{"users":[{"name":"Ada",}],"ok":true')
# '{"users": [{"name": "Ada"}], "ok": true}'

decoded_object = repair_json('{"value": "1"}', return_objects=True)
# {'value': '1'}
```
