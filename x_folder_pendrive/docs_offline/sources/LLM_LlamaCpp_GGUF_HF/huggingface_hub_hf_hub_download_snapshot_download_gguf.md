# huggingface_hub — hf_hub_download snapshot_download gguf

- Category: LLM_LlamaCpp_GGUF_HF
- Library ID: /huggingface/huggingface_hub
- Source: Context7 MCP

### Use the Python library > Download files

Source: https://github.com/huggingface/huggingface_hub/blob/main/README.md

Download a single file

```py
from huggingface_hub import hf_hub_download

hf_hub_download(repo_id="zai-org/GLM-5.2", filename="config.json")
```

Or an entire repository

```py
from huggingface_hub import snapshot_download

snapshot_download("sentence-transformers/all-MiniLM-L6-v2")
```

Files will be downloaded in a local cache folder. More details in [this guide](https://huggingface.co/docs/huggingface_hub/en/guides/manage-cache).

--------------------------------

### snapshot_download

Source: https://github.com/huggingface/huggingface_hub/blob/main/src/huggingface_hub/README.md

Downloads all files of a repository at a specified revision.

```APIDOC
## snapshot_download

### Description
Downloads all files of a remote repository at a specified revision and stores them locally in a version-aware way.

### Parameters
- **repo_id** (string) - Required - The repository ID in the format `namespace/repository`.
- **revision** (string) - Optional - The revision on which the repository will be downloaded.
- **cache_dir** (string) - Optional - The directory where files are cached.

### Returns
- **local_path** (string) - The local file path of the downloaded repository.

### Example
```python
from huggingface_hub import snapshot_download

snapshot_download("lysandre/arxiv-nlp")
```
```

--------------------------------

### Download files from the Hub > `snapshot_download`

Source: https://github.com/huggingface/huggingface_hub/blob/main/src/huggingface_hub/README.md

Using `hf_hub_download()` works well when you know which files you want to download;
for example a model file alongside a configuration file, both with static names.
There are cases in which you will prefer to download all the files of the remote
repository at a specified revision. That's what `snapshot_download()` does. It
downloads and stores a remote repository to disk (in a versioning-aware way) and
returns its local file path.

Parameters:
- a `repo_id` in the format `namespace/repository`
- a `revision` on which the repository will be downloaded
- a `cache_dir` which you can specify if you want to control where on disk the
  files are cached

--------------------------------

### Download a repository with snapshot_download

Source: https://github.com/huggingface/huggingface_hub/blob/main/docs/source/en/guides/download.md

Downloads an entire repository at the latest revision. The function returns the local path to the downloaded snapshot. The example also shows downloading a dataset by specifying `repo_type='dataset'`.

```python
>>> from huggingface_hub import snapshot_download
>>> snapshot_download(repo_id="lysandre/arxiv-nlp")
'/home/lysandre/.cache/huggingface/hub/models--lysandre--arxiv-nlp/snapshots/894a9adde21d9a3e3843e6d5aeaaf01875c7fade'

# Or from a dataset
>>> snapshot_download(repo_id="google/fleurs", repo_type="dataset")
'/home/lysandre/.cache/huggingface/hub/datasets--google--fleurs/snapshots/199e4ae37915137c555b1765c01477c216287d34'
```

--------------------------------

### Download an entire repository

Source: https://github.com/huggingface/huggingface_hub/blob/main/docs/source/en/guides/download.md

## Download an entire repository

[`snapshot_download`] downloads an entire repository at a given revision. It uses internally [`hf_hub_download`] which
means all downloaded files are cached on your local disk. Downloads are made concurrently to speed up the process.

To download a whole repository, just pass the `repo_id` and `repo_type`:
