# faiss — indexflatip ivf search save load

- Category: AI_Inference_Hybrid_Search
- Library ID: /facebookresearch/faiss
- Source: Context7 MCP

### Persist and read index files

Source: https://github.com/facebookresearch/faiss/blob/main/faiss/index_io.h

write_index serializes any Index (including an IndexFlatIP) to a binary file given a path, FILE*, or custom IOWriter; read_index loads the file back into a new Index. These are the APIs for persisting the index to disk and restoring it.

```cpp
void write_index(const Index* idx, const char* fname, int io_flags = 0);
void write_index(const Index* idx, FILE* f, int io_flags = 0);
void write_index(const Index* idx, IOWriter* writer, int io_flags = 0);
// ...
Index* read_index(const char* fname, int io_flags = 0);
Index* read_index(FILE* f, int io_flags = 0);
Index* read_index(IOReader* reader, int io_flags = 0);
```

--------------------------------

### Exact CPU inner-product index (IndexFlatIP)

Source: https://github.com/facebookresearch/faiss/blob/main/faiss/IndexFlat.h

IndexFlatIP is the exact CPU index that stores raw float32 vectors and searches with the inner-product metric (METRIC_INNER_PRODUCT). add() and exhaustive search are inherited from IndexFlat/IndexFlatCodes, so it is used directly once vectors are L2-normalized (inner product then equals cosine similarity).

```cpp
struct IndexFlatIP : IndexFlat {
    explicit IndexFlatIP(idx_t d_in) : IndexFlat(d_in, METRIC_INNER_PRODUCT) {}
    IndexFlatIP() {}
};
```

--------------------------------

### Set nprobe on opaque index in Python using extract_index_ivf

Source: https://github.com/facebookresearch/faiss/wiki/FAQ

Extract the IndexIVF from an opaque index and set nprobe directly. Direct assignment on cpu_index.index does not error but does not set the value.

```python
cpu_index = faiss.read_index(faissindex_file)
index_ivf = faiss.extract_index_ivf(cpu_index)
index_ivf.nprobe = 123;
```

--------------------------------

### On-disk storage

Source: https://github.com/facebookresearch/faiss/wiki/Indexes-that-do-not-fit-in-RAM

Faiss supports storing IVF indexes in a file on disk and accessing the file on-the-fly.

--------------------------------

### Default nprobe for IVFPQ/IVF indices

Source: https://github.com/facebookresearch/faiss/blob/main/faiss/IndexIVF.h

IndexIVFInterface (base of IndexIVFPQ) defaults nprobe to 1, i.e. at query time only the single inverted list matching the quantized query is visited unless nprobe is changed.

```cpp
struct IndexIVFInterface : Level1Quantizer {
    size_t nprobe = 1;    ///< number of probes at query time
    size_t max_codes = 0; ///< max nb of codes to visit to do a query
```
