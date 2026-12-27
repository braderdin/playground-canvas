# fastapi — HTTPException middleware CORS

- Category: FastAPI_Backend
- Library ID: /websites/fastapi_tiangolo
- Source: Context7 MCP

### Add CORSMiddleware to FastAPI with allow_origins, allow_credentials, allow_methods, allow_headers

Source: https://fastapi.tiangolo.com/tutorial/cors/

Configure CORSMiddleware in a FastAPI application to allow cross-origin requests from specified origins. The default parameters are restrictive, so you must explicitly enable origins, methods, or headers. Note that allow_origins, allow_methods, and allow_headers cannot be set to ['*'] if allow_credentials is True.

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

origins = [
    "http://localhost.tiangolo.com",
    "https://localhost.tiangolo.com",
    "http://localhost",
    "http://localhost:8080",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def main():
    return {"message": "Hello World"}
```

--------------------------------

### CORSMiddleware

Source: https://fastapi.tiangolo.com/reference/middleware/

CORSMiddleware is a middleware class provided by Starlette that adds CORS (Cross-Origin Resource Sharing) headers to responses. It can be added to a FastAPI application to control which origins, methods, and headers are allowed for cross-origin requests.

```APIDOC
## CORSMiddleware

### Description
CORSMiddleware is a middleware class provided by Starlette that adds CORS (Cross-Origin Resource Sharing) headers to responses. It can be added to a FastAPI application to control which origins, methods, and headers are allowed for cross-origin requests.

### Constructor
```python
CORSMiddleware(
    app,
    allow_origins=(),
    allow_methods=("GET",),
    allow_headers=(),
    allow_credentials=False,
    allow_origin_regex=None,
    allow_private_network=False,
    expose_headers=(),
    max_age=600,
)
```

### Parameters
- **app** (ASGIApp) - Required - The ASGI application to wrap.
- **allow_origins** (Collection[str]) - Optional - A list of origins that are allowed to make cross-origin requests. Defaults to `()`.
- **allow_methods** (Collection[str]) - Optional - A list of HTTP methods allowed for cross-origin requests. Defaults to `("GET",)`.
- **allow_headers** (Collection[str]) - Optional - A list of HTTP headers that are allowed in cross-origin requests. Defaults to `()`.
- **allow_credentials** (bool) - Optional - Indicates whether the browser should include credentials (cookies, HTTP authentication) in cross-origin requests. Defaults to `False`.
- **allow_origin_regex** (str | None) - Optional - A regex pattern to match allowed origins. Defaults to `None`.
- **allow_private_network** (bool) - Optional - Whether to allow private network access. Defaults to `False`.
- **expose_headers** (Collection[str]) - Optional - A list of headers that are safe to expose to the browser. Defaults to `()`.
- **max_age** (int) - Optional - The maximum time in seconds that the results of a preflight request can be cached. Defaults to `600`.

### Methods
#### is_allowed_origin
```python
is_allowed_origin(origin)
```
Checks if the given origin is allowed based on the configured `allow_origins` and `allow_origin_regex`.

**Parameters:**
- **origin** (str) - The origin to check.

**Returns:**
- **bool** - `True` if the origin is allowed, `False` otherwise.

### Attributes
- **app** (ASGIApp) - The wrapped ASGI application.
- **allow_origins** (Collection[str]) - The configured allowed origins.
- **allow_methods** (Collection[str]) - The configured allowed methods.
- **allow_headers** (list[str]) - The configured allowed headers, lowercased.
- **allow_all_origins** (bool) - Whether all origins are allowed (`"*"` in `allow_origins`).
- **allow_all_headers** (bool) - Whether all headers are allowed (`"*"` in `allow_headers`).
- **allow_credentials** (bool) - Whether credentials are allowed.
- **preflight_explicit_allow_origin** (bool) - Whether preflight responses should explicitly set the allowed origin.
- **allow_origin_regex** (re.Pattern | None) - The compiled regex pattern for allowed origins.
- **allow_private_network** (bool) - Whether private network access is allowed.
- **simple_headers** (dict[str, str]) - Headers to include in simple responses.
- **preflight_headers** (dict[str, str]) - Headers to include in preflight responses.
```

--------------------------------

### Use `CORSMiddleware`

Source: https://fastapi.tiangolo.com/tutorial/cors/

The default parameters used by the `CORSMiddleware` implementation are restrictive by default, so you'll need to explicitly enable particular origins, methods, or headers, in order for browsers to be permitted to use them in a Cross-Domain context.

The following arguments are supported:

- `allow_origins` - A list of origins that should be permitted to make cross-origin requests. E.g. `['https://example.org', 'https://www.example.org']`. You can use `['*']` to allow any origin.
- `allow_origin_regex` - A regex string to match against origins that should be permitted to make cross-origin requests. e.g. `'https://.*\.example\.org'`.
- `allow_methods` - A list of HTTP methods that should be allowed for cross-origin requests. Defaults to `['GET']`. You can use `['*']` to allow all standard methods.
- `allow_headers` - A list of HTTP request headers that should be supported for cross-origin requests. Defaults to `[]`. You can use `['*']` to allow all headers. The `Accept`, `Accept-Language`, `Content-Language` and `Content-Type` headers are always allowed for simple CORS requests.
- `allow_credentials` - Indicate that cookies should be supported for cross-origin requests. Defaults to `False`.

 None of `allow_origins`, `allow_methods` and `allow_headers` can be set to `['*']` if `allow_credentials` is set to `True`. All of them must be explicitly specified.

- `expose_headers` - Indicate any response headers that should be made accessible to the browser. Defaults to `[]`.

- `max_age` - Sets a maximum time in seconds for browsers to cache CORS responses. Defaults to `600`.

The middleware responds to two particular types of HTTP request...

--------------------------------

### Import CORSMiddleware from FastAPI

Source: https://fastapi.tiangolo.com/reference/middleware/

Import CORSMiddleware from FastAPI to enable CORS handling in a FastAPI application.

```python
from fastapi.middleware.cors import CORSMiddleware
```

--------------------------------

### CORSMiddleware signature

Source: https://fastapi.tiangolo.com/reference/middleware/

Signature of CORSMiddleware with default parameters. Use to configure CORS for a FastAPI app.

```python
CORSMiddleware(
    app,
    allow_origins=(),
    allow_methods=("GET",),
    allow_headers=(),
    allow_credentials=False,
    allow_origin_regex=None,
    allow_private_network=False,
    expose_headers=(),
    max_age=600,
)
```
