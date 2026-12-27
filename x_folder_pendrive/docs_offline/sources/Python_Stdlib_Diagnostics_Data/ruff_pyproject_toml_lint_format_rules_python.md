# ruff — pyproject.toml lint format rules python

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /astral-sh/ruff
- Source: Context7 MCP

### pyproject.toml: Configure lint and format settings

Source: https://github.com/astral-sh/ruff/blob/main/docs/configuration.md

Example configuration for pyproject.toml. Enables flake8-bugbear rules, ignores E501, marks B rules as unfixable, sets per-file ignores for E402, and uses single quotes in ruff format.

```toml
[tool.ruff.lint]
# 1. Enable all flake8-bugbear (`B`) rules, in addition to the defaults.
extend-select = ["B"]

# 2. Avoid enforcing line-length violations (`E501`)
ignore = ["E501"]

# 3. Avoid trying to fix flake8-bugbear (`B`) violations.
unfixable = ["B"]

# 4. Ignore `E402` (import violations) in all `__init__.py` files, and in selected subdirectories.
[tool.ruff.lint.per-file-ignores]
"__init__.py" = ["E402"]
"**/{tests,docs,tools}/*" = ["E402"]

[tool.ruff.format]
# 5. Use single quotes in `ruff format`.
quote-style = "single"
```

--------------------------------

### Enable pydocstyle rules in pyproject.toml

Source: https://github.com/astral-sh/ruff/blob/main/docs/tutorial.md

Adds the `D` rule category and sets the pydocstyle convention to `google`, alongside the `UP` rules.

```toml
[project]
requires-python = ">=3.10"

[tool.ruff.lint]
extend-select = [
  "UP",  # pyupgrade
  "D",   # pydocstyle
]

[tool.ruff.lint.pydocstyle]
convention = "google"
```

--------------------------------

### Default configuration in pyproject.toml

Source: https://github.com/astral-sh/ruff/blob/main/docs/configuration.md

Equivalent to Ruff's default configuration when left unspecified. Includes exclusions, line-length, indent-width, target-version, lint settings, and format settings.

```toml
[tool.ruff]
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

[tool.ruff.lint]
# select = [...]  # See the Default Rules page for the full listing.
ignore = []

# Allow fix for all enabled rules (when `--fix`) is provided.
fixable = ["ALL"]
unfixable = []

# Allow unused variables when underscore-prefixed.
dummy-variable-rgx = "^(_+|(_+[\\p{XID_Continue}]*[\\p{XID_Continue}--_]+?))$"

[tool.ruff.format]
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

### extend-select TOML syntax under [tool.ruff.lint]

Source: https://github.com/astral-sh/ruff/blob/main/crates/ruff_workspace/src/options.rs

The `extend_select` option definition in Ruff's settings metadata, showing the exact pyproject.toml syntax: `extend-select = ["B"]` placed under `[tool.ruff.lint]` to add rule selectors on top of the defaults (unlike `select`, which replaces them).

```rust
    /// A list of rule codes or prefixes to enable, in addition to those
    /// specified by [`select`](#lint_select).
    ///
    /// Unlike [`select`](#lint_select), which _replaces_ the default rule set
    /// when specified, `extend-select` _adds_ to whatever rules are already
    /// active. This makes `extend-select` the preferred option when you want
    /// to enable additional rules on top of the defaults without having to
    /// enumerate them.
    ///
    /// For example, to enable the defaults plus flake8-bugbear:
    ///
    /// ```toml
    /// [tool.ruff.lint]
    /// # Adds flake8-bugbear on top of the default rules.
    /// extend-select = ["B"]
    /// ```
    ///
    /// Using `select = ["B"]` instead would _replace_ the defaults, enabling
    /// only flake8-bugbear.
```

--------------------------------

### Rule selection

Source: https://github.com/astral-sh/ruff/blob/main/docs/linter.md

For example, a configuration that enables some of the most popular rules (without being too
pedantic) might look like the following:

=== "pyproject.toml"

    ```toml
    [tool.ruff.lint]
    select = [
        # pycodestyle
        "E",
        # Pyflakes
        "F",
        # pyupgrade
        "UP",
        # flake8-bugbear
        "B",
        # flake8-simplify
        "SIM",
        # isort
        "I",
    ]
    ```

=== "ruff.toml"

    ```toml
    [lint]
    select = [
        # pycodestyle
        "E",
        # Pyflakes
        "F",
        # pyupgrade
        "UP",
        # flake8-bugbear
        "B",
        # flake8-simplify
        "SIM",
        # isort
        "I",
    ]
    ```
