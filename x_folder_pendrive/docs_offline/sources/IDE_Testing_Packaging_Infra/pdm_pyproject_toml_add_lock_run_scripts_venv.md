# pdm — pyproject.toml add lock run scripts venv

- Category: IDE_Testing_Packaging_Infra
- Library ID: /pdm-project/pdm
- Source: Context7 MCP

### Define a simple script in pyproject.toml

Source: https://github.com/pdm-project/pdm/blob/main/docs/usage/scripts.md

Defines a 'start' script that runs 'flask run -p 54321'. Invoke with 'pdm run start'.

```toml
[tool.pdm.scripts]
start = "flask run -p 54321"
```

--------------------------------

### Run commands in a virtualenv without activating it

Source: https://github.com/pdm-project/pdm/blob/main/docs/usage/venv.md

Shows how to run scripts, sync packages, list installed packages, and list outdated packages in a specific virtualenv using the `--venv` flag. Requires the virtualenv to be created with `pdm venv create --name <name>`.

```bash
# Run a script
pdm run --venv test test
# Install packages
pdm sync --venv test
# List the packages installed
pdm list --venv test
# List the outdated packages
pdm outdated --venv test
```

--------------------------------

### Run a command in a virtual environment without activating it

Source: https://github.com/pdm-project/pdm/blob/main/docs/usage/venv.md

```bash
# Run a script
pdm run --venv test test
# Install packages
pdm sync --venv test
# List the packages installed
pdm list --venv test
# List the outdated packages
pdm outdated --venv test
```

There are other commands supporting `--venv` flag or `PDM_IN_VENV` environment variable, see the [CLI reference](../reference/cli.md). You should create the virtualenv with `pdm venv create --name <name>` before using this feature.

--------------------------------

### User Scripts

Source: https://github.com/pdm-project/pdm/blob/main/docs/usage/scripts.md

!!! note "Confuse with `[project.scripts]`?"
    There is another field `[project.scripts]` in `pyproject.toml`, and the scripts can also be invoked with `pdm run`. It's used to define the console script entry points to be installed with the package. Therefore, the executables can only be run after the project itself is installed into the environment. That is to say, you must have `distribution = true`.

    In contrast, `[tool.pdm.scripts]` defines some tasks to be run in your project. It works for projects regardless of whether the `distribution` is `true` or `false`. The tasks are primarily for development and testing purposes and support more types and settings, as will be shown later., you can regard it as a replacement for `Makefile`. It doesn't require the project to be installed but requires the existence of a `pyproject.toml` file.

    See more explanations about `[project.scripts]` [here](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#creating-executable-scripts).

--------------------------------

### Lock file > Command effects

Source: https://github.com/pdm-project/pdm/blob/main/docs/usage/lockfile.md

There are three separate pieces of project state:

1. **`pyproject.toml` declares requirements.** It records the packages you request, acceptable version ranges, dependency groups, and other resolution inputs. It is not a list of the exact versions currently installed.
2. **The lock file records a resolution.** It pins versions and artifacts for the groups included when locking. It can contain packages for several Python versions or platforms, not all of which will be installed in the current environment.
3. **The environment contains installed packages.** It can lag behind the lock file or contain packages that are not in it. Installing a selected set of dependencies does not, by default, remove everything else.

The following table describes normal successful invocations, without flags such as `--dry-run` or `--frozen-lockfile`. Commands operate in stages: an installation error can occur after the lock file has already been updated.

| Command | Requirements and group arguments | `pyproject.toml` | Lock file | Installed packages |
| --- | --- | --- | --- | --- |
| [`pdm add`](../reference/cli.md#add) | Add or change the requested requirements in one target group (`default` unless selected otherwise). | Writes the target group's declarations. | Resolves the previously locked groups plus the target group. A new lock includes `default` and the target group. | Installs the target group's dependencies; keeps unrelated packages. |
| [`pdm lock`](../reference/cli.md#lock) | Resolve the selected groups, or reuse the recorded group selection when none is specified. | Reads, but does not change, declarations. | Creates or updates the resolution; may select new versions according to the update strategy. | Does not install or remove packages. |
| [`pdm install`](../reference/cli.md#install) | Install selected groups. A new lock uses the requested groups; refreshing an existing lock preserves its group selection. | Reads, but does not change, declarations. | Creates a missing lock or updates an outdated one, reusing compatible pins where possible. A fresh lock is reused. | Installs selected dependencies; keeps unrelated packages. |
| [`pdm sync`](../reference/cli.md#sync) | Select groups already included in an existing lock. | Reads group selections without changing declarations. | Reads the locked resolution without creating or updating it. | Installs selected pinned versions; keeps unrelated packages unless a cleanup option is used. |
| [`pdm update`](../reference/cli.md#update) | Update named packages or the selected groups, using the existing constraints and update strategy. | Keeps declarations unless `--unconstrained` is used. | Updates the resolution while preserving the locked groups. | Installs the selected dependencies; keeps unrelated packages. |

`pdm update` does not add new dependencies: use `pdm add` for that. Named update targets can be declared requirements or transitive packages already in the lock. For a requirement declared outside the default group, specify its group with `-G`. Without package names, the selected groups determine the update targets.

When the project is a distributable package and the `default` group is selected, synchronization also installs the project itself unless `--no-self` is given. A project configured with `distribution = false` is not installed itself.
