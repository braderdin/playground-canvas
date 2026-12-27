# llama.cpp — quantize vulkan cuda flash attention offload layers

- Category: LLM_LlamaCpp_GGUF_HF
- Library ID: /ggml-org/llama.cpp
- Source: Context7 MCP

### Performance Tips

Source: https://github.com/ggml-org/llama.cpp/blob/master/docs/backend/OPENCL.md

- **Offload all layers.** Use `-ngl 99`. A partial offload runs the remaining layers on the CPU and is much slower.

--------------------------------

### Test llama-cli with Vulkan offloading

Source: https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md

Run the built binary to test Vulkan offloading. The -ngl 99 flag offloads all layers to the GPU for most models. The output should show ggml_vulkan detecting your GPU.

```bash
# Test the output binary
# "-ngl 99" should offload all of the layers to GPU for most (if not all) models.
./build/bin/llama-cli -m "PATH_TO_MODEL" -p "Hi you how are you" -ngl 99

# You should see in the output, ggml_vulkan detected your GPU. For example:
# ggml_vulkan: Using Intel(R) Graphics (ADL GT2) | uma: 1 | fp16: 1 | warp size: 32
```

--------------------------------

### Vulkan: quantized (q8_0) K/V rows are dequantized into an f16 scratch for flash attention

Source: https://github.com/ggml-org/llama.cpp/blob/master/ggml/src/ggml-vulkan/ggml-vulkan.cpp

In the Vulkan flash-attention implementation, when the fused "Flash Attention over K/V rows" op reads row lists (kv_rows) from a quantized KV cache such as q8_0, the quantized K/V blocks are dequantized once into an f16 scratch buffer (kv_scratch_ts = sizeof(ggml_fp16_t), and the effective K/V types become GGML_TYPE_F16) so the attention shaders can read them contiguously instead of re-reading each quantized cell. This shows how the q8_0 + f16 combination is handled on the Vulkan backend for this fused op.

```cpp
    // if row lists would read each quantized cache cell 4+ times on average, dequantize the whole cache instead
    const bool dequant_cache = kv_rows && !rows_compact && k_quant && v_quant &&
                               (uint64_t)neq3 * std::min<int64_t>(KV, nek1) >= 4 * (uint64_t)nek1 * nek3;
    // rows per head in the f16 scratch
    const uint32_t kv_scratch_rows = dequant_cache ? (uint32_t)nek1 : KV;
    const size_t kv_scratch_ts = kv_raw_strided ? ggml_type_size(k->type) : sizeof(ggml_fp16_t);
    // ...
    const ggml_type k_type_eff = (use_dequant_kv && !kv_raw_strided) ? GGML_TYPE_F16 : k->type;
    const ggml_type v_type_eff = (use_dequant_kv && !kv_raw_strided) ? GGML_TYPE_F16 : v->type;
```

--------------------------------

### llama-bench options: prompt processing, token generation, GPU layers, flash attention

Source: https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/llama-bench.cpp

Usage text in llama-bench.cpp: -p/--n-prompt measures prompt processing, -n/--n-gen measures token generation, -pg runs both, -ngl/--n-gpu-layers offloads layers to the GPU, and -fa/--flash-attn toggles flash attention.

```cpp
    printf("  -p, --n-prompt <n>                                (default: %s)\n", join(cmd_params_defaults.n_prompt, ",").c_str());
    printf("  -n, --n-gen <n>                                   (default: %s)\n", join(cmd_params_defaults.n_gen, ",").c_str());
    printf("  -pg <pp,tg>                                       (default: %s)\n", join(transform_to_str(cmd_params_defaults.n_pg, pair_str), ",").c_str());
    // ...
    printf("  -ngl, --n-gpu-layers <n>                          (default: %s)\n", join(cmd_params_defaults.n_gpu_layers, ",").c_str());
    // ...
    printf("  -fa, --flash-attn <on|off|auto>                   (default: %s)\n", join(transform_to_str(cmd_params_defaults.flash_attn, llama_flash_attn_type_name), ",").c_str());
```

--------------------------------

### Benchmark different numbers of layers offloaded to GPU with -ngl

Source: https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md

Use this command to benchmark performance with varying numbers of layers offloaded to the GPU. The -ngl flag accepts a comma-separated list of layer counts.

```sh
$ ./llama-bench -ngl 10,20,30,31,32,33,34,35
```
