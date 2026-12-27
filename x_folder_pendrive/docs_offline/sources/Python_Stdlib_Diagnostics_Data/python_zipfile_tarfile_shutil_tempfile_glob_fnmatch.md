# python — zipfile tarfile shutil tempfile glob fnmatch

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /python/cpython
- Source: Context7 MCP

### glob.iglob(pathname, *, root_dir=None, dir_fd=None, recursive=False, include_hidden=False)

Source: https://github.com/python/cpython/blob/main/Doc/library/glob.rst

Returns an iterator which yields the same values as glob() without actually storing them all simultaneously. Supports the same parameters as glob().

```APIDOC
## glob.iglob(pathname, *, root_dir=None, dir_fd=None, recursive=False, include_hidden=False)

### Description
Return an iterator which yields the same values as glob() without actually storing them all simultaneously.

### Method
glob.iglob

### Parameters
- **pathname** (str) - Required - A string containing a path specification, which may include shell-style wildcards.
- **root_dir** (path-like object) - Optional - Specifies the root directory for searching. If *pathname* is relative, the result will contain paths relative to *root_dir*.
- **dir_fd** (int) - Optional - Directory descriptor for paths relative to directory descriptors.
- **recursive** (bool) - Optional - If true, the pattern '**' will match any files and zero or more directories, subdirectories and symbolic links to directories.
- **include_hidden** (bool) - Optional - If true, wildcards can match path segments that begin with a dot ('.').

### Notes
- Raises an auditing event `glob.glob` with arguments `pathname`, `recursive`.
- Raises an auditing event `glob.glob/2` with arguments `pathname`, `recursive`, `root_dir`, `dir_fd`.
- This function may return duplicate path names if *pathname* contains multiple '**' patterns and *recursive* is true.
- Any OSError exceptions raised from scanning the filesystem are suppressed, including PermissionError when accessing directories without read permission.

### Version History
- Changed in version 3.5: Support for recursive globs using '**'.
- Changed in version 3.10: Added the *root_dir* and *dir_fd* parameters.
- Changed in version 3.11: Added the *include_hidden* parameter.
```

--------------------------------

### fnmatch.fnmatch(name, pat)

Source: https://github.com/python/cpython/blob/main/Doc/library/fnmatch.rst

Test whether the filename string name matches the pattern string pat, returning True or False. Both parameters are case-normalized using os.path.normcase().

```APIDOC
## fnmatch.fnmatch(name, pat)

### Description
Test whether the filename string *name* matches the pattern string *pat*, returning `True` or `False`. Both parameters are case-normalized using `os.path.normcase()`.

### Method
fnmatch.fnmatch

### Parameters
- **name** (str or bytes) - Required - The filename string to test.
- **pat** (str or bytes) - Required - The pattern string to match against.

### Response
- **bool** - `True` if the filename matches the pattern, `False` otherwise.

### Example
```python3
import fnmatch
import os

for file in os.listdir('.'):
    if fnmatch.fnmatch(file, '*.txt'):
        print(file)
```
```

--------------------------------

### zipfile.Path.glob/rglob: pathlib-style globbing inside zip archives

Source: https://github.com/python/cpython/blob/main/Lib/zipfile/_path/__init__.py

The zipfile._path module provides a Path-like (pathlib-style) interface for zipfiles, and these methods implement glob/rglob pattern matching over the archive's member names — directly combining pathlib-style glob semantics with the zipfile module.

```python
    def glob(self, pattern):
        if not pattern:
            raise ValueError(f"Unacceptable pattern: {pattern!r}")

        prefix = re.escape(self.at)
        tr = Translator(seps='/')
        matches = re.compile(prefix + tr.translate(pattern)).fullmatch
        return map(self._next, filter(matches, self.root.namelist()))

    def rglob(self, pattern):
        return self.glob(f'**/{pattern}')
```

--------------------------------

### shutil.unpack_archive(filename)

Source: https://github.com/python/cpython/blob/main/Doc/library/shutil.rst

Unpack an archive. *filename* is the full path of the archive.

*extract_dir* is the name of the target directory where the archive is
unpacked. If not provided, the current working directory is used.

*format* is the archive format: one of “zip”, “tar”, “gztar”, “bztar”,
“xztar”, “zstdtar”, or “whl”.  Or any other format registered with
[`register_unpack_format()`](#shutil.register_unpack_format).  If not provided, [`unpack_archive()`](#shutil.unpack_archive)
will use the archive file name extension and see if an unpacker was
registered for that extension.  In case none is found,
a [`ValueError`](../builtins/exceptions.md#ValueError) is raised.

The keyword-only *filter* argument is passed to the underlying unpacking
function. For zip files, *filter* is not accepted.
For tar files, it is recommended to use `'data'` (default since Python
3.14), unless using features specific to tar and UNIX-like filesystems.
(See [Extraction filters](tarfile.md#tarfile-extraction-filter) for details.)

Raises an [auditing event](sys.md#auditing) `shutil.unpack_archive` with arguments `filename`, `extract_dir`, `format`.

Never extract archives from untrusted sources without prior inspection.
It is possible that files are created outside of the path specified in
the *extract_dir* argument, for example, members that have absolute filenames
or filenames with “..” components.

Since Python 3.14, the defaults for both built-in formats (zip and tar
files) will prevent the most dangerous of such security issues,
but will not prevent *all* unintended behavior.
Read the [Hints for further verification](tarfile.md#tarfile-further-verification)
section for tar-specific details.

Changed in version 3.7: Accepts a [path-like object](../glossary.md#term-path-like-object) for *filename* and *extract_dir*.

Changed in version 3.12: Added the *filter* argument.

Changed in version 3.16: Added the “whl” format.

--------------------------------

### fnmatch.translate(pat)

Source: https://github.com/python/cpython/blob/main/Doc/library/fnmatch.rst

Return the shell-style pattern pat converted to a regular expression for using with re.prefixmatch(). The pattern is expected to be a str.

```APIDOC
## fnmatch.translate(pat)

### Description
Return the shell-style pattern *pat* converted to a regular expression for using with `re.prefixmatch()`. The pattern is expected to be a `str`.

### Method
fnmatch.translate

### Parameters
- **pat** (str) - Required - The shell-style pattern to convert.

### Response
- **str** - A regular expression string.

### Example
```pycon
>>> import fnmatch, re
>>>
>>> regex = fnmatch.translate('*.txt')
>>> regex
'(?s:.*\\.txt)\\z'
>>> reobj = re.compile(regex)
>>> reobj.prefixmatch('foobar.txt')
<re.Match object; span=(0, 10), match='foobar.txt'>
```
```
