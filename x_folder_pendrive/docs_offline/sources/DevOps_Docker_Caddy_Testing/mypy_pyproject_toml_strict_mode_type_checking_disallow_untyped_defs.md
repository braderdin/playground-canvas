# mypy — pyproject.toml strict mode type checking disallow_untyped_defs

- Category: DevOps_Docker_Caddy_Testing
- Library ID: /python/mypy
- Source: Context7 MCP

### Example pyproject.toml with global and per-module mypy options

Source: https://github.com/python/mypy/blob/master/docs/source/config_file.rst

Place this file at the root of your repo or append it to an existing pyproject.toml, then run mypy. It sets global options like python_version, warn_return_any, warn_unused_configs, and exclude patterns, and uses [[tool.mypy.overrides]] for per-module options. Note the TOML string escaping differences between literal and basic strings in the exclude list.

```toml
# mypy global options:

[tool.mypy]
python_version = "3.10"
warn_return_any = true
warn_unused_configs = true
exclude = [
    '^file1\.py$',  # TOML literal string (single-quotes, no escaping necessary)
    "^file2\\.py$",  # TOML basic string (double-quotes, backslash and other characters need escaping)
]

# mypy per-module options:

[[tool.mypy.overrides]]
module = "mycode.foo.*"
disallow_untyped_defs = true

[[tool.mypy.overrides]]
module = "mycode.bar"
warn_return_any = false

[[tool.mypy.overrides]]
module = [
    "somelibrary",
    "some_other_library"
]
ignore_missing_imports = true

```

--------------------------------

### Untyped definitions and calls > disallow_untyped_defs

Source: https://github.com/python/mypy/blob/master/docs/source/config_file.rst

### disallow_untyped_defs

* **Type:**
  boolean
* **Default:**
  False

Disallows defining functions without type annotations or with incomplete type
annotations (a superset of [`disallow_incomplete_defs`](#confval-disallow_incomplete_defs)).

For example, it would report an error for `def f(a, b)` and `def f(a: int, b)`.

--------------------------------

### Mypy configuration equivalent to --strict

Source: https://github.com/python/mypy/blob/master/docs/source/existing_code.rst

Configuration file options that replicate the behavior of `mypy --strict` as of mypy 1.0. Use this as a starting point for stricter type checking; you can enable individual options per-module.

```text
# Start off with these
warn_unused_configs = True
warn_redundant_casts = True
warn_unused_ignores = True

# Getting this passing should be easy
strict_equality = True

# Strongly recommend enabling this one as soon as you can
check_untyped_defs = True

# These shouldn't be too much additional work, but may be tricky to
# get passing if you use a lot of untyped libraries
disallow_subclassing_any = True
disallow_untyped_decorators = True
disallow_any_generics = True

# These next few are various gradations of forcing use of type annotations
disallow_untyped_calls = True
disallow_incomplete_defs = True
disallow_untyped_defs = True

# This one isn't too hard to get passing, but return on investment is lower
no_implicit_reexport = True

# This one can be tricky to get passing if you use a lot of untyped libraries
warn_return_any = True

# This one is a catch-all flag for the rest of strict checks that are technically
# correct but may not be practical
extra_checks = True
```

--------------------------------

### Introduce stricter options

Source: https://github.com/python/mypy/blob/master/docs/source/existing_code.rst

The following config is equivalent to `--strict` (as of mypy 1.0):

```text
# Start off with these
warn_unused_configs = True
warn_redundant_casts = True
warn_unused_ignores = True

# Getting this passing should be easy
strict_equality = True

# Strongly recommend enabling this one as soon as you can
check_untyped_defs = True

# These shouldn't be too much additional work, but may be tricky to
# get passing if you use a lot of untyped libraries
disallow_subclassing_any = True
disallow_untyped_decorators = True
disallow_any_generics = True

# These next few are various gradations of forcing use of type annotations
disallow_untyped_calls = True
disallow_incomplete_defs = True
disallow_untyped_defs = True

# This one isn't too hard to get passing, but return on investment is lower
no_implicit_reexport = True

# This one can be tricky to get passing if you use a lot of untyped libraries
warn_return_any = True

# This one is a catch-all flag for the rest of strict checks that are technically
# correct but may not be practical
extra_checks = True
```

--------------------------------

### Strict mode and configuration

Source: https://github.com/python/mypy/blob/master/docs/source/getting_started.rst

Mypy has a *strict mode* that enables a number of additional checks,
like [`--disallow-untyped-defs`](command_line.md#cmdoption-mypy-disallow-untyped-defs).

If you run mypy with the [`--strict`](command_line.md#cmdoption-mypy-strict) flag, you
will basically never get a type related error at runtime without a corresponding
mypy error, unless you explicitly circumvent mypy somehow.

However, this flag will probably be too aggressive if you are trying
to add static types to a large, existing codebase. See [Using mypy with an existing codebase](existing_code.md#existing-code)
for suggestions on how to handle that case.

Mypy is very configurable, so you can start with using `--strict`
and toggle off individual checks. For instance, if you use many third
party libraries that do not have types,
[`--ignore-missing-imports`](command_line.md#cmdoption-mypy-ignore-missing-imports)
may be useful. See [Introduce stricter options](existing_code.md#getting-to-strict) for how to build up to `--strict`.

See [The mypy command line](command_line.md#command-line) and [The mypy configuration file](config_file.md#config-file) for a complete reference on
configuration options.
