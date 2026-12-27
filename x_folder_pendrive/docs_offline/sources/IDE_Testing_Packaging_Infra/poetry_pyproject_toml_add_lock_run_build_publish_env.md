# poetry — pyproject.toml add lock run build publish env

- Category: IDE_Testing_Packaging_Infra
- Library ID: /python-poetry/poetry
- Source: Context7 MCP

### poetry lock - lock dependencies without installing

Source: https://github.com/python-poetry/poetry/blob/main/docs/cli.md

Locks the dependencies specified in pyproject.toml without installing them. By default, packages already in the lock file are not updated; use `poetry update --lock` or `poetry lock --regenerate` to update all dependencies. Also available as a pre-commit hook.

```bash
poetry lock
```

--------------------------------

### Publish to PyPI with poetry publish

Source: https://github.com/python-poetry/poetry/blob/main/docs/libraries.md

Packages and publishes the library to PyPI. Requires registered user and configured credentials. Does not build by default; use --build to build and publish together.

```bash
poetry publish
```

--------------------------------

### lock

Source: https://github.com/python-poetry/poetry/blob/main/docs/cli.md

This command locks (without installing) the dependencies specified in `pyproject.toml`.

{{% note %}}
By default, packages that have already been added to the lock file before will not be updated.
To update all dependencies to the latest available compatible versions, use `poetry update --lock`
or `poetry lock --regenerate`, which normally produce the same result.
This command is also available as a pre-commit hook. See [pre-commit hooks]({{< relref "pre-commit-hooks#poetry-lock">}}) for more information.
{{% /note %}}

--------------------------------

### Libraries > Packaging

Source: https://github.com/python-poetry/poetry/blob/main/docs/libraries.md

Before you can actually publish your library, you will need to package it.

You need to define a build-system according to [PEP 517](https://peps.python.org/pep-0517/) in the `pyproject.toml` file:

```toml
[build-system]
requires = ["poetry-core>=2.0.0,<3.0.0"]
build-backend = "poetry.core.masonry.api"
```

Then you can package your library by running:

```bash
poetry build
```

This command will package your library in two different formats: `sdist` which is
the source format, and `wheel` which is a `compiled` package.

Poetry will automatically include some license-related files when building a package -
in the `.dist-info/licenses` directory when building a `wheel`,
and in the root folder when building an `sdist`:
- `LICENSE*`
- `LICENCE*`
- `COPYING*`
- `AUTHORS*`
- `NOTICE*`
- `LICENSES/**/*`

You can override this behavior by specifying
[`license-files`]({{< relref "pyproject/#license-files" >}})
in the `pyproject.toml` file.

--------------------------------

### publish

Source: https://github.com/python-poetry/poetry/blob/main/docs/cli.md

This command publishes the package, previously built with the [`build`](#build) command, to the remote repository.

It will automatically register the package before uploading if this is the first time it is submitted.

It can also build the package if you pass it the `--build` option.

{{% note %}}
See [Publishable Repositories]({{< relref "repositories/#publishable-repositories" >}}) for more information
on how to configure and use publishable repositories.
{{% /note %}}

{{% warning %}}
Only artifacts of the latest version of your package in the dist directory will be uploaded.
Older versions from previous builds as well as artifacts of other packages are ignored.
{{% /warning %}}
