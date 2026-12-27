# bandit — pyproject.toml skip tests severity confidence cli scan

- Category: Security_OWASP_Hardening
- Library ID: /pycqa/bandit
- Source: Context7 MCP

### Scanning Behavior > Skipping Tests

Source: https://github.com/pycqa/bandit/blob/main/doc/source/config.rst

The bandit config may contain optional lists of test IDs to either include
(tests) or exclude (skips). These lists are equivalent to using -t and
-s on the command line. If only tests is given then bandit will include
only those tests, effectively excluding all other tests. If only skips
is given then bandit will include all tests not in the skips list. If both are
given then bandit will include only tests in tests and then remove skips
from that set. It is an error to include the same test ID in both tests and
skips.

Note that command line options -t/-s can still be used in conjunction with
tests and skips given in a config. The result is to concatenate -t with
tests and likewise for -s and skips before working out the tests to run.

--------------------------------

### Configuration > Bandit Settings

Source: https://github.com/pycqa/bandit/blob/main/doc/source/config.rst

Projects may include an INI file named .bandit, which specifies
command line arguments that should be supplied for that project.
In addition or alternatively, you can use a YAML or TOML file, which
however needs to be explicitly specified using the -c option.
The currently supported arguments are:

`targets`
: comma separated list of target dirs/files to run bandit on

`exclude`
: comma separated list of excluded paths – *INI only*

`exclude_dirs`
: comma separated list of excluded paths (directories or files) – *YAML and TOML only*

`skips`
: comma separated list of tests to skip

`tests`
: comma separated list of tests to run

To use this, put an INI file named .bandit in your project’s directory.
Command line arguments must be in [bandit] section.
For example:

```ini
# FILE: .bandit
[bandit]
exclude = tests,path/to/file
tests = B201,B301
skips = B101,B601
```

Alternatively, put a YAML or TOML file anywhere, and use the -c option.
For example:

```yaml
# FILE: bandit.yaml
exclude_dirs: ['tests', 'path/to/file']
tests: ['B201', 'B301']
skips: ['B101', 'B601']
```

```toml
# FILE: pyproject.toml
[tool.bandit]
exclude_dirs = ["tests", "path/to/file"]
tests = ["B201", "B301"]
skips = ["B101", "B601"]
```

Then run bandit like this:

```console
bandit -c bandit.yaml -r .
```

```console
bandit -c pyproject.toml -r .
```

Note that Bandit will look for .bandit file only if it is invoked with -r option.
If you do not use -r or the INI file’s name is not .bandit, you can specify
the file’s path explicitly with –ini option, e.g.

```console
bandit --ini tox.ini
```

If Bandit is used via [pre-commit](https://pre-commit.com/) and a config file, you have to specify the config file
and optional additional dependencies in the [pre-commit](https://pre-commit.com/) configuration:

```yaml
repos:
- repo: https://github.com/PyCQA/bandit
  rev: '' # Update me!
  hooks:
  - id: bandit
    args: ["-c", "pyproject.toml"]
    additional_dependencies: ["bandit[toml]"]
```

--------------------------------

### pyproject.toml configuration example

Source: https://github.com/pycqa/bandit/blob/main/doc/source/config.rst

Example bandit configuration in a pyproject.toml file. It uses the [tool.bandit] table and can specify exclude_dirs, tests, skips, and plugin overrides. Run with 'bandit -c pyproject.toml -r .'.

```toml
[tool.bandit]
exclude_dirs = ["tests", "path/to/file"]
tests = ["B201", "B301"]
skips = ["B101", "B601"]

[tool.bandit.any_other_function_with_shell_equals_true]
no_shell = [
  "os.execl",
  "os.execle",
  "os.execlp",
  "os.execlpe",
  "os.execv",
  "os.execve",
  "os.execvp",
  "os.execvpe",
  "os.spawnl",
  "os.spawnle",
  "os.spawnlp",
  "os.spawnlpe",
  "os.spawnv",
  "os.spawnve",
  "os.spawnvp",
  "os.spawnvpe",
  "os.startfile"
]
shell = [
  "os.system",
  "os.popen",
  "os.popen2",
  "os.popen3",
  "os.popen4",
  "popen2.popen2",
  "popen2.popen3",
  "popen2.popen4",
  "popen2.Popen3",
  "popen2.Popen4",
  "commands.getoutput",
  "commands.getstatusoutput"
]
subprocess = [
  "subprocess.Popen",
  "subprocess.call",
  "subprocess.check_call",
  "subprocess.check_output"
]

```

--------------------------------

### -ll severity filter mapping and exit-status logic

Source: https://github.com/pycqa/bandit/blob/main/bandit/cli/main.py

The -l/--level flag is a count argument: -ll raises args.severity to 2 (default 1), and sev_level = constants.RANKING[args.severity - 1] maps that to RANKING[1] = "MEDIUM". So -ll reports only issues of MEDIUM or HIGH severity (and only those issues also meet the confidence threshold). The same sev_level/conf_level are passed to output_results and to results_count, and the final block makes the CLI exit with code 1 when the filtered (reported) issue count is > 0 — unless --exit-zero is given, in which case it exits 0. This is the behavior CI sees. Note metrics totals are unaffected by this filter (see tester.py snippet).

```python
    severity_group.add_argument(
        "-l",
        "--level",
        dest="severity",
        action="count",
        default=1,
        help="report only issues of a given severity level or "
        "higher (-l for LOW, -ll for MEDIUM, -lll for HIGH)",
    )
# ...
    parser.add_argument(
        "--exit-zero",
        action="store_true",
        dest="exit_zero",
        default=False,
        help="exit with 0, " "even with results found",
    )
# ...
    sev_level = constants.RANKING[args.severity - 1]
    conf_level = constants.RANKING[args.confidence - 1]
    b_mgr.output_results(
        args.context_lines,
        sev_level,
        conf_level,
        args.output_file,
        args.output_format,
        args.msg_template,
    )

    if (
        b_mgr.results_count(sev_filter=sev_level, conf_filter=conf_level) > 0
        and not args.exit_zero
    ):
        sys.exit(1)
    else:
        sys.exit(0)
```

--------------------------------

### Issue threshold check behind the -l/-ll filter

Source: https://github.com/pycqa/bandit/blob/main/bandit/core/issue.py

Issue.filter is the predicate used (via manager.filter_results/get_issue_list) by both the formatters and results_count. It keeps an issue only if its severity rank AND its confidence rank are each >= the corresponding threshold rank. For -ll the severity threshold is MEDIUM, so LOW-severity issues are dropped from the report and from the exit-status count.

```python
    def filter(self, severity, confidence):
        """Utility to filter on confidence and severity

        This function determines whether an issue should be included by
        comparing the severity and confidence rating of the issue to minimum
        thresholds specified in 'severity' and 'confidence' respectively.

        Formatters should call manager.filter_results() directly.

        This will return false if either the confidence or severity of the
        issue are lower than the given threshold values.

        :param severity: Severity threshold
        :param confidence: Confidence threshold
        :return: True/False depending on whether issue meets threshold

        """
        rank = constants.RANKING
        return rank.index(self.severity) >= rank.index(
            severity
        ) and rank.index(self.confidence) >= rank.index(confidence)
```
