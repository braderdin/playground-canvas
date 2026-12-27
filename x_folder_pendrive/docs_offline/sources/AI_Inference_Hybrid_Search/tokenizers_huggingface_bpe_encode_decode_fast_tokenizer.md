# tokenizers — huggingface bpe encode decode fast tokenizer

- Category: AI_Inference_Hybrid_Search
- Library ID: /huggingface/tokenizers
- Source: Context7 MCP

### Python: Load and compile tokenizer from pretrained model

Source: https://github.com/huggingface/tokenizers/blob/main/docs/source-doc-builder/index.mdx

Loads a tokenizer from the Hugging Face Hub, compiles it for faster encoding, and encodes a sample string. The output shows token IDs and the decoded text.

```python
from tokenizers import Tokenizer

compiled = Tokenizer.from_pretrained("Qwen/Qwen3-0.6B").compile()
encoding = compiled.encode("Hello, world!")
print(encoding.ids)                  # [9707, 11, 1879, 0]
print(compiled.decode(encoding.ids)) # "Hello, world!"
```

--------------------------------

### Load, compile, encode, and decode with Tokenizer

Source: https://github.com/huggingface/tokenizers/blob/main/bindings/python/README.md

Load a tokenizer from a JSON file or a Hugging Face Hub repo, compile it to an optimized Rust-backed object, then encode and decode text. Shows DLPack access for torch/numpy, special token handling, padding, and spec-level padding settings.

```python
import numpy as np
import torch
from tokenizers import Padding, Tokenizer

# A `Tokenizer` represents a tokenizer's spec (json) and can be edited.
# You can load it from the JSON file
tokenizer = Tokenizer.from_file("tokenizer.json")
# Or load the `tokenizer.json` of a model repo on the Hub.
# Downloads go through the `huggingface_hub` package
tokenizer = Tokenizer.from_pretrained("Qwen/Qwen3.5-9B", revision="main")

# `compile()` compiles the specification to an optimized tokenizer in rust.
# The resulting `CompiledTokenizer` object can encode text to token ids and decode ids back to text.
# It's immutable and can be shared among threads.
compiled = tokenizer.compile()

encoding = compiled.encode("Hello there, how are you?")
encoding.ids             # [9419, 1017, 11, 1204, 513, 488, 30]
encoding.type_ids        # [0, 0, 0, 0, 0, 0, 0]
encoding.attention_mask  # [1, 1, 1, 1, 1, 1, 1]

# The same fields for array libraries, through DLPack. Each read is an `int64` copy.
torch.tensor(encoding.ids_dlpack)   # tensor([9419, 1017, ...]), torch 2.6 or later
np.from_dlpack(encoding.attention_mask_dlpack)  # array([1, 1, ...])

compiled.decode(encoding.ids)  # "Hello there, how are you?"

# Special tokens in the text match as one id, unless `encode_special_tokens=True`.
chat = compiled.encode("<|im_start|>user")
chat.ids                                                     # [248045, 846]
compiled.encode("<|im_start|>user", encode_special_tokens=True).ids  # [27, 91, 316, 4747, 91, 29, 846]
compiled.decode(chat.ids)                            # "user"
compiled.decode(chat.ids, skip_special_tokens=False)  # "<|im_start|>user"

# Pad one call. `length=None` pads each batch to its longest item.
short, long = compiled.encode_batch(
    ["Hello", "Hello there, how are you?"],
    padding=Padding(direction="left", pad_id=248044, pad_token="<|endoftext|>"),
)
len(short) == len(long)  # True
short.attention_mask     # [0, 0, 0, 0, 0, 0, 1]
compiled.encode("Hello", padding=Padding(length=16))  # exactly 16 ids

# Padding and truncation can also be set on the spec.
# `padding=None` switches the default off for one call.
tokenizer.padding = Padding(pad_to_multiple_of=8)
padded = tokenizer.compile()
padded.encode("Hello", padding=None)
```

--------------------------------

### Python: Load, compile, and use a tokenizer

Source: https://github.com/huggingface/tokenizers/blob/main/README.md

Loads a pretrained tokenizer, compiles it, and demonstrates encoding, tokenization, decoding, and type_ids for single and pair inputs. The Tokenizer holds the tokenizer.json config and can be edited; compile() builds the CompiledTokenizer that encodes and decodes.

```python
>>> from tokenizers import Tokenizer
>>> tokenizer = Tokenizer.from_pretrained("meta-llama/Llama-3.1-8B")   # or .from_file(path)
>>> compiled = tokenizer.compile()
>>> compiled.encode("Hello, y'all! How are you 😁 ?")
Encoding(ids=[128000, 9906, 11, 379, 65948, 0, 2650, 527, 499, 27623, 223, 949], type_ids=[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], attention_mask=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1])
>>> compiled.encode(("What is this?", "A pair.")).type_ids
[0, 0, 0, 0, 0, 1, 1, 1, 1]
>>> compiled.tokenize("Hello")
['<|begin_of_text|>', 'Hello']
>>> compiled.decode([15339, 1917])
'hello world'
>>> compiled.decode_tokens(compiled.encode("Hello"))
['<|begin_of_text|>', 'Hello']
```

--------------------------------

### Assemble a Tokenizer from Components

Source: https://github.com/huggingface/tokenizers/blob/main/docs/source-doc-builder/guides/build.mdx

Build a BPE tokenizer from scratch by passing a model and assigning pipeline components: normalizer, piece_normalizer, pre_tokenizer, and decoder. Compile it into a read-only CompiledTokenizer and encode/decode text.

```python
from tokenizers import Tokenizer, decoders, models, normalizers, piece_normalizers, pre_tokenizers

# 1. Start from a model
bpe = models.BPE(
    vocab={
        "[UNK]": 0,
        "▁": 1,
        "h": 2,
        "u": 3,
        "g": 4,
        "s": 5,
        "▁h": 6,
        "▁hu": 7,
        "▁hug": 8,
        "▁hugs": 9,
    },
    merges=[("▁", "h"), ("▁h", "u"), ("▁hu", "g"), ("▁hug", "s")],
    unk_token="[UNK]",
)
tokenizer = Tokenizer(bpe)

# 2. Attach pipeline components: lowercase, mark word starts with "▁", split before each "▁"
tokenizer.normalizer = normalizers.Lowercase()
tokenizer.piece_normalizer = piece_normalizers.Metaspace()
tokenizer.pre_tokenizer = pre_tokenizers.Split("▁", behavior="merged_with_next")
tokenizer.decoder = decoders.Metaspace()

# 3. Compile into a fast, read-only CompiledTokenizer
compiled = tokenizer.compile()
encoding = compiled.encode("Hugs hug")
print(encoding.ids)                   # [9, 8]
print(compiled.decode(encoding.ids))  # "hugs hug"
```

--------------------------------

### Load GPT-2 tokenizer and encode text

Source: https://github.com/huggingface/tokenizers/blob/main/bindings/wasm/README.md

Import the Tokenizer class, load a pretrained model from Hugging Face Hub, and encode a string. The module loads its WebAssembly on import; the tokenizer is garbage-collected when unreachable. Outputs a Uint32Array of token IDs and decoded tokens/string.

```typescript
import { Tokenizer } from "tokenizers-wasm";

const tokenizer = await Tokenizer.fromPretrained("openai-community/gpt2");
const { ids } = tokenizer.encode("Hello world!");
console.log(ids); // Uint32Array [15496, 995, 0]
console.log(tokenizer.decodeTokens(ids)); // ["Hello", "Ġworld", "!"]
console.log(tokenizer.decode(ids)); // "Hello world!"
```
