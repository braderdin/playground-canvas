# uv — uv run uv add uv tool uv python script metadata

- Category: Pydantic_HTTPX_UV
- Library ID: /astral-sh/uv
- Source: Context7 MCP

### Declare dependencies and run single-file scripts

Source: https://github.com/astral-sh/uv/blob/main/README.md

Declare inline metadata dependencies for a single-file script using uv add --script and execute it in an isolated environment with uv run.

```console
$ echo 'import requests; print(requests.get("https://astral.sh"))' > example.py

$ uv add --script example.py requests
Updated `example.py`
```

```console
$ uv run example.py
Reading inline script metadata from: example.py
Installed 5 packages in 12ms
<Response [200]>
```

--------------------------------

### Add dependencies to a script with uv add --script

Source: https://github.com/astral-sh/uv/blob/main/docs/guides/scripts.md

Use `uv add --script` to declare dependencies for a script. This updates the inline metadata with the specified packages.

```console
$ uv add --script example.py 'requests<3' 'rich'
```

--------------------------------

### Declare dependencies in script with uv shebang

Source: https://github.com/astral-sh/uv/blob/main/docs/guides/scripts.md

Use inline metadata to declare dependencies and Python version requirements. The script uses `httpx` to fetch a URL.

```python
#!/usr/bin/env -S uv run --script
#
# /// script
# requires-python = ">=3.12"
# dependencies = ["httpx"]
# ///

import httpx

print(httpx.get("https://example.com"))
```

--------------------------------

### Declaring script dependencies

Source: https://github.com/astral-sh/uv/blob/main/docs/guides/scripts.md

The inline metadata format allows the dependencies for a script to be declared in the script itself.

uv supports adding and updating inline script metadata for you. Use `uv add --script` to declare the
dependencies for the script:

This will add a `script` section at the top of the script declaring the dependencies using TOML:

--------------------------------

### Features > Scripts

Source: https://github.com/astral-sh/uv/blob/main/docs/getting-started/features.md

Executing standalone Python scripts, e.g., `example.py`.

- `uv run`: Run a script.
- `uv add --script`: Add a dependency to a script.
- `uv remove --script`: Remove a dependency from a script.

See the [guide on running scripts](../guides/scripts.md) to get started.
