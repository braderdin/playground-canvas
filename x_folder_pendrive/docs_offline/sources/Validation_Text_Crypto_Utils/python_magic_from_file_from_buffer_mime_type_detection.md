# python-magic — from_file from_buffer mime type detection

- Category: Validation_Text_Crypto_Utils
- Library ID: /ahupp/python-magic
- Source: Context7 MCP

### Basic file type identification with magic.from_file and magic.from_buffer

Source: https://github.com/ahupp/python-magic/blob/master/README.md

Use the module-level functions to identify file types from a file path or a buffer. The from_buffer example reads the first 2048 bytes; the source recommends at least 2048 bytes to avoid incorrect identification. The mime=True option returns the MIME type.

```python
>>> import magic
>>> magic.from_file("testdata/test.pdf")
'PDF document, version 1.2'
# recommend using at least the first 2048 bytes, as less can produce incorrect identification
>>> magic.from_buffer(open("testdata/test.pdf", "rb").read(2048))
'PDF document, version 1.2'
>>> magic.from_file("testdata/test.pdf", mime=True)
'application/pdf'
```

--------------------------------

### from_buffer

Source: https://github.com/ahupp/python-magic

Accepts a binary string and returns the detected filetype. Return value is the mimetype if mime=True, otherwise a human readable name. This is libmagic's magic_buffer, which identifies contents by looking at the bytes passed rather than a file on disk.

```APIDOC
## from_buffer

### Description
Accepts a binary string and returns the detected filetype. Return value is the mimetype if mime=True, otherwise a human readable name. This is libmagic's magic_buffer, which identifies contents by looking at the bytes passed rather than a file on disk. It is the only way to identify a file whose contents exist only in memory.

### Method
Function call

### Signature
```python
def from_buffer(buffer, mime=False):
```

### Parameters
- **buffer** (bytes preferred or str) - Required - Contents to identify. On Python 3, a str is encoded to UTF-8 with errors="replace" first; passing bytes avoids lossy encoding
- **mime** (bool) - Optional, default False - If True, return a mimetype string

### Return Type
Text (str)

### Throws
- MagicException - the underlying libmagic call failed

### Request Example
```python
import magic

with open("photo.jpg", "rb") as f:
    # The README recommends at least the first 2048 bytes; less can
    # produce incorrect identification
    print(magic.from_buffer(f.read(2048), mime=True))
# 'image/jpeg'
```
```

--------------------------------

### Module-level convenience functions > `from_buffer`

Source: https://github.com/ahupp/python-magic

### `from_buffer`

```python
def from_buffer(buffer, mime=False):
    """
    Accepts a binary string and returns the detected filetype.  Return
    value is the mimetype if mime=True, otherwise a human readable
    name.

    >>> with open("testdata/test.pdf", "rb") as pdf:
    ...     magic.from_buffer(pdf.read(2048), mime=True)
    'application/pdf'
    """
```

Source: `magic/__init__.py:221`

This is libmagic's `magic_buffer`, which identifies contents by looking at the
bytes passed rather than a file on disk. It is the only way to identify a file
whose contents exist only in memory.

Return type: `Text` (str).

Parameters table:

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| buffer | `bytes` (preferred) or `str` | yes | — | Contents to identify. On Python 3, a `str` is encoded to UTF-8 with `errors="replace"` first; passing `bytes` avoids lossy encoding |
| mime | `bool` | no | `False` | If `True`, return a mimetype string |

Throws: `MagicException` — the underlying libmagic call failed. See [errors.md](../errors.md).

Example:

```python
import magic

with open("photo.jpg", "rb") as f:
    # The README recommends at least the first 2048 bytes; less can
    # produce incorrect identification
    print(magic.from_buffer(f.read(2048), mime=True))
# 'image/jpeg'
```

--------------------------------

### Module-level convenience functions > `from_file`

Source: https://github.com/ahupp/python-magic

### `from_file`

```python
def from_file(filename, mime=False):
    """
    Accepts a filename and returns the detected filetype.  Return
    value is the mimetype if mime=True, otherwise a human readable
    name.

    >>> magic.from_file("testdata/test.pdf", mime=True)
    'application/pdf'
    """
```

Source: `magic/__init__.py:208`

Return type: `Text` (str).

Parameters table:

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| filename | `str`, `bytes`, or `os.PathLike` | yes | — | Path of the file to identify; `PathLike` objects are converted via `__fspath__()`, unicode is encoded to UTF-8 (`surrogateescape`) |
| mime | `bool` | no | `False` | If `True`, return a mimetype string instead of the human-readable description |

Throws: `MagicException` — the underlying libmagic call failed (eg. file
exists but cannot be read); `OSError`/`FileNotFoundError` — the file does not
exist (`os.stat` is called first). See [errors.md](../errors.md).

Examples:

```python
import magic

# Human-readable description
print(magic.from_file("archive.zip"))
# 'Zip archive data, at least v2.0 to extract'

# Mimetype
print(magic.from_file("archive.zip", mime=True))
# 'application/zip'

# pathlib.Path is also accepted
from pathlib import Path
print(magic.from_file(Path("docs/manual.pdf"), mime=True))
```

--------------------------------

### magic.from_buffer(buffer, mime)

Source: https://github.com/ahupp/python-magic

Module-level function to identify data in a buffer, with MIME type option. Accepts bytes or str.

```APIDOC
## magic.from_buffer(buffer, mime)

### Description
Module-level function to identify data in a buffer, with MIME type option. Accepts bytes or str.

### Parameters
- **buffer** (Union[bytes, str]) - Required - Buffer containing data to identify.
- **mime** (bool) - Required - If True, return MIME type instead of description.

### Response
- Returns **Text** (str) - The data type description or MIME type.
```
