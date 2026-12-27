# pytest-asyncio — pytest.mark.asyncio fixture event_loop

- Category: DevOps_Docker_Caddy_Testing
- Library ID: /pytest-dev/pytest-asyncio
- Source: Context7 MCP

### Define a module-scoped async fixture and test with loop_scope

Source: https://github.com/pytest-dev/pytest-asyncio/blob/main/docs/how-to-guides/change_fixture_loop.rst

Use the loop_scope='module' argument to pytest_asyncio.fixture to make the fixture run in a module-scoped event loop. The test also uses pytest.mark.asyncio(loop_scope='module') to ensure it runs in the same loop, and asserts that the fixture's loop is the running loop.

```python
import asyncio

import pytest

import pytest_asyncio


@pytest_asyncio.fixture(loop_scope="module")
async def current_loop():
    return asyncio.get_running_loop()


@pytest.mark.asyncio(loop_scope="module")
async def test_runs_in_module_loop(current_loop):
    assert current_loop is asyncio.get_running_loop()
```

--------------------------------

### How to migrate from pytest-asyncio v0.21

Source: https://github.com/pytest-dev/pytest-asyncio/blob/main/docs/how-to-guides/migrate_from_0_21.rst

1. If your test suite re-implements the *event_loop* fixture, make sure the fixture implementations don’t do anything besides creating a new asyncio event loop, yielding it, and closing it.
2. Convert all synchronous test cases requesting the *event_loop* fixture to asynchronous test cases.
3. Convert all synchronous fixtures requesting the *event_loop* fixture to asynchronous fixtures.
4. Remove the *event_loop* argument from all asynchronous test cases in favor of `event_loop = asyncio.get_running_loop()`.
5. Remove the *event_loop* argument from all asynchronous fixtures in favor of `event_loop = asyncio.get_running_loop()`.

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

### How to migrate from pytest-asyncio v0.21

Source: https://github.com/pytest-dev/pytest-asyncio/blob/main/docs/how-to-guides/migrate_from_0_21.rst

Go through all re-implemented *event_loop* fixtures in your test suite one by one, starting with the the fixture with the deepest nesting level and take note of the fixture scope:

1. For all tests and fixtures affected by the re-implemented *event_loop* fixture, configure the *loop_scope* for async tests and fixtures to match the *event_loop* fixture scope. This can be done for each test and fixture individually using either the `pytest.mark.asyncio(loop_scope="…")` marker for async tests or `@pytest_asyncio.fixture(loop_scope="…")` for async fixtures. Alternatively, you can set the default loop scope for fixtures using the [asyncio_default_fixture_loop_scope](../reference/configuration.md#configuration-asyncio-default-fixture-loop-scope) configuration option. Snippets to mark all tests with the same *asyncio* marker, thus sharing the same loop scope, are present in the how-to section of the documentation. Depending on the homogeneity of your test suite, you may want a mixture of explicit decorators and default settings.
2. Remove the re-implemented *event_loop* fixture.

--------------------------------

### Markers > `pytest.mark.asyncio`

Source: https://github.com/pytest-dev/pytest-asyncio/blob/main/docs/reference/markers/index.rst

## `pytest.mark.asyncio`

A coroutine or async generator with this marker is treated as a test function by pytest.
The marked function is executed as an asyncio task in the event loop provided by pytest-asyncio.

Multiple async tests in a single class or module can be marked in different ways:

decorator

pytestmark

The `pytest.mark.asyncio` marker can be omitted entirely in [*auto mode*](../../concepts.html#auto-mode) where the *asyncio* marker is added automatically to *async* test functions.

By default, each test runs in its own asyncio event loop.
Multiple tests can share the same event loop by providing a *loop_scope* keyword argument to the *asyncio* mark.
The supported scopes are *function*, *class*, *module*, *package*, and *session*.

The following code example provides a shared event loop for all tests in `TestClassScopedLoop`:

Similar to class-scoped event loops, a module-scoped loop is provided when setting mark’s scope to *module*:

Subpackages do not share the loop with their parent package.

Tests marked with *session* scope share the same event loop, even if the tests exist in different packages.

The `pytest.mark.asyncio` marker also accepts a `loop_factories` keyword argument to select a subset of configured event loop factories for a test. If `loop_factories` contains names not available from the hook, those test variants are skipped.
