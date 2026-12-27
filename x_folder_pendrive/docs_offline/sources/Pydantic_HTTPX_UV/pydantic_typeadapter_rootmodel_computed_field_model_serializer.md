# pydantic — TypeAdapter RootModel computed_field model_serializer

- Category: Pydantic_HTTPX_UV
- Library ID: /pydantic/pydantic
- Source: Context7 MCP

### @computed_field

Source: https://github.com/pydantic/pydantic/blob/main/docs/concepts/fields.md

The @computed_field decorator includes properties (or cached properties) when serializing a model or dataclass. The property is also included in the JSON Schema in serialization mode. It can be used to define fields computed from other fields, and supports conditional exclusion via the exclude_if parameter (added in v2.13).

```APIDOC
## @computed_field

### Description
The `@computed_field` decorator can be used to include properties (or cached properties) when serializing a model or dataclass. The property will also be included in the JSON Schema (in serialization mode).

### Method
Decorator

### Parameters
- **exclude_if** (callable) - Optional - Conditionally exclude the computed field from serialization output (added in v2.13).

### Example
```python
from pydantic import BaseModel, computed_field


class Box(BaseModel):
    width: float
    height: float
    depth: float

    @computed_field
    @property  # (1)!
    def volume(self) -> float:
        return self.width * self.height * self.depth


print(Box.model_json_schema(mode='serialization'))
"""
{
    'properties': {
        'width': {'title': 'Width', 'type': 'number'},
        'height': {'title': 'Height', 'type': 'number'},
        'depth': {'title': 'Depth', 'type': 'number'},
        'volume': {'readOnly': True, 'title': 'Volume', 'type': 'number'},
    },
    'required': ['width', 'height', 'depth', 'volume'],
    'title': 'Box',
    'type': 'object',
}
"""
```

1. If not specified, `@computed_field` will implicitly convert the method to a `@property`. However, it is preferable to explicitly use the `@property` decorator for type checking purposes.

### Example using model_dump()
```python
from pydantic import BaseModel, computed_field


class Box(BaseModel):
    width: float
    height: float
    depth: float

    @computed_field
    @property
    def volume(self) -> float:
        return self.width * self.height * self.depth


b = Box(width=1, height=2, depth=3)
print(b.model_dump())
#> {'width': 1.0, 'height': 2.0, 'depth': 3.0, 'volume': 6.0}
```

### Example with deprecated computed field
```python
from typing_extensions import deprecated

from pydantic import BaseModel, computed_field


class Box(BaseModel):
    width: float
    height: float
    depth: float

    @computed_field
    @property
    @deprecated("'volume' is deprecated")
    def volume(self) -> float:
        return self.width * self.height * self.depth
```
```

--------------------------------

### Plain model serializer with @model_serializer

Source: https://github.com/pydantic/pydantic/blob/main/docs/concepts/serialization.md

Use a plain model serializer to unconditionally customize serialization of the entire model. The return value can be any type, not just a dictionary.

```python
from pydantic import BaseModel, model_serializer


class UserModel(BaseModel):
    username: str
    password: str

    @model_serializer(mode='plain')  # (1)!
    def serialize_model(self) -> str:  # (2)!
        return f'{self.username} - {self.password}'


print(UserModel(username='foo', password='bar').model_dump())
#> foo - bar
```

--------------------------------

### The `computed_field` decorator

Source: https://github.com/pydantic/pydantic/blob/main/docs/concepts/fields.md

1. If not specified, [`@computed_field`][pydantic.fields.computed_field] will implicitly convert the method
   to a [`@property`][property]. However, it is preferable to explicitly use the [`@property`][property] decorator
   for type checking purposes.

Here's an example using the [`model_dump()`][pydantic.BaseModel.model_dump] method with a computed field:

--------------------------------

### Introduction of `TypeAdapter`

Source: https://github.com/pydantic/pydantic/blob/main/docs/migration.md

Pydantic V1 had weak support for validating or serializing non-`BaseModel` types.

To work with them, you had to either create a "root" model or use the utility functions in `pydantic.tools`
(namely, `parse_obj_as` and `schema_of`).

In Pydantic V2 this is *a lot* easier: the [`TypeAdapter`][pydantic.type_adapter.TypeAdapter] class lets you create an object
with methods for validating, serializing, and producing JSON schemas for arbitrary types.
This serves as a complete replacement for `parse_obj_as` and `schema_of` (which are now deprecated),
and also covers some of the use cases of "root" models. ([`RootModel`](concepts/models.md#rootmodel-and-custom-root-types),
[discussed above](#changes-to-pydanticbasemodel), covers the others.)

--------------------------------

### pydantic.RootModel

Source: https://github.com/pydantic/pydantic/blob/main/docs/concepts/models.md

RootModel allows defining Pydantic models with a custom root type. The root type is specified via the generic parameter, and the root value can be passed to the model's __init__ or model_validate method as the first and only argument.

```APIDOC
## pydantic.RootModel

### Description
Pydantic models can be defined with a "custom root type" by subclassing `pydantic.RootModel`. The root type can be any type supported by Pydantic, and is specified by the generic parameter to `RootModel`. The root value can be passed to the model `__init__` or `model_validate` via the first and only argument.

### Usage

```python
from pydantic import RootModel

Pets = RootModel[list[str]]
PetsByName = RootModel[dict[str, str]]


print(Pets(['dog', 'cat']))
#> root=['dog', 'cat']
print(Pets(['dog', 'cat']).model_dump_json())
#> ["dog","cat"]
print(Pets.model_validate(['dog', 'cat']))
#> root=['dog', 'cat']
print(Pets.model_json_schema())
"""
{'items': {'type': 'string'}, 'title': 'RootModel[list[str]]', 'type': 'array'}
"""

print(PetsByName({'Otis': 'dog', 'Milo': 'cat'}))
#> root={'Otis': 'dog', 'Milo': 'cat'}
print(PetsByName({'Otis': 'dog', 'Milo': 'cat'}).model_dump_json())
#> {"Otis":"dog","Milo":"cat"}
print(PetsByName.model_validate({'Otis': 'dog', 'Milo': 'cat'}))
#> root={'Otis': 'dog', 'Milo': 'cat'}
```

You can also create subclasses of the parametrized root model directly:

```python
from pydantic import RootModel


class Pets(RootModel[list[str]]):
    def describe(self) -> str:
        return f'Pets: {", ".join(self.root)}'


my_pets = Pets.model_validate(['dog', 'cat'])

print(my_pets.describe())
#> Pets: dog, cat
```
```
