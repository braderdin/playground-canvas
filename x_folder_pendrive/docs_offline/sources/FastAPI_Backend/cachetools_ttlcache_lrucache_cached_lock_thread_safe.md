# cachetools — TTLCache LRUCache cached lock thread safe

- Category: FastAPI_Backend
- Library ID: /tkem/cachetools
- Source: Context7 MCP

### Thread safety of cache classes is documented: caches are NOT thread-safe

Source: https://github.com/tkem/cachetools/blob/master/docs/index.rst

Directly documents, for this version of cachetools, that the cache classes themselves are not thread-safe and that shared caches need external synchronization (e.g. a lock passed to a memoizing decorator). This is the core documented thread-safety statement for the dependency and the constraint a user like LiteLLM's call cache must respect (no LiteLLM-specific statements exist in the repo).

```rst
.. note::

   Please be aware that all these classes are *not* thread-safe.
   Access to a shared cache from multiple threads must be properly
   synchronized, e.g. by using one of the memoizing decorators with a
   suitable `lock` object.
```

--------------------------------

### Guide: Memoization > Thread safety and cache stampedes

Source: https://github.com/tkem/cachetools

Cache classes are not thread-safe; with `cached`/`cachedmethod` provide a
`lock` (any context manager, e.g. `threading.Lock` or `threading.RLock`).
Every cache access is nested in `with lock:`, but the wrapped function itself
runs outside the lock, so it must be thread-safe on its own. To additionally
prevent *cache stampedes* (multiple threads computing the same missing key
simultaneously), provide a `condition` variable; threads then wait while the
key is being computed and re-check the cache. The condition must be
associated with the lock guarding the cache (e.g.
`condition=threading.Condition(lock)`); an unrelated `Condition` raises
`RuntimeError`. A recursive call with the same key runs uncached rather than
deadlocking, and counts as a miss when `info=True`.

The `cachetools.func` decorators are always thread-safe — the internal
implementation passes an `RLock` and a `Condition(lock)` to `cached`.

--------------------------------

### cachetools > Cache implementations

Source: https://github.com/tkem/cachetools/blob/master/docs/index.rst

#### NOTE
Please be aware that all these classes are *not* thread-safe.
Access to a shared cache from multiple threads must be properly
synchronized, e.g. by using one of the memoizing decorators with a
suitable lock object.

--------------------------------

### Guide: Cache Implementations > Thread safety

Source: https://github.com/tkem/cachetools

## Thread safety

All cache classes are **not thread-safe** by themselves. Access to a shared
cache from multiple threads must be synchronized, e.g. by using one of the
memoizing decorators with a suitable `lock` object — see
[memoization.md](memoization.md).

--------------------------------

### cachetools.cached

Source: https://github.com/tkem/cachetools

**Notes on `lock` and `condition`.** Without a separate `lock`, `condition`
must itself implement the context manager protocol and will guard cache access.
`lock` only guards cache access; the wrapped function runs outside `with lock:`
and must be thread-safe. When the computing thread calls the wrapper
recursively with the same key, the recursive call runs uncached and counts as a
miss when `info=True`; only the outermost call can store a result for that key.
