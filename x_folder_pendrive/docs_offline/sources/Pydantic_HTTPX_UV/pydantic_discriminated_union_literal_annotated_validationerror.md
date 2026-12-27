# pydantic — discriminated union Literal Annotated validationerror

- Category: Pydantic_HTTPX_UV
- Library ID: /pydantic/pydantic
- Source: Context7 MCP

### Define discriminated unions with string discriminators

Source: https://github.com/pydantic/pydantic/blob/main/docs/concepts/unions.md

Set a common Literal field on each union model and pass the discriminator field name to Field(discriminator=...). Validation targets only the matched model, preventing error proliferation across all union members.

```python
from typing import Literal

from pydantic import BaseModel, Field, ValidationError


class Cat(BaseModel):
    pet_type: Literal['cat']
    meows: int


class Dog(BaseModel):
    pet_type: Literal['dog']
    barks: float


class Lizard(BaseModel):
    pet_type: Literal['reptile', 'lizard']
    scales: bool


class Model(BaseModel):
    pet: Cat | Dog | Lizard = Field(discriminator='pet_type')
    n: int


print(Model(pet={'pet_type': 'dog', 'barks': 3.14}, n=1))
#> pet=Dog(pet_type='dog', barks=3.14) n=1
try:
    Model(pet={'pet_type': 'dog'}, n=1)
except ValidationError as e:
    print(e)
    """
    1 validation error for Model
    pet.dog.barks
      Field required [type=missing, input_value={'pet_type': 'dog'}, input_type=dict]
    """
```

--------------------------------

### Define and validate nested discriminated unions

Source: https://github.com/pydantic/pydantic/blob/main/docs/concepts/unions.md

Combine multiple discriminator fields by creating nested Annotated union types. This enables multi-level tagged union validation across related model schemas.

```python
from typing import Annotated, Literal

from pydantic import BaseModel, Field, ValidationError


class BlackCat(BaseModel):
    pet_type: Literal['cat']
    color: Literal['black']
    black_name: str


class WhiteCat(BaseModel):
    pet_type: Literal['cat']
    color: Literal['white']
    white_name: str


Cat = Annotated[BlackCat | WhiteCat, Field(discriminator='color')]


class Dog(BaseModel):
    pet_type: Literal['dog']
    name: str


Pet = Annotated[Cat | Dog, Field(discriminator='pet_type')]


class Model(BaseModel):
    pet: Pet
    n: int


m = Model(pet={'pet_type': 'cat', 'color': 'black', 'black_name': 'felix'}, n=1)
print(m)
#> pet=BlackCat(pet_type='cat', color='black', black_name='felix') n=1
try:
    Model(pet={'pet_type': 'cat', 'color': 'red'}, n='1')
except ValidationError as e:
    print(e)
    """
    1 validation error for Model
    pet.cat
      Input tag 'red' found using 'color' does not match any of the expected tags: 'black', 'white' [type=union_tag_invalid, input_value={'pet_type': 'cat', 'color': 'red'}, input_type=dict]
    """
try:
    Model(pet={'pet_type': 'cat', 'color': 'black'}, n='1')
except ValidationError as e:
    print(e)
    """
    1 validation error for Model
    pet.cat.black.black_name
      Field required [type=missing, input_value={'pet_type': 'cat', 'color': 'black'}, input_type=dict]
    """
```

--------------------------------

### union_tag_not_found error with discriminated union

Source: https://github.com/pydantic/pydantic/blob/main/docs/errors/validation_errors.md

Raised when it is not possible to extract a discriminator value from the input. The example uses a discriminated union and catches the ValidationError to print the error type.

```python
from typing import Literal

from pydantic import BaseModel, Field, ValidationError


class BlackCat(BaseModel):
    pet_type: Literal['blackcat']


class WhiteCat(BaseModel):
    pet_type: Literal['whitecat']


class Model(BaseModel):
    cat: BlackCat | WhiteCat = Field(discriminator='pet_type')


try:
    Model(cat={'name': 'blackcat'})
except ValidationError as exc:
    print(repr(exc.errors()[0]['type']))
    #> 'union_tag_not_found'
```

--------------------------------

### Use discriminator with a field name in Pydantic

Source: https://github.com/pydantic/pydantic/blob/main/docs/concepts/fields.md

Set `discriminator` to a field name to discriminate between models in a union. The field must be present in all union members.

```python
from typing import Literal

from pydantic import BaseModel, Field


class Cat(BaseModel):
    pet_type: Literal['cat']
    age: int


class Dog(BaseModel):
    pet_type: Literal['dog']
    age: int


class Model(BaseModel):
    pet: Cat | Dog = Field(discriminator='pet_type')


print(Model.model_validate({'pet': {'pet_type': 'cat', 'age': 12}}))  # (1)!
#> pet=Cat(pet_type='cat', age=12)
```

--------------------------------

### Discriminated unions > Discriminated unions with string discriminators

Source: https://github.com/pydantic/pydantic/blob/main/docs/concepts/unions.md

Frequently, in the case of a union with multiple models, there is a common field to all members of the union
that can be used to distinguish which union case the data should be validated against.

To validate models based on that information, you can set a common field on each model of the union (`pet_type` in the example below),
typed as accepting one or multiple literal values. When defining the discriminated union type, the `discriminator` parameter of
[the `Field()` function](./fields.md) must be specified (the [`Discriminator`][pydantic.Discriminator] type can also be used).

/// version-added | v2.13
[Root models](./models.md#rootmodel-and-custom-root-types) with a [`Literal`][typing.Literal] root type can be used in place of [`Literal`][typing.Literal] types.
///
