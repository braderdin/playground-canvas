# ruff — pyproject.toml lint rules format ignore check fix

- Category: DevOps_Docker_Caddy_Testing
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

### Select and ignore rules in pyproject.toml

Source: https://github.com/astral-sh/ruff/blob/main/docs/linter.md

Configuration for pyproject.toml that enables all E and F rules except F401. Use this to set the initial rule set explicitly.

```TOML
[tool.ruff.lint]
select = ["E", "F"]
ignore = ["F401"]
```

--------------------------------

### Error suppression > Configuration

Source: https://github.com/astral-sh/ruff/blob/main/docs/linter.md

To omit a lint rule everywhere, add it to the "ignore" list via the [`lint.ignore`](settings.md#lint_ignore)
setting, either on the command-line or in your `pyproject.toml` or `ruff.toml` file.

To omit a lint rule within specific files based on file path prefixes or patterns,
see the [`lint.per-file-ignores`](settings.md#lint_per-file-ignores) setting.

--------------------------------

### Rule selection

Source: https://github.com/astral-sh/ruff/blob/main/docs/linter.md

To resolve the enabled rule set, Ruff may need to reconcile [`lint.select`](settings.md#lint_select) and
[`lint.ignore`](settings.md#lint_ignore) from a variety of sources, including the current `pyproject.toml`,
any inherited `pyproject.toml` files, and the CLI (e.g., [`--select`](settings.md#lint_select)).

In those scenarios, Ruff uses the "highest-priority" [`select`](settings.md#lint_select) as the basis for
the rule set, and then applies [`extend-select`](settings.md#lint_extend-select) and
[`ignore`](settings.md#lint_ignore) adjustments. CLI options are given higher priority than
`pyproject.toml` options, and the current `pyproject.toml` file is given higher priority than any
inherited `pyproject.toml` files.

For example, given the following configuration file:

=== "pyproject.toml"

    ```toml
    [tool.ruff.lint]
    select = ["E", "F"]
    ignore = ["F401"]
    ```

=== "ruff.toml"

    ```toml
    [lint]
    select = ["E", "F"]
    ignore = ["F401"]
    ```

Running `ruff check --select F401` would result in Ruff enforcing `F401`, and no other rules.

Running `ruff check --extend-select B` would result in Ruff enforcing the `E`, `F`, and `B` rules,
with the exception of `F401`.

--------------------------------

### Select suspicious category except UP rules in pyproject.toml

Source: https://github.com/astral-sh/ruff/blob/main/docs/linter.md

Selects all suspicious rules but ignores UP rules, showing that a linter prefix overrides a category.

```TOML
[tool.ruff.lint]
    preview = true
    select = ["suspicious"]
    ignore = ["UP"]
```
