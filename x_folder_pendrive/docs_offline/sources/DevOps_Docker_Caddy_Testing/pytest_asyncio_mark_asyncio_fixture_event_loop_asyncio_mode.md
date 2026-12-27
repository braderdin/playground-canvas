# pytest-asyncio — mark.asyncio fixture event_loop asyncio_mode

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

--------------------------------

### Set asyncio_mode to auto via pytest.ini

Source: https://github.com/pytest-dev/pytest-asyncio/blob/main/docs/reference/configuration.rst

Sets the asyncio_mode configuration option in the pytest configuration file to auto. If the mode is also set via the command line, the command-line option takes precedence. If no mode is specified, it defaults to strict.

```ini
# pytest.ini
[pytest]
asyncio_mode = auto
```

--------------------------------

### Configuration > asyncio_mode

Source: https://github.com/pytest-dev/pytest-asyncio/blob/main/docs/reference/configuration.rst

The pytest-asyncio mode can be set by the `asyncio_mode` configuration option in the [configuration file](https://docs.pytest.org/en/latest/reference/customize.html):

```ini
# pytest.ini
[pytest]
asyncio_mode = auto
```

The value can also be set via the `--asyncio-mode` command-line option:

```bash
$ pytest tests --asyncio-mode=strict
```

If the asyncio mode is set in both the pytest configuration file and the command-line option, the command-line option takes precedence. If no asyncio mode is specified, the mode defaults to strict.

--------------------------------

### Configure strict mode with asyncio_mode = "strict"

Source: https://github.com/pytest-dev/pytest-asyncio/blob/main/docs/concepts.rst

Sets pytest-asyncio to strict mode, the default. Only tests with the asyncio marker and fixtures decorated with @pytest_asyncio.fixture are handled. Use this mode when supporting multiple async libraries.

```toml
[tool.pytest.ini_options]
asyncio_mode = "strict"
```
