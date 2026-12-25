# Reference: pypi_org_project_huggingface_hub
> Source: https://pypi.org/project/huggingface-hub/ | Category: LLM_LlamaCpp_GGUF_HF

huggingface-hub · PyPI                                  Skip to main content

# huggingface-hub 2.8.0

Client library to download and publish models, datasets and other repos on the huggingface.co hub

 pip install huggingface-hub

 The official CLI and Python client for the Hugging Face Hub.
 About · Documentation · Install · CLI Guide · Contributing

###

 English | Deutsch | Français | हिंदी | 한국어 | 中文 (简体) | ಕನ್ನಡ

## Quick start

Install the `hf` CLI with the standalone installer:

```
# On macOS and Linux.
curl -LsSf https://hf.co/cli/install.sh | bash

```

```
# On Windows.
powershell -ExecutionPolicy ByPass -c "irm https://hf.co/cli/install.ps1 | iex"

```

Log in, then start working with the Hub:

```
# Log in (use --token $HF_TOKEN in non-interactive environments)
hf auth login

# Find models served by Inference Providers
hf models ls --warm

# Download a model
hf download Qwen/Qwen3-0.6B

# Upload files to your own repo
hf upload username/my-cool-model ./model.safetensors

# Sync a local folder to a storage bucket
hf buckets sync ./checkpoints hf://buckets/username/my-bucket

# Run a job on Hugging Face infrastructure
hf jobs run python:3.12 python -c "print('Hello from the cloud!')"

# Discover everything else
hf --help

```

The Hub uses tokens to authenticate applications (see docs). Check out the CLI guide for a tour of the main features.

## What is `huggingface_hub`?

The `huggingface_hub` library allows you to interact with the Hugging Face Hub, a platform democratizing open-source Machine Learning for creators and collaborators. Discover pre-trained models and datasets for your projects, play with the thousands of machine learning apps hosted on the Hub, or create and share your own models, datasets and demos with the community. Everything ships in one package with two interfaces: the `hf` CLI for your terminal and the `huggingface_hub` library for Python — both designed to work well for humans and AI agents. Use them to:
- Download files from the Hub.
- Upload files to the Hub.
- Manage your repositories.
- Run Inference on deployed models.
- Run Jobs on Hugging Face infrastructure.
- Search for models, datasets and Spaces.
- Share Model Cards to document your models.
- Engage with the community through PRs and comments.
- Do all of the above from the terminal with the `hf` CLI.

## Built for humans and AI agents

The `hf` CLI is designed for people and coding agents alike: the same commands adapt their output when run by an agent. If you use Claude Code, Codex, Cursor, or another coding agent, install the `hf` CLI Skill — a command reference generated from your installed CLI:

```
# works with Claude Code, Codex, Cursor, OpenCode, Pi and any agent that loads skills from `.agents/skills`
hf skills add

```

Learn more in the Hugging Face CLI for AI agents guide and the announcement blog post.

## Use the Python library

Install the `huggingface_hub` package with pip (this also installs the `hf` CLI):

```
pip install huggingface_hub

```

We recommend using `uv` for a fast and reliable install:

```
uv pip install huggingface_hub

```

In order to keep the package minimal by default, `huggingface_hub` comes with optional dependencies useful for some use cases. For example, if you want to use the MCP module, run:

```
pip install "huggingface_hub[mcp]"

```

To learn more about installation and optional dependencies, check out the installation guide.

### Download files

Download a single file

```
from huggingface_hub import hf_hub_download

hf_hub_download(repo_id="zai-org/GLM-5.2", filename="config.json")

```

Or an entire repository

```
from huggingface_hub import snapshot_download

snapshot_download("sentence-transformers/all-MiniLM-L6-v2")

```

Files will be downloaded in a local cache folder. More details in this guide.

### Create a repository

```
from huggingface_hub import create_repo

create_repo(repo_id="super-cool-model")

```

### Upload files

Upload a single file

```
from huggingface_hub import upload_file

upload_file(
    path_or_fileobj="/home/lysandre/dummy-test/README.md",
    path_in_repo="README.md",
    repo_id="lysandre/test-model",
)

```

Or an entire folder

```
from huggingface_hub import upload_folder

upload_folder(
    folder_path="/path/to/local/space",
    repo_id="username/my-cool-space",
    repo_type="space",
)

```

More details in the upload guide.

## Integrating with the Hub.

We're partnering with cool open source ML libraries to provide free model hosting and versioning. You can find the existing integrations here.

The advantages are:
- Free model or dataset hosting for libraries and their users.
- Built-in file versioning, even with very large files, made possible by Xet, the Hub's chunk-deduplicated storage backend.
- In-browser widgets to play with the uploaded models.
- Anyone can upload a new model for your library, they just need to add the corresponding tag for the model to be discoverable.
- Fast downloads! We use Cloudfront (a CDN) to geo-replicate downloads so they're blazing fast from anywhere on the globe.
- Usage stats and more features to come.

If you would like to integrate your library, feel free to open an issue to begin the discussion. We wrote a step-by-step guide with ❤️ showing how to do this integration.

## Contributions (feature requests, bugs, etc.) are super welcome 💙💚💛💜🧡❤️

Everyone is welcome to contribute, and we value everybody's contribution. Code is not the only way to help the community. Answering questions, helping others, reaching out and improving the documentations are immensely valuable to the community. We wrote a contribution guide to summarize how to get started to contribute to this repository.

## Project links

   Data verified by PyPI on Dec 17, 2026

 Data provided by the project maintainers, verified at the time the release was uploaded to PyPI.

-   Homepage

## Key dates

  PyPI data

Data sourced directly from PyPI's database.

-  Released:  Dec 17, 2026    Latest release

##  5 maintainers

  PyPI data

Data sourced directly from PyPI's database.

   celinah    chaumond    lysandre   +2 more   Wauplin    xcid

