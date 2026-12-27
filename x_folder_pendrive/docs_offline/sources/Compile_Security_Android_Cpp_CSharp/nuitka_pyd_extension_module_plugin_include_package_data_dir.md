# nuitka — pyd extension module plugin include package data dir

- Category: Compile_Security_Android_Cpp_CSharp
- Library ID: /nuitka/nuitka
- Source: Context7 MCP

### Data-inclusion options: --include-package-data, --include-data-dir, --include-raw-dir, --include-distribution-metadata

Source: https://github.com/nuitka/nuitka/blob/develop/nuitka/options/OptionParsing.py

Help texts from the 'Data files' and 'Metadata support' option groups documenting how to bundle data files into the distribution: --include-package-data (data files of a package, optionally filtered by a ':' pattern), --include-data-dir (recursive copy of a whole directory into a target folder), --include-raw-dir (recursive raw copy; docs point to --include-data-dir as the sane option), and --include-distribution-metadata (package metadata for version/entry point checks). The '...' lines mark omitted sibling options (--include-data-files, --noinclude-data-files, --include-data-files-external, --list-package-data).

```python
data_group.add_option(
    "--include-package-data",
    action="append",
    dest="package_data",
    metavar="PACKAGE",
    default=[],
    help="""\
Include data files for the given package name. DLLs and extension modules
are not data files and never included like this. Can use patterns the
filenames as indicated below. Data files of packages are not included
by default, but package configuration can do it.
This will only include non-DLL, non-extension modules, i.e. actual data
files. After a ":" optionally a filename pattern can be given as
well, selecting only matching files. Examples:
"--include-package-data=package_name" (all files)
"--include-package-data=package_name:*.txt" (only certain type)
"--include-package-data=package_name:some_filename.dat (concrete file)
Default empty.""",
)
# ...
data_group.add_option(
    "--include-data-dir",
    action="append",
    dest="data_dirs",
    metavar="DIRECTORY",
    default=[],
    help="""\
Include data files from complete directory in the distribution. This is
recursive. Check '--include-data-files' with patterns if you want non-recursive
inclusion. An example would be '--include-data-dir=/path/some_dir=data/some_dir'
for plain copy, of the whole directory. All non-code files are copied, if you
want to use '--noinclude-data-files' option to remove them. Default empty.""",
)
# ...
data_group.add_option(
    "--include-raw-dir",
    action="append",
    dest="raw_dirs",
    metavar="DIRECTORY",
    default=[],
    help="""\
Include raw directories completely in the distribution. This is
recursive. Check '--include-data-dir' to use the sane option.
Default empty.""",
)


del data_group

metadata_group = parser.add_option_group("Metadata support")

metadata_group.add_option(
    "--include-distribution-metadata",
    action="append",
    dest="include_distribution_metadata",
    metavar="DISTRIBUTION",
    default=[],
    help="""\
Include metadata information for the given distribution name. Some packages
check metadata for presence, version, entry points, etc. and without this
option given, it only works when it's recognized at compile time which is
not always happening. This of course only makes sense for packages that are
included in the compilation. Default empty.""",
)
```

--------------------------------

### OPTIONS > Data files

Source: https://github.com/nuitka/nuitka/blob/develop/doc/nuitka-run.1

**\--include-package-data**\=_PACKAGE_

Include data files for the given package name. DLLs and extension modules are not data files and never included like this. Can use patterns the filenames as indicated below. Data files of packages are not included by default, but package configuration can do it. This will only include non-DLL, non-extension modules, i.e. actual data files. After a ":" optionally a filename pattern can be given as well, selecting only matching files. Examples: "--include-package-data=package\_name" (all files) "--include-package-data=package\_name:\*.txt" (only certain type) "--include-package-data=package\_name:some\_filename.dat (concrete file) Default empty.

--------------------------------

### --include-data-dir option definition

Source: https://github.com/nuitka/nuitka/blob/develop/nuitka/options/OptionParsing.py

Defines the --include-data-dir command-line option that recursively copies a complete source directory (for example a folder containing an icon or other assets) into the distribution at a target path.

```python
data_group.add_option(
    "--include-data-dir",
    action="append",
    dest="data_dirs",
    metavar="DIRECTORY",
    default=[],
    help="""\
Include data files from complete directory in the distribution. This is
recursive. Check '--include-data-files' with patterns if you want non-recursive
inclusion. An example would be '--include-data-dir=/path/some_dir=data/some_dir'
for plain copy, of the whole directory. All non-code files are copied, if you
want to use '--noinclude-data-files' option to remove them. Default empty.""",
)
```

--------------------------------

### OPTIONS

Source: https://github.com/nuitka/nuitka/blob/develop/doc/nuitka-run.1

**\--file-reference-choice**\=_FILE\_MODE_

Select what value "\_\_file\_\_" is going to be. With "runtime" (default for standalone binary mode and module mode), the created binaries and modules, use the location of themselves to deduct the value of "\_\_file\_\_". Included packages pretend to be in directories below that location. This allows you to include data files in deployments. If you merely seek acceleration, it's better for you to use the "original" value, where the source files location will be used. With "frozen" a notation "<frozen module\_name>" is used. For compatibility reasons, the "\_\_file\_\_" value will always have ".py" suffix independent of what it really is.

--------------------------------

### Find bundled data file using __compiled__.python_runtime_dir

Source: https://github.com/nuitka/nuitka/blob/develop/README.rst

Use this snippet to access a data file that Nuitka bundled with the program. __compiled__.python_runtime_dir points to the .dist folder in standalone mode, the onefile bootstrap unpack directory, or the directory of the loaded library for DLL/module builds.

```python
# This will find a bundled data file of the program
open(os.path.join(__compiled__.python_runtime_dir, "some", "bundled-file.txt"))
```
