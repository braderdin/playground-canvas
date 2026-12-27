# huggingface_hub — list_repo_files hf_api login upload_file

- Category: LLM_LlamaCpp_GGUF_HF
- Library ID: /huggingface/huggingface_hub
- Source: Context7 MCP

### HfApi.list_repo_files

Source: https://github.com/huggingface/huggingface_hub/blob/main/src/huggingface_hub/README.md

Lists the files in a repository.

```APIDOC
## HfApi.list_repo_files

### Description
Lists the files in a repository.

### Parameters
- **repo_id** (string) - Required - The repository ID.
- **revision** (string) - Optional - The revision to list files from.

### Returns
- **files** (list of strings) - The list of file names in the repository.

### Example
```python
from huggingface_hub import HfApi

api = HfApi()
files = api.list_repo_files("my-org/my-repo")
```
```

--------------------------------

### Upload a file with upload_file

Source: https://github.com/huggingface/huggingface_hub/blob/main/docs/source/en/quick-start.md

Uploads a local file to a repository on the Hub. Specify the local path, the destination path in the repo, and the repository id. Requires a User Access Token with write permission.

```python
>>> from huggingface_hub import HfApi
>>> api = HfApi()
>>> api.upload_file(
...     path_or_fileobj="/home/lysandre/dummy-test/README.md",
...     path_in_repo="README.md",
...     repo_id="lysandre/test-model",
... )
```

--------------------------------

### Login via CLI with hf auth login

Source: https://github.com/huggingface/huggingface_hub/blob/main/docs/source/en/quick-start.md

Run this command to authenticate with the Hub via browser. You will be prompted to open a URL, enter a short code, and approve the request. The access token is saved in your HF_HOME directory (defaults to ~/.cache/huggingface/token) and refreshed automatically.

```bash
hf auth login
```

--------------------------------

### hf auth login - interactive login

Source: https://github.com/huggingface/huggingface_hub/blob/main/docs/source/en/guides/cli.md

Run in terminal to log in to Hugging Face. If already logged in, the new token is saved alongside existing ones and becomes active; use `hf auth switch` to switch back. By default, it uses a browser flow: prints a URL and short code, then retrieves and saves an access token that expires but is refreshed automatically while in use.

```bash
>>> hf auth login
```

--------------------------------

### Authentication > Login command

Source: https://github.com/huggingface/huggingface_hub/blob/main/docs/source/en/quick-start.md

Alternatively, you can programmatically log in using [`login`] in a notebook or a script:

```py
>>> from huggingface_hub import login
>>> login()
```

The CLI uses one active token at a time. Logging in with another token makes it active while keeping previously saved tokens available to switch back to. Run `hf auth whoami` to see which account the CLI is using.