## Credits

  Author:  Hugging Face, Inc.

## GitHub Statistics

  Data verified by PyPI on Dec 17, 2026

The GitHub source repository was provided by the project maintainers and verified by PyPI at the time of upload. Stars, forks, and open issues/PRs are derived from that repository and have not been independently verified.

-    Repository
-    Stars:
-    Forks:
-    Open issues:
-    Open PRs:

##  Provenance

  Data verified by PyPI on Dec 17, 2026

Data provided by the project maintainers and verified by PyPI at the time of upload.

  Full provenance

 Both files in this release have provenance metadata.

 View provenance details

## License

Apache Software License (Apache-2.0)

## Requires

Python >=3.10.0

## Provides Extra

 `oauth` `torch` `fastai` `hf-xet` `mcp` `testing` `gradio` `typing` `quality` `all` `dev`

## Tags

 `model-hub` `machine-learning` `models` `natural-language-processing` `deep-learning` `pytorch` `pretrained-models`

## Classifiers

-  Intended Audience
-   Developers
-   Education
-   Science/Research
-  License
-   OSI Approved :: Apache Software License
-  Operating System
-   OS Independent
-  Programming Language
-   Python :: 3
-   Python :: 3 :: Only
-   Python :: 3.10
-   Python :: 3.11
-   Python :: 3.12
-   Python :: 3.13
-   Python :: 3.14
-   Python :: 3.15
-  Topic
-   Scientific/Engineering :: Artificial Intelligence

## Metadata

## Project links

   Data verified by PyPI on Dec 17, 2026

 Data provided by the project maintainers, verified at the time the release was uploaded to PyPI.

-   Homepage

## Key dates

  PyPI data

Data sourced directly from PyPI's database.

-  Released:  Dec 17, 2026    Latest release

##  5 maintainers

  PyPI data

Data sourced directly from PyPI's database.

   celinah    chaumond    lysandre   +2 more   Wauplin    xcid

## Credits

  Author:  Hugging Face, Inc.

## GitHub Statistics

  Data verified by PyPI on Dec 17, 2026

The GitHub source repository was provided by the project maintainers and verified by PyPI at the time of upload. Stars, forks, and open issues/PRs are derived from that repository and have not been independently verified.

-    Repository
-    Stars:
-    Forks:
-    Open issues:
-    Open PRs:

##  Provenance

  Data verified by PyPI on Dec 17, 2026

Data provided by the project maintainers and verified by PyPI at the time of upload.

  Full provenance

 Both files in this release have provenance metadata.

 View provenance details

## License

Apache Software License (Apache-2.0)

## Requires

Python >=3.10.0

## Provides Extra

 `oauth` `torch` `fastai` `hf-xet` `mcp` `testing` `gradio` `typing` `quality` `all` `dev`

## Tags

 `model-hub` `machine-learning` `models` `natural-language-processing` `deep-learning` `pytorch` `pretrained-models`

## Classifiers

-  Intended Audience
-   Developers
-   Education
-   Science/Research
-  License
-   OSI Approved :: Apache Software License
-  Operating System
-   OS Independent
-  Programming Language
-   Python :: 3
-   Python :: 3 :: Only
-   Python :: 3.10
-   Python :: 3.11
-   Python :: 3.12
-   Python :: 3.13
-   Python :: 3.14
-   Python :: 3.15
-  Topic
-   Scientific/Engineering :: Artificial Intelligence

## Release files for huggingface-hub 2.8.0

 For a detailed explanation of source distributions (sdists) and built distributions (wheels), please see the package formats documentation.

###   Source distribution (sdist)
  Source distribution for huggingface-hub 2.8.0
|  File |  Size |  Uploaded |  Provenance |   Actions  |
|     huggingface_hub-2.8.0.tar.gz   |  1.1 MB |    Dec 17, 2026   |    With provenance |   Details for huggingface_hub-2.8.0.tar.gz  |

###   Built distribution (wheel)
  Table of built distributions (wheels) for huggingface-hub 2.8.0
|  File |   Interpreter  |   ABI  |   Platform  |   Actions Reset  |
|     huggingface_hub-2.8.0-py3-none-any.whl   874.9 kB     Dec 17, 2026      With provenance   |   Python 3  |   none  |   any  |   Details for huggingface_hub-2.8.0-py3-none-any.whl  |

 Total release size: 2.0 MB

##  Release files / huggingface_hub-2.8.0.tar.gz

|  Download URL |     huggingface_hub-2.8.0.tar.gz   |
|  Size |  1.1 MB |
|  Tags |   Source  |
|   SHA-256 checksum
 How to use checksums  |   ` 4c14389247457225fa4f2eddbf59d39ec7fa5dcaec3d5d3aa641df19f443fa3e  `  |
|   BLAKE2b-256 checksum
 How to use checksums  |   ` 6a8f690d128b12a6b6fca6d296e503808bbcf39112ca89f374d524dfa186992e  `  |
|  Upload date |   Dec 17, 2026  |
|   Uploaded using Trusted Publishing?
 What is trusted publishing?  |   Yes  |
|  Uploaded via |   `twine/7.0.0 CPython/3.13.16`  |

### Provenance

 Provenance describes where a file came from. On PyPI, provenance is shared via attestations, which provide a verifiable record of the build or publishing details. View details, limitations and caveats.

