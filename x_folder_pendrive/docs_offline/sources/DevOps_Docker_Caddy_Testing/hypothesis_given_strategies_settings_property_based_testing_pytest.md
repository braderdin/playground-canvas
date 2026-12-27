# hypothesis — given strategies settings property based testing pytest

- Category: DevOps_Docker_Caddy_Testing
- Library ID: /hypothesisworks/hypothesis
- Source: Context7 MCP

### Configure a single test with @settings

Source: https://github.com/hypothesisworks/hypothesis/blob/master/hypothesis/docs/tutorial/settings.rst

Use the @settings decorator to configure a single test. It can be placed before or after @given; both are equivalent.

```python
from hypothesis import given, settings, strategies as st

@given(st.integers())
@settings(max_examples=200)
def runs_200_times_instead_of_100(n):
    pass
```

--------------------------------

### settings

Source: https://github.com/hypothesisworks/hypothesis/blob/master/hypothesis/docs/reference/api.rst

A settings object controls various aspects of test behavior. It can be applied as a decorator to a test function, passed to settings.register_profile, or used as a parent to another settings object.

```APIDOC
## settings

### Description
A settings object controls various aspects of test behavior. It can be applied as a decorator to a test function, passed to settings.register_profile, or used as a parent to another settings object.

### Constructor
```python
class settings(metaclass=settingsMeta)
    def __init__(self, parent: Optional['settings']=None, *, max_examples: int=not_set, derandomize: bool=not_set, database: Optional['ExampleDatabase']=not_set, verbosity: 'Verbosity'=not_set, phases: Collection['Phase']=not_set, stateful_step_count: int=not_set, report_multiple_bugs: bool=not_set, suppress_health_check: Collection['HealthCheck']=not_set, deadline: int | float | datetime.timedelta | None=not_set, print_blob: bool=not_set, backend: str=not_set)
```

### Parameters
- **parent** (Optional['settings']) - Optional - Parent settings object for attribute inheritance.
- **max_examples** (int) - Optional - Maximum number of satisfying test cases to consider before stopping.
- **derandomize** (bool) - Optional - If True, seed Hypothesis' random number generator using a hash of the test function.
- **database** (Optional['ExampleDatabase']) - Optional - An instance of ExampleDatabase for saving and loading failing test cases.
- **verbosity** ('Verbosity') - Optional - Control the verbosity level of Hypothesis messages.
- **phases** (Collection['Phase']) - Optional - Control which phases should be run.
- **stateful_step_count** (int) - Optional - Number of steps to run in stateful testing.
- **report_multiple_bugs** (bool) - Optional - Whether to report multiple bugs.
- **suppress_health_check** (Collection['HealthCheck']) - Optional - Health checks to suppress.
- **deadline** (int | float | datetime.timedelta | None) - Optional - Per-test-case deadline.
- **print_blob** (bool) - Optional - Whether to print the blob.
- **backend** (str) - Optional - Backend to use.

### Notes
Settings objects are immutable once created. Attributes not specified inherit from the parent or the current settings profile.

### Built-in Profiles
Two built-in profiles exist: `default` and `ci`. The `default` profile is active by default, unless the `CI` environment variable is set, in which case `ci` is active. The attributes of the currently active profile can be retrieved with `settings()`.

```python
default = settings.register_profile(
    "default",
    max_examples=100,
    derandomize=False,
    database=not_set,  # see settings.database for default behavior
    verbosity=Verbosity.normal,
    phases=tuple(Phase),
    stateful_step_count=50,
    report_multiple_bugs=True,
    suppress_health_check=(),
    deadline=duration(milliseconds=200),
    print_blob=False,
    backend="hypothesis",
)

ci = settings.register_profile(
    "ci",
    parent=default,
    derandomize=True,
    deadline=None,
    database=None,
    print_blob=True,
    suppress_health_check=[HealthCheck.too_slow],
)
```

You can replace either built-in profile with `settings.register_profile`:

```python
# run more examples in CI
settings.register_profile(
    "ci",
    settings.get_profile("ci"),
    max_examples=1000,
)
```
```

--------------------------------

### Configuring test settings > Configuring a single test

Source: https://github.com/hypothesisworks/hypothesis/blob/master/hypothesis/docs/tutorial/settings.rst

Hypothesis lets you configure the default behavior of a test using the `@settings` decorator. You can use settings to configure how many `test cases` Hypothesis generates, how Hypothesis replays `failing test cases`, and the verbosity level of the test, among others.

Using `@settings` on a single test looks like this:

```python
from hypothesis import given, settings, strategies as st

@given(st.integers())
@settings(max_examples=200)
def runs_200_times_instead_of_100(n):
    pass
```

You can put `@settings` either before or after `@given`. Both are equivalent.

--------------------------------

### Configuring test settings > Changing settings across your test suite

Source: https://github.com/hypothesisworks/hypothesis/blob/master/hypothesis/docs/tutorial/settings.rst

In addition to configuring individual test functions with `@settings`, you can configure test behavior across your test suite using a settings profile. This might be useful for creating a development settings profile which runs fewer test cases, or a settings profile in CI which connects to a separate database.

To create a settings profile, use `settings.register_profile`:

```python
from hypothesis import HealthCheck, settings

settings.register_profile("fast", max_examples=10)
```

You can place this code in any file which gets loaded before your tests get run. This includes an `__init__.py` file in the test directory or any of the test files themselves. If using pytest, the standard location to place this code is in a `confest.py` file (though an `__init__.py` or test file will also work).

Note that registering a new profile will not affect tests until it is loaded with `settings.load_profile`:

```python
from hypothesis import HealthCheck, settings

settings.register_profile("fast", max_examples=10)

# any tests executed before loading this profile will still use the
# default active profile of 100 test cases.

settings.load_profile("fast")

# any tests executed after this point will use the active fast
# profile of 10 test cases.
```

There is no limit to the number of settings profiles you can create. Hypothesis creates a profile called `"default"`, which is active by default. You can also explicitly make it active at any time using `settings.load_profile("default")`, if for instance you wanted to revert a custom profile you had previously loaded.

--------------------------------

### Basic property-based test with Hypothesis

Source: https://github.com/hypothesisworks/hypothesis/blob/master/website/content/2017-03-09-hypothesis-for-researchers.md

Defines a test that checks that sorting a list twice is idempotent. Uses the @given decorator with a strategy for lists of integers. The test function is a normal function that can be run by pytest or called directly.

```python
from hypothesis import given, strategies as st


@given(st.lists(st.integers()))
def test_sort_is_idempotent(ls):
    sort1 = sorted(ls)
    assert sorted(sort1) == sort1
```

```python
if __name__ == "__main__":
    test_sort_is_idempotent()
```
