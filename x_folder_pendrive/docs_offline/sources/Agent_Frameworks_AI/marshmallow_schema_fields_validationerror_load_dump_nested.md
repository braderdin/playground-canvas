# marshmallow — Schema fields ValidationError load dump nested

- Category: Agent_Frameworks_AI
- Library ID: /marshmallow-code/marshmallow
- Source: Context7 MCP

### Catch ValidationError from Schema.load

Source: https://github.com/marshmallow-code/marshmallow/blob/dev/docs/quickstart.rst

Shows how to catch ValidationError when loading invalid data. The error messages and valid_data attributes are printed; the email field has built-in validation.

```python
from marshmallow import ValidationError

try:
    result = UserSchema().load({"name": "John", "email": "foo"})
except ValidationError as err:
    print(err.messages)  # => {"email": ['"foo" is not a valid email address.']}
    print(err.valid_data)  # => {"name": "John"}
```

--------------------------------

### Schema.load

Source: https://github.com/marshmallow-code/marshmallow/blob/dev/docs/quickstart.rst

Deserializes input data to an object and raises a ValidationError if invalid data are passed. The errors dictionary is available in the exception's messages attribute, and correctly deserialized data in valid_data.

```APIDOC
## Schema.load

### Description
Deserializes input data to an object and raises a ValidationError if invalid data are passed. The errors dictionary is available in the exception's messages attribute, and correctly deserialized data in valid_data.

### Method
load

### Parameters
#### Request Body
- **data** (dict) - Required - The data to deserialize.

### Response
#### Success Response
- **result** (object) - The deserialized object.

#### Error Response
- **ValidationError** - Raised when invalid data are passed. Contains `messages` and `valid_data` attributes.

### Request Example
```python
from marshmallow import ValidationError

try:
    result = UserSchema().load({"name": "John", "email": "foo"})
except ValidationError as err:
    print(err.messages)  # => {"email": ['"foo" is not a valid email address.']}
    print(err.valid_data)  # => {"name": "John"}
```
```

--------------------------------

### Partial loading with nested schemas

Source: https://github.com/marshmallow-code/marshmallow/blob/dev/docs/nesting.rst

Defines strict schemas with required fields and uses partial=True in load to allow missing fields. The output shows that the author is empty and title is present, demonstrating that partial loading applies to nested schemas.

```python
class UserSchemaStrict(Schema):
    name = fields.String(required=True)
    email = fields.Email()
    created_at = fields.DateTime(required=True)


class BlogSchemaStrict(Schema):
    title = fields.String(required=True)
    author = fields.Nested(UserSchemaStrict, required=True)


schema = BlogSchemaStrict()
blog = {"title": "Something Completely Different", "author": {}}
result = schema.load(blog, partial=True)
pprint(result)
# {'author': {}, 'title': 'Something Completely Different'}
```

--------------------------------

### Self-nesting schema with callable and dump output

Source: https://github.com/marshmallow-code/marshmallow/blob/dev/docs/nesting.rst

Nest a schema within itself by passing a callable that returns an instance of the same schema. The 'exclude' argument prevents infinite recursion. The output shows the serialized result with nested friends and employer.

```python
class UserSchema(Schema):
    name = fields.String()
    email = fields.Email()
    # Use the 'exclude' argument to avoid infinite recursion
    employer = fields.Nested(lambda: UserSchema(exclude=("employer", "friends")))
    friends = fields.List(
        fields.Nested(lambda: UserSchema(exclude=("employer", "friends")))
    )


user = User("Steve", "steve@example.com")
user.friends.append(User("Mike", "mike@example.com"))
user.friends.append(User("Joe", "joe@example.com"))
user.employer = User("Dirk", "dirk@example.com")
result = UserSchema().dump(user)
pprint(result, indent=2)
# {
#     "name": "Steve",
#     "email": "steve@example.com",
#     "friends": [
#         {
#             "name": "Mike",
#             "email": "mike@example.com",
#             "friends": [],
#             "employer": null
#         },
#         {
#             "name": "Joe",
#             "email": "joe@example.com",
#             "friends": [],
#             "employer": null
#         }
#     ],
#     "employer": {
#         "name": "Dirk",
#         "email": "dirk@example.com",
#         "friends": []
#     }
# }
```

--------------------------------

### Nested.__init__

Source: https://github.com/marshmallow-code/marshmallow/blob/dev/docs/marshmallow.fields.rst

Initializes a Nested field that allows nesting a Schema inside a field. It accepts the nested schema and options for only, exclude, many, and unknown.

```APIDOC
## Nested.__init__

### Description
Initializes a Nested field that allows nesting a Schema inside a field.

### Method
Constructor

### Signature
```python
Nested(nested: Schema | SchemaMeta | str | dict[str, Field] | typing.Callable[[], Schema | SchemaMeta | str | dict[str, Field]], *, only: types.StrSequenceOrSet | None = None, exclude: types.StrSequenceOrSet = (), many: bool | None = None, unknown: types.UnknownOption | None = None, **kwargs: Unpack[_BaseFieldKwargs])
```

### Parameters
- **nested** (Schema | SchemaMeta | str | dict[str, Field] | Callable) - Required - The nested schema, schema class, string, dict, or callable returning a schema.
- **only** (types.StrSequenceOrSet | None) - Optional - Fields to include.
- **exclude** (types.StrSequenceOrSet) - Optional - Fields to exclude.
- **many** (bool | None) - Optional - Whether the nested field is a collection.
- **unknown** (types.UnknownOption | None) - Optional - Behavior for unknown fields.
- **kwargs** (Unpack[_BaseFieldKwargs]) - Optional - Additional field keyword arguments.
```