###   PyPI Publish  Attestation

 PyPI verified that this artifact, at this checksum, originated from the publisher listed below.

  Signed by GitHub Actions, verified by PyPI on Dec 17, 2026.   Transparency log

    Identity    Publishing platform   GitHub Actions   Publishing repository   github.com/huggingface/huggingface_hub   Publishing commit   github.com/huggingface/huggingface_hub/tree/26eb3445efc739fb3e1131d390b3134065e497d9

     Workflow     Publishing configuration   github.com/huggingface/huggingface_hub/blob/26eb3445efc739fb3e1131d390b3134065e497d9/.github/workflows/release.yml   Publishing logs   github.com/huggingface/huggingface_hub/actions/runs/50042668392/attempts/1

    Artifact   Subject  `huggingface_hub-2.8.0.tar.gz`  SHA-256 checksum  ` 4c14389247457225fa4f2eddbf59d39ec7fa5dcaec3d5d3aa641df19f443fa3e  ` Verifying attestations

##  Release files / huggingface_hub-2.8.0-py3-none-any.whl

|  Download URL |     huggingface_hub-2.8.0-py3-none-any.whl   |
|  Size |  874.9 kB |
|  Tags |   Python 3  |
|   SHA-256 checksum
 How to use checksums  |   ` e70940e7dda7b2c49d5bfe521d380501322ba9b96c33745318ffd902793c5ad6  `  |
|   BLAKE2b-256 checksum
 How to use checksums  |   ` 3f467eaf352186f0255785a32016ea418f1f8a835b660a91c2cf14af70474ed5  `  |
|  Upload date |   Dec 17, 2026  |
|   Uploaded using Trusted Publishing?
 What is trusted publishing?  |   Yes  |
|  Uploaded via |   `twine/7.0.0 CPython/3.13.16`  |

### Provenance

 Provenance describes where a file came from. On PyPI, provenance is shared via attestations, which provide a verifiable record of the build or publishing details. View details, limitations and caveats.

###   PyPI Publish  Attestation

 PyPI verified that this artifact, at this checksum, originated from the publisher listed below.

  Signed by GitHub Actions, verified by PyPI on Dec 17, 2026.   Transparency log

    Identity    Publishing platform   GitHub Actions   Publishing repository   github.com/huggingface/huggingface_hub   Publishing commit   github.com/huggingface/huggingface_hub/tree/26eb3445efc739fb3e1131d390b3134065e497d9

     Workflow     Publishing configuration   github.com/huggingface/huggingface_hub/blob/26eb3445efc739fb3e1131d390b3134065e497d9/.github/workflows/release.yml   Publishing logs   github.com/huggingface/huggingface_hub/actions/runs/50042668392/attempts/1

    Artifact   Subject  `huggingface_hub-2.8.0-py3-none-any.whl`  SHA-256 checksum  ` e70940e7dda7b2c49d5bfe521d380501322ba9b96c33745318ffd902793c5ad6  ` Verifying attestations

## Security for huggingface-hub 2.8.0

 Report project as malware

### Provenance

 Provenance describes where a file came from. On PyPI, provenance is shared via attestations, which provide a verifiable record of the build or publishing details. View details, limitations and caveats.

###   Full provenance

 Both files in this release have been uploaded with provenance metadata.

 Select from 2 files

  No files match the current filters. Reset filters
-
-

###  Attestation for huggingface_hub-2.8.0.tar.gz

###   PyPI Publish  Attestation

 PyPI verified that this artifact, at this checksum, originated from the publisher listed below.

  Signed by GitHub Actions, verified by PyPI on Dec 17, 2026.   Transparency log

    Identity    Publishing platform   GitHub Actions   Publishing repository   github.com/huggingface/huggingface_hub   Publishing commit   github.com/huggingface/huggingface_hub/tree/26eb3445efc739fb3e1131d390b3134065e497d9

     Workflow     Publishing configuration   github.com/huggingface/huggingface_hub/blob/26eb3445efc739fb3e1131d390b3134065e497d9/.github/workflows/release.yml   Publishing logs   github.com/huggingface/huggingface_hub/actions/runs/50042668392/attempts/1

    Artifact   Subject  `huggingface_hub-2.8.0.tar.gz`  SHA-256 checksum  ` 4c14389247457225fa4f2eddbf59d39ec7fa5dcaec3d5d3aa641df19f443fa3e  ` Verifying attestations

###  Attestation for huggingface_hub-2.8.0-py3-none-any.whl

###   PyPI Publish  Attestation

 PyPI verified that this artifact, at this checksum, originated from the publisher listed below.

  Signed by GitHub Actions, verified by PyPI on Dec 17, 2026.   Transparency log

    Identity    Publishing platform   GitHub Actions   Publishing repository   github.com/huggingface/huggingface_hub   Publishing commit   github.com/huggingface/huggingface_hub/tree/26eb3445efc739fb3e1131d390b3134065e497d9

     Workflow     Publishing configuration   github.com/huggingface/huggingface_hub/blob/26eb3445efc739fb3e1131d390b3134065e497d9/.github/workflows/release.yml   Publishing logs   github.com/huggingface/huggingface_hub/actions/runs/50042668392/attempts/1

    Artifact   Subject  `huggingface_hub-2.8.0-py3-none-any.whl`  SHA-256 checksum  ` e70940e7dda7b2c49d5bfe521d380501322ba9b96c33745318ffd902793c5ad6  ` Verifying attestations

### A note on package security

 PyPI is a repository for distributing packages, not a service for auditing them. While third-party security researchers and our staff do their best to detect and remove malicious packages, PyPI cannot guarantee the quality, security or suitability of any given package.

 To learn more about protecting yourself from malicious actors, visit our package security documentation.

##  Release history  Release notifications | RSS feed

 This release

###  2.8.0 This release

   Dec 17, 2026   2 release files   Full provenance

  Pre-release

###  2.8.0rc1

   Dec 17, 2026   2 release files   Full provenance

  Pre-release

###  2.8.0rc0

   Dec 17, 2026   2 release files   Full provenance

###  2.7.0

   Dec 10, 2026   2 release files   Full provenance

  Pre-release

###  2.7.0rc0

   Dec 10, 2026   2 release files   Full provenance

###  2.6.0

   Dec 4, 2026   2 release files   Full provenance

  Pre-release

