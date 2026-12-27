# fastapi — staticfiles jinja2templates redirectresponse htmlresponse

- Category: FastAPI_Backend
- Library ID: /websites/fastapi_tiangolo
- Source: Context7 MCP

### Render a Jinja2 template with Jinja2Templates and TemplateResponse

Source: https://fastapi.tiangolo.com/advanced/templates/

Use Jinja2Templates to render HTML templates in a FastAPI path operation. Declare a Request parameter and pass it to TemplateResponse along with the template name and context. The response_class=HTMLResponse informs the docs UI that the response is HTML.

```python
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")


templates = Jinja2Templates(directory="templates")


@app.get("/items/{id}", response_class=HTMLResponse)
async def read_item(request: Request, id: str):
    return templates.TemplateResponse(
        request=request, name="item.html", context={"id": id}
    )
```

--------------------------------

### RedirectResponse signature and source

Source: https://fastapi.tiangolo.com/reference/responses/

Signature and source code for RedirectResponse. Creates a redirect response with default status code 307 and sets the Location header.

```python
RedirectResponse(
    url, status_code=307, headers=None, background=None
)
```

```python
def __init__(
    self,
    url: str | URL,
    status_code: int = 307,
    headers: Mapping[str, str] | None = None,
    background: BackgroundTask | None = None,
) -> None:
    super().__init__(content=b"", status_code=status_code, headers=headers, background=background)
    self.headers["location"] = quote(str(url), safe=":/%#?=@[]!$&'()*+,;")
```

--------------------------------

### Return a RedirectResponse directly

Source: https://fastapi.tiangolo.com/advanced/custom-response/

Return a RedirectResponse directly to redirect to a URL. Uses a 307 status code by default.

```python
from fastapi import FastAPI
from fastapi.responses import RedirectResponse

app = FastAPI()


@app.get("/typer")
async def redirect_typer():
    return RedirectResponse("https://typer.tiangolo.com")
```

--------------------------------

### Use RedirectResponse as response_class

Source: https://fastapi.tiangolo.com/advanced/custom-response/

Use RedirectResponse as the response_class and return the URL directly. The default status code is 307.

```python
from fastapi import FastAPI
from fastapi.responses import RedirectResponse

app = FastAPI()


@app.get("/fastapi", response_class=RedirectResponse)
async def redirect_fastapi():
    return "https://fastapi.tiangolo.com"
```

--------------------------------

### RedirectResponse

Source: https://fastapi.tiangolo.com/advanced/custom-response/

Returns an HTTP redirect. Uses a 307 status code (Temporary Redirect) by default. You can return a RedirectResponse directly, or use it in the response_class parameter. You can also use the status_code parameter combined with the response_class parameter.

```APIDOC
## RedirectResponse

### Description
Returns an HTTP redirect. Uses a 307 status code (Temporary Redirect) by default.

You can return a `RedirectResponse` directly:

### Request Example
```python
from fastapi import FastAPI
from fastapi.responses import RedirectResponse

app = FastAPI()


@app.get("/typer")
async def redirect_typer():
    return RedirectResponse("https://typer.tiangolo.com")
```

---

Or you can use it in the `response_class` parameter:

### Request Example
```python
from fastapi import FastAPI
from fastapi.responses import RedirectResponse

app = FastAPI()


@app.get("/fastapi", response_class=RedirectResponse)
async def redirect_fastapi():
    return "https://fastapi.tiangolo.com"
```

If you do that, then you can return the URL directly from your _path operation_ function.

In this case, the `status_code` used will be the default one for the `RedirectResponse`, which is `307`.

---

You can also use the `status_code` parameter combined with the `response_class` parameter:

### Request Example
```python
from fastapi import FastAPI
from fastapi.responses import RedirectResponse

app = FastAPI()


@app.get("/pydantic", response_class=RedirectResponse, status_code=302)
async def redirect_pydantic():
    return "https://docs.pydantic.dev/"
```
```
