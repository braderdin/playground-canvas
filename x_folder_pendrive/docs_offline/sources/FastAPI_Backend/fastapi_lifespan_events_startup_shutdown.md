# fastapi — lifespan events startup shutdown

- Category: FastAPI_Backend
- Library ID: /websites/fastapi_tiangolo
- Source: Context7 MCP

### Define lifespan async context manager with @asynccontextmanager

Source: https://fastapi.tiangolo.com/release-notes/

Use this to replace independent startup and shutdown events with a single lifespan function. The function must be decorated with @asynccontextmanager and yield control; code before yield runs on startup, after yield on shutdown. Pass the function to FastAPI(lifespan=lifespan).

```python
from contextlib import asynccontextmanager

from fastapi import FastAPI


def fake_answer_to_everything_ml_model(x: float):
    return x * 42


ml_models = {}


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Load the ML model
    ml_models["answer_to_everything"] = fake_answer_to_everything_ml_model
    yield
    # Clean up the ML models and release the resources
    ml_models.clear()


app = FastAPI(lifespan=lifespan)


@app.get("/predict")
async def predict(x: float):
    result = ml_models["answer_to_everything"](x)
    return {"result": result}
```

--------------------------------

### 0.93.0 (2023-03-07) > Features

Source: https://fastapi.tiangolo.com/release-notes/

✨ Add support for `lifespan` async context managers (superseding `startup` and `shutdown` events). Initial PR #2944 by @uSpike.

Now, instead of using independent `startup` and `shutdown` events, you can define that logic in a single function with `yield` decorated with `@asynccontextmanager` (an async context manager).

For example:

**Note**: This is the recommended way going forward, instead of using `startup` and `shutdown` events.

Read more about it in the new docs: Advanced User Guide: Lifespan Events.

--------------------------------

### Alternative Events (deprecated)

Source: https://fastapi.tiangolo.com/advanced/lifespan/

The `@app.on_event("startup")` and `@app.on_event("shutdown")` decorators are deprecated. To move setup and cleanup from two event handlers into one lifespan dependency, put setup before `yield` and cleanup after it. If you pass a `lifespan` handler to `FastAPI()`, FastAPI skips the deprecated event handlers.

--------------------------------

### lifespan

Source: https://fastapi.tiangolo.com/reference/fastapi/

A [lifespan context manager](https://fastapi.tiangolo.com/advanced/lifespan/#use-a-lifespan-context-manager)
for application startup and shutdown.

For new code, use [lifespan dependencies](https://fastapi.tiangolo.com/advanced/lifespan/).

--------------------------------

### Use a lifespan context manager

Source: https://fastapi.tiangolo.com/advanced/lifespan/

For startup and shutdown logic in FastAPI, it's recommended to use lifespan dependencies as explained above. They let your _path operations_ and other dependencies use the resources you create at startup through `Depends()`.