###  2.6.0rc0

   Dec 4, 2026   2 release files   Full provenance

###  2.5.0

   Nov 26, 2026   2 release files   Full provenance

  Pre-release

###  2.5.0rc0

   Nov 26, 2026   2 release files   Full provenance

###  2.4.0

   Oct 29, 2026   2 release files   Full provenance

  Pre-release

###  2.4.0rc0

   Oct 29, 2026   2 release files   Full provenance

###  2.3.0

   Oct 23, 2026   2 release files   Full provenance

  Pre-release

###  2.3.0rc1

   Oct 22, 2026   2 release files   Full provenance

  Pre-release

###  2.3.0rc0

   Oct 22, 2026   2 release files   Full provenance

###  2.2.0

   Oct 8, 2026   2 release files   Full provenance

  Pre-release

###  2.2.0rc0

   Oct 8, 2026   2 release files   Full provenance

###  2.1.1

   Oct 1, 2026   2 release files   Full provenance

  Yanked

###  2.1.0

   Oct 1, 2026   2 release files   Full provenance

Yanked reason: (renamed CLI command in 2.1.1)

  Pre-release

###  2.1.0rc0

   Oct 1, 2026   2 release files   Full provenance

###  2.0.0

   Sep 24, 2026   2 release files   Full provenance

  Pre-release

###  2.0.0rc0

   Sep 24, 2026   2 release files   Full provenance

###  1.33.0

   Sep 24, 2026   2 release files   Full provenance

  Pre-release

###  1.33.0rc1

   Sep 24, 2026   2 release files   Full provenance

  Pre-release

###  1.33.0rc0

   Sep 24, 2026   2 release files   Full provenance

###  1.32.0

   Sep 17, 2026   2 release files   Full provenance

  Pre-release

###  1.32.0rc0

   Sep 17, 2026   2 release files   Full provenance

###  1.31.0

   Sep 10, 2026   2 release files   Full provenance

  Pre-release

###  1.31.0rc1

   Sep 10, 2026   2 release files   Full provenance

  Pre-release

###  1.31.0rc0

   Sep 10, 2026   2 release files   Full provenance

###  1.30.0

   Sep 3, 2026   2 release files   Full provenance

  Pre-release

###  1.30.0rc0

   Sep 3, 2026   2 release files   Full provenance

###  1.29.0

   Aug 27, 2026   2 release files   Full provenance

  Pre-release

###  1.29.0rc1

   Aug 27, 2026   2 release files   Full provenance

###  1.28.0

   Aug 18, 2026   2 release files   Full provenance

  Pre-release

###  1.28.0rc0

   Aug 18, 2026   2 release files   Full provenance

###  1.27.0

   Aug 7, 2026   2 release files   Full provenance

  Pre-release

###  1.27.0rc0

   Aug 7, 2026   2 release files   Full provenance

###  1.26.1

   Aug 6, 2026   2 release files   Full provenance

###  1.26.0

   Jul 30, 2026   2 release files   Full provenance

  Pre-release

###  1.26.0rc2

   Jul 30, 2026   2 release files   Full provenance

  Pre-release

###  1.26.0rc1

   Jul 30, 2026   2 release files   Full provenance

  Pre-release

###  1.26.0rc0

   Jul 30, 2026   2 release files   Full provenance

###  1.25.1

   Jul 27, 2026   2 release files   Full provenance

###  1.25.0

   Jul 27, 2026   2 release files   Full provenance

  Pre-release

###  1.25.0rc0

   Jul 27, 2026   2 release files   Full provenance

###  1.24.0

   Jul 17, 2026   2 release files   Full provenance

  Pre-release

###  1.24.0rc3

   Jul 17, 2026   2 release files   Full provenance

  Pre-release

###  1.24.0rc1

   Jul 17, 2026   2 release files   Full provenance

  Pre-release

###  1.24.0rc0

   Jul 17, 2026   2 release files   Full provenance

###  1.23.0

   Jul 9, 2026   2 release files   Full provenance

  Pre-release

###  1.23.0rc0

   Jul 9, 2026   2 release files   Full provenance

###  1.22.0

   Jul 3, 2026   2 release files   Full provenance

  Pre-release

###  1.22.0rc0

   Jul 3, 2026   2 release files   Full provenance

###  1.21.0

   Jun 25, 2026   2 release files   Full provenance

  Pre-release

###  1.21.0rc0

   Jun 25, 2026   2 release files   Full provenance

###  1.20.1

   Jun 18, 2026   2 release files   Full provenance

###  1.20.0

   Jun 18, 2026   2 release files   Full provenance

  Pre-release

###  1.20.0rc0

   Jun 18, 2026   2 release files   Full provenance

###  1.19.0

   Jun 11, 2026   2 release files   Full provenance

  Pre-release

###  1.19.0rc1

   Jun 11, 2026   2 release files   Full provenance

  Pre-release

###  1.19.0rc0

   Jun 11, 2026   2 release files   Full provenance

###  1.18.0

   Jun 5, 2026   2 release files   Full provenance

  Pre-release

###  1.18.0rc0

   Jun 5, 2026   2 release files   Full provenance

###  1.17.0

   May 28, 2026   2 release files   Full provenance

  Pre-release

###  1.17.0rc0

   May 28, 2026   2 release files   Full provenance

###  1.16.4

   May 26, 2026   2 release files   Full provenance

  Yanked

###  1.16.3

   May 26, 2026   2 release files   Full provenance

Yanked reason: Companion `hf` CLI package was not published for this version. Please upgrade to 1.16.4 for a complete release.

###  1.16.1

   May 21, 2026   2 release files   No provenance

###  1.16.0

   May 21, 2026   2 release files   No provenance

  Pre-release

###  1.16.0rc0

   May 21, 2026   2 release files   No provenance

