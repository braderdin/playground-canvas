# fastapi — StreamingResponse SSE BackgroundTasks UploadFile

- Category: FastAPI_Backend
- Library ID: /websites/fastapi_tiangolo
- Source: Context7 MCP

### BackgroundTasks

Source: https://fastapi.tiangolo.com/reference/background/

A collection of background tasks that will be called after a response has been sent to the client. Declare a parameter with the type BackgroundTasks in a path operation function or dependency function to schedule background tasks after the response is sent.

```APIDOC
## BackgroundTasks

### Description
A collection of background tasks that will be called after a response has been sent to the client. You can declare a parameter in a path operation function or dependency function with the type `BackgroundTasks`, and then use it to schedule the execution of background tasks after the response is sent.

### Signature
```
BackgroundTasks(tasks=None)
```

### Import
```
from fastapi import BackgroundTasks
```

### Attributes
- **func** (instance-attribute) - The function to call after the response is sent.
- **args** (instance-attribute) - Positional arguments passed to the function.
- **kwargs** (instance-attribute) - Keyword arguments passed to the function.
- **is_async** (instance-attribute) - Whether the function is an async callable.
- **tasks** (instance-attribute) - The list of background tasks.

### Example
```
from fastapi import BackgroundTasks, FastAPI

app = FastAPI()


def write_notification(email: str, message=""):
    with open("log.txt", mode="w") as email_file:
        content = f"notification for {email}: {message}"
        email_file.write(content)


@app.post("/send-notification/{email}")
async def send_notification(email: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(write_notification, email, message="some notification")
    return {"message": "Notification sent in the background"}
```
```

--------------------------------

### Server-Sent Events - `EventSourceResponse` and `ServerSentEvent` > fastapi.sse.EventSourceResponse

Source: https://fastapi.tiangolo.com/reference/sse/

Bases: `StreamingResponse`

Streaming response with `text/event-stream` media type.

Use as `response_class=EventSourceResponse` on a _path operation_ that uses `yield` to enable Server Sent Events (SSE) responses.

Works with **any HTTP method** (`GET`, `POST`, etc.), which makes it compatible with protocols like MCP that stream SSE over `POST`.

The actual encoding logic lives in the FastAPI routing layer. This class serves mainly as a marker and sets the correct `Content-Type`.

--------------------------------

### Import BackgroundTasks from fastapi

Source: https://fastapi.tiangolo.com/reference/background/

Import BackgroundTasks directly from fastapi to declare a parameter in a path operation function or dependency function.

```python
from fastapi import BackgroundTasks
```

--------------------------------

### Server-Sent Events - `EventSourceResponse` and `ServerSentEvent`

Source: https://fastapi.tiangolo.com/reference/sse/

To stream Server-Sent Events (SSE), use `yield` in your _path operation function_ and set `response_class=EventSourceResponse`.

If you need to set SSE fields like `event`, `id`, `retry`, or `comment`, you can `yield` `ServerSentEvent` objects instead of plain data.

Read more about it in the FastAPI docs for Server-Sent Events (SSE).

You can import them directly from `fastapi.sse`:

--------------------------------

### Stream SSE with FastAPI using EventSourceResponse

Source: https://fastapi.tiangolo.com/tutorial/server-sent-events/

Use `yield` in a path operation function with `response_class=EventSourceResponse` to stream SSE. Each yielded item is encoded as JSON and sent in the `data:` field of an SSE event. Declaring the return type as `AsyncIterable[Item]` enables FastAPI to validate, document, and serialize the data using Pydantic.

```python
from collections.abc import AsyncIterable, Iterable

from fastapi import FastAPI
from fastapi.sse import EventSourceResponse
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    name: str
    description: str | None


items = [
    Item(name="Plumbus", description="A multi-purpose household device."),
    Item(name="Portal Gun", description="A portal opening device."),
    Item(name="Meeseeks Box", description="A box that summons a Meeseeks."),
]


@app.get("/items/stream", response_class=EventSourceResponse)
async def sse_items() -> AsyncIterable[Item]:
    for item in items:
        yield item

# Code below omitted 👇
```

```python
from collections.abc import AsyncIterable, Iterable

from fastapi import FastAPI
from fastapi.sse import EventSourceResponse
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    name: str
    description: str | None


items = [
    Item(name="Plumbus", description="A multi-purpose household device."),
    Item(name="Portal Gun", description="A portal opening device."),
    Item(name="Meeseeks Box", description="A box that summons a Meeseeks."),
]


@app.get("/items/stream", response_class=EventSourceResponse)
async def sse_items() -> AsyncIterable[Item]:
    for item in items:
        yield item


@app.get("/items/stream-no-async", response_class=EventSourceResponse)
def sse_items_no_async() -> Iterable[Item]:
    for item in items:
        yield item


@app.get("/items/stream-no-annotation", response_class=EventSourceResponse)
async def sse_items_no_annotation():
    for item in items:
        yield item


@app.get("/items/stream-no-async-no-annotation", response_class=EventSourceResponse)
def sse_items_no_async_no_annotation():
    for item in items:
        yield item
```
