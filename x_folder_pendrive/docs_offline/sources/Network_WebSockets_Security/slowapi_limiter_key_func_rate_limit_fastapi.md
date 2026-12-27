# slowapi — Limiter key_func rate limit fastapi

- Category: Network_WebSockets_Security
- Library ID: /laurents/slowapi
- Source: Context7 MCP

### FastAPI rate limiting example

Source: https://github.com/laurents/slowapi/blob/master/docs/index.md

Sets up a FastAPI app with slowapi rate limiting. The route decorator must be above the limit decorator. The /home and /mars endpoints each allow 5 requests per minute.

```python
    from fastapi import FastAPI, Request, Response
    from slowapi import Limiter, _rate_limit_exceeded_handler
    from slowapi.util import get_remote_address
    from slowapi.errors import RateLimitExceeded

    limiter = Limiter(key_func=get_remote_address)
    app = FastAPI()
    app.state.limiter = limiter
    app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

    # Note: the route decorator must be above the limit decorator, not below it
    @app.get("/home")
    @limiter.limit("5/minute")
    async def home(request: Request):
        return Response("test")

    @app.get("/mars")
    @limiter.limit("5/minute")
    async def mars(request: Request, response: Response):
        return {"key": "value"}
```

--------------------------------

### Limiter.limit

Source: https://github.com/laurents/slowapi

Decorator factory that applies a rate limit to a single route function. It supports dynamic limits, per-method scoping, custom key functions, costs, and error messages.

```APIDOC
## Limiter.limit

### Description
Decorator factory that applies a rate limit to a single route function. It supports dynamic limits, per-method scoping, custom key functions, costs, and error messages.

### Method
Decorator

### Signature
```python
def limit(
    self,
    limit_value: StrOrCallableStr,
    key_func: Optional[Callable[..., str]] = None,
    per_method: bool = False,
    methods: Optional[List[str]] = None,
    error_message: Optional[str] = None,
    exempt_when: Optional[Callable[..., bool]] = None,
    cost: Union[int, Callable[..., int]] = 1,
    override_defaults: bool = True,
) -> Callable:
```

### Parameters
- **limit_value** (StrOrCallableStr) - Required - Rate-limit string (e.g. `"5/minute"`, `"2/second; 10 per minute; 20/hour"`) or a callable returning one (dynamic limit). Multiple limits separated by `;` are each applied.
- **key_func** (Optional[Callable[..., str]]) - Optional (default: `None`) - Key function for this limit; defaults to the `Limiter`'s `key_func`. May accept a `Request` argument — `__evaluate_limits` inspects the signature and passes the request if it declares a `request` parameter.
- **per_method** (bool) - Optional (default: `False`) - Sub-categorize the limit by HTTP method (the method is appended to the scope: `"%s:%s" % (scope, method)`).
- **methods** (Optional[List[str]]) - Optional (default: `None`) - Only limits requests whose `request.method.lower()` is in this list.
- **error_message** (Optional[str]) - Optional (default: `None`) - Overrides the `detail` of the raised `RateLimitExceeded`; may be a callable returning the message.
- **exempt_when** (Optional[Callable[..., bool]]) - Optional (default: `None`) - Callable returning `True` to exempt a request from this limit. If it takes exactly one parameter, the `Request` is passed to it.
- **cost** (Union[int, Callable[..., int]]) - Optional (default: `1`) - Cost of one hit; a callable receives the `Request`.
- **override_defaults** (bool) - Optional (default: `True`) - When `False`, the default limits are still applied on top of this route limit.

### Returns
`Callable` — a decorator for a route function (sync or async). The wrapped function must declare a `request` (or `websocket`) parameter, or an `Exception('No "request" or "websocket" argument on function ...')` is raised at decoration time.

Wrapper behavior (per call, only when `self.enabled`):
1. Resolves the `Request` from the decorated function's `request` parameter (kwarg or positional). Raises `Exception("parameter \`request\` must be an instance of starlette.requests.Request")` if it is not a `Request`.
2. If `auto_check` and `request.state._rate_limiting_complete` is not set: calls `self._check_request_limit(request, func, False)` and sets the flag, so middleware will not re-check.
3. Calls the wrapped function.
4. If enabled: passes the returned `Response` (or, when the function returns a non-`Response` value such as a dict, the `response` kwarg — the FastAPI `response: Response` parameter pattern) to `self._inject_headers` with `request.state.view_rate_limit`.

### Raises
- `Exception` if the decorated function has no `request`/`websocket` parameter.
- `Exception` if the resolved request object is not a `starlette.requests.Request`.
- `RateLimitExceeded` when a limit is exceeded (see [errors.md](../errors.md)).
- Any exception from the storage backend, unless swallowed.

### Request Example
```python
from fastapi import FastAPI, Request, Response
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
app = FastAPI()
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Route decorator must be ABOVE the limit decorator.
@app.get("/home")
@limiter.limit("5/minute")
async def homepage(request: Request):
    return "test"