###  1.15.0

   May 15, 2026   2 release files   No provenance

  Pre-release

###  1.15.0rc0

   May 15, 2026   2 release files   No provenance

###  1.14.0

   May 6, 2026   2 release files   No provenance

  Pre-release

###  1.14.0rc0

   May 6, 2026   2 release files   No provenance

###  1.13.0

   Apr 30, 2026   2 release files   No provenance

  Pre-release

###  1.13.0rc0

   Apr 30, 2026   2 release files   No provenance

###  1.12.2

   Apr 29, 2026   2 release files   No provenance

###  1.12.1

   Apr 29, 2026   2 release files   No provenance

###  1.12.0

   Apr 24, 2026   2 release files   No provenance

  Pre-release

###  1.12.0rc1

   Apr 24, 2026   2 release files   No provenance

  Pre-release

###  1.12.0rc0

   Apr 24, 2026   2 release files   No provenance

###  1.11.0

   Apr 16, 2026   2 release files   No provenance

  Pre-release

###  1.11.0rc0

   Apr 16, 2026   2 release files   No provenance

###  1.10.2

   Apr 14, 2026   2 release files   No provenance

###  1.10.1

   Apr 9, 2026   2 release files   No provenance

###  1.10.0

   Apr 9, 2026   2 release files   No provenance

  Pre-release

###  1.10.0rc1

   Apr 9, 2026   2 release files   No provenance

  Pre-release

###  1.10.0rc0

   Apr 9, 2026   2 release files   No provenance

###  1.9.2

   Apr 8, 2026   2 release files   No provenance

###  1.9.1

   Apr 7, 2026   2 release files   No provenance

###  1.9.0

   Apr 3, 2026   2 release files   No provenance

  Pre-release

###  1.9.0rc0

   Apr 2, 2026   2 release files   No provenance

###  1.8.0

   Mar 25, 2026   2 release files   No provenance

  Pre-release

###  1.8.0rc0

   Mar 25, 2026   2 release files   No provenance

###  1.7.2

   Mar 20, 2026   2 release files   No provenance

###  1.7.1

   Mar 13, 2026   2 release files   No provenance

###  1.7.0

   Mar 13, 2026   2 release files   No provenance

  Pre-release

###  1.7.0rc1

   Mar 12, 2026   2 release files   No provenance

  Pre-release

###  1.7.0rc0

   Mar 12, 2026   2 release files   No provenance

###  1.6.0

   Mar 6, 2026   2 release files   No provenance

  Pre-release

###  1.6.0rc0

   Mar 6, 2026   2 release files   No provenance

###  1.5.0

   Feb 26, 2026   2 release files   No provenance

  Pre-release

###  1.5.0rc0

   Feb 26, 2026   2 release files   No provenance

###  1.4.1

   Feb 6, 2026   2 release files   No provenance

###  1.4.0

   Feb 4, 2026   2 release files   No provenance

  Pre-release

###  1.4.0rc0

   Feb 3, 2026   2 release files   No provenance

###  1.3.7

   Feb 2, 2026   2 release files   No provenance

###  1.3.5

   Jan 29, 2026   2 release files   No provenance

###  1.3.4

   Jan 26, 2026   2 release files   No provenance

###  1.3.3

   Jan 22, 2026   2 release files   No provenance

###  1.3.2

   Jan 14, 2026   2 release files   No provenance

###  1.3.1

   Jan 9, 2026   2 release files   No provenance

###  1.3.0

   Jan 9, 2026   2 release files   No provenance

  Pre-release

###  1.3.0rc0

   Jan 8, 2026   2 release files   No provenance

###  1.2.4

   Jan 6, 2026   2 release files   No provenance

###  1.2.3

   Dec 12, 2025   2 release files   No provenance

###  1.2.2

   Dec 10, 2025   2 release files   No provenance

###  1.2.1

   Dec 5, 2025   2 release files   No provenance

###  1.2.0

   Dec 5, 2025   2 release files   No provenance

  Pre-release

###  1.2.0rc0

   Dec 4, 2025   2 release files   No provenance

###  1.1.7

   Dec 1, 2025   2 release files   No provenance

###  1.1.6

   Nov 28, 2025   2 release files   No provenance

###  1.1.5

   Nov 20, 2025   2 release files   No provenance

###  1.1.4

   Nov 13, 2025   2 release files   No provenance

###  1.1.3

   Nov 13, 2025   2 release files   No provenance

###  1.1.2

   Nov 6, 2025   2 release files   No provenance

###  1.1.1

   Nov 5, 2025   2 release files   No provenance

###  1.1.0

   Nov 5, 2025   2 release files   No provenance

  Pre-release

###  1.1.0rc2

   Nov 5, 2025   2 release files   No provenance

  Pre-release

###  1.1.0rc1

   Nov 5, 2025   2 release files   No provenance

  Pre-release

###  1.1.0rc0

   Nov 5, 2025   2 release files   No provenance

###  1.0.1

   Oct 28, 2025   2 release files   No provenance

###  1.0.0

   Oct 27, 2025   2 release files   No provenance

  Pre-release

###  1.0.0rc7

   Oct 21, 2025   2 release files   No provenance

  Pre-release

###  1.0.0rc6

   Oct 13, 2025   2 release files   No provenance

  Pre-release

###  1.0.0rc5

   Oct 10, 2025   2 release files   No provenance

  Pre-release

###  1.0.0rc4

   Oct 8, 2025   2 release files   No provenance

  Pre-release

###  1.0.0rc3

   Oct 8, 2025   2 release files   No provenance

  Pre-release

###  1.0.0rc2

   Sep 25, 2025   2 release files   No provenance

  Pre-release

###  1.0.0rc1

   Sep 24, 2025   2 release files   No provenance

  Pre-release

###  1.0.0rc0

   Sep 15, 2025   2 release files   No provenance

