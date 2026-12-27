# coveragepy — run report html xml pyproject.toml omit branch

- Category: IDE_Testing_Packaging_Infra
- Library ID: /coveragepy/coveragepy
- Source: Context7 MCP

### Execution

Source: https://github.com/coveragepy/coveragepy/blob/main/doc/source.rst

```toml
[tool.coverage.run]
omit = [
    # omit anything in a .local directory anywhere
    "*/.local/*",
    # omit everything in /usr
    "/usr/*",
    # omit this single file
    "utils/tirefire.py",
    ]
```

```ini
[run]
omit =
    # omit anything in a .local directory anywhere
    */.local/*
    # omit everything in /usr
    /usr/*
    # omit this single file
    utils/tirefire.py
```

```toml
# You can also use sections like [tool.coverage.run]
[run]
omit = [
    # omit anything in a .local directory anywhere
    "*/.local/*",
    # omit everything in /usr
    "/usr/*",
    # omit this single file
    "utils/tirefire.py",
    ]
```

```ini
[coverage:run]
omit =
    # omit anything in a .local directory anywhere
    */.local/*
    # omit everything in /usr
    /usr/*
    # omit this single file
    utils/tirefire.py
```

--------------------------------

### [run] > [run] omit

Source: https://github.com/coveragepy/coveragepy/blob/main/doc/config.rst

### [run] omit

(multi-string) A list of file name patterns, the files to leave out of
measurement or reporting.  See [Specifying source files](source.md#source) for details.

--------------------------------

### Enable branch coverage with --branch flag

Source: https://github.com/coveragepy/coveragepy/blob/main/doc/branch.rst

Command to run coverage.py with branch coverage enabled for the program myprog.py. After this, coverage report, html, xml, or json will include branch information in their outputs.

```python
coverage run --branch myprog.py
```

--------------------------------

### Branch coverage measurement > How to measure branch coverage

Source: https://github.com/coveragepy/coveragepy/blob/main/doc/branch.rst

To measure branch coverage, run coverage.py with the `--branch` flag:

```python
coverage run --branch myprog.py
```

When you report on the results with `coverage report` or `coverage html`, the percentage of branch possibilities taken will be included in the percentage covered total for each file.  The coverage percentage for a file is the actual executions divided by the execution opportunities.  Each line in the file is an execution opportunity, as is each branch destination.

The HTML report gives information about which lines had missing branches. Lines that were missing some branches are shown in yellow, with an annotation at the far right showing branch destination line numbers that were not exercised.

The XML and JSON reports produced by `coverage xml` and `coverage json` also include branch information, including separate statement and branch coverage percentages.

--------------------------------

### TOML [run] omit configuration (alternative section)

Source: https://github.com/coveragepy/coveragepy/blob/main/doc/source.rst

Configure omit patterns in a TOML file using the [run] section. This is an alternative to the [tool.coverage.run] section, but the source notes that sections like [tool.coverage.run] are also supported.

```toml
# You can also use sections like [tool.coverage.run]
[run]
omit = [
    # omit anything in a .local directory anywhere
    "*/.local/*",
    # omit everything in /usr
    "/usr/*",
    # omit this single file
    "utils/tirefire.py",
    ]
```
