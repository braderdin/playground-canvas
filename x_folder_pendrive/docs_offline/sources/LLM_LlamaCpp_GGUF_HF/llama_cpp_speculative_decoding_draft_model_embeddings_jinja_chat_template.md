# llama.cpp — speculative decoding draft model embeddings jinja chat template

- Category: LLM_LlamaCpp_GGUF_HF
- Library ID: /ggml-org/llama.cpp
- Source: Context7 MCP

### Convert DSpark draft and run llama-server with draft-dspark

Source: https://github.com/ggml-org/llama.cpp/blob/master/docs/speculative.md

Convert a DSpark draft with --target-model-dir to inherit the target's tokenizer and token embeddings, then run llama-server with --spec-type draft-dspark. --spec-draft-n-max is clamped to the draft model's trained block size.

```bash
python convert_hf_to_gguf.py deepseek-ai/dspark_qwen3_4b_block7 \
    --target-model-dir Qwen/Qwen3-4B --outtype bf16 --outfile Qwen3-4B-DSpark.gguf

llama-server -m Qwen3-4B.gguf -md Qwen3-4B-DSpark.gguf \
    --spec-type draft-dspark --spec-draft-n-max 7 -fa on --jinja
```

--------------------------------

### Convert DFlash draft and run llama-server with draft-dflash

Source: https://github.com/ggml-org/llama.cpp/blob/master/docs/speculative.md

Convert a DFlash draft model with --target-model-dir to inherit the target's tokenizer and token embeddings, then run llama-server with --spec-type draft-dflash. --spec-draft-n-max is clamped to the draft model's trained block size.

```bash
python convert_hf_to_gguf.py z-lab/Qwen3-4B-DFlash \
    --target-model-dir Qwen/Qwen3-4B --outtype bf16 --outfile Qwen3-4B-DFlash.gguf

llama-server -m Qwen3-4B.gguf -md Qwen3-4B-DFlash.gguf \
    --spec-type draft-dflash --spec-draft-n-max 15 -fa on --jinja
```

--------------------------------

### Convert LiliCorr draft model and run llama-server with draft-lilicorr

Source: https://github.com/ggml-org/llama.cpp/blob/master/docs/speculative.md

Use this to convert a LiliCorr draft model to GGUF and launch the server with speculative decoding. The conversion requires the target model directory via --target-model-dir. The server command enables speculative decoding with --spec-type draft-lilicorr and requires flash attention (--fa on) and --jinja.

```bash
python convert_hf_to_gguf.py <lilicorr-draft-dir> \
    --target-model-dir <target-model-dir> --outtype bf16 --outfile LiliCorr.gguf

llama-server -m target.gguf -md LiliCorr.gguf --spec-type draft-lilicorr -fa on --jinja
```

--------------------------------

### Multimodal (mmproj) limitation: draft context can't read target-projected embeddings

Source: https://github.com/ggml-org/llama.cpp/blob/master/common/speculative.cpp

In the generic draft-model implementation (draft-simple with a separate --spec-draft-model), multimodal/vision tokens arrive as embeddings projected by the target's mmproj encoder. When the draft model's input width differs from that embedding width, the draft batch receives zero rows instead and llama.cpp logs a warning that "drafts after multimodal input will be poor". This is the code-level statement of the mmproj limitation for draft-model-based speculation.

```cpp
            } else {
                // mtmd input is projected by the target encoder, a draft with a different width cannot read it
                // it gets zeros instead, keeping its positions contiguous
                // ref: https://github.com/ggml-org/llama.cpp/pull/29385#discussion_r4124743243
                const size_t n_embd = t.embd.n_rows * t.embd.n_embd;
                const bool same_width = n_embd == zeros.size();
                if (!same_width && !zeros_warned) {
                    SPC_WRN("target embeddings of size %zu do not fit the draft input width %zu, "
                            "the draft receives zero rows for them and drafts after multimodal input will be poor\n",
                            n_embd, zeros.size());
                    zeros_warned = true;
                }
                if (same_width && t.source) {
                    batch.add_embd(*t.source, t.source_row, n_embd, t.pos.data(), t.seq_id, output);
                    continue;
                }
                const llama_embd embd = same_width ? t.embd : llama_embd{ zeros.data(), 1, zeros.size() };
                batch.add_embd(embd, t.pos.data(), t.seq_id, output);
            }
```

--------------------------------

### Run speculative decoding with llama-speculative-simple

Source: https://github.com/ggml-org/llama.cpp/blob/master/examples/speculative-simple/README.md

Execute greedy speculative decoding using different speculative types including draft-simple, draft-mtp, draft-eagle3, draft-dflash, and draft-dspark. Note that certain models like Gemma may require a leading <s> token when running without a chat template.

```bash
# spec-type draft-simple
./bin/llama-speculative-simple \
        -hf  ggml-org/Qwen3-8B-Base-GGUF:Q8_0 \
        -hfd ggml-org/Qwen3-0.6B-Base-GGUF \
        -p "Here is a quick sort implementation in C++. Just code, no comments:\n\n#include" \
        --spec-type draft-simple --spec-draft-n-max 7 -ngld 99 --color on \
        -n 256 --temp 0 --top-k 1 --seed 42 -ngl 99 -lv 4

# spec-type draft-mtp
./bin/llama-speculative-simple \
        -hf ggml-org/Qwen3.6-27B-GGUF:Q8_0 \
        -p "Here is a quick sort implementation in C++. Just code, no comments:\n\n#include" \
        --spec-type draft-mtp --spec-draft-n-max 3 -ngld 99 --color on \
        -n 256 --temp 0 --top-k 1 --seed 42 -ngl 99 -lv 4

# spec-type draft-mtp (with shared KV cache)
# note: this model needs a <s> token at the start to somewhat work without the chat template
./bin/llama-speculative-simple \
        -hf ggml-org/Gemma-4-31B-it-GGUF:Q8_0 \
        -p "<s>Here is a quick sort implementation in C++. Just code, no comments:\n\n#include" \
        --spec-type draft-mtp --spec-draft-n-max 3 -ngld 99 --color on \
        -n 256 --temp 0 --top-k 1 --seed 42 -ngl 99 -lv 4

# spec-type draft-eagle3
./bin/llama-speculative-simple \
        -hf ggml-org/gpt-oss-20b-GGUF \
        -p "Here is a quick sort implementation in C++. Just code, no comments:\n\n#include" \
        --spec-type draft-eagle3 --spec-draft-n-max 3 -ngld 99 --color on \
        -n 256 --temp 0 --top-k 1 --seed 42 -ngl 99 -lv 4

# spec-type draft-dflash
./bin/llama-speculative-simple \
        -hf ggml-org/Qwen3-8B-GGUF \
        -p "Here is a quick sort implementation in C++. Just code, no comments:\n\n#include" \
        --spec-type draft-dflash --spec-draft-n-max 7 -ngld 99 --color on \
        -n 256 --temp 0 --top-k 1 --seed 42 -ngl 99 -lv 4

# spec-type draft-dspark
./bin/llama-speculative-simple \
        -hf ggml-org/Qwen3-8B-GGUF \
        -p "Here is a quick sort implementation in C++. Just code, no comments:\n\n#include" \
        --spec-type draft-dspark --spec-draft-n-max 7 -ngld 99 --color on \
        -n 256 --temp 0 --top-k 1 --seed 42 -ngl 99 -lv 4
```