###  0.36.2

   Feb 6, 2026   2 release files   No provenance

###  0.36.1

   Feb 2, 2026   2 release files   No provenance

###  0.36.0

   Oct 23, 2025   2 release files   No provenance

  Pre-release

###  0.36.0rc0

   Oct 21, 2025   2 release files   No provenance

###  0.35.3

   Sep 29, 2025   2 release files   No provenance

###  0.35.2

   Sep 29, 2025   2 release files   No provenance

###  0.35.1

   Sep 23, 2025   2 release files   No provenance

###  0.35.0

   Sep 16, 2025   2 release files   No provenance

  Pre-release

###  0.35.0rc1

   Sep 16, 2025   2 release files   No provenance

  Pre-release

###  0.35.0rc0

   Jul 24, 2025   2 release files   No provenance

###  0.34.6

   Sep 16, 2025   2 release files   No provenance

###  0.34.5

   Sep 15, 2025   2 release files   No provenance

###  0.34.4

   Aug 8, 2025   2 release files   No provenance

###  0.34.3

   Jul 29, 2025   2 release files   No provenance

###  0.34.2

   Jul 28, 2025   2 release files   No provenance

###  0.34.1

   Jul 25, 2025   2 release files   No provenance

###  0.34.0

   Jul 25, 2025   2 release files   No provenance

  Pre-release

###  0.34.0rc0

   Jul 24, 2025   2 release files   No provenance

###  0.33.5

   Jul 24, 2025   2 release files   No provenance

###  0.33.4

   Jul 11, 2025   2 release files   No provenance

###  0.33.3

   Jul 11, 2025   2 release files   No provenance

###  0.33.2

   Jul 2, 2025   2 release files   No provenance

###  0.33.1

   Jun 25, 2025   2 release files   No provenance

###  0.33.0

   Jun 11, 2025   2 release files   No provenance

  Pre-release

###  0.33.0rc0

   Jun 11, 2025   2 release files   No provenance

###  0.32.6

   Jun 11, 2025   2 release files   No provenance

###  0.32.5

   Jun 10, 2025   2 release files   No provenance

###  0.32.4

   Jun 3, 2025   2 release files   No provenance

###  0.32.3

   May 30, 2025   2 release files   No provenance

###  0.32.2

   May 27, 2025   2 release files   No provenance

###  0.32.1

   May 26, 2025   2 release files   No provenance

###  0.32.0

   May 23, 2025   2 release files   No provenance

  Pre-release

###  0.32.0rc1

   May 23, 2025   2 release files   No provenance

  Pre-release

###  0.32.0rc0

   May 22, 2025   2 release files   No provenance

###  0.31.4

   May 19, 2025   2 release files   No provenance

  Yanked

###  0.31.3

   May 19, 2025   2 release files   No provenance

Yanked reason: The documentation is not building correctly on this version, it's fixed in 0.31.4

###  0.31.2

   May 13, 2025   2 release files   No provenance

###  0.31.1

   May 7, 2025   2 release files   No provenance

###  0.31.0

   May 7, 2025   2 release files   No provenance

  Pre-release

###  0.31.0rc0

   May 6, 2025   2 release files   No provenance

###  0.30.2

   Apr 8, 2025   2 release files   No provenance

###  0.30.1

   Mar 31, 2025   2 release files   No provenance

###  0.30.0

   Mar 31, 2025   2 release files   No provenance

  Pre-release

###  0.30.0rc3

   Mar 28, 2025   2 release files   No provenance

  Pre-release

###  0.30.0rc2

   Mar 27, 2025   2 release files   No provenance

  Pre-release

###  0.30.0rc1

   Mar 27, 2025   2 release files   No provenance

  Pre-release

###  0.30.0rc0

   Mar 27, 2025   2 release files   No provenance

###  0.29.3

   Mar 11, 2025   2 release files   No provenance

  Pre-release

###  0.29.3rc0

   Mar 11, 2025   2 release files   No provenance

###  0.29.2

   Mar 5, 2025   2 release files   No provenance

###  0.29.1

   Feb 20, 2025   2 release files   No provenance

###  0.29.0

   Feb 19, 2025   2 release files   No provenance

  Pre-release

###  0.29.0rc7

   Feb 18, 2025   2 release files   No provenance

  Pre-release

###  0.29.0rc6

   Feb 18, 2025   2 release files   No provenance

  Pre-release

###  0.29.0rc5

   Feb 18, 2025   2 release files   No provenance

  Pre-release

###  0.29.0rc4

   Feb 18, 2025   2 release files   No provenance

  Pre-release

###  0.29.0rc3

   Feb 18, 2025   2 release files   No provenance

  Pre-release

###  0.29.0rc2

   Feb 18, 2025   2 release files   No provenance

  Pre-release

###  0.29.0rc1

   Feb 18, 2025   2 release files   No provenance

  Pre-release

###  0.29.0rc0

   Feb 18, 2025   2 release files   No provenance

###  0.28.1

   Jan 30, 2025   2 release files   No provenance

###  0.28.0

   Jan 28, 2025   2 release files   No provenance

  Pre-release

###  0.28.0rc5

   Jan 28, 2025   2 release files   No provenance

  Pre-release

###  0.28.0rc4

   Jan 28, 2025   2 release files   No provenance

  Pre-release

###  0.28.0rc3

   Jan 28, 2025   2 release files   No provenance

  Pre-release

###  0.28.0rc2

   Jan 28, 2025   2 release files   No provenance

  Pre-release

###  0.28.0rc1

   Jan 28, 2025   2 release files   No provenance

  Pre-release

###  0.28.0rc0

   Jan 28, 2025   2 release files   No provenance

###  0.27.1

   Jan 6, 2025   2 release files   No provenance

###  0.27.0

   Dec 16, 2024   2 release files   No provenance

  Pre-release

