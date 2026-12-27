# fastapi — APIRouter prefix tags dependencies responses

- Category: FastAPI_Backend
- Library ID: /websites/fastapi_tiangolo
- Source: Context7 MCP

### Create an APIRouter with prefix, tags, dependencies, and responses in app/routers/items.py

Source: https://fastapi.tiangolo.com/tutorial/bigger-applications/

Use APIRouter to group path operations for items, applying common prefix, tags, dependencies, and responses. The router includes endpoints for listing items, getting a single item, and updating an item with custom tags and responses.

```python
from fastapi import APIRouter, Depends, HTTPException

from ..dependencies import get_token_header

router = APIRouter(
    prefix="/items",
    tags=["items"],
    dependencies=[Depends(get_token_header)],
    responses={404: {"description": "Not found"}},
)


fake_items_db = {"plumbus": {"name": "Plumbus"}, "gun": {"name": "Portal Gun"}}


@router.get("/")
async def read_items():
    return fake_items_db


@router.get("/{item_id}")
async def read_item(item_id: str):
    if item_id not in fake_items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"name": fake_items_db[item_id]["name"], "item_id": item_id}


@router.put(
    "/{item_id}",
    tags=["custom"],
    responses={403: {"description": "Operation forbidden"}},
)
async def update_item(item_id: str):
    if item_id != "plumbus":
        raise HTTPException(
            status_code=403, detail="You can only update the item: plumbus"
        )
    return {"item_id": item_id, "name": "The great Plumbus"}
```

--------------------------------

### APIRouter

Source: https://fastapi.tiangolo.com/reference/fastapi/

The APIRouter class allows you to define path operations and include them in a FastAPI application. It supports configuration options such as dependencies, responses, deprecated status, and more.

```APIDOC
## APIRouter

### Description

`APIRouter` is a class for creating modular route handlers. It provides a way to group path operations and include them in a FastAPI app with a common prefix, tags, dependencies, and other settings.

### Parameters

- **prefix** (str) - Optional - An optional path prefix for all routes in this router.
- **tags** (list[str]) - Optional - A list of tags for all path operations in this router.
- **dependencies** (Sequence[Dependency]) - Optional - A list of dependencies for all path operations in this router, declared with `Depends()` or `Annotated[T, Depends(dependency_function)]`.
- **responses** (dict[int | str, dict[str, Any]]) - Optional - Additional responses to be shown in OpenAPI.
- **deprecated** (bool) - Optional - Mark all the path operations in this router as deprecated.
- **include_in_schema** (bool) - Optional - Include (or not) all the path operations in this router in the generated OpenAPI schema. Defaults to `True`.
- **default_response_class** (type[Response]) - Optional - Default response class to be used for the path operations in this router. Defaults to `JSONResponse`.
- **callbacks** (list[BaseRoute]) - Optional - List of path operations that will be used as OpenAPI callbacks.
- **generate_unique_id_function** (Callable[[routing.APIRoute], str]) - Optional - Customize the function used to generate unique IDs for the path operations shown in the generated OpenAPI.

### Example

```python
from fastapi import Depends, FastAPI

from .dependencies import get_token_header
from .internal import admin

app = FastAPI()

app.include_router(
    admin.router,
    dependencies=[Depends(get_token_header)],
)
```

```python
from fastapi import FastAPI

from .internal import old_api

app = FastAPI()

app.include_router(
    old_api.router,
    deprecated=True,
)
```

```python
from fastapi import FastAPI

from .internal import old_api

app = FastAPI()

app.include_router(
    old_api.router,
    include_in_schema=False,
)
```

```python
from fastapi import FastAPI
from fastapi.responses import ORJSONResponse

from .internal import old_api

app = FastAPI()

app.include_router(
    old_api.router,
    default_response_class=ORJSONResponse,
)
```
```

--------------------------------

### Another module with `APIRouter`

Source: https://fastapi.tiangolo.com/tutorial/bigger-applications/

As the path of each _path operation_ has to start with `/`, like in:

```
@router.get("/{item_id}")
async def read_item(item_id: str): ...
```

...the prefix must not include a final `/`.

So, the prefix in this case is `/items`.

We can also add a list of `tags` and extra `responses` that will be applied to all the _path operations_ included in this router.

And we can add a list of `dependencies` that will be added to all the _path operations_ in the router and will be executed/solved for each request made to them.

Tip

Note that, much like dependencies in _path operation decorators_, no value will be passed to your _path operation function_.

The end result is that the item paths are now:

- `/items/`
- `/items/{item_id}`

...as we intended.

- They will be marked with a list of tags that contain a single string `"items"`.
 - These "tags" are especially useful for the automatic interactive documentation systems (using OpenAPI).
- All of them will include the predefined `responses`.
- All these _path operations_ will have the list of `dependencies` evaluated/executed before them.
 - If you also declare dependencies in a specific _path operation_, **they will be executed too**.
 - The router dependencies are executed first, then the `dependencies` in the decorator, and then the normal parameter dependencies.
 - You can also add `Security` dependencies with `scopes`.

