# nuitka — module standalone compile options exclude

- Category: Compile_Security_Android_Cpp_CSharp
- Library ID: /nuitka/nuitka
- Source: Context7 MCP

### Create standalone distribution with --mode=standalone

Source: https://github.com/nuitka/nuitka/blob/develop/README.rst

Produces a folder for distribution to other systems. Following all imports is default; use --nofollow-import-to to exclude modules, but an ImportError will be raised at runtime if they are imported. Data files can be included with --include-data-files.

```bash
python -m nuitka --mode=standalone program.py
```

--------------------------------

### --nofollow-import-to: per-module exclusion from compilation that overrides all other options

Source: https://github.com/nuitka/nuitka/blob/develop/nuitka/options/OptionParsing.py

The classic per-module mechanism: '--nofollow-import-to=MODULE' makes Nuitka not follow into that module (so it is not compiled; it is then used from bytecode). The help text states it applies to the named module even if used and 'overrides all other options', i.e. it wins over user package configuration and include/follow options, making it the documented way to demote a single problematic third-party module.

```python
follow_group.add_option(
    "--nofollow-import-to",
    action="append",
    dest="follow_not_modules",
    metavar="MODULE_PATTERN",
    default=[],
    help="""\
Do not follow to that module name even if used, or if a package name, to the
whole package in any case, overrides all other options. This can also contain
patterns, e.g. "*.tests". Can be given multiple times. Default empty.""",
)
```

--------------------------------

### Use Case 4 - Program Distribution

Source: https://github.com/nuitka/nuitka/blob/develop/README.rst

For distribution to other systems, there is the standalone mode, which
   produces a folder for which you can specify ``--mode=standalone``.

.. code:: bash

   python -m nuitka --mode=standalone program.py

Following all imports is default in this mode. You can selectively
   exclude modules by specifically saying ``--nofollow-import-to``, but
   then an ``ImportError`` will be raised when import of it is attempted at
   program run time. This may cause different behavior, but it may also
   improve your compile time if done wisely.

For data files to be included, use the option
   ``--include-data-files=<source>=<target>`` where the source is a file
   system path, but the target has to be specified relative. For the
   standalone mode, you can also copy them manually, but this can do extra
   checks, and for the onefile mode, there is no manual copying possible.

To copy some or all file in a directory, use the option
   ``--include-data-files=/etc/*.txt=etc/`` where you get to specify shell
   patterns for the files, and a subdirectory where to put them, indicated
   by the trailing slash.

.. important::

   Nuitka does not consider data files code, do not include DLLs, or
   Python files as data files, and expect them to work, they will not,
   unless you really know what you are doing.

In the following, non-code data files are all files, not matching on of
   these criterions.

+------------+----------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------+
| Suffix     | Rationale                                                                              | Solution                                                                                               |
+============+========================================================================================+========================================================================================================+
| ``.py``    | Nuitka trims even the stdlib modules to be included. If it doesn't see Python code,    | Use ``--include-module`` on them instead                                                               |
|            | there is no dependencies analyzed, and as a result it will just not work.              |                                                                                                        |
+------------+----------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------+
| ``.pyc``   | Same as ``.py``.                                                                       | Use ``--include-module`` on them from their source code instead.                                       |
+------------+----------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------+
| ``.pyo``   | Same as ``.pyc``.                                                                      | Use ``--include-module`` on them from their source code instead.                                       |
+------------+----------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------+

--------------------------------

### --include-package option

Source: https://github.com/nuitka/nuitka/blob/develop/nuitka/options/OptionParsing.py

Help text from the 'Control the inclusion of modules and packages' group explaining that --include-package takes a Python namespace (e.g. some_package.sub_package) and includes the whole package plus all modules below that disk location, making them importable; sub-packages like tests can be excluded with --nofollow-import-to=*.tests.

```python
include_group.add_option(
    "--include-package",
    action="append",
    dest="include_packages",
    metavar="PACKAGE",
    default=[],
    help="""\
Include a whole package. Give as a Python namespace, e.g. "some_package.sub_package"
and Nuitka will then find it and include it and all the modules found below that
disk location in the binary or extension module it creates, and make it available
for import by the code. To avoid unwanted sub packages, e.g. tests you can e.g. do
this "--nofollow-import-to=*.tests". Default empty.""",
)
```

--------------------------------

### OPTIONS

Source: https://github.com/nuitka/nuitka/blob/develop/doc/nuitka-run.1

**\--noinclude-dlls**\=_PATTERN_

Do not include DLL files matching the filename pattern given. This is against the target filename, not source paths. So ignore a DLL 'someDLL' contained in the package 'package\_name' it should be matched as 'package\_name/someDLL.\*'. Default empty.