###  0.27.0rc1

   Dec 16, 2024   2 release files   No provenance

  Pre-release

###  0.27.0rc0

   Dec 13, 2024   2 release files   No provenance

###  0.26.5

   Dec 6, 2024   2 release files   No provenance

  Yanked

###  0.26.4

   Dec 6, 2024   2 release files   No provenance

Yanked reason: The version contains duplicate code with huggingface-hub==0.26.5 and includes unnecessary code that was accidentally merged.

###  0.26.3

   Nov 28, 2024   2 release files   No provenance

###  0.26.2

   Oct 28, 2024   2 release files   No provenance

###  0.26.1

   Oct 21, 2024   2 release files   No provenance

###  0.26.0

   Oct 18, 2024   2 release files   No provenance

  Pre-release

###  0.26.0rc0

   Oct 17, 2024   2 release files   No provenance

###  0.25.2

   Oct 9, 2024   2 release files   No provenance

###  0.25.1

   Sep 23, 2024   2 release files   No provenance

###  0.25.0

   Sep 17, 2024   2 release files   No provenance

  Pre-release

###  0.25.0rc1

   Sep 17, 2024   2 release files   No provenance

  Pre-release

###  0.25.0rc0

   Sep 16, 2024   2 release files   No provenance

###  0.24.7

   Sep 12, 2024   2 release files   No provenance

###  0.24.6

   Aug 19, 2024   2 release files   No provenance

###  0.24.5

   Jul 31, 2024   2 release files   No provenance

###  0.24.4

   Jul 31, 2024   2 release files   No provenance

###  0.24.3

   Jul 29, 2024   2 release files   No provenance

###  0.24.2

   Jul 24, 2024   2 release files   No provenance

###  0.24.1

   Jul 23, 2024   2 release files   No provenance

###  0.24.0

   Jul 18, 2024   2 release files   No provenance

  Pre-release

###  0.24.0rc0

   Jul 17, 2024   2 release files   No provenance

###  0.23.5

   Jul 16, 2024   2 release files   No provenance

###  0.23.4

   Jun 14, 2024   2 release files   No provenance

###  0.23.3

   Jun 5, 2024   2 release files   No provenance

###  0.23.2

   May 27, 2024   2 release files   No provenance

###  0.23.1

   May 21, 2024   2 release files   No provenance

###  0.23.0

   May 2, 2024   2 release files   No provenance

  Pre-release

###  0.23.0rc1

   Apr 30, 2024   2 release files   No provenance

  Pre-release

###  0.23.0rc0

   Apr 30, 2024   2 release files   No provenance

###  0.22.2

   Mar 29, 2024   2 release files   No provenance

###  0.22.1

   Mar 26, 2024   2 release files   No provenance

###  0.22.0

   Mar 25, 2024   2 release files   No provenance

  Pre-release

###  0.22.0rc1

   Mar 25, 2024   2 release files   No provenance

  Pre-release

###  0.22.0rc0

   Mar 21, 2024   2 release files   No provenance

###  0.21.4

   Mar 6, 2024   2 release files   No provenance

###  0.21.3

   Feb 29, 2024   2 release files   No provenance

###  0.21.2

   Feb 28, 2024   2 release files   No provenance

###  0.21.1

   Feb 27, 2024   2 release files   No provenance

###  0.21.0

   Feb 27, 2024   2 release files   No provenance

  Pre-release

###  0.21.0rc0

   Feb 27, 2024   2 release files   No provenance

###  0.20.3

   Jan 22, 2024   2 release files   No provenance

###  0.20.2

   Jan 5, 2024   2 release files   No provenance

###  0.20.1

   Dec 20, 2023   2 release files   No provenance

###  0.20.0

   Dec 20, 2023   2 release files   No provenance

  Pre-release

###  0.20.0rc1

   Dec 19, 2023   2 release files   No provenance

  Pre-release

###  0.20.0rc0

   Dec 19, 2023   2 release files   No provenance

###  0.19.4

   Nov 16, 2023   2 release files   No provenance

###  0.19.3

   Nov 15, 2023   2 release files   No provenance

###  0.19.2

   Nov 15, 2023   2 release files   No provenance

###  0.19.1

   Nov 13, 2023   2 release files   No provenance

###  0.19.0

   Nov 8, 2023   2 release files   No provenance

  Pre-release

###  0.19.0rc0

   Nov 6, 2023   2 release files   No provenance

###  0.18.0

   Oct 10, 2023   2 release files   No provenance

  Pre-release

###  0.18.0rc0

   Oct 6, 2023   2 release files   No provenance

###  0.17.3

   Sep 26, 2023   2 release files   No provenance

###  0.17.2

   Sep 18, 2023   2 release files   No provenance

###  0.17.1

   Sep 11, 2023   2 release files   No provenance

###  0.17.0

   Sep 11, 2023   2 release files   No provenance

  Pre-release

###  0.17.0rc0

   Sep 8, 2023   2 release files   No provenance

###  0.16.4

   Jul 7, 2023   2 release files   No provenance

###  0.16.3

   Jul 7, 2023   2 release files   No provenance

###  0.16.2

   Jul 5, 2023   2 release files   No provenance

  Yanked

###  0.16.1

   Jul 5, 2023   2 release files   No provenance

  Pre-release

###  0.16.0rc0

   Jul 4, 2023   2 release files   No provenance

###  0.15.1

   Jun 1, 2023   2 release files   No provenance

###  0.15.0

   Jun 1, 2023   2 release files   No provenance

  Pre-release

###  0.15.0rc0

   Jun 1, 2023   2 release files   No provenance

###  0.14.1

   Apr 25, 2023   2 release files   No provenance

###  0.14.0

   Apr 24, 2023   2 release files   No provenance

  Pre-release

###  0.14.0rc1

   Apr 20, 2023   2 release files   No provenance

  Pre-release

