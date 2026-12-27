# zstandard — ZstdCompressor ZstdDecompressor stream_writer compress decompress

- Category: Media_PDF_QR_Archives
- Library ID: /indygreg/python-zstandard
- Source: Context7 MCP

### Using stream_writer for decompression

Source: https://github.com/indygreg/python-zstandard

Example of using stream_writer to decompress data into a BytesIO buffer. The write_size parameter is set to 16384.

```python
import zstandard as zstd

dctx = zstd.ZstdDecompressor()
buffer = io.BytesIO()
with dctx.stream_writer(buffer, write_size=16384) as decompressor:
    decompressor.write(compressed_data)
raw = buffer.getvalue()
```

--------------------------------

### stream_writer

Source: https://github.com/indygreg/python-zstandard

Creates a stream that writes compressed data into another stream. The writer argument must have a write() method. Returns a ZstdCompressionWriter object.

```APIDOC
## stream_writer

### Description
Creates a stream that will write compressed data into another stream. The argument to `stream_writer()` must have a `write(data)` method. As compressed data is available, `write()` will be called with the compressed data as its argument.

### Method
stream_writer

### Endpoint
ZstdCompressor.stream_writer(writer, size=-1, write_size=COMPRESSION_RECOMMENDED_OUTPUT_SIZE, write_return_read=True, *, closefd=True)

### Parameters
#### Parameters
- **writer** (_Writable) - Required - Stream to write compressed data to (must have `write()`).
- **size** (int) - Optional - Size in bytes of data to be compressed. If set, it will be used to influence compression parameter tuning and could result in the size being written into the header of the compressed data.
- **write_size** (int) - Optional - How much data to `write()` to `writer` at a time.
- **write_return_read** (bool) - Optional - Whether `write()` should return the number of bytes that were consumed from the input.
- **closefd** (bool) - Optional - Whether to `close` the `writer` when this stream is closed (keyword-only in the type stub).

### Response
#### Returns
- **ZstdCompressionWriter** - The compression writer object.

#### Raises
- **ValueError** - if `writer` has no `write()` method ("must pass an object with a write() method").

### Request Example
```python
import zstandard as zstd

cctx = zstd.ZstdCompressor()
with open("out.zst", "wb") as fh:
    with cctx.stream_writer(fh, size=6) as compressor:
        compressor.write(b"chunk 1\n")
        compressor.write(b"chunk 2\n")
        compressor.flush(zstandard.FLUSH_FRAME)  # end the frame
```

```python
import zstandard as zstd

cctx = zstd.ZstdCompressor()
try:
    cctx.stream_writer(12345)  # no write() method
except ValueError as e:
    print(e)
```
```

--------------------------------

### stream_writer

Source: https://github.com/indygreg/python-zstandard

Constructs a push-based stream wrapper that performs decompression. The wrapper conforms to the io.RawIOBase interface and transparently decompresses data written to it, sending the decompressed output to the provided writer.

```APIDOC
## stream_writer

### Description
Constructs a push-based stream wrapper that performs decompression. The wrapper conforms to the io.RawIOBase interface and transparently decompresses data written to it, sending the decompressed output to the provided writer.

### Method
stream_writer

### Endpoint
ZstdDecompressor.stream_writer(writer, write_size=..., write_return_read=..., *, closefd=...)

### Parameters
#### Parameters
- **writer** (_Writable) - Required - Destination for decompressed output (must have `write(data)`).
- **write_size** (int) - Optional - Size of chunks to `write()` to `writer`. Default: `DECOMPRESSION_RECOMMENDED_OUTPUT_SIZE`.
- **write_return_read** (bool) - Optional - Whether `write()` should return the number of bytes of input consumed. If False, `write()` returns the number of bytes sent to the inner stream. Default: `True`.
- **closefd** (bool) - Optional - Whether to `close()` the inner stream when this stream is closed (keyword-only in the type stub). Default: `True`.

### Response
#### Success Response
Returns a `ZstdDecompressionWriter` object.

#### Error Response
Raises `ValueError` if `writer` has no `write()` method ("must pass an object with a write() method").

### Request Example
```python
import zstandard as zstd

dctx = zstd.ZstdDecompressor()
buffer = io.BytesIO()
with dctx.stream_writer(buffer, write_size=16384) as decompressor:
    decompressor.write(compressed_data)
raw = buffer.getvalue()
```

### Request Example
```python
import zstandard as zstd

dctx = zstd.ZstdDecompressor()
try:
    dctx.stream_writer(12345)  # no write() method
except ValueError as e:
    print("must pass an object with a write() method:", e)
```
```

--------------------------------

### Usage pattern with stream_writer

Source: https://github.com/indygreg/python-zstandard

Shows how to use ZstdDecompressionWriter via stream_writer to decompress data into a BytesIO buffer. The write call triggers buffer.write() with uncompressed data, and the final raw bytes are retrieved with getvalue().

```python
import zstandard as zstd

dctx = zstd.ZstdDecompressor()
buffer = io.BytesIO()
with dctx.stream_writer(buffer, write_size=16384) as decompressor:
    # Will call buffer.write() with uncompressed data.
    decompressor.write(compressed_data)
raw = buffer.getvalue()
```

--------------------------------

### stream_writer usage example

Source: https://github.com/indygreg/python-zstandard

Example of compressing data into a file using stream_writer. The size parameter is set to 6, and the frame is ended with flush(zstandard.FLUSH_FRAME).

```python
import zstandard as zstd

cctx = zstd.ZstdCompressor()
with open("out.zst", "wb") as fh:
    with cctx.stream_writer(fh, size=6) as compressor:
        compressor.write(b"chunk 1\n")
        compressor.write(b"chunk 2\n")
        compressor.flush(zstandard.FLUSH_FRAME)  # end the frame
```
