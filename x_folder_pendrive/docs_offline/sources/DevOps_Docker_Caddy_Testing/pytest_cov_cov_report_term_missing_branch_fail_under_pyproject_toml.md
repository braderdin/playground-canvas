# pytest-cov — cov-report term-missing branch fail-under pyproject.toml

- Category: DevOps_Docker_Caddy_Testing
- Library ID: /pytest-dev/pytest-cov
- Source: Context7 MCP

### Configuration

Source: https://github.com/pytest-dev/pytest-cov/blob/master/docs/config.rst

### --cov-report TYPE

Type of report to generate: term, term-missing, annotate, html, xml, json, markdown, markdown-append, lcov (multi-allowed). term, term-missing may be followed by “:skip-covered”.
annotate, html, xml, json, markdown, markdown-append and lcov may be followed by “:DEST” where DEST specifies the output location. Use `--cov-report=` to not generate any output.

--------------------------------

### xdist workers measure with `branch=self.cov_branch`; only the master reports (term-missing)

Source: https://github.com/pytest-dev/pytest-cov/blob/master/src/pytest_cov/engine.py

Each `DistWorker.start()` creates its own `coverage.Coverage` passing `branch=self.cov_branch`, so `--cov-branch` and the config file (which may set branch/source in pyproject.toml) apply inside every worker. Workers never print reports -- `DistWorker.summary` is an explicit no-op -- so the `--cov-report=term-missing` terminal report is produced once by the master: the base `CovController.summary()` runs on the master after `DistMaster.finish()` combines all worker data files, and emits the report with `show_missing: ('term-missing' in self.cov_report)` for term-missing.

```python
        self.cov = coverage.Coverage(
            source=self.cov_source,
            branch=self.cov_branch,
            data_suffix=True,
            config_file=self.cov_config,
        )
# ...
    def summary(self, stream):
        """Only the master reports so do nothing."""
```

--------------------------------

### Definition of the --cov-fail-under CLI option

Source: https://github.com/pytest-dev/pytest-cov/blob/master/src/pytest_cov/plugin.py

Shows how `--cov-fail-under MIN` is registered: it accepts an integer or float (validated by `validate_fail_under`) and makes pytest fail the run if total coverage is below MIN, combined with `--cov` in `pytest_addoption`.

```python
    group.addoption(
        '--cov-fail-under',
        action='store',
        metavar='MIN',
        type=validate_fail_under,
        help='Fail if the total coverage is less than MIN.',
    )
```

--------------------------------

### Configuration

Source: https://github.com/pytest-dev/pytest-cov/blob/master/docs/config.rst

If you wish to always run pytest-cov with pytest, you can use `addopts` under the `pytest` or `tool:pytest` section of
your `setup.cfg`, or the `tool.pytest.ini_options` section of your `pyproject.toml` file.

For example, in `setup.cfg`:

```default
[tool:pytest]
addopts = --cov=<project-name> --cov-report html
```

Or for `pyproject.toml`:

```default
[tool.pytest.ini_options]
addopts = "--cov=<project-name> --cov-report html"
```

--------------------------------

### pytest --cov-report=term-missing --cov=myproj tests/ terminal report with missing lines

Source: https://github.com/pytest-dev/pytest-cov/blob/master/docs/reporting.rst

Terminal report with line numbers showing missing lines for each module. The output includes a Missing column.

```default
pytest --cov-report=term-missing --cov=myproj tests/

-------------------- coverage: platform linux2, python 2.6.4-final-0 ---------------------
Name                 Stmts   Miss  Cover   Missing
--------------------------------------------------
myproj/__init__          2      0   100%
myproj/myproj          257     13    94%   24-26, 99, 149, 233-236, 297-298, 369-370
myproj/feature4286      94      7    92%   183-188, 197
--------------------------------------------------
TOTAL                  353     20    94%

```
