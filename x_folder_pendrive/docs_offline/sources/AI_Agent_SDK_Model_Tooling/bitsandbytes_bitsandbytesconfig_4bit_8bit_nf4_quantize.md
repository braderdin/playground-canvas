# bitsandbytes — BitsAndBytesConfig 4bit 8bit nf4 quantize

- Category: AI_Agent_SDK_Model_Tooling
- Library ID: /bitsandbytes-foundation/bitsandbytes
- Source: Context7 MCP

### 4-bit quantization with BitsAndBytesConfig

Source: https://github.com/bitsandbytes-foundation/bitsandbytes/blob/main/docs/source/quickstart.mdx

Configure 4-bit quantization with NF4 type and bfloat16 compute dtype for even greater memory savings (75% reduction).

```py
import torch
from transformers import AutoModelForCausalLM, BitsAndBytesConfig

bnb_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_compute_dtype=torch.bfloat16,
    bnb_4bit_quant_type="nf4",
)

model = AutoModelForCausalLM.from_pretrained(
    "meta-llama/Llama-2-7b-hf",
    quantization_config=bnb_config,
    device_map="auto",
)
```

--------------------------------

### Configure BitsAndBytesConfig for FSDP-QLoRA

Source: https://github.com/bitsandbytes-foundation/bitsandbytes/blob/main/docs/source/fsdp_qlora.md

Configure 4-bit quantization with bnb_4bit_quant_storage set to torch.bfloat16 to enable FSDP sharding of quantized weights. The compute_dtype is used for CUDA kernel computation, and the storage dtype must match the model's data types for FSDP to wrap layers correctly.

```python
from transformers import BitsAndBytesConfig, AutoModelForCausalLM

bnb_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_compute_dtype=torch.bfloat16,
    bnb_4bit_quant_storage=torch.bfloat16,
)

model = AutoModelForCausalLM.from_pretrained(
    "meta-llama/Llama-2-70b",
    quantization_config=bnb_config,
    torch_dtype=torch.bfloat16,
)
```

--------------------------------

### Downstream Integrations Guide > 1. HuggingFace Transformers > 1.2 BitsAndBytesConfig — Parameter Mapping

Source: https://github.com/bitsandbytes-foundation/bitsandbytes/blob/main/agents/downstream_integrations.md

The `BitsAndBytesConfig` dataclass in `utils/quantization_config.py` is the user-facing entry point. It maps to bnb constructor parameters as follows:

| BitsAndBytesConfig field | bnb constructor arg | Used by |
|---|---|---|
| `load_in_4bit` | (selects `bnb.nn.Linear4bit`) | `replace_with_bnb_linear()` |
| `load_in_8bit` | (selects `bnb.nn.Linear8bitLt`) | `replace_with_bnb_linear()` |
| `llm_int8_threshold` | `threshold` kwarg to `Linear8bitLt()` | 8-bit quantizer |
| `llm_int8_has_fp16_weight` | `has_fp16_weights` kwarg to `Linear8bitLt()` | 8-bit quantizer |
| `llm_int8_skip_modules` | modules excluded from conversion | Both quantizers |
| `llm_int8_enable_fp32_cpu_offload` | controls device_map filtering | Both quantizers |
| `bnb_4bit_compute_dtype` | positional arg to `Linear4bit()` | 4-bit quantizer |
| `bnb_4bit_use_double_quant` | `compress_statistics` kwarg to `Linear4bit()` | 4-bit quantizer |
| `bnb_4bit_quant_type` | `quant_type` kwarg to `Linear4bit()` | 4-bit quantizer |
| `bnb_4bit_quant_storage` | `quant_storage` kwarg to `Linear4bit()` | 4-bit quantizer |

**Breaking-change risk**: If any of these `bnb.nn.Linear4bit` or `bnb.nn.Linear8bitLt` constructor signatures change, transformers will break. The config field names are public API for thousands of user scripts and HuggingFace model cards.

--------------------------------

### Configure BitsAndBytesConfig for FSDP-QLoRA

Source: https://github.com/bitsandbytes-foundation/bitsandbytes/blob/main/docs/source/fsdp_qlora.md

Set up BitsAndBytesConfig with bnb_4bit_quant_storage to enable FSDP-QLoRA. The storage data type is set to bfloat16 to match the compute dtype.

```python
from transformers import BitsAndBytesConfig

bnb_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_compute_dtype=torch.bfloat16,
    bnb_4bit_use_double_quant=True,
    bnb_4bit_quant_storage=torch.bfloat16,
)
```

--------------------------------

### Load model in 4-bit with bfloat16 compute using BitsAndBytesConfig

Source: https://github.com/bitsandbytes-foundation/bitsandbytes/blob/main/docs/source/integrations.mdx

Configure quantization with BitsAndBytesConfig to load a model in 4-bit and use bfloat16 for compute. bfloat16 is ideal if hardware supports it; float32 is default for compatibility but slower, while float16 is faster but can be unstable.

```python
from transformers import AutoModelForCausalLM, BitsAndBytesConfig

quantization_config = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_compute_dtype=torch.bfloat16)
model_4bit = AutoModelForCausalLM.from_pretrained(
    "bigscience/bloom-1b7",
    device_map=device_map,
    quantization_config=quantization_config,
)
```
