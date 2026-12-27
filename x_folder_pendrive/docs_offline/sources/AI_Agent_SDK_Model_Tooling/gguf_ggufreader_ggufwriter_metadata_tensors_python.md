# gguf — GGUFReader GGUFWriter metadata tensors python

- Category: AI_Agent_SDK_Model_Tooling
- Library ID: /infinitensor/gguf
- Source: Context7 MCP

### GGufWriter::write_meta_kv

Source: https://github.com/infinitensor/gguf

Writes a metadata key-value pair. Returns Some(alignment) if the key is 'general.alignment' and the value is exactly 4 bytes, otherwise None.

```APIDOC
## GGufWriter::write_meta_kv

### Description
Writes a metadata key-value pair. If the key is `general.alignment`, the value is interpreted as a little-endian u32 and returned as `Some(alignment)`. Otherwise returns `None`.

### Method
`pub fn write_meta_kv(&mut self, key: &str, ty: GGufMetaDataValueType, val: &[u8]) -> Result<Option<usize>>`

### Parameters
- **key** (&str) - Required - The metadata key.
- **ty** (GGufMetaDataValueType) - Required - The metadata value type.
- **val** (&[u8]) - Required - The raw bytes of the value.

### Response
- **Result<Option<usize>>** - `std::io::Result` containing `Some(alignment)` if the key is `general.alignment` and the value is exactly 4 bytes, otherwise `None`. Panics if the value is not exactly 4 bytes for `general.alignment`.
```

--------------------------------

### GGufReader::read_tensor_meta

Source: https://github.com/infinitensor/gguf

Reads a tensor metadata segment: name string, ndim u32, ndim u64 shape values, GGmlType, and offset u64. Returns a GGufTensorMeta wrapping the raw bytes of the segment.

```APIDOC
## GGufReader::read_tensor_meta

### Description
Reads a tensor metadata segment: name string, `ndim: u32`, `ndim` `u64` shape values, `GGmlType`, and `offset: u64`. Returns a `GGufTensorMeta` wrapping the raw bytes of the segment.

### Method
Function call

### Signature
```rust
pub fn read_tensor_meta(&mut self) -> Result<GGufTensorMeta<'a>, GGufReadError>
```

### Returns
- `Result<GGufTensorMeta<'a>, GGufReadError>` - The tensor metadata wrapper or a read error
```

--------------------------------

### GGufWriter::write_tensor_info

Source: https://github.com/infinitensor/gguf

Writes tensor information including name, shape, type, and offset.

```APIDOC
## GGufWriter::write_tensor_info

### Description
Writes tensor information including name, shape, type, and offset.

### Method
`pub fn write_tensor_info(&mut self, name: &str, shape: &[u64], ty: GGmlType, offset: u64) -> Result<()>`

### Parameters
- **name** (&str) - Required - The tensor name.
- **shape** (&[u64]) - Required - The tensor shape.
- **ty** (GGmlType) - Required - The tensor data type.
- **offset** (u64) - Required - The offset of the tensor data.

### Response
- **Result<()>** - `std::io::Result` indicating success or failure.
```

--------------------------------

### 数据流 (Data Flow)

Source: https://github.com/infinitensor/gguf

**读取路径**：`Mmap`/`[u8]` → `GGufReader`（游标读取）→ 逐项解析 header / meta kv / tensor meta → 零拷贝 `GGufMetaKV`、`GGufTensorMeta` 结构（`#[repr(transparent)]` 包装原始字节切片，`GGufTensorMeta::to_info()` 才解析）→ `GGuf::new()` 汇总为 `GGuf` 结构。

--------------------------------

### GGufTensorWriter<T: Write, U: DataFuture>

Source: https://github.com/infinitensor/gguf

## GGufTensorWriter<T: Write, U: DataFuture>

### 方法

- `write_tensor`：按当前 `offset` 对齐后记录张量元信息与偏移，按 `ty.size().elements_to_bytes(shape)` 推进逻辑偏移；若 `write_data` 为真则把 `data` 存入待写列表。**实际数据不会立即写入**——统一的原始字节在 `finish()` 才写出。
- `finish`：按序对每个张量：`write_padding(alignment)` + `write_data(data.get())`，返回已写入的总字节数 `usize`（`Result<usize>`）。
