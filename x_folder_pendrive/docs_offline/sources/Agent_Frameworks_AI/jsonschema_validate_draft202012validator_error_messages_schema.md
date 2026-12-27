# jsonschema — validate draft202012validator error messages schema

- Category: Agent_Frameworks_AI
- Library ID: /python-jsonschema/jsonschema
- Source: Context7 MCP

### Iterate errors with Draft202012Validator

Source: https://github.com/python-jsonschema/jsonschema/blob/main/docs/errors.rst

Uses Draft202012Validator to iterate and print validation errors for the example instance.

```python
v = Draft202012Validator(schema)
for error in sorted(v.iter_errors(["spam", 2]), key=str):
    print(error.message)
```

--------------------------------

### jsonschema.exceptions.ValidationError

Source: https://github.com/python-jsonschema/jsonschema/blob/main/docs/errors.rst

An instance was invalid under a provided schema. This class carries information about what happened, why it happened, and what was being validated.

```APIDOC
## ValidationError

### Description
An instance was invalid under a provided schema. The information carried by an error roughly breaks down into: What Happened, Why Did It Happen, What Was Being Validated.

### Attributes
- **message** (str) - A human readable message explaining the error.
- **validator** (str) - The name of the failed keyword.
- **validator_value** (any) - The associated value for the failed keyword in the schema.
- **schema** (dict) - The full schema that this error came from.
- **relative_schema_path** (collections.deque) - The path to the failed keyword within the schema.
- **absolute_schema_path** (collections.deque) - The path to the failed keyword within the schema, always relative to the original schema.
- **schema_path** (collections.deque) - Same as relative_schema_path.
- **relative_path** (collections.deque) - The path to the offending element within the instance.
- **absolute_path** (collections.deque) - The path to the offending element within the instance, always relative to the original instance.
- **json_path** (str) - A JSON path to the offending element within the instance.
- **path** (collections.deque) - Same as relative_path.
- **instance** (any) - The instance that was being validated.
- **context** (list) - If the error was caused by errors in subschemas, the list of errors from the subschemas.
- **cause** (Exception) - If the error was caused by a non-validation error, the exception object.
- **parent** (ValidationError) - A validation error which this error is the context of. None if there wasn't one.
```

--------------------------------

### test_ref_sibling: Draft202012Validator error details for local $defs $ref embedded in properties

Source: https://github.com/python-jsonschema/jsonschema/blob/main/jsonschema/tests/test_validators.py

Demonstrates exactly the queried scenario: a Draft202012Validator schema whose `properties` embeds a subschema using a local `#/$defs/foo` reference. It calls `iter_errors` and asserts `absolute_path`, `schema_path`, `schema` and `json_path` for both errors (e1 from the referenced `$defs` subschema and e2 from the `$ref` sibling keyword), showing how paths are reported when `$defs` references are embedded inside `properties`.

```python
    def test_ref_sibling(self):
        schema = {
            "$defs": {"foo": {"required": ["bar"]}},
            "properties": {
                "aprop": {
                    "$ref": "#/$defs/foo",
                    "required": ["baz"],
                },
            },
        }

        validator = validators.Draft202012Validator(schema)
        e1, e2 = validator.iter_errors({"aprop": {}})
        self.assertEqual(
            (
                e1.message,
                e1.validator,
                e1.validator_value,
                e1.instance,
                e1.absolute_path,
                e1.schema,
                e1.schema_path,
                e1.relative_schema_path,
                e1.json_path,
            ),
            (
                "'bar' is a required property",
                "required",
                ["bar"],
                {},
                deque(["aprop"]),
                {"required": ["bar"]},
                deque(["properties", "aprop", "required"]),
                deque(["properties", "aprop", "required"]),
                "$.aprop",
            ),
        )
        self.assertEqual(
            (
                e2.message,
                e2.validator,
                e2.validator_value,
                e2.instance,
                e2.absolute_path,
                e2.schema,
                e2.schema_path,
                e2.relative_schema_path,
                e2.json_path,
            ),
            (
                "'baz' is a required property",
                "required",
                ["baz"],
                {},
                deque(["aprop"]),
                {"$ref": "#/$defs/foo", "required": ["baz"]},
                deque(["properties", "aprop", "required"]),
                deque(["properties", "aprop", "required"]),
                "$.aprop",
            ),
        )
```

--------------------------------

### Validator.iter_errors

Source: https://github.com/python-jsonschema/jsonschema/blob/main/docs/validate.rst

Lazily yields each of the validation errors in the given instance. This is useful for iterating over all errors without stopping at the first one.

```APIDOC
## Validator.iter_errors

### Description
Lazily yields each of the validation errors in the given instance. This is useful for iterating over all errors without stopping at the first one.

### Method
Instance Method

### Signature
```python
def Validator.iter_errors(self, instance: Any) -> Iterable[ValidationError]
```

### Parameters
- **instance** (Any) - Required - The instance to validate.

### Returns
- **Iterable[ValidationError]** - An iterable of ValidationError objects.
```

--------------------------------

### Print string representation of a validation error

Source: https://github.com/python-jsonschema/jsonschema/blob/main/docs/errors.rst

Print the string representation of an error to get a combined view of the message, failing schema, and instance for easier debugging.

```python
print(errors[1])
```

```text
3 is not valid under any of the given schemas

Failed validating 'anyOf' in schema['items']:
    {'anyOf': [{'type': 'string', 'maxLength': 2},
               {'type': 'integer', 'minimum': 5}]}

On instance[1]:
    3
```