###  0.14.0rc0

   Apr 18, 2023   1 release file   No provenance

###  0.13.4

   Apr 6, 2023   2 release files   No provenance

###  0.13.3

   Mar 20, 2023   2 release files   No provenance

###  0.13.2

   Mar 13, 2023   2 release files   No provenance

###  0.13.1

   Mar 9, 2023   2 release files   No provenance

###  0.13.0

   Mar 8, 2023   2 release files   No provenance

  Pre-release

###  0.13.0rc1

   Mar 8, 2023   2 release files   No provenance

  Pre-release

###  0.13.0rc0

   Mar 8, 2023   2 release files   No provenance

###  0.12.1

   Feb 17, 2023   2 release files   No provenance

###  0.12.0

   Jan 25, 2023   2 release files   No provenance

  Pre-release

###  0.12.0rc0

   Jan 20, 2023   2 release files   No provenance

###  0.11.1

   Nov 28, 2022   2 release files   No provenance

###  0.11.0

   Nov 16, 2022   2 release files   No provenance

  Pre-release

###  0.11.0rc1

   Nov 15, 2022   2 release files   No provenance

  Pre-release

###  0.11.0rc0

   Nov 14, 2022   2 release files   No provenance

###  0.10.1

   Oct 11, 2022   2 release files   No provenance

###  0.10.0

   Sep 28, 2022   2 release files   No provenance

  Pre-release

###  0.10.0rc3

   Sep 27, 2022   2 release files   No provenance

  Pre-release

###  0.10.0rc1

   Sep 27, 2022   2 release files   No provenance

  Pre-release

###  0.10.0rc0

   Sep 26, 2022   2 release files   No provenance

###  0.9.1

   Aug 25, 2022   2 release files   No provenance

###  0.9.0

   Aug 23, 2022   2 release files   No provenance

  Pre-release

###  0.9.0rc3

   Aug 23, 2022   2 release files   No provenance

  Pre-release

###  0.9.0rc2

   Aug 18, 2022   2 release files   No provenance

  Yanked

###  0.9.0rc0

   Aug 18, 2022   2 release files   No provenance

  Yanked

###  0.9.0.dev0

   Aug 18, 2022   2 release files   No provenance

###  0.8.1

   Jun 21, 2022   2 release files   No provenance

  Yanked

###  0.8.0

   Jun 16, 2022   2 release files   No provenance

Yanked reason: Lacking commits

  Pre-release

###  0.8.0rc4

   Jun 20, 2022   2 release files   No provenance

  Pre-release

###  0.8.0rc3

   Jun 17, 2022   2 release files   No provenance

  Pre-release

###  0.8.0rc2

   Jun 16, 2022   2 release files   No provenance

  Pre-release

###  0.8.0rc1

   Jun 16, 2022   2 release files   No provenance

  Pre-release

###  0.8.0rc0

   Jun 15, 2022   2 release files   No provenance

###  0.7.0

   May 24, 2022   2 release files   No provenance

  Pre-release

###  0.7.0rc0

   May 24, 2022   2 release files   No provenance

###  0.6.0

   May 11, 2022   2 release files   No provenance

  Pre-release

###  0.6.0rc0

   May 9, 2022   2 release files   No provenance

###  0.5.1

   Apr 6, 2022   2 release files   No provenance

###  0.5.0

   Apr 5, 2022   2 release files   No provenance

###  0.4.0

   Jan 11, 2022   2 release files   No provenance

###  0.2.1

   Dec 3, 2021   2 release files   No provenance

###  0.2.0

   Dec 1, 2021   2 release files   No provenance

###  0.1.2

   Nov 8, 2021   2 release files   No provenance

###  0.1.1

   Nov 5, 2021   2 release files   No provenance

###  0.1.0

   Nov 2, 2021   2 release files   No provenance

###  0.0.19

   Oct 6, 2021   2 release files   No provenance

###  0.0.18

   Oct 4, 2021   2 release files   No provenance

###  0.0.17

   Sep 14, 2021   2 release files   No provenance

###  0.0.16

   Aug 27, 2021   2 release files   No provenance

###  0.0.15

   Jul 28, 2021   2 release files   No provenance

###  0.0.14

   Jul 16, 2021   2 release files   No provenance

###  0.0.13

   Jun 28, 2021   2 release files   No provenance

###  0.0.12

   Jun 23, 2021   2 release files   No provenance

###  0.0.11

   Jun 23, 2021   2 release files   No provenance

###  0.0.10

   Jun 8, 2021   2 release files   No provenance

###  0.0.9

   May 20, 2021   2 release files   No provenance

###  0.0.8

   Apr 7, 2021   2 release files   No provenance

###  0.0.7

   Mar 18, 2021   2 release files   No provenance

###  0.0.6

   Mar 2, 2021   2 release files   No provenance

###  0.0.5

   Mar 2, 2021   2 release files   No provenance

  Pre-release

###  0.0.3rc2

   Feb 23, 2021   2 release files   No provenance

  Pre-release

###  0.0.3rc1

   Feb 20, 2021   2 release files   No provenance

###  0.0.2

   Feb 12, 2021   2 release files   No provenance

###  0.0.1

   Dec 23, 2020   2 release files   No provenance

   Anthropic, PBC Visionary sponsor    Bloomberg Visionary sponsor    Hudson River Trading Visionary sponsor    Meta Visionary sponsor    NVIDIA Visionary sponsor    Microsoft Sustainability sponsor    Depot Continuous Integration    AWS Cloud computing and Security Sponsor    Datadog Monitoring    Fastly CDN    Google Download Analytics    Sentry Error logging    StatusPage Status page

- "PyPI", "Python Package Index", and the blocks logos are registered trademarks of the Python Software Foundation.
-  © 2026 Python Software Foundation
-  Site map
-  Deployed from `7dc1510`
