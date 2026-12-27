# pre-commit — yaml config repos hooks autoupdate ci python

- Category: Code_Quality_Lint_Typing
- Library ID: /pre-commit/pre-commit
- Source: Context7 MCP

### The `pre-commit` CLI > Command reference > `pre-commit autoupdate`

Source: https://github.com/pre-commit/pre-commit

Auto-update the pre-commit config to the latest repos' versions.
Implementation: `pre_commit.commands.autoupdate.autoupdate`.

Options: `-c/--config` (default `.pre-commit-config.yaml`);
`--bleeding-edge` (update to `HEAD` instead of the latest tag — maps to
`tags_only=False`); `--freeze` (store frozen hashes in `rev`, printing the
tag as ` # frozen: ...` comment); `--repo REPO` (repeatable, only update
those repos); `-j/--jobs` (threads, default `1`; `0` means CPU count).

Behavior: first runs `migrate_config` quietly; clones each non-`local`/
non-`meta` repo, fetches `HEAD`, computes the best tag (`git describe
--abbrev=0` for tags-only or `--exact` otherwise; uses `get_best_candidate_tag`
which prefers a tag containing `.`); verifies the manifest loads and that no
configured hook id disappeared at the new rev (else
`RepositoryCannotBeUpdatedError`, reported and `retv=1`); rewrites `rev:`
lines preserving style.  Exit code 1 if a repo listed with `--repo` was not
found in the config.

--------------------------------

### pre_commit.commands.autoupdate.autoupdate

Source: https://github.com/pre-commit/pre-commit

Auto-update the pre-commit config to the latest versions of repos. Returns 0 on success, 1 when a listed repo is not found or cannot be updated.

```APIDOC
## `pre_commit.commands.autoupdate.autoupdate`

### Description
Auto-update the pre-commit config to the latest versions of repos.

### Signature
```python
def autoupdate(
        config_file: str,
        tags_only: bool,
        freeze: bool,
        repos: Sequence[str] = (),
        jobs: int = 1,
) -> int:
    """Auto-update the pre-commit config to the latest versions of repos."""
```

### Parameters
- `config_file` (str) - Required - Path to the config to update
- `tags_only` (bool) - Required - True for `--bleeding-edge` off: `git describe --abbrev=0` (latest tag); False: exact tag or `FETCH_HEAD` hash
- `freeze` (bool) - Required - Store the resolved hash in `rev` with a `# frozen:` comment
- `repos` (Sequence[str]) - Optional, default `()` - Only update the listed repo URLs
- `jobs` (int) - Optional, default `1` - Thread pool size; `0` → CPU count

### Returns
`int` — 0 on success; 1 when a listed repo is not in the config (`repos (...) were not found in <config_file>`) or when a repo cannot be updated to a rev that keeps all configured hooks.

### Raises
Nothing directly; per-repo failures are caught as `RepositoryCannotBeUpdatedError`, printed, and reflected in the return value. First runs `migrate_config(config_file, quiet=True)`.

### Request Example
```python
from pre_commit.commands.autoupdate import autoupdate

ret = autoupdate('.pre-commit-config.yaml', tags_only=True, freeze=True)
```

```python
# partial update + parallel jobs
ret = autoupdate(
    '.pre-commit-config.yaml',
    tags_only=False, freeze=False,
    repos=['https://github.com/pre-commit/pre-commit-hooks'],
    jobs=8,
)
```
```

--------------------------------

### .pre-commit-config.yaml (CONFIG_SCHEMA)

Source: https://github.com/pre-commit/pre-commit

## `.pre-commit-config.yaml` (CONFIG_SCHEMA)

Top-level keys (all optional except `repos`):

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `repos` | array of repo dicts | required | Repositories (and `local`/`meta` repos) whose hooks run |
| `default_install_hook_types` | array of `HOOK_TYPES` | `['pre-commit']` | Hook types `pre-commit install` installs when `-t` is not given |
| `default_language_version` | map language → string | `{}` | Per-language `language_version` default; each key validated with `NoAdditionalKeys(language_names)`; values default to `C.DEFAULT` |
| `default_stages` | array of stage names | `STAGES` | Default `stages` for hooks that don't specify their own |
| `files` | regex string | `''` | Include filter applied to candidate filenames at the config level (`check_string_regex`) |
| `exclude` | regex string | `^$` | Exclude filter applied at the config level |
| `fail_fast` | bool | `False` | Stop after the first failing hook |
| `minimum_pre_commit_version` | string | `'0'` | Required pre-commit version; verified with `check_min_version` (error if the installed version is older) |
| `ci` | dict | (no default) | Optional, opaque dict for pre-commit.ci configuration; never warned about |

Unknown top-level keys trigger `warn_unknown_keys_root` (a warning listing
the extra keys).  Legacy plural form `default_language_versions` and other
old keys are not accepted.

`files`/`exclude` top-level values are checked by `OptionalSensibleRegexAtTop`
which warns when the value contains `'/*'` (a glob, not a regex) or
`[\\/]`-style slash classes (pre-commit normalizes slashes to forward
slashes).

--------------------------------

### autoupdate function signature

Source: https://github.com/pre-commit/pre-commit

Defines the autoupdate function that auto-updates the pre-commit config to the latest versions of repos. Returns 0 on success, 1 on failure. First runs migrate_config(config_file, quiet=True).

```python
def autoupdate(
        config_file: str,
        tags_only: bool,
        freeze: bool,
        repos: Sequence[str] = (),
        jobs: int = 1,
) -> int:
    """Auto-update the pre-commit config to the latest versions of repos."""
```

--------------------------------

### Filter non-local/meta repos for autoupdate

Source: https://github.com/pre-commit/pre-commit

Loads config and filters out LOCAL and META repos, leaving only updatable ones. Useful for autoupdate-style workflows.

```python
# autoupdate-style use: only non-local/meta repos can be updated
from pre_commit.clientlib import load_config, LOCAL, META

config = load_config('.pre-commit-config.yaml')
updatable = [
    repo for repo in config['repos']
    if repo['repo'] not in {LOCAL, META}
]
```
