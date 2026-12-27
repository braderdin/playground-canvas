# fastapi — custom exception handler status codes response_model

- Category: FastAPI_Backend
- Library ID: /websites/fastapi_tiangolo
- Source: Context7 MCP

### exception_handler(exc_class_or_status_code)

Source: https://fastapi.tiangolo.com/reference/fastapi/

Add an exception handler to the FastAPI app. This method is used as a decorator on a handler function, allowing you to register a custom handler for a specific exception class or HTTP status code. The handler function receives the request and the exception instance, and must return a Response.

```APIDOC
## exception_handler(exc_class_or_status_code)

### Description
Add an exception handler to the app. Read more about it in the FastAPI docs for Handling Errors.

### Method
exception_handler(exc_class_or_status_code)

### Parameters
- **exc_class_or_status_code** (`int | type[Exception]`) - Required - The Exception class this would handle, or a status code.

### Request Example
```python
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse


class UnicornException(Exception):
    def __init__(self, name: str):
        self.name = name


app = FastAPI()


@app.exception_handler(UnicornException)
async def unicorn_exception_handler(request: Request, exc: UnicornException):
    return JSONResponse(
        status_code=418,
        content={"message": f"Oops! {exc.name} did something. There goes a rainbow..."},
    )
```
```

--------------------------------

### Install custom exception handler with @app.exception_handler()

Source: https://fastapi.tiangolo.com/tutorial/handling-errors/

Install a custom exception handler for a custom exception using @app.exception_handler(). When a request to /unicorns/yolo raises UnicornException, the handler returns a JSON response with status code 418 and the message shown.

```python
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse


class UnicornException(Exception):
    def __init__(self, name: str):
        self.name = name


app = FastAPI()


@app.exception_handler(UnicornException)
async def unicorn_exception_handler(request: Request, exc: UnicornException):
    return JSONResponse(
        status_code=418,
        content={"message": f"Oops! {exc.name} did something. There goes a rainbow..."},
    )


@app.get("/unicorns/{name}")
async def read_unicorn(name: str):
    if name == "yolo":
        raise UnicornException(name=name)
    return {"unicorn_name": name}
```

```json
{"message": "Oops! yolo did something. There goes a rainbow..."}
```

--------------------------------

### Override request validation and HTTPException handlers with plain text responses

Source: https://fastapi.tiangolo.com/tutorial/handling-errors/

Override the default exception handlers for RequestValidationError and StarletteHTTPException to return plain text responses instead of JSON. Use this to customize error output for invalid requests and HTTP exceptions.

```python
from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.responses import PlainTextResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

app = FastAPI()


@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request, exc):
    return PlainTextResponse(str(exc.detail), status_code=exc.status_code)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc: RequestValidationError):
    message = "Validation errors:"
    for error in exc.errors():
        message += f"\nField: {error['loc']}, Error: {error['msg']}"
    return PlainTextResponse(message, status_code=400)


@app.get("/items/{item_id}")
async def read_item(item_id: int):
    if item_id == 3:
        raise HTTPException(status_code=418, detail="Nope! I don't like 3.")
    return {"item_id": item_id}
```

--------------------------------

### exception_handler example with UnicornException

Source: https://fastapi.tiangolo.com/reference/fastapi/

Example of using @app.exception_handler to handle a custom exception and return a JSONResponse with status code 418.

```python
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse


class UnicornException(Exception):
    def __init__(self, name: str):
        self.name = name


app = FastAPI()


@app.exception_handler(UnicornException)
async def unicorn_exception_handler(request: Request, exc: UnicornException):
    return JSONResponse(
        status_code=418,
        content={"message": f"Oops! {exc.name} did something. There goes a rainbow..."},
    )
```

--------------------------------

### Override the default exception handlers > Override request validation exceptions

Source: https://fastapi.tiangolo.com/tutorial/handling-errors/

When a request contains invalid data, **FastAPI** internally raises a `RequestValidationError`.

And it also includes a default exception handler for it.

To override it, import the `RequestValidationError` and use it with `@app.exception_handler(RequestValidationError)` to decorate the exception handler.

The exception handler will receive a `Request` and the exception.
