# transformers — AutoModel AutoTokenizer pipeline generate Trainer

- Category: IDE_Data_Science_ML
- Library ID: /huggingface/transformers
- Source: Context7 MCP

### Generate text using AutoModelForCausalLM and AutoTokenizer with Laguna

Source: https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/laguna.md

Load the Laguna model and tokenizer using AutoModel classes with bfloat16 precision and run generation.

```python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

model_id = "poolside/Laguna-XS.2"
tokenizer = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForCausalLM.from_pretrained(
    model_id,
    dtype=torch.bfloat16,
    device_map="auto",
)

prompt = "The capital of France is"
inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
generated = model.generate(**inputs, max_new_tokens=20, do_sample=False)
print(tokenizer.decode(generated[0], skip_special_tokens=True))
```

--------------------------------

### Generate text with AutoModelForCausalLM and AutoTokenizer

Source: https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/dots1.md

Load the model and tokenizer with automatic device mapping to generate token completions.

```python
from transformers import AutoModelForCausalLM, AutoTokenizer


tokenizer = AutoTokenizer.from_pretrained("rednote-hilab/dots.llm1.base")
model = AutoModelForCausalLM.from_pretrained(
    "rednote-hilab/dots.llm1.base",
    device_map="auto",
)
input_ids = tokenizer("The advantage of mixture-of-experts models is", return_tensors="pt").to(model.device)

output = model.generate(**input_ids, max_new_tokens=50)
print(tokenizer.decode(output[0], skip_special_tokens=True))
```

--------------------------------

### Generate text using AutoModelForCausalLM and AutoTokenizer

Source: https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/gpt_oss.md

Load `openai/gpt-oss-20b` using `AutoModelForCausalLM` and `AutoTokenizer` with automatic device placement to tokenize input and generate output tokens.

```python
from transformers import AutoModelForCausalLM, AutoTokenizer


tokenizer = AutoTokenizer.from_pretrained("openai/gpt-oss-20b")
model = AutoModelForCausalLM.from_pretrained(
    "openai/gpt-oss-20b",
    device_map="auto",
)
input_ids = tokenizer("Plants create energy through a process known as", return_tensors="pt").to(model.device)

output = model.generate(**input_ids, max_new_tokens=50)
print(tokenizer.decode(output[0], skip_special_tokens=True))
```

--------------------------------

### Generate text with AutoModel

Source: https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/flex_olmo.md

Use AutoModelForCausalLM and AutoTokenizer for text generation with FlexOlmo. Set device_map and attn_implementation.

```python
from transformers import AutoModelForCausalLM, AutoTokenizer


tokenizer = AutoTokenizer.from_pretrained(
    "allenai/FlexOlmo-7x7B-1T"
)

model = AutoModelForCausalLM.from_pretrained(
    "allenai/FlexOlmo-7x7B-1T",
    device_map="auto",
    attn_implementation="sdpa"
)
input_ids = tokenizer("Plants create energy through a process known as", return_tensors="pt").to(model.device)

output = model.generate(**input_ids, max_length=50, cache_implementation="static")
print(tokenizer.decode(output[0], skip_special_tokens=True))
```

--------------------------------

### AutoTokenizer.from_pretrained

Source: https://github.com/huggingface/transformers/blob/main/docs/source/en/fast_tokenizers.md

Instantiates a tokenizer with optional configuration for extra special tokens.

```APIDOC
### Method
`AutoTokenizer.from_pretrained(pretrained_model_name_or_path, extra_special_tokens=None, **kwargs)`

### Description
Loads a tokenizer from a pretrained model name or path and optionally registers additional named special tokens.

### Parameters
- **pretrained_model_name_or_path** (str) - Model identifier or path to load the tokenizer from.
- **extra_special_tokens** (dict, optional) - Dictionary mapping special token names to token strings (e.g., `{"image_token": "<image>"}`) used as placeholders.

### Usage Example
```python
from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained(
    "google/gemma-3-4b-pt",
    extra_special_tokens={"image_token": "<image>"}
)
```

### Return Value
Returns an instantiated tokenizer instance.
```
