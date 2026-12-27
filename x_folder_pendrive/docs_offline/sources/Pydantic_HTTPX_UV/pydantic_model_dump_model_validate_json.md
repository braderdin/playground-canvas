# pydantic — model_dump model_validate JSON

- Category: Pydantic_HTTPX_UV
- Library ID: /pydantic/pydantic
- Source: Context7 MCP

### Model methods and properties

Source: https://github.com/pydantic/pydantic/blob/main/docs/concepts/models.md

### Model methods and properties

The example above only shows the tip of the iceberg of what models can do.
Model classes possess the following methods and attributes:

* [`model_validate()`][pydantic.main.BaseModel.model_validate]: Validates the given object against the Pydantic model. See [Validating data](#validating-data).
* [`model_validate_json()`][pydantic.main.BaseModel.model_validate_json]: Validates the given JSON data against the Pydantic model. See
    [Validating data](#validating-data).
* [`model_construct()`][pydantic.main.BaseModel.model_construct]: Creates models without running validation. See
    [Creating models without validation](#creating-models-without-validation).
* [`model_dump()`][pydantic.main.BaseModel.model_dump]: Returns a dictionary of the model's fields and values. See
    [Serialization](serialization.md#python-mode).
* [`model_dump_json()`][pydantic.main.BaseModel.model_dump_json]: Returns a JSON string representation of [`model_dump()`][pydantic.main.BaseModel.model_dump]. See [Serialization](serialization.md#json-mode).
* [`model_copy()`][pydantic.main.BaseModel.model_copy]: Returns a copy (by default, shallow copy) of the model. See
    [Model copy](#model-copy).
* [`model_json_schema()`][pydantic.main.BaseModel.model_json_schema]: Returns a jsonable dictionary representing the model's JSON Schema. See [JSON Schema](json_schema.md).
* [`model_fields`][pydantic.main.BaseModel.model_fields]: A mapping between field names and their definitions ([`FieldInfo`][pydantic.fields.FieldInfo] instances).
* [`model_computed_fields`][pydantic.main.BaseModel.model_computed_fields]: A mapping between computed field names and their definitions ([`ComputedFieldInfo`][pydantic.fields.ComputedFieldInfo] instances).
* [`model_parametrized_name()`][pydantic.main.BaseModel.model_parametrized_name]: Computes the class name for parametrizations of generic classes.
* [`model_post_init()`][pydantic.main.BaseModel.model_post_init]: Performs additional actions after the model is instantiated and all field validators are applied.
* [`model_rebuild()`][pydantic.main.BaseModel.model_rebuild]: Rebuilds the model schema, which also supports building recursive generic models.
    See [Rebuilding model schema](#rebuilding-model-schema).

Model instances possess the following attributes:

* [`model_extra`][pydantic.main.BaseModel.model_extra]: The extra fields set during validation.
* [`model_fields_set`][pydantic.main.BaseModel.model_fields_set]: The set of fields which were explicitly provided when the model was initialized.

!!! note
    See the API documentation of [`BaseModel`][pydantic.main.BaseModel] for the class definition including a full list of methods and attributes.

--------------------------------

### Validate and dump a model with SchemaValidator and SchemaSerializer

Source: https://github.com/pydantic/pydantic/blob/main/docs/internals/architecture.md

Defines a BaseModel and validates input via model_validate, which sends data to pydantic-core's SchemaValidator.validate_python and populates the model's __dict__. model_dump then uses SchemaSerializer.to_python to read __dict__ and build the result following the model's core schema.

```python
from pydantic import BaseModel


class Model(BaseModel):
    foo: int


model = Model.model_validate({'foo': 1})  # (1)!
dumped = model.model_dump()  # (2)!
```

--------------------------------

### Serialize a Pydantic model to JSON-compatible types with model_dump(mode='json')

Source: https://github.com/pydantic/pydantic/blob/main/docs/concepts/serialization.md

Set mode='json' to ensure JSON-compatible types are used, converting tuples to lists.

```python
print(m.model_dump(mode='json'))
#> {'banana': 3.14, 'foo': 'hello', 'bar': {'whatever': [1, 2]}}
```

--------------------------------

### model_validate_json() — validate the JSON string returned by the chat model

Source: https://github.com/pydantic/pydantic/blob/main/pydantic/main.py

This is the `BaseModel.model_validate_json()` classmethod: it takes the raw JSON string/bytes returned by an LLM chat call (after the model produced output matching the schema from `model_json_schema()`) and validates it directly against the model via `cls.__pydantic_validator__.validate_json(...)`. Note the `strict` parameter, which enforces types strictly during JSON validation.

```python
@classmethod
    def model_validate_json(
        cls,
        json_data: str | bytes | bytearray,
        *,
        strict: bool | None = None,
        extra: ExtraValues | None = None,
        context: Any | None = None,
        by_alias: bool | None = None,
        by_name: bool | None = None,
    ) -> Self:
        """!!! abstract "Usage Documentation"
            [JSON Parsing](../concepts/json.md#json-parsing)

        Validate the given JSON data against the Pydantic model.

        A [`ValidationError`][pydantic_core.ValidationError] raised here reports the rejected locations and
        values, but may not retain the complete source document. Recording validations with
        [Logfire](../integrations/logfire.md) keeps the complete JSON input alongside the error — see
        [Troubleshooting validation errors](../errors/troubleshooting.md).

        Args:
            json_data: The JSON data to validate.
            strict: Whether to enforce types strictly.
            extra: Whether to ignore, allow, or forbid extra data during model validation.
                See the [`extra` configuration value][pydantic.ConfigDict.extra] for details.
            context: Extra variables to pass to the validator.
            by_alias: Whether to use the field's alias when validating against the provided input data.
            by_name: Whether to use the field's name when validating against the provided input data.

        Returns:
            The validated Pydantic model.

        Raises:
            ValidationError: If `json_data` is not a JSON string or the object could not be validated.
        """
        # `__tracebackhide__` tells pytest and some other tools to omit this function from tracebacks
        __tracebackhide__ = True

        if by_alias is False and by_name is not True:
            raise PydanticUserError(
                'At least one of `by_alias` or `by_name` must be set to True.',
                code='validate-by-alias-and-name-false',
            )

        return cls.__pydantic_validator__.validate_json(
            json_data, strict=strict, extra=extra, context=context, by_alias=by_alias, by_name=by_name
        )
```

--------------------------------

### Serialize a Pydantic model three ways with model_dump and model_dump_json

Source: https://github.com/pydantic/pydantic/blob/main/docs/why.md

Use model_dump(exclude_unset=True) to get a dict of Python objects, model_dump(exclude={'where'}, mode='json') to get a JSON-compatible dict, and model_dump_json(exclude_defaults=True) to get a JSON string. Output can be customized by excluding fields, unset fields, defaults, or None values.

```python
from datetime import datetime

from pydantic import BaseModel


class Meeting(BaseModel):
    when: datetime
    where: bytes
    why: str = 'No idea'


m = Meeting(when='2020-01-01T12:00', where='home')
print(m.model_dump(exclude_unset=True))
#> {'when': datetime.datetime(2020, 1, 1, 12, 0), 'where': b'home'}
print(m.model_dump(exclude={'where'}, mode='json'))
#> {'when': '2020-01-01T12:00:00', 'why': 'No idea'}
print(m.model_dump_json(exclude_defaults=True))
#> {"when":"2020-01-01T12:00:00","where":"home"}
```
