# schemathesis — from_uri from_asgi openapi fuzz testing pytest

- Category: Profiling_Debug_Testing_Adv
- Library ID: /schemathesis/schemathesis
- Source: Context7 MCP

### FastAPI (ASGI) setup with schemathesis.openapi.from_asgi

Source: https://github.com/schemathesis/schemathesis/blob/master/docs/guides/python-apps.md

Loads an OpenAPI schema directly from a FastAPI app and parametrizes a test that calls and validates each case. Save as test_api.py and run pytest test_api.py.

```python
from fastapi import FastAPI
import schemathesis

app = FastAPI()


@app.get("/users")
async def get_users():
    return [{"id": 1, "name": "Alice"}]


# Load schema directly from the app
schema = schemathesis.openapi.from_asgi("/openapi.json", app)


@schema.parametrize()
def test_api(case):
    case.call_and_validate()

```

--------------------------------

### `from_asgi` binds a schema to an ASGI app

Source: https://github.com/schemathesis/schemathesis/blob/master/src/schemathesis/openapi/loaders.py

Binding a schema to an ASGI application is done through the dedicated `from_asgi(path, app)` loader: it fetches the schema document from the app's endpoint and passes `app=app` down to `_from_dict`, which stores the app on the resulting schema. This is the supported way to bind a schema to an ASGI app, not via `from_dict`.

```python
def from_asgi(path: str, app: Any, *, config: SchemathesisConfig | None = None, **kwargs: Any) -> OpenApiSchema:
    """Load OpenAPI schema from an ASGI application.

    Args:
        path: Relative URL path to the OpenAPI schema endpoint (e.g., "/openapi.json")
        app: ASGI application instance
        config: Custom configuration. If `None`, uses auto-discovered config
        **kwargs: Additional request parameters passed to the ASGI test client

    Example:
        ```python
        from fastapi import FastAPI
        import schemathesis

        app = FastAPI()
        schema = schemathesis.openapi.from_asgi("/openapi.json", app)
        ```

    """
    from schemathesis.python import asgi

    require_relative_url(path)
    with inside_application(), asgi.get_client(app) as client, django.explain_disallowed_host(app, host=asgi.HOST):
        response = load_from_url(client.get, url=path, **kwargs)
    content_type = detect_content_type(headers=response.headers, path=path)
    schema = load_content(decode_lossy(response.content, response.encoding), content_type)
    return _from_dict(schema, config=config, stringify=False, app=app, location=path)
```

--------------------------------

### schemathesis.openapi.from_asgi

Source: https://github.com/schemathesis/schemathesis/blob/master/docs/reference/python.md

Load an OpenAPI schema from an ASGI application. This function returns an OpenApiSchema object.

```APIDOC
## `schemathesis.openapi.from_asgi`

### Description
Load OpenAPI schema from an ASGI application.

### Signature
```python
def from_asgi(path: str, app: Any, *, config: SchemathesisConfig | None=None, **kwargs: Any) -> OpenApiSchema
```

### Parameters
- `path` (str) - Required - The path to the schema within the application.
- `app` (Any) - Required - The ASGI application.
- `config` (SchemathesisConfig | None) - Optional - Configuration for the schema.
- `**kwargs` (Any) - Optional - Additional keyword arguments.

### Returns
- `OpenApiSchema` - The loaded OpenAPI schema.
```

--------------------------------

### Deferred schema discovery with from_fixture

Source: https://github.com/schemathesis/schemathesis/blob/master/docs/explanations/pytest.md

Use schemathesis.pytest.from_fixture when you need pytest fixtures for schema setup. Schema loading happens during test execution, not import time. Test output uses pytest subtests instead of parametrization, and --collect-only shows one item per test function because operations are discovered lazily.

```python
@pytest.fixture
def api_schema(database):
    return schemathesis.openapi.from_asgi("/openapi.json", app)


schema = schemathesis.pytest.from_fixture("api_schema")


@schema.parametrize()
def test_api(case):
    case.call_and_validate()
```

--------------------------------

### Custom ASGI test client with module-scoped fixture

Source: https://github.com/schemathesis/schemathesis/blob/master/docs/guides/python-apps.md

Creates a shared ASGIClient for state like cookies or headers. Use a module-scoped fixture to avoid Hypothesis FailedHealthCheck from function scope. ASGIClient is a requests.Session subclass.

```python
import pytest
from fastapi import FastAPI
import schemathesis
from schemathesis.python.asgi import ASGIClient

app = FastAPI()


@app.get("/users")
async def get_users():
    return [{"id": 1, "name": "Alice"}]


schema = schemathesis.openapi.from_asgi("/openapi.json", app)


@pytest.fixture(scope="module")
def client():
    with ASGIClient(app) as client:
        yield client


@schema.parametrize()
def test_api_with_session(case, client):
    case.call_and_validate(session=client)

```
