# pytest-asyncio — auto mode async fixture scope event_loop_policy

- Category: Testing_Mocking_LoadTest
- Library ID: /pytest-dev/pytest-asyncio
- Source: Context7 MCP

### 1.4.0 > Deprecated

Source: https://github.com/pytest-dev/pytest-asyncio/blob/main/docs/reference/changelog.rst

## [1.4.0](https://github.com/pytest-dev/pytest-asyncio/tree/1.4.0) - 2026-05-26

### Deprecated

- Overriding the *event_loop_policy* fixture is deprecated. Use the `pytest_asyncio_loop_factories` hook instead. ([#1419](https://github.com/pytest-dev/pytest-asyncio/issues/1419))

--------------------------------

### Configuration > asyncio_default_fixture_loop_scope

Source: https://github.com/pytest-dev/pytest-asyncio/blob/main/docs/reference/configuration.rst

Determines the default event loop scope of asynchronous fixtures. When this configuration option is unset, it defaults to the fixture scope. In future versions of pytest-asyncio, the value will default to `function` when unset. Possible values are: `function`, `class`, `module`, `package`, `session`, `fixture-scope`. Setting the value to `fixture-scope` makes each asynchronous fixture use an event loop whose scope matches that fixture’s scope.

--------------------------------

### Decorators

Source: https://github.com/pytest-dev/pytest-asyncio/blob/main/docs/reference/decorators/index.rst

The `@pytest_asyncio.fixture` decorator allows coroutines and async generator functions to be used as pytest fixtures.

The decorator takes all arguments supported by @pytest.fixture.
Additionally, `@pytest_asyncio.fixture` supports the *loop_scope* keyword argument, which selects the event loop in which the fixture is run (see [asyncio event loops](../../concepts.md#concepts-event-loops)).
The default event loop scope is *function* scope.
Possible loop scopes are *session,* *package,* *module,* *class,* and *function*.

The *loop_scope* of a fixture can be chosen independently from its caching *scope*.
However, the event loop scope must be larger or the same as the fixture’s caching scope.
In other words, it’s possible to reevaluate an async fixture multiple times within the same event loop, but it’s not possible to switch out the running event loop in an async fixture.

--------------------------------

### Using @pytest_asyncio.fixture with loop_scope and scope

Source: https://github.com/pytest-dev/pytest-asyncio/blob/main/docs/reference/decorators/index.rst

Shows four ways to use @pytest_asyncio.fixture: default (fresh loop per function), session loop with module scope, module loop with module scope, and module loop with function scope. The loop_scope must be larger or equal to the fixture's caching scope.

```python
import pytest_asyncio


@pytest_asyncio.fixture
async def fixture_runs_in_fresh_loop_for_every_function(): ...


@pytest_asyncio.fixture(loop_scope="session", scope="module")
async def fixture_runs_in_session_loop_once_per_module(): ...


@pytest_asyncio.fixture(loop_scope="module", scope="module")
async def fixture_runs_in_module_loop_once_per_module(): ...


@pytest_asyncio.fixture(loop_scope="module")
async def fixture_runs_in_module_loop_once_per_function(): ...

```

--------------------------------

### How to migrate from pytest-asyncio v0.23

Source: https://github.com/pytest-dev/pytest-asyncio/blob/main/docs/how-to-guides/migrate_from_0_23.rst

1. Explicitly set the *loop_scope* of async fixtures by replacing occurrences of `@pytest.fixture(scope="…")` and `@pytest_asyncio.fixture(scope="…")` with `@pytest_asyncio.fixture(loop_scope="…", scope="…")` such that *loop_scope* and *scope* are the same. If you use auto mode, resolve all import errors from missing imports of *pytest_asyncio*. If your async fixtures all use the same *loop_scope*, you may choose to set the *asyncio_default_fixture_loop_scope* configuration option to that loop scope, instead.
