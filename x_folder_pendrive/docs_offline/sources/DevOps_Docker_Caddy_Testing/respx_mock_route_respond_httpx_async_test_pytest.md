# respx — mock route respond httpx async test pytest

- Category: DevOps_Docker_Caddy_Testing
- Library ID: /lundberg/respx
- Source: Context7 MCP

### pytest: Async test with respx.mock decorator

Source: https://github.com/lundberg/respx/blob/master/docs/examples.md

Uses `@respx.mock` decorator on an async test to mock a GET request to `https://example.org/`, asserting the route was called and response status is 200. Requires `httpx` and `respx`.

```python
import httpx
import respx


@respx.mock
async def test_async_decorator():
    async with httpx.AsyncClient() as client:
        route = respx.get("https://example.org/")
        response = await client.get("https://example.org/")
        assert route.called
        assert response.status_code == 200
```

--------------------------------

### Decorator with local state and injected respx_mock reference (async)

Source: https://github.com/lundberg/respx

Use the @mock decorator with base_url to create a local MockRouter and inject the respx_mock fixture into the test function. The router is active only within the decorated function, and routes are added via respx_mock.get().

```python
import httpx
from respx import mock


@mock(base_url="https://foo.bar")
async def test_example(respx_mock):
    respx_mock.get("/baz/", name="index").mock(return_value=httpx.Response(204))
    async with httpx.AsyncClient() as client:
        response = await client.get("https://foo.bar/baz/")
    assert respx_mock["index"].called
    assert response.status_code == 204
```

--------------------------------

### pytest: Async test with respx.mock context manager

Source: https://github.com/lundberg/respx/blob/master/docs/examples.md

Uses `async with respx.mock` to mock a GET request inside an async test, asserting the route was called and response status is 200. Requires `httpx` and `respx`.

```python
import httpx
import respx


async def test_async_ctx_manager():
    async with respx.mock:
        async with httpx.AsyncClient() as client:
            route = respx.get("https://example.org/")
            response = await client.get("https://example.org/")
            assert route.called
            assert response.status_code == 200
```

--------------------------------

### Route.respond()

Source: https://github.com/lundberg/respx/blob/master/docs/api.md

Shortcut for creating and mocking an HTTPX Response with various content options. Returns the Route instance.

```APIDOC
## Route.respond()

### Description
Shortcut for creating and mocking an HTTPX Response.

### Method
respond

### Signature
route.respond(*status_code=200, headers=None, cookies=None, content=None, text=None, html=None, json=None, stream=None, content_type=None)

### Parameters
#### Parameters
- **status_code** (int) - Optional - Response status code to mock. Default: 200.
- **headers** (dict | Sequence[tuple[str, str]]) - Optional - Response headers to mock.
- **cookies** (dict | Sequence[tuple[str, str]] | Sequence[SetCookie]) - Optional - Response cookies to mock as Set-Cookie headers.
- **content** (bytes | str | Iterable[bytes]) - Optional - Response raw content to mock.
- **text** (str) - Optional - Response text content to mock, with automatic content-type header added.
- **html** (str) - Optional - Response HTML content to mock, with automatic content-type header added.
- **json** (Any) - Optional - Response JSON content to mock, with automatic content-type header added.
- **stream** (Iterable[bytes]) - Optional - Response stream to mock.
- **content_type** (str) - Optional - Response Content-Type header to mock.

### Returns
- **Route** - The Route instance.
```

--------------------------------

### Async test with error handling

Source: https://github.com/lundberg/respx

Async test using `@pytest.mark.respx(base_url="https://foo.bar")` and `httpx.AsyncClient`. Mocks a route with `side_effect=httpx.ConnectError("down")` and verifies the error message and that the named route "flaky" was called.

```python
import httpx
import pytest


@pytest.mark.respx(base_url="https://foo.bar")
async def test_async(respx_mock):
    respx_mock.get("/flaky/", name="flaky").mock(
        side_effect=httpx.ConnectError("down")
    )
    async with httpx.AsyncClient() as client:
        try:
            await client.get("https://foo.bar/flaky/")
        except httpx.ConnectError as error:
            assert str(error) == "down"
    assert respx_mock["flaky"].called
```
