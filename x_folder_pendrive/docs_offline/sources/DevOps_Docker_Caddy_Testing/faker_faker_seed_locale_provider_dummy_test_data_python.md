# faker — Faker seed locale provider dummy test data python

- Category: DevOps_Docker_Caddy_Testing
- Library ID: /joke2k/faker
- Source: Context7 MCP

### Configuration options > Seeding configuration

Source: https://github.com/joke2k/faker/blob/master/docs/pytest-fixtures.rst

### Seeding configuration

On top of `faker_locale`, the `faker` fixture also checks if a `faker_seed` fixture is active
for a test. If there is none, a seed value of `0` will be used, and if there is one, then the
return value will be used as the seed. The important thing to remember here is this: any test that
uses the `faker` fixture, whether it returns a session-scoped or a function-scoped `Faker`
instance, is guaranteed a seeded instance. Seeding is performed independently of the instance
selection logic.

Like briefly mentioned above, defining an autouse session-scoped `faker_seed` fixture will affect
all relevant tests in the session, but if you want to use a certain seed for a specific set of tests
and just like `faker_locale`, you will just need to define and activate a `faker_seed` fixture
in the appropriate place in accordance to how `pytest` handles fixtures. For example, if you declare
this in a submodule’s `conftest.py`, the `faker` fixture will return an instance seeded using
`12345` for all relevant tests under that submodule.

```python
import pytest

@pytest.fixture(scope=any_non_session_scope,  autouse=True)
def faker_seed():
    return 12345
```

If you want to be more explicit or if you need finer control over which tests should use a different
seed, you may drop `autouse=True` and use manual injection just as you would for `faker_locale`:

```python
import pytest

@pytest.fixture(scope=any_non_session_scope)
def faker_seed():
    return 12345

def test_something(faker):
    # The faker fixture will use the session seed value
    pass

def test_something_else(faker, faker_seed):
    # The faker fixture will use the seed value 12345
    pass
```

If you need multiple different seeds for each test, or if you need to reseed halfway inside a test,
you may still explicitly call `seed_instance` as you normally would with any `Faker` instance.
Doing so will not affect other tests because of the `faker` fixture’s seeding guarantee.

```python
# Assume the active seed value is 54321 for these tests

def test_something_first(faker):
    # The faker fixture, at first, uses seed value 54321
    do_thing_a()

    # Explicit call to seed_instance
    faker.seed_instance(12345)

    # The faker fixture now uses seed value 12345
    do_thing_b()

def test_something_second(faker):
    # The faker fixture's seed value is still 54321, not 12345
    pass
```

--------------------------------

### README > Seeding the Generator

Source: https://github.com/joke2k/faker/blob/master/README.rst

When using Faker for unit testing, you will often want to generate the same
data set. For convenience, the generator also provides a ``seed()`` method,
which seeds the shared random number generator. A Seed produces the same result
when the same methods with the same version of faker are called.

.. code:: python

    from faker import Faker
    fake = Faker()
    Faker.seed(4321)

    print(fake.name())
    # 'Margaret Boehm'

Each generator can also be switched to use its own instance of ``random.Random``,
separated from the shared one, by using the ``seed_instance()`` method, which acts
the same way. For example:

.. code:: python

    from faker import Faker
    fake = Faker()
    fake.seed_instance(4321)

    print(fake.name())
    # 'Margaret Boehm'

Please note that as we keep updating datasets, results are not guaranteed to be
consistent across patch versions. If you hardcode results in your test, make sure
you pinned the version of ``Faker`` down to the patch number.

If you are using ``pytest``, you can seed the ``faker`` fixture by defining a ``faker_seed``
fixture. Please check out the `pytest fixture docs` to learn more.

--------------------------------

### Customize locale and seed with faker_session_locale and faker_seed fixtures

Source: https://github.com/joke2k/faker/blob/master/docs/pytest-fixtures.rst

Define session-scoped autouse fixtures `faker_session_locale` and `faker_seed` in your top-level `conftest.py` to change the default locale and seed. This example sets the locale to `it_IT` and seed to `12345`.

```python
import pytest

@pytest.fixture(scope='session', autouse=True)
def faker_session_locale():
    return ['it_IT']

@pytest.fixture(scope='session', autouse=True)
def faker_seed():
    return 12345
```

--------------------------------

### Seed the shared random number generator with Faker.seed()

Source: https://github.com/joke2k/faker/blob/master/docs/index.rst

Use Faker.seed(4321) to generate the same data set for unit testing. The same methods with the same version of faker produce the same result. Note that results are not guaranteed consistent across patch versions; pin the Faker version to the patch number if you hardcode results.

```python
from faker import Faker
fake = Faker()
Faker.seed(4321)

print(fake.name())
# 'Margaret Boehm'
```

--------------------------------

### Define an autouse faker_seed fixture for seeding

Source: https://github.com/joke2k/faker/blob/master/docs/pytest-fixtures.rst

Define an autouse faker_seed fixture with a non-session scope to seed the Faker instance with a specific value for all relevant tests. The faker fixture will return an instance seeded with the given value.

```python
import pytest

@pytest.fixture(scope=any_non_session_scope,  autouse=True)
def faker_seed():
    return 12345
```
