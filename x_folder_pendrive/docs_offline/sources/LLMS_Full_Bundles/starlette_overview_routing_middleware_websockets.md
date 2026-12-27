# starlette — overview routing middleware websockets

- Category: LLMS_Full_Bundles
- Library ID: /kludex/starlette
- Source: Context7 MCP

### WebSocket Routing

Source: https://github.com/kludex/starlette/blob/main/docs/routing.md

When working with WebSocket endpoints, you should use `WebSocketRoute` instead of the usual `Route`.

Path parameters, and reverse URL lookups for `WebSocketRoute` work the same as HTTP `Route`, which can be found in the HTTP [Route](#http-routing) section above.

--------------------------------

### WebSocketRoute usage with async functions

Source: https://github.com/kludex/starlette/blob/main/docs/routing.md

Use WebSocketRoute for WebSocket endpoints. Path parameters and reverse URL lookups work like HTTP Route. The endpoint can be an async function accepting a single websocket argument or a class implementing the ASGI interface.

```python
from starlette.applications import Starlette
from starlette.routing import WebSocketRoute


async def websocket_index(websocket):
    await websocket.accept()
    await websocket.send_text("Hello, websocket!")
    await websocket.close()


async def websocket_user(websocket):
    name = websocket.path_params["name"]
    await websocket.accept()
    await websocket.send_text(f"Hello, {name}")
    await websocket.close()


routes = [
    WebSocketRoute("/", endpoint=websocket_index),
    WebSocketRoute("/{name}", endpoint=websocket_user),
]

app = Starlette(routes=routes)
```

--------------------------------

### Applying middleware to groups of routes

Source: https://github.com/kludex/starlette/blob/main/docs/middleware.md

The `Route` and `WebSocketRoute` classes also accept a `middleware` argument, which allows you to apply middleware to a single route:

```python
from starlette.applications import Starlette
from starlette.middleware import Middleware
from starlette.middleware.gzip import GZipMiddleware
from starlette.routing import Route


routes = [
    Route(
        "/example",
        endpoint=...,
        middleware=[Middleware(GZipMiddleware)]
    )
]

app = Starlette(routes=routes)
```

--------------------------------

### Applying middleware to groups of routes

Source: https://github.com/kludex/starlette/blob/main/docs/middleware.md

You can also apply middleware to the `Router` class, which allows you to apply middleware to a group of routes:

```python
from starlette.applications import Starlette
from starlette.middleware import Middleware
from starlette.middleware.gzip import GZipMiddleware
from starlette.routing import Route, Router


routes = [
    Route("/example", endpoint=...),
    Route("/another", endpoint=...),
]

router = Router(routes=routes, middleware=[Middleware(GZipMiddleware)])
```

--------------------------------

### WebSocketRoute

Source: https://github.com/kludex/starlette/blob/main/docs/routing.md

WebSocketRoute is used to define WebSocket endpoints in Starlette. It supports path parameters and reverse URL lookups similar to HTTP Route.

```APIDOC
## WebSocketRoute

### Description
WebSocketRoute is used to define WebSocket endpoints in Starlette. It supports path parameters and reverse URL lookups similar to HTTP Route.

### Usage
```python
from starlette.applications import Starlette
from starlette.routing import WebSocketRoute


async def websocket_index(websocket):
    await websocket.accept()
    await websocket.send_text("Hello, websocket!")
    await websocket.close()


async def websocket_user(websocket):
    name = websocket.path_params["name"]
    await websocket.accept()
    await websocket.send_text(f"Hello, {name}")
    await websocket.close()


routes = [
    WebSocketRoute("/", endpoint=websocket_index),
    WebSocketRoute("/{name}", endpoint=websocket_user),
]

app = Starlette(routes=routes)
```

### Parameters
- **path** (str) - Required - The URL path for the WebSocket endpoint.
- **endpoint** (callable or class) - Required - An async function that accepts a single `websocket` argument, or a class that implements the ASGI interface (e.g., Starlette's `WebSocketEndpoint`).

### Notes
- Path parameters are accessible via `websocket.path_params`.
- Reverse URL lookups work the same as HTTP `Route`.
```
