# factory-boy — Factory Faker SubFactory LazyAttribute build create

- Category: Profiling_Debug_Testing_Adv
- Library ID: /factoryboy/factory_boy
- Source: Context7 MCP

### factory.LazyAttribute

Source: https://github.com/factoryboy/factory_boy/blob/master/docs/reference.rst

The LazyAttribute declaration computes a value for a factory field based on the object being built. It takes a method (usually a lambda) that accepts the object as sole argument and returns a value.

```APIDOC
## factory.LazyAttribute

### Description
A declaration that computes a value for a factory field based on the object being built. The method should accept the object as sole argument and return a value.

### Usage
```python
class UserFactory(factory.Factory):
    class Meta:
        model = User

    username = 'john'
    email = factory.LazyAttribute(lambda o: '%s@example.com' % o.username)
```

### Parameters
- **method_to_call** (callable) - Required - A method that accepts the object being built and returns a value.

### Notes
- The object passed is a `builder.Resolver`, not an instance of the target class.

```

--------------------------------

### Define associations with factory.SubFactory

Source: https://github.com/factoryboy/factory_boy/blob/master/docs/index.rst

Defines a factory with a SubFactory field that creates an associated UserFactory object. The associated object's strategy is used: PostFactory() saves both the Post and its author, while PostFactory.build() builds both without saving.

```python
class PostFactory(factory.Factory):
    class Meta:
        model = models.Post

    author = factory.SubFactory(UserFactory)
```

```python
# Builds and saves a User and a Post
>>> post = PostFactory()
>>> post.id is None  # Post has been 'saved'
False
>>> post.author.id is None  # post.author has been saved
False

# Builds but does not save a User, and then builds but does not save a Post
>>> post = PostFactory.build()
>>> post.id is None
True
>>> post.author.id is None
True
```

--------------------------------

### SubFactory strategy behavior with create and build

Source: https://github.com/factoryboy/factory_boy/blob/master/README.rst

Shows how the associated object's strategy is used: create saves both, build saves neither.

```python
# Builds and saves a User and a Post
>>> post = PostFactory()
>>> post.id is None  # Post has been 'saved'
False
>>> post.author.id is None  # post.author has been saved
False

# Builds but does not save a User, and then builds but does not save a Post
>>> post = PostFactory.build()
>>> post.id is None
True
>>> post.author.id is None
True
```

--------------------------------

### Standard factory and SubFactory usage

Source: https://github.com/factoryboy/factory_boy/blob/master/docs/reference.rst

Defines UserFactory and CompanyFactory, where CompanyFactory uses SubFactory to create an owner. Shows overriding the subfactory's first_name.

```python
# A standard factory
class UserFactory(factory.Factory):
    class Meta:
        model = User

    # Various fields
    first_name = 'John'
    last_name = factory.Sequence(lambda n: 'D%se' % ('o' * n))  # De, Doe, Dooe, Doooe, ...
    email = factory.LazyAttribute(lambda o: '%s.%s@example.org' % (o.first_name.lower(), o.last_name.lower()))

# A factory for an object with a 'User' field
class CompanyFactory(factory.Factory):
    class Meta:
        model = Company

    name = factory.Sequence(lambda n: 'FactoryBoyz' + 'z' * n)

    # Let's use our UserFactory to create that user, and override its first name.
    owner = factory.SubFactory(UserFactory, first_name='Jack')
```

--------------------------------

### Declarations > LazyAttribute

Source: https://github.com/factoryboy/factory_boy/blob/master/docs/reference.rst

The [`LazyAttribute`](#factory.LazyAttribute) is a simple yet extremely powerful building brick
for extending a [`Factory`](#factory.Factory).

It takes as argument a method to call (usually a lambda); that method should
accept the object being built as sole argument, and return a value.

```python
class UserFactory(factory.Factory):
    class Meta:
        model = User

    username = 'john'
    email = factory.LazyAttribute(lambda o: '%s@example.com' % o.username)
```

```pycon
>>> u = UserFactory()
>>> u.email
'john@example.com'

>>> u = UserFactory(username='leo')
>>> u.email
'leo@example.com'
```

The object passed to [`LazyAttribute`](#factory.LazyAttribute) is not an instance of the target class,
but instead a `builder.Resolver`: a temporary container that computes
the value of all declared fields.
