# mypy — overrides warn_return_any typeddict protocol generics

- Category: Code_Quality_Lint_Typing
- Library ID: /python/mypy
- Source: Context7 MCP

### Configuring warnings > warn_return_any

Source: https://github.com/python/mypy/blob/master/docs/source/config_file.rst

### warn_return_any

* **Type:**
  boolean
* **Default:**
  False

Shows a warning when returning a value with type `Any` from a function
declared with a non- `Any` return type.

--------------------------------

### Configuring warnings > --warn-return-any

Source: https://github.com/python/mypy/blob/master/docs/source/command_line.rst

### --warn-return-any

This flag causes mypy to generate a warning when returning a value
with type `Any` from a function declared with a non-`Any` return type.

--------------------------------

### Check that function does not return Any value [no-any-return]

Source: https://github.com/python/mypy/blob/master/docs/source/error_code_list2.rst

## Check that function does not return Any value [no-any-return]

If you use [`--warn-return-any`](command_line.md#cmdoption-mypy-warn-return-any), mypy generates an error if you return a
value with a plain `Any` type in a function that is annotated to return a
non-`Any` value. You can use this to enforce better boundaries around unsafe/dynamic code

Example:

```python
# mypy: warn-return-any

def fields(s):
     return s.split(',')

def reversed_fields_bad(x: str) -> list[str]:
    # Error: Returning Any from function declared to return "list[str]"  [no-any-return]
    return fields(x)[::-1]

def reversed_fields_ok(x: str) -> list[str]:
    x_fields = fields(x)
    assert isinstance(x_fields, list)
    # OK, we can at least guarantee return is list[Any]
    return x_fields[::-1]
```

--------------------------------

### Mypy configuration starting from --strict and subtracting

Source: https://github.com/python/mypy/blob/master/docs/source/existing_code.rst

Alternative configuration that starts with `strict = True` and disables `warn_return_any`. Use this when you want most strict checks but need to relax the `warn_return_any` option.

```text
strict = True
warn_return_any = False
```

--------------------------------

### no-any-return: Returning Any from function declared to return list[str]

Source: https://github.com/python/mypy/blob/master/docs/source/error_code_list2.rst

Use with --warn-return-any. Generates an error when a function annotated to return a non-Any type returns a value with a plain Any type. Shows both a failing and an OK version.

```python
# mypy: warn-return-any

def fields(s):
     return s.split(',')

def reversed_fields_bad(x: str) -> list[str]:
    # Error: Returning Any from function declared to return "list[str]"  [no-any-return]
    return fields(x)[::-1]

def reversed_fields_ok(x: str) -> list[str]:
    x_fields = fields(x)
    assert isinstance(x_fields, list)
    # OK, we can at least guarantee return is list[Any]
    return x_fields[::-1]
```
