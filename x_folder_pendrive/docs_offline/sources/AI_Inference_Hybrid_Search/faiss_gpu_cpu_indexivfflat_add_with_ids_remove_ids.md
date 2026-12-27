# faiss — gpu cpu indexivfflat add_with_ids remove_ids

- Category: AI_Inference_Hybrid_Search
- Library ID: /facebookresearch/faiss
- Source: Context7 MCP

### remove_ids

Source: https://github.com/facebookresearch/faiss/wiki/Special-operations-on-indexes

Removes a subset of vectors from an index using an IDSelector.

```APIDOC
## remove_ids

### Description
Removes a subset of vectors from an index. It takes an IDSelector object that is called for every element in the index to decide whether it should be removed. IDSelectorBatch will do this for a list of indices. The Python interface constructs this from numpy arrays if necessary.

### Method
remove_ids

### Parameters
- **selector** (IDSelector) - Required - The selector that determines which vectors to remove.

### Notes
- Supported by IndexFlat, IndexIVFFlat, IDMap.
- For sequential indexes (IndexFlat, IndexPQ, IndexLSH), removal shifts the ids of vectors above the removed vector id.
- For IndexIVF and IndexIDMap2, the ids of other vectors are not changed.
- DirectMap type Array does not support removal.
- With DirectMap type Hashtable and IDSelectorArray, elements can be removed without scanning the whole index.
```

--------------------------------

### Faiss on the GPU > CPU / GPU interoperability

Source: https://github.com/facebookresearch/faiss/wiki/Faiss-on-the-GPU

## CPU / GPU interoperability 

The GPU `Index`-es can accommodate both host and device pointers as input to `add()` and `search()`. If the inputs to `add()` and `search()` are already on the same GPU as the index, then no copies are performed and the execution is fastest. Otherwise, a CPU -> GPU copy (or cross-device if the input is resident on a different GPU than the index) will be performed, with a copy back for any results when done (e.g., for `search()`).

The GPU `Index`-es should also be usable as drop-in replacements for anything that expects a CPU `Index`; copies are handled as needed. For example, a `GpuIndexFlatL2` can be used in place of an `IndexFlatL2` and will provide significant acceleration. The `GpuIndexIVFFlat` and `GpuIndexIVFPQ` deliberately do not support the full APIs of their CPU counterparts `IndexIVF`, `IndexIVFFlat` and `IndexIVFPQ` (e.g., direct manipulation of the inverted lists), but most features of the base `Index` API are supported, as well as all of the important indexing features.

--------------------------------

### Design Decisions

Source: https://github.com/facebookresearch/faiss/blob/main/AGENTS.md

## Design Decisions

These were considered and rejected; do not propose them again without new evidence.

- **No private members.** Users must be able to adjust internals; use anonymous namespaces instead.
- **Raw pointers in the `Index` object graph.** Quantizers, sub-indexes and transforms are raw pointers with explicit ownership (the parent owns them when `own_fields = true`), because SWIG handles `std::unique_ptr`/`std::shared_ptr` poorly and smart pointers add cache-unfriendly indirection in hot paths. Smart pointers are not banned: internal code uses them, and a new function returning ownership adds, as in `faiss/index_io.h`, a `*_up()` variant returning `std::unique_ptr`, excluded from SWIG via `%ignore` in `faiss/python/swigfaiss.swig`.
- **`InvertedLists` is a separate abstraction.** It decouples storage from search, enabling memory-mapped on-disk lists (`OnDiskInvertedLists`), sharded lists and custom storage backends without search code changes; every IVF deployment at scale uses it.
- **`remove_ids()` and `range_search()` are optional.** `remove_ids()` is implemented by `IndexFlatCodes` and its subclasses (`IndexFlat`, `IndexPQ`, `IndexScalarQuantizer`, `IndexRaBitQ`, ...), by `IndexFastScan` and by `IndexIVF`, not by graph indexes (`IndexHNSW*`, `IndexNSG*`). `range_search` needs exhaustive distance computation that some index structures cannot provide efficiently. The base `Index` defaults throw on purpose.
- **`faiss::gpu` does not duplicate the CPU code.** GPU indexes manage GPU memory, use CUDA kernels and make different algorithmic tradeoffs; they share little beyond the API, so shared code would be a false abstraction. To serialize a GPU index, convert it to a CPU index first.
- **OpenMP is scoped on purpose.** Thread spawning costs more than it saves on small operations, some operations are memory-bandwidth-bound, and OpenMP and CUDA interact in ways that need careful thread-safety management.

--------------------------------

### Implemented indexes

Source: https://github.com/facebookresearch/faiss/wiki/Faiss-on-the-GPU

## Implemented indexes 

The index types `IndexFlat`, `IndexIVFFlat`, `IndexIVFScalarQuantizer` and `IndexIVFPQ` are implemented on the GPU, as `GpuIndexFlat`, `GpuIndexIVFFlat`, `GpuIndexIVFScalarQuantizer` and `GpuIndexIVFPQ`. In addition to their normal arguments, they take a resource object as input, along with index storage configuration options and float16/float32 configuration parameters.

--------------------------------

### Using IndexIDMap to add vectors with custom IDs

Source: https://github.com/facebookresearch/faiss/wiki/Pre--and-post-processing

Shows how to wrap an index that does not support add_with_ids (IndexFlatL2) with IndexIDMap to enable custom IDs. The first add_with_ids call on the raw index crashes, while the wrapped index works.

```python
index = faiss.IndexFlatL2(xb.shape[1]) 
ids = np.arange(xb.shape[0])
index.add_with_ids(xb, ids)  # this will crash, because IndexFlatL2 does not support add_with_ids
index2 = faiss.IndexIDMap(index)
index2.add_with_ids(xb, ids) # works, the vectors are stored in the underlying index
```
