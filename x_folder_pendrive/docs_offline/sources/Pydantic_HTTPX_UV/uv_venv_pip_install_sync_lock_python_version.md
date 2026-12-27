# uv — venv pip install sync lock python version

- Category: Pydantic_HTTPX_UV
- Library ID: /astral-sh/uv
- Source: Context7 MCP

### Create virtual environment with specific Python version

Source: https://github.com/astral-sh/uv/blob/main/docs/concepts/python-versions.md

Use the --python flag with uv venv to request a specific Python version. uv will download and install the version if necessary.

```console
$ uv venv --python 3.11.6
```

--------------------------------

### Pin directory Python version using uv python pin

Source: https://github.com/astral-sh/uv/blob/main/README.md

Lock the Python version for the current working directory by writing to .python-version.

```console
$ uv python pin 3.11
Pinned `.python-version` to `3.11`
```

--------------------------------

### Sync environment with requirements.txt using uv pip sync

Source: https://github.com/astral-sh/uv/blob/main/docs/pip/compile.md

Use uv pip sync to make the environment exactly match the lockfile, removing any packages not declared. This ensures reproducibility.

```console
$ uv pip sync requirements.txt
```

--------------------------------

### Sync the environment with uv sync

Source: https://github.com/astral-sh/uv/blob/main/docs/concepts/projects/sync.md

Explicitly syncs the environment to match the lockfile. Useful for ensuring your editor has the correct versions of dependencies.

```console
$ uv sync
```

--------------------------------

### Sync locked dependencies with uv pip sync

Source: https://github.com/astral-sh/uv/blob/main/README.md

Install and synchronize packages in the active environment according to a compiled requirements.txt file.

```console
$ uv pip sync requirements.txt
Resolved 43 packages in 11ms
Installed 43 packages in 208ms
 + babel==2.15.0
 + black==24.4.2
 + certifi==2024.7.4
 ...
```
