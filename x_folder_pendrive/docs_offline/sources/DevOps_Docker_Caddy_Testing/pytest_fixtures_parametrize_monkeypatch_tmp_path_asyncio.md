# pytest — fixtures parametrize monkeypatch tmp_path asyncio

- Category: DevOps_Docker_Caddy_Testing
- Library ID: /pytest-dev/pytest
- Source: Context7 MCP

### Async fixtures are not supported by pytest natively

Source: https://github.com/pytest-dev/pytest/blob/main/src/_pytest/fixtures.py

During fixture setup, if the resolved fixture is an async generator or coroutine function and no plugin handled it, pytest fails with an explicit error telling the user that async fixtures are not natively supported. This directly answers the 'async test fixtures' part of the query.

```python
    if inspect.isasyncgenfunction(fixturefunc) or inspect.iscoroutinefunction(
        fixturefunc
    ):
        auto_str = " with autouse=True" if fixturedef._autouse else ""
        fail(
            f"{request.node.name!r} requested an async fixture {request.fixturename!r}{auto_str}, "
            "with no plugin or hook that handled it. This is an error, as pytest does not natively support it.\n"
            "See: https://docs.pytest.org/en/stable/deprecations.html#sync-test-depending-on-async-fixture",
            pytrace=False,
        )
```

--------------------------------

### monkeypatch

Source: https://github.com/pytest-dev/pytest/blob/main/doc/en/builtin.rst

A convenient fixture for monkey-patching. It provides methods to modify objects, dictionaries, or os.environ. All modifications will be undone after the requesting test function or fixture has finished.

```APIDOC
## monkeypatch

### Description
A convenient fixture for monkey-patching. The fixture provides these methods to modify objects, dictionaries, or `os.environ`:

* `monkeypatch.setattr(obj, name, value, raising=True)`
* `monkeypatch.delattr(obj, name, raising=True)`
* `monkeypatch.setitem(mapping, name, value)`
* `monkeypatch.delitem(obj, name, raising=True)`
* `monkeypatch.setenv(name, value, prepend=None)`
* `monkeypatch.delenv(name, raising=True)`
* `monkeypatch.syspath_prepend(path)`
* `monkeypatch.chdir(path)`
* `monkeypatch.context()`

All modifications will be undone after the requesting test function or fixture has finished. The `raising` parameter determines if a `KeyError` or `AttributeError` will be raised if the set/deletion operation does not have the specified target.

To undo modifications done by the fixture in a contained scope, use `context()`.

### Method
Fixture

### Parameters
None

### Example
No example provided in source.
```

--------------------------------

### Fixtures reference > Built-in fixtures

Source: https://github.com/pytest-dev/pytest/blob/main/doc/en/reference/fixtures.rst

`tmp_path`
: Provide a `pathlib.Path` object to a temporary directory
  which is unique to each test function.

--------------------------------

### Parametrize a fixture factory with @pytest.fixture(params=[...])

Source: https://github.com/pytest-dev/pytest/blob/main/doc/en/funcarg_compare.rst

Use the params argument of @pytest.fixture to parametrize the factory directly. The factory is invoked once per parameter, and tests requiring the fixture run for each parameter value.

```python
@pytest.fixture(params=["mysql", "pg"])
def db(request): ...  # use request.param
```

--------------------------------

### Pytest API and builtin fixtures > monkeypatch

Source: https://github.com/pytest-dev/pytest/blob/main/doc/en/builtin.rst

monkeypatch -- .../_pytest/monkeypatch.py:35
    A convenient fixture for monkey-patching.

    The fixture provides these methods to modify objects, dictionaries, or
    :data:`os.environ`:

    * :meth:`monkeypatch.setattr(obj, name, value, raising=True) <pytest.MonkeyPatch.setattr>`
    * :meth:`monkeypatch.delattr(obj, name, raising=True) <pytest.MonkeyPatch.delattr>`
    * :meth:`monkeypatch.setitem(mapping, name, value) <pytest.MonkeyPatch.setitem>`
    * :meth:`monkeypatch.delitem(obj, name, raising=True) <pytest.MonkeyPatch.delitem>`
    * :meth:`monkeypatch.setenv(name, value, prepend=None) <pytest.MonkeyPatch.setenv>`
    * :meth:`monkeypatch.delenv(name, raising=True) <pytest.MonkeyPatch.delenv>`
    * :meth:`monkeypatch.syspath_prepend(path) <pytest.MonkeyPatch.syspath_prepend>`
    * :meth:`monkeypatch.chdir(path) <pytest.MonkeyPatch.chdir>`
    * :meth:`monkeypatch.context() <pytest.MonkeyPatch.context>`

    All modifications will be undone after the requesting test function or
    fixture has finished. The ``raising`` parameter determines if a :class:`KeyError`
    or :class:`AttributeError` will be raised if the set/deletion operation does not have the
    specified target.

    To undo modifications done by the fixture in a contained scope,
    use :meth:`context() <pytest.MonkeyPatch.context>`.