# Shared key function, per-method scoping, custom cost, custom error message.
def hit_cost(request: Request) -> int:
    return len(request.state.payload) if hasattr(request.state, "payload") else 1

@app.post("/upload")
@limiter.limit("100/hour", per_method=True, cost=hit_cost,
              error_message="Upload quota exceeded")
async def upload(request: Request):
    return {"ok": True}

# Recovery pattern: your own exception handler instead of the default one.
@app.exception_handler(RateLimitExceeded)
async def rate_limit_handler(request: Request, exc: RateLimitExceeded):
    return JSONResponse(status_code=429,
                        content={"error": f"slow down: {exc.detail}"},
                        headers={"Retry-After": "60"})
```
```

--------------------------------

### Example usage of @limiter.limit

Source: https://github.com/laurents/slowapi

Complete example showing how to apply `@limiter.limit` to FastAPI routes. The route decorator must be above the limit decorator. Includes a custom key function, per-method scoping, custom cost, custom error message, and a custom exception handler for `RateLimitExceeded`.

```python
from fastapi import FastAPI, Request, Response
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
app = FastAPI()
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Route decorator must be ABOVE the limit decorator.
@app.get("/home")
@limiter.limit("5/minute")
async def homepage(request: Request):
    return "test"

# Shared key function, per-method scoping, custom cost, custom error message.
def hit_cost(request: Request) -> int:
    return len(request.state.payload) if hasattr(request.state, "payload") else 1

@app.post("/upload")
@limiter.limit("100/hour", per_method=True, cost=hit_cost,
              error_message="Upload quota exceeded")
async def upload(request: Request):
    return {"ok": True}

# Recovery pattern: your own exception handler instead of the default one.
@app.exception_handler(RateLimitExceeded)
async def rate_limit_handler(request: Request, exc: RateLimitExceeded):
    return JSONResponse(status_code=429,
                        content={"error": f"slow down: {exc.detail}"},
                        headers={"Retry-After": "60"})
```

--------------------------------

### get_remote_address usage example with Limiter

Source: https://github.com/laurents/slowapi

Example showing how to use get_remote_address as the key_func for a Limiter instance. Import get_remote_address from slowapi.util.

```python
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
```

--------------------------------

### Key function dispatch: passes Request if key_func declares a `request` parameter

Source: https://github.com/laurents/slowapi/blob/master/slowapi/extension.py

In Limiter.__evaluate_limits, the key function's signature is inspected at request time: if it declares a `request` parameter, the Starlette Request object is passed to it; otherwise it is called with no arguments. The call is synchronous (no `await`), so async key functions are never awaited (using one would yield a coroutine as the key), and the request body/form (which require awaiting) cannot be read in the key function — only synchronous request data such as headers is usable. This directly answers that a custom key function receiving the request is supported, while async key_func / body-form reads are not.


```python
            if "request" in inspect.signature(lim.key_func).parameters.keys():
                limit_key = lim.key_func(request)
            else:
                limit_key = lim.key_func()

```
