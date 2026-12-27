# python-dotenv — load_dotenv dotenv_values find_dotenv override

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /theskumar/python-dotenv
- Source: Context7 MCP

### Load .env and read values with load_dotenv and dotenv_values

Source: https://github.com/theskumar/python-dotenv

Use load_dotenv() to read a .env file (searched upward from the calling file) into os.environ. dotenv_values() returns a dict without touching the environment; keys without a value are None. Streams are supported via the stream parameter. By default load_dotenv() does not override existing environment variables (override=False); pass override=True to override them. dotenv_values() always uses override=True semantics for variable interpolation.

```python
from dotenv import load_dotenv, dotenv_values

load_dotenv()  # reads .env (searched upward from the calling file) into os.environ

# Without touching the environment: returns a dict; keys without a value are None
config = dotenv_values(".env")  # {"USER": "foo", "EMAIL": "foo@example.org"}

# Streams are supported too:
from io import StringIO
load_dotenv(stream=StringIO("USER=foo\nEMAIL=foo@example.org"))
```

--------------------------------

### load_dotenv function signature

Source: https://github.com/theskumar/python-dotenv

Signature of the load_dotenv function. It parses a .env file and loads variables as environment variables. Returns True if at least one variable is set, else False. If both dotenv_path and stream are None, find_dotenv() is used. If PYTHON_DOTENV_DISABLED is set to a truthy value, loading is disabled and False is returned immediately. Keys with None value are skipped. Missing file raises no errors.

```python
def load_dotenv(
    dotenv_path: Optional[StrPath] = None,
    stream: Optional[IO[str]] = None,
    verbose: bool = False,
    override: bool = False,
    interpolate: bool = True,
    encoding: Optional[str] = "utf-8",
) -> bool:
```

--------------------------------

### dotenv_values

Source: https://github.com/theskumar/python-dotenv

Reads the .env file and returns a dictionary of key-value pairs. It always interpolates with override=True semantics, meaning file values take precedence over the environment.

```APIDOC
## dotenv_values

### Description
Reads the .env file and returns a dictionary of key-value pairs. It always interpolates with override=True semantics, meaning file values take precedence over the environment.

### Signature
`dotenv_values(dotenv_path=None, stream=None, verbose=False, interpolate=True, encoding="utf-8")`

### Parameters
- `dotenv_path` (Optional[StrPath]) - Optional - Path to the `.env` file; leading `~` expanded. Defaults to `None` (falls back to `find_dotenv()`).
- `stream` (Optional[IO[str]]) - Optional - `StringIO`-like stream with `.env` content.
- `verbose` (bool) - Optional - Warn when the `.env` file is missing. Defaults to `False`.
- `interpolate` (bool) - Optional - POSIX variable expansion. Defaults to `True`.
- `encoding` (Optional[str]) - Optional - Encoding used to read the file. Defaults to `"utf-8"`.

### Notes
`dotenv_values` always interpolates with `override=True` semantics (file values take precedence over the environment).
```

--------------------------------

### load_dotenv

Source: https://github.com/theskumar/python-dotenv

Loads environment variables from a .env file or stream into os.environ. This function is the primary entry point for loading dotenv files.

```APIDOC
## load_dotenv

### Description
Loads environment variables from a .env file or stream into os.environ. This function is the primary entry point for loading dotenv files.

### Parameters
#### Function Parameters
- `dotenv_path` (Optional[StrPath]) - Optional - Path to the .env file; leading ~ expanded. Default: None (then find_dotenv() with default parameters is used when stream is also None).
- `stream` (Optional[IO[str]]) - Optional - Text stream with .env content, used when dotenv_path is None. Default: None.
- `verbose` (bool) - Optional - Warn when the .env file is missing. Default: False.
- `override` (bool) - Optional - Override existing os.environ entries with .env values. Default: False.
- `interpolate` (bool) - Optional - POSIX variable expansion (${VAR}, ${VAR:-default}). Default: True.
- `encoding` (Optional[str]) - Optional - Encoding used to read the file. Default: "utf-8".

### Response
#### Return Value
- Returns False immediately without reading any file or stream when PYTHON_DOTENV_DISABLED is set to a truthy value.

```

--------------------------------

### dotenv_values

Source: https://github.com/theskumar/python-dotenv

Parses a .env file and returns its content as a dictionary. This function is part of the python-dotenv library and can be called directly by users.

```APIDOC
## dotenv_values

### Description
Parses a .env file and returns its content as a dict.

### Method
Function call

### Signature
```python
def dotenv_values(
    dotenv_path: Optional[StrPath] = None,
    stream: Optional[IO[str]] = None,
    verbose: bool = False,
    interpolate: bool = True,
    encoding: Optional[str] = "utf-8",
) -> Dict[str, Optional[str]]:
```

### Parameters
- `dotenv_path` (Optional[StrPath]) - Optional - Absolute or relative path to the .env file. A leading `~` is expanded to the user's home directory.
- `stream` (Optional[IO[str]]) - Optional - `StringIO` object with .env content, used if `dotenv_path` is `None`.
- `verbose` (bool) - Optional - Whether to output a warning if the .env file is missing.
- `interpolate` (bool) - Optional - Whether to interpolate variables using POSIX variable expansion.
- `encoding` (Optional[str]) - Optional - Encoding to be used to read the file.

### Returns
`Dict[str, Optional[str]]` — the .env content. The returned dict has `None` values for keys without values in the .env file. For example, `foo=bar` results in `{"foo": "bar"}` whereas `foo` alone results in `{"foo": None}`.

### Notes
If both `dotenv_path` and `stream` are `None`, `find_dotenv()` is used to find the .env file. Interpolation (when enabled) is performed with `override=True` semantics: file values take precedence over `os.environ`.

### Request Example
```python
from dotenv import dotenv_values

config = dotenv_values(".env")  # {"USER": "foo", "EMAIL": "foo@example.org"}
```

```python
import os
from dotenv import dotenv_values

# Layered configuration: shared + secret files, then real environment wins
config = {
    **dotenv_values(".env.shared"),
    **dotenv_values(".env.secret"),
    **os.environ,
}
```
```
