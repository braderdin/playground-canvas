# fastapi — overview tutorial quickstart

- Category: LLMS_Full_Bundles
- Library ID: /websites/fastapi_tiangolo
- Source: Context7 MCP

### Run a FastAPI example with uv run fastapi dev

Source: https://fastapi.tiangolo.com/tutorial/

Copy any tutorial example to a file named main.py, then start the development server with uv run fastapi dev. All code blocks in the tutorial are tested Python files that can be copied and used directly.

```bash
uv run fastapi dev
```

--------------------------------

### Create a FastAPI app with sync path operations

Source: https://fastapi.tiangolo.com/

Create a file main.py with a FastAPI app defining two GET endpoints: / and /items/{item_id}. The item_id is an int path parameter and q is an optional str query parameter.

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}
```

--------------------------------

### Create a FastAPI project and add fastapi[standard] with uv

Source: https://fastapi.tiangolo.com/tutorial/

Initializes a bare project, enters its directory, and adds FastAPI with the standard optional dependencies. uv add creates the .venv virtual environment, updates pyproject.toml, and writes uv.lock to lock exact package versions.

```bash
uv init awesome-project --bare
cd awesome-project
uv add "fastapi[standard]"
```

--------------------------------

### Install FastAPI with uv

Source: https://fastapi.tiangolo.com/

Install FastAPI with the standard dependencies using uv. The package name must be quoted to work in all terminals.

```bash
uv add "fastapi[standard]"
```

--------------------------------

### Create a FastAPI app with async path operations

Source: https://fastapi.tiangolo.com/

Use async def for path operations when your code uses async/await. This is an alternative to the sync version.

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
async def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}
```
