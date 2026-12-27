# python — io BytesIO StringIO struct pack unpack mmap

- Category: IDE_Python_Stdlib_Deep
- Library ID: /python/cpython
- Source: Context7 MCP

### struct.pack(format, v1, v2, ...)

Source: https://github.com/python/cpython/blob/main/Doc/library/struct.rst

Packs the provided values according to the specified format string and returns a bytes object. Arguments must match the format specification exactly.

```APIDOC
### struct.pack(format, v1, v2, ...)

#### Description
Return a bytes object containing the values *v1*, *v2*, … packed according to the format string *format*. The arguments must match the values required by the format exactly.

#### Parameters
- **format** - Format string determining the layout of the packed binary data.
- **v1, v2, ...** - Values to be packed matching the format specification.

#### Returns
- **bytes** - A bytes object containing the packed values.
```

--------------------------------

### struct.unpack(format, buffer)

Source: https://github.com/python/cpython/blob/main/Doc/library/struct.rst

Unpacks binary data from a buffer according to the format string. Returns a tuple containing the unpacked values.

```APIDOC
### struct.unpack(format, buffer)

#### Description
Unpack from the buffer *buffer* (presumably packed by `pack(format, ...)`) according to the format string *format*. The result is a tuple even if it contains exactly one item. The buffer’s size in bytes must match the size required by the format, as reflected by `calcsize()`.

#### Parameters
- **format** - Format string.
- **buffer** - Buffer containing packed binary data.

#### Returns
- **tuple** - Unpacked values from the buffer.
```

--------------------------------

### Pack and unpack integers using big-endian ordering

Source: https://github.com/python/cpython/blob/main/Doc/library/struct.rst

Packs and unpacks integers of three different byte sizes using big-endian ordering ('>'). Also calculates the byte size of the format string.

```python
>>> from struct import *
>>> pack(">bhl", 1, 2, 3)
b'\x01\x00\x02\x00\x00\x00\x03'
>>> unpack('>bhl', b'\x01\x00\x02\x00\x00\x00\x03')
(1, 2, 3)
>>> calcsize('>bhl')
7
```

--------------------------------

### Functions and Exceptions > struct.unpack(format, buffer)

Source: https://github.com/python/cpython/blob/main/Doc/library/struct.rst

Unpack from the buffer *buffer* (presumably packed by `pack(format, ...)`) 
according to the format string *format*.  The result is a tuple even if it
contains exactly one item.  The buffer’s size in bytes must match the
size required by the format, as reflected by [`calcsize()`](#struct.calcsize).

--------------------------------

### Struct.unpack_from(buffer, offset=0)

Source: https://github.com/python/cpython/blob/main/Doc/library/struct.rst

Unpacks binary data from a buffer starting at a given byte offset according to the compiled format string.

```APIDOC
### Struct.unpack_from(buffer, offset=0)

Identical to the `unpack_from()` function, using the compiled format.

#### Parameters
- **buffer** - The buffer containing binary data. Its size in bytes, starting at position `offset`, must be at least `size`.
- **offset** (`int`, optional) - Starting byte offset in buffer. Defaults to `0`.

#### Returns
- A tuple of unpacked values.
```
