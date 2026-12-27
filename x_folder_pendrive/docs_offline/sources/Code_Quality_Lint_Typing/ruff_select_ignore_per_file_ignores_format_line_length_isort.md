# ruff — select ignore per-file-ignores format line-length isort

- Category: Code_Quality_Lint_Typing
- Library ID: /astral-sh/ruff
- Source: Context7 MCP

### Error suppression > Configuration

Source: https://github.com/astral-sh/ruff/blob/main/docs/linter.md

To omit a lint rule everywhere, add it to the "ignore" list via the [`lint.ignore`](settings.md#lint_ignore)
setting, either on the command-line or in your `pyproject.toml` or `ruff.toml` file.

To omit a lint rule within specific files based on file path prefixes or patterns,
see the [`lint.per-file-ignores`](settings.md#lint_per-file-ignores) setting.

--------------------------------

### Default configuration in ruff.toml

Source: https://github.com/astral-sh/ruff/blob/main/docs/configuration.md

Equivalent to Ruff's default configuration when left unspecified, using the ruff.toml format without the [tool.ruff] prefix. Includes exclusions, line-length, indent-width, target-version, lint settings, and format settings.

```toml
# Exclude a variety of commonly ignored directories.
exclude = [
    ".bzr",
    ".direnv",
    ".eggs",
    ".git",
    ".git-rewrite",
    ".hg",
    ".ipynb_checkpoints",
    ".mypy_cache",
    ".nox",
    ".pants.d",
    ".pyenv",
    ".pytest_cache",
    ".pytype",
    ".ruff_cache",
    ".svn",
    ".tox",
    ".venv",
    ".vscode",
    "__pypackages__",
    "_build",
    "buck-out",
    "build",
    "dist",
    "node_modules",
    "site-packages",
    "venv",
]

# Same as Black.
line-length = 88
indent-width = 4

# Assume Python 3.11
target-version = "py311"

[lint]
# select = [...]  # See the Default Rules page for the full listing.
ignore = []

# Allow fix for all enabled rules (when `--fix`) is provided.
fixable = ["ALL"]
unfixable = []

# Allow unused variables when underscore-prefixed.
dummy-variable-rgx = "^(_+|(_+[\\p{XID_Continue}]*[\\p{XID_Continue}--_]+?))$"

[format]
# Like Black, use double quotes for strings.
quote-style = "double"

# Like Black, indent with spaces, rather than tabs.
indent-style = "space"

# Like Black, respect magic trailing commas.
skip-magic-trailing-comma = false

# Like Black, automatically detect the appropriate line ending.
line-ending = "auto"

# Enable auto-formatting of code examples in docstrings. Markdown,
# reStructuredText code/literal blocks and doctests are all supported.
#
# This is currently disabled by default, but it is planned for this
# to be opt-out in the future.
docstring-code-format = false

# Set the line length limit used when formatting code snippets in
# docstrings.
#
# This only has an effect when the `docstring-code-format` setting is
# enabled.
docstring-code-line-length = "dynamic"
```

--------------------------------

### per-file-ignores configuration schema (ruff.schema.json)

Source: https://github.com/astral-sh/ruff/blob/main/ruff.schema.json

Authoritative schema for scoping by file pattern: `lint.per-file-ignores` maps glob patterns to lists of rule codes/prefixes to exclude for matching files. To scope the ban, configure `banned-api` globally and then ignore `TID251` for test paths (e.g. `"tests/**" = ["TID251"]`), so `unittest.mock` remains banned outside test files.

```json
    "per-file-ignores": {
      "description": "A list of mappings from file pattern to rule codes or prefixes to\nexclude, when considering any matching files. An initial '!' negates\nthe file pattern.\n\nFor more information on the glob syntax, refer to the [`globset` documentation](https://docs.rs/globset/latest/globset/#syntax).",
      "type": [
        "object",
        "null"
      ],
      "additionalProperties": {
        "type": "array",
        "items": {
          "$ref": "#/definitions/RuleSelector"
        }
      },
      "deprecated": true
    },
```

--------------------------------

### extend-per-file-ignores is scoped under tool.ruff.lint

Source: https://github.com/astral-sh/ruff/blob/main/crates/ruff_workspace/src/options.rs

Defines `extend-per-file-ignores` inside `LintOptions` with option scope `extend-per-file-ignores`, confirming it belongs in the `[tool.ruff.lint]` table and takes a dict mapping file patterns to rule selectors (e.g. `[tool.ruff.lint] extend-per-file-ignores = { "__init__.py" = ["E402"] }`).

```rust
    /// A list of mappings from file pattern to rule codes or prefixes to
    /// exclude, in addition to any rules excluded by [`per-file-ignores`](#lint_per-file-ignores).
    #[option(
        default = "{}",
        value_type = "dict[str, list[RuleSelector]]",
        scope = "extend-per-file-ignores",
        example = r#"
            # Also ignore `E402` in all `__init__.py` files.
            "__init__.py" = ["E402"]
        "#
    )]
    pub extend_per_file_ignores: Option<FxHashMap<String, Vec<UnresolvedRuleSelector>>>,
    // WARNING: Don't add new options to this type. Add them to `LintOptions` instead.
}
```

--------------------------------

### Default ruff.toml configuration

Source: https://github.com/astral-sh/ruff/blob/main/README.md

Default configuration equivalent when no settings are specified. Includes exclusions, line-length, target-version, lint and format settings. In pyproject.toml, prefix section headers with tool.ruff.

```toml
# Exclude a variety of commonly ignored directories.
exclude = [
    ".bzr",
    ".direnv",
    ".eggs",
    ".git",
    ".git-rewrite",
    ".hg",
    ".ipynb_checkpoints",
    ".mypy_cache",
    ".nox",
    ".pants.d",
    ".pyenv",
    ".pytest_cache",
    ".pytype",
    ".ruff_cache",
    ".svn",
    ".tox",
    ".venv",
    ".vscode",
    "__pypackages__",
    "_build",
    "buck-out",
    "build",
    "dist",
    "node_modules",
    "site-packages",
    "venv",
]

# Same as Black.
line-length = 88
indent-width = 4

# Assume Python 3.11
target-version = "py311"

[lint]
# select = [...]  # See the Default Rules page for the full listing.
ignore = []

# Allow fix for all enabled rules (when `--fix`) is provided.
fixable = ["ALL"]
unfixable = []

# Allow unused variables when underscore-prefixed.
dummy-variable-rgx = "^(_+|(_+[\\p{XID_Continue}]*[\\p{XID_Continue}--_]+?))$"

[format]
# Like Black, use double quotes for strings.
quote-style = "double"

# Like Black, indent with spaces, rather than tabs.
indent-style = "space"

# Like Black, respect magic trailing commas.
skip-magic-trailing-comma = false

# Like Black, automatically detect the appropriate line ending.
line-ending = "auto"

```
