# cpp — smart pointers unique_ptr shared_ptr vector map lambdas raii

- Category: Core_Other_Languages
- Library ID: /ggml-org/llama.cpp
- Source: Context7 MCP

### Approach and design (when a new component/infra is introduced)

Source: https://github.com/ggml-org/llama.cpp/blob/master/skills/code-review/SKILL.md

- **Clear ownership/lifetime:** prefer RAII and obvious ownership over manual liveness flags, hand-tracked pointers, and "is it still alive?" checks - manual lifetime tracking is a recurring source of subtle bugs.

--------------------------------

### Resumable streaming (SSE replay buffer)

Source: https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README-dev.md

Lifetime safety: the session holds no back reference to the response, so `spipe` is a plain `unique_ptr` touched only by the http worker. `cancel` raises an atomic the producer polls; the producer finalizes the session from its destructor, which also runs `~server_response_reader::stop()` to cancel the generation at the queue level. A `DELETE` stops work by raising the flag and letting the worker unwind.

--------------------------------

### Security review (mandatory)

Source: https://github.com/ggml-org/llama.cpp/blob/master/skills/code-review/SKILL.md

- **Lifetime/UAF:** flag stored raw pointers to caller/temporary storage, cached pointers to buffers a later free releases, async ops whose source may drop before completion, and structures not invalidated on free/realloc. Null-check conditionally-built or "not required" tensors before dereferencing.
