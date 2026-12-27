# pydantic — ConfigDict extra forbid strict frozen alias

- Category: Pydantic_HTTPX_UV
- Library ID: /pydantic/pydantic
- Source: Context7 MCP

### extra_forbidden: Forbid extra fields

Source: https://github.com/pydantic/pydantic/blob/main/docs/errors/validation_errors.md

Raises when the input value contains extra fields and model_config['extra'] == 'forbid'. The error type is 'extra_forbidden'.

```python
from pydantic import BaseModel, ConfigDict, ValidationError


class Model(BaseModel):
    x: str

    model_config = ConfigDict(extra='forbid')


try:
    Model(x='test', y='test')
except ValidationError as exc:
    print(repr(exc.errors()[0]['type']))
    #> 'extra_forbidden'
```

--------------------------------

### Enable strict mode via ConfigDict with field-level override

Source: https://github.com/pydantic/pydantic/blob/main/docs/concepts/strict_mode.md

Set strict mode at the model level with ConfigDict(strict=True). Individual fields can override this using Field(strict=False), allowing coercion for that field only.

```python
from pydantic import BaseModel, ConfigDict, Field


class User(BaseModel):
    model_config = ConfigDict(strict=True)

    name: str
    age: int = Field(strict=False)


print(User(name='John', age='18'))
#> name='John' age=18
```

--------------------------------

### ConfigDict entries: extra ('forbid'), frozen, allow_inf_nan

Source: https://github.com/pydantic/pydantic/blob/main/pydantic/config.py

The v2 ConfigDict (TypedDict) source in config.py documenting the `extra='forbid'` behavior (with the ValidationError example), the `frozen` faux-immutability setting that also generates `__hash__`, and `allow_inf_nan` for float/Decimal. Sections omitted between the shown blocks are marked with `# ...`.

```python
    extra: ExtraValues | None
    '''
    Whether to ignore, allow, or forbid extra data during model initialization. Defaults to `'ignore'`.

    Three configuration values are available:

    - `'ignore'`: Providing extra data is ignored (the default):
# ...
    - `'forbid'`: Providing extra data is not permitted, and a [`ValidationError`][pydantic_core.ValidationError]
      will be raised if this is the case:
      ```python
      from pydantic import BaseModel, ConfigDict, ValidationError


      class Model(BaseModel):
          x: int

          model_config = ConfigDict(extra='forbid')


      try:
          Model(x=1, y='a')
      except ValidationError as exc:
          print(exc)
          """
          1 validation error for Model
          y
            Extra inputs are not permitted [type=extra_forbidden, input_value='a', input_type=str]
          """
      ```

# ...
    '''

    frozen: bool
    """
    Whether models are faux-immutable, i.e. whether `__setattr__` is allowed, and also generates
    a `__hash__()` method for the model. This makes instances of the model potentially hashable if all the
    attributes are hashable. Defaults to `False`.
    """
# ...
    allow_inf_nan: bool
    """Whether to allow infinity (`+inf` and `-inf`) and NaN values for [`float`][] and [`Decimal`][decimal.Decimal] types.
    Defaults to `True` for floats  and `False` for decimals.
    """
```

--------------------------------

### Default values for every ConfigDict field

Source: https://github.com/pydantic/pydantic/blob/main/pydantic/_internal/_config.py

The internal `config_defaults` dict in `_internal/_config.py` lists the authoritative default for every ConfigDict key, covering every field the user asked about: extra=None (effective 'ignore'), strict=False, validate_assignment=False, validate_default=False, from_attributes=False, validate_by_alias=True, validate_by_name=False, populate_by_name=False, serialize_by_alias=False, revalidate_instances='never', frozen=False, arbitrary_types_allowed=False, use_enum_values=False, str_strip_whitespace/str_to_lower/str_to_upper=False, loc_by_alias=True, hide_input_in_errors=False.

```python
config_defaults = ConfigDict(
    title=None,
    str_to_lower=False,
    str_to_upper=False,
    str_strip_whitespace=False,
    str_min_length=0,
    str_max_length=None,
    # let the model / dataclass decide how to handle it
    extra=None,
    frozen=False,
    populate_by_name=False,
    use_enum_values=False,
    validate_assignment=False,
    arbitrary_types_allowed=False,
    from_attributes=False,
    loc_by_alias=True,
    alias_generator=None,
    model_title_generator=None,
    field_title_generator=None,
    ignored_types=(),
    allow_inf_nan=True,
    json_schema_extra=None,
    strict=False,
    revalidate_instances='never',
    ser_json_timedelta='iso8601',
    ser_json_temporal='iso8601',
    val_temporal_unit='infer',
    ser_json_bytes='utf8',
    val_json_bytes='utf8',
    ser_json_inf_nan='null',
    validate_default=False,
    validate_return=False,
    protected_namespaces=('model_validate', 'model_dump'),
    hide_input_in_errors=False,
    json_encoders=None,
    defer_build=False,
    plugin_settings=None,
    json_schema_serialization_defaults_required=False,
    json_schema_mode_override=None,
    coerce_numbers_to_str=False,
    regex_engine='rust-regex',
    validation_error_cause=False,
    use_attribute_docstrings=False,
    cache_strings=True,
    validate_by_alias=True,
    validate_by_name=False,
    serialize_by_alias=False,
    url_preserve_empty_path=False,
    polymorphic_serialization=False,
)
```

--------------------------------

### Frozen model with ConfigDict(frozen=True)

Source: https://github.com/pydantic/pydantic/blob/main/docs/concepts/models.md

Configure a Pydantic model to be immutable by setting model_config = ConfigDict(frozen=True). Attempting to change an attribute raises a ValidationError; however, mutable attributes like dicts can still be modified.

```python
from pydantic import BaseModel, ConfigDict, ValidationError


class FooBarModel(BaseModel):
    model_config = ConfigDict(frozen=True)

    a: str
    b: dict


foobar = FooBarModel(a='hello', b={'apple': 'pear'})

try:
    foobar.a = 'different'
except ValidationError as e:
    print(e)
    """
    1 validation error for FooBarModel
    a
      Instance is frozen [type=frozen_instance, input_value='different', input_type=str]
    """

print(foobar.a)
#> hello
print(foobar.b)
#> {'apple': 'pear'}
foobar.b['apple'] = 'grape'
print(foobar.b)
#> {'apple': 'grape'}
```