Tip

Having `dependencies` in the `APIRouter` can be used, for example, to require authentication for a whole group of _path operations_. Even if the dependencies are not added individually to each one of them.

Tip

The `prefix`, `tags`, `responses`, and `dependencies` parameters are (as in many other cases) just a feature from **FastAPI** to help you avoid code duplication.

--------------------------------

### APIRouter class > fastapi.APIRouter

Source: https://fastapi.tiangolo.com/reference/apirouter/

| PARAMETER | DESCRIPTION |
| --- | --- |
| `prefix` | An optional path prefix for the router.<br>**TYPE:** `str` **DEFAULT:** `''` |
| `tags` | A list of tags to be applied to all the _path operations_ in this router.<br>It will be added to the generated OpenAPI (e.g. visible at `/docs`).<br>Read more about it in the FastAPI docs for Path Operation Configuration.<br>**TYPE:** `list[str | Enum] | None` **DEFAULT:** `None` |
| `dependencies` | A list of dependencies for all _path operations_ in this router, declared with `Depends()` or `Annotated[T, Depends(dependency_function)]`.<br>Read more about it in the FastAPI docs for Bigger Applications - Multiple Files.<br>**TYPE:** `Sequence[Dependency] | None` **DEFAULT:** `None` |
| `default_response_class` | The default response class to be used.<br>Read more in the FastAPI docs for Custom Response - HTML, Stream, File, others.<br>**TYPE:** `type[Response]` **DEFAULT:** `Default(JSONResponse)` |
| `responses` | Additional responses to be shown in OpenAPI.<br>It will be added to the generated OpenAPI (e.g. visible at `/docs`).<br>Read more about it in the FastAPI docs for Additional Responses in OpenAPI.<br>And in the FastAPI docs for Bigger Applications.<br>**TYPE:** `dict[int | str, dict[str, Any]] | None` **DEFAULT:** `None` |
| `callbacks` | OpenAPI callbacks that should apply to all _path operations_ in this router.<br>It will be added to the generated OpenAPI (e.g. visible at `/docs`).<br>Read more about it in the FastAPI docs for OpenAPI Callbacks.<br>**TYPE:** `list[BaseRoute] | None` **DEFAULT:** `None` |
| `routes` | **Note**: you probably shouldn't use this parameter, it is inherited from Starlette and supported for compatibility.<br>---<br>A list of routes to serve incoming HTTP and WebSocket requests.<br>**TYPE:** `list[BaseRoute] | None` **DEFAULT:** `None` |
| `redirect_slashes` | Whether to detect and redirect slashes in URLs when the client doesn't use the same format.<br>**TYPE:** `bool` **DEFAULT:** `True` |
| `default` | Default function handler for this router. Used to handle 404 Not Found errors.<br>**TYPE:** `ASGIApp | None` **DEFAULT:** `None` |
| `dependency_overrides_provider` | Only used internally by FastAPI to handle dependency overrides.<br>You shouldn't need to use it. It normally points to the `FastAPI` app object.<br>**TYPE:** `Any | None` **DEFAULT:** `None` |
| `route_class` | Custom route (_path operation_) class to be used by this router.<br>Read more about it in the FastAPI docs for Custom Request and APIRoute class.<br>**TYPE:** `type[APIRoute]` **DEFAULT:** `APIRoute` |
| `on_startup` | A list of startup event handler functions.<br>For new code, use lifespan dependencies.<br>**TYPE:** `Sequence[Callable[[], Any]] | None` **DEFAULT:** `None` |
| `on_shutdown` | A list of shutdown event handler functions.<br>For new code, use lifespan dependencies.<br>**TYPE:** `Sequence[Callable[[], Any]] | None` **DEFAULT:** `None` |
| `lifespan` | A lifespan context manager for application startup and shutdown.<br>For new code, use lifespan dependencies.<br>**TYPE:** `Lifespan[Any] | None` **DEFAULT:** `None` |
| `deprecated` | Mark all _path operations_ in this router as deprecated.<br>It will be added to the generated OpenAPI (e.g. visible at `/docs`).<br>Read more about it in the FastAPI docs for Path Operation Configuration.<br>**TYPE:** `bool | None` **DEFAULT:** `None` |

--------------------------------

### Create FastAPI app with global dependencies and include routers

Source: https://fastapi.tiangolo.com/tutorial/bigger-applications/

Use this in app/main.py to tie together the application. It declares a global dependency get_query_token and includes the users, items, and admin routers, with the admin router using a prefix, tags, and its own dependency.

```python
from fastapi import Depends, FastAPI

from .dependencies import get_query_token, get_token_header
from .internal import admin
from .routers import items, users

app = FastAPI(dependencies=[Depends(get_query_token)])


app.include_router(users.router)
app.include_router(items.router)
app.include_router(
    admin.router,
    prefix="/admin",
    tags=["admin"],
    dependencies=[Depends(get_token_header)],
    responses={418: {"description": "I'm a teapot"}},
)


@app.get("/")
async def root():
    return {"message": "Hello Bigger Applications!"}
```
