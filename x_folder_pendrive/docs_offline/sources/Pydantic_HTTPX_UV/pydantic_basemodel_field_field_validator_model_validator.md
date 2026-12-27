# pydantic — BaseModel Field field_validator model_validator

- Category: Pydantic_HTTPX_UV
- Library ID: /pydantic/pydantic
- Source: Context7 MCP

### Validate field using @field_validator decorator

Source: https://github.com/pydantic/pydantic/blob/main/docs/concepts/validators.md

Applies the @field_validator decorator to a class method with mode='after' to enforce validation rules on a field. The 'after' mode is the default and can be omitted.

```python
from pydantic import BaseModel, ValidationError, field_validator


class Model(BaseModel):
    number: int

    @field_validator('number', mode='after')  # (1)!
    @classmethod
    def is_even(cls, value: int) -> int:
        if value % 2 == 1:
            raise ValueError(f'{value} is not an even number')
        return value  # (2)!


try:
    Model(number=1)
except ValidationError as err:
    print(err)
    """
    1 validation error for Model
    number
      Value error, 1 is not an even number [type=value_error, input_value=1, input_type=int]
    """
```

--------------------------------

### Define before validator using @field_validator decorator

Source: https://github.com/pydantic/pydantic/blob/main/docs/concepts/validators.md

Use the @field_validator decorator with mode='before' to transform raw inputs before standard validation occurs. Pydantic continues to validate the returned value against the specified field type.

```python
from typing import Any

from pydantic import BaseModel, ValidationError, field_validator


class Model(BaseModel):
    numbers: list[int]

    @field_validator('numbers', mode='before')
    @classmethod
    def ensure_list(cls, value: Any) -> Any:  # (1)!
        if not isinstance(value, list):  # (2)!
            return [value]
        else:
            return value


print(Model(numbers=2))
#> numbers=[2]
try:
    Model(numbers='str')
except ValidationError as err:
    print(err)  # (3)!
    """
    1 validation error for Model
    numbers.0
      Input should be a valid integer, unable to parse string as an integer [type=int_parsing, input_value='str', input_type=str]
    """
```

--------------------------------

### Apply validation across multiple fields with field_validator

Source: https://github.com/pydantic/pydantic/blob/main/docs/concepts/validators.md

Use the @field_validator decorator to apply a single validator method to multiple fields at once before or after parsing.

```python
from pydantic import BaseModel, field_validator


class Model(BaseModel):
    f1: str
    f2: str

    @field_validator('f1', 'f2', mode='before')
    @classmethod
    def capitalize(cls, value: str) -> str:
        return value.capitalize()
```

--------------------------------

### Validate nested fields using outer model @model_validator

Source: https://github.com/pydantic/pydantic/blob/main/docs/examples/custom_validators.md

Use an after model validator on the parent class to validate child model fields against parent fields. Raises a ValueError if a nested user password matches forbidden passwords defined on the organization.

```python
from typing_extensions import Self

from pydantic import BaseModel, ValidationError, model_validator


class User(BaseModel):
    username: str
    password: str


class Organization(BaseModel):
    forbidden_passwords: list[str]
    users: list[User]

    @model_validator(mode='after')
    def validate_user_passwords(self) -> Self:
        """Check that user password is not in forbidden list. Raise a validation error if a forbidden password is encountered."""
        for user in self.users:
            current_pw = user.password
            if current_pw in self.forbidden_passwords:
                raise ValueError(
                    f'Password {current_pw} is forbidden. Please choose another password for user {user.username}.'
                )
        return self


data = {
    'forbidden_passwords': ['123'],
    'users': [
        {'username': 'Spartacat', 'password': '123'},
        {'username': 'Iceburgh', 'password': '87'},
    ],
}
try:
    org = Organization(**data)
except ValidationError as e:
    print(e)
    """
    1 validation error for Organization
      Value error, Password 123 is forbidden. Please choose another password for user Spartacat. [type=value_error, input_value={'forbidden_passwords': [...gh', 'password': '87'}]}, input_type=dict]
    """
```

--------------------------------

### Define wrap validator with @field_validator mode='wrap'

Source: https://github.com/pydantic/pydantic/blob/main/docs/concepts/validators.md

Use @field_validator with mode='wrap' to receive the target value and the ValidatorFunctionWrapHandler callable. This allows running code before, after, or in place of standard validation.

```python
from typing import Any

from typing import Annotated

from pydantic import BaseModel, Field, ValidationError, ValidatorFunctionWrapHandler, field_validator


class Model(BaseModel):
    my_string: Annotated[str, Field(max_length=5)]

    @field_validator('my_string', mode='wrap')
    @classmethod
    def truncate(cls, value: Any, handler: ValidatorFunctionWrapHandler) -> str:
        try:
            return handler(value)
        except ValidationError as err:
            if err.errors()[0]['type'] == 'string_too_long':
                return handler(value[:5])
            else:
                raise


print(Model(my_string='abcde'))
#> my_string='abcde'
print(Model(my_string='abcdef'))
#> my_string='abcde'
```
