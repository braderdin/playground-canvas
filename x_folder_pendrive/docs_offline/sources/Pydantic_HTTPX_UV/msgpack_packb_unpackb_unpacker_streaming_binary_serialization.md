# msgpack — packb unpackb Unpacker streaming binary serialization

- Category: Pydantic_HTTPX_UV
- Library ID: /msgpack/msgpack-python
- Source: Context7 MCP

### Streaming unpacking with Unpacker

Source: https://github.com/msgpack/msgpack-python/blob/main/README.md

Create an Unpacker to read multiple packed objects from a stream. Feed bytes via the constructor or the feed method. If Unpacker.unpack() stops with an exception other than OutOfData, the Unpacker cannot be reused; create a new one for another stream.

```python
import msgpack
from io import BytesIO

buf = BytesIO()
for i in range(100):
   buf.write(msgpack.packb(i))

buf.seek(0)

unpacker = msgpack.Unpacker(buf)
for unpacked in unpacker:
    print(unpacked)
```

--------------------------------

### One-shot pack and unpack with packb and unpackb

Source: https://github.com/msgpack/msgpack-python/blob/main/README.md

Use packb to serialize a list to MessagePack bytes and unpackb to deserialize it back. The output shows the packed bytes and the unpacked list.

```pycon
>>> import msgpack
>>> msgpack.packb([1, 2, 3])
b'\x93\x01\x02\x03'
>>> msgpack.unpackb(_)
[1, 2, 3]
```

--------------------------------

### How to use > Streaming unpacking

Source: https://github.com/msgpack/msgpack-python/blob/main/README.md

`Unpacker` is a "streaming unpacker". It unpacks multiple objects from one
stream (or from bytes provided through its `feed` method).

--------------------------------

### How to use > One-shot pack & unpack

Source: https://github.com/msgpack/msgpack-python/blob/main/README.md

Use `packb` for packing and `unpackb` for unpacking.
msgpack provides `dumps` and `loads` as aliases for compatibility with
`json` and `pickle`.

`pack` and `dump` pack to a file-like object.
`unpack` and `load` unpack from a file-like object.

Read the docstring for options.

--------------------------------

### How to use > Streaming unpacking

Source: https://github.com/msgpack/msgpack-python/blob/main/README.md

> [!IMPORTANT]
> If `Unpacker.unpack()` stops with an exception other than `OutOfData`, that `Unpacker` cannot be reused.
> Create a new `Unpacker` when reading another stream.
