# tiktoken — encoding_for_model encode decode token count batching

- Category: Search_RAG_Vector_Pipelines
- Library ID: /openai/tiktoken
- Source: Context7 MCP

### encode_batch

Source: https://github.com/openai/tiktoken

Encodes a list of strings into tokens in parallel. Supports special token handling via allowed_special and disallowed_special parameters.

```APIDOC
## encode_batch

### Description
Encodes a list of strings into tokens, in parallel. See `encode` for more details on `allowed_special` and `disallowed_special`.

### Method
Python method

### Signature
```python
def encode_batch(
    self,
    text: list[str],
    *,
    num_threads: int = 8,
    allowed_special: Literal["all"] | AbstractSet[str] = set(),  # noqa: B006
    disallowed_special: Literal["all"] | Collection[str] = "all",
) -> list[list[int]]:
```

### Parameters
- `text` (list[str]) - Required - The texts to tokenise.
- `num_threads` (int) - Optional (keyword) - Default: 8 - Number of worker threads.
- `allowed_special` (`Literal["all"]` | AbstractSet[str]) - Optional (keyword) - Default: `set()` - Same semantics as `encode`.
- `disallowed_special` (`Literal["all"]` | Collection[str]) - Optional (keyword) - Default: `"all"` - Same semantics as `encode`.

### Return
`list[list[int]]` — one token list per input text.

### Throws
`ValueError` when any input text contains a disallowed special token.

### Request Example
```python
>>> enc.encode_batch(["hello world", "goodbye world"])
[[31373, 995], [11274, 16390, 995]]
```

```python
import tiktoken
enc = tiktoken.get_encoding("cl100k_base")
batch = ["hello world", "a <|endoftext|> b"]
try:
    enc.encode_batch(batch)
except ValueError:
    enc.encode_batch(batch, allowed_special="all")
```
```

--------------------------------

### Quick start: get encoding and encode/decode

Source: https://github.com/openai/tiktoken

Shows how to get an encoding by name, round-trip encode/decode, and get the tokeniser for a specific model. The token count is used for tiktoken-style billing.

```python
import tiktoken

# Get an encoding by name
enc = tiktoken.get_encoding("o200k_base")

# Round-trip encode/decode
assert enc.decode(enc.encode("hello world")) == "hello world"

# Get the tokeniser corresponding to a specific model in the OpenAI API
enc = tiktoken.encoding_for_model("gpt-4o")
tokens = enc.encode("hello world")
count = len(tokens)  # token count for tiktoken-style billing
```

--------------------------------

### tiktoken.core.Encoding.encode_batch

Source: https://github.com/openai/tiktoken

Encodes a list of strings into tokens, in parallel.

See `encode` for more details on `allowed_special` and `disallowed_special`.

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `text` | list[str] | yes | — | The texts to tokenise. |
| `num_threads` | int | no (keyword) | 8 | Number of worker threads. |
| `allowed_special` | `Literal["all"]` \| AbstractSet[str] | no (keyword) | `set()` | Same semantics as `encode`. |
| `disallowed_special` | `Literal["all"]` \| Collection[str] | no (keyword) | `"all"` | Same semantics as `encode`. |

Return: `list[list[int]]` — one token list per input text.

Throws: `ValueError` when any input text contains a disallowed special token.

--------------------------------

### tiktoken API Reference > Quick start

Source: https://github.com/openai/tiktoken

```python
import tiktoken

# Get an encoding by name
enc = tiktoken.get_encoding("o200k_base")

# Round-trip encode/decode
assert enc.decode(enc.encode("hello world")) == "hello world"

# Get the tokeniser corresponding to a specific model in the OpenAI API
enc = tiktoken.encoding_for_model("gpt-4o")
tokens = enc.encode("hello world")
count = len(tokens)  # token count for tiktoken-style billing
```

--------------------------------

### tiktoken.core.Encoding.decode_batch

Source: https://github.com/openai/tiktoken

Decodes a batch of token sequences into a list of strings. This method is part of the tiktoken Encoding class and is used to decode multiple token sequences at once.

```APIDOC
## tiktoken.core.Encoding.decode_batch

### Description
Decodes a batch (list of lists of tokens) into a list of strings.

### Method
`decode_batch`

### Signature
```python
def decode_batch(
    self, batch: Sequence[Sequence[int]], *, errors: str = "replace", num_threads: int = 8
) -> list[str]:
```

### Parameters
- `batch` (Sequence[Sequence[int]]) - Required - The token sequences to decode.
- `errors` (str) - Optional (keyword) - Default: `"replace"` - Passed through to `decode`.
- `num_threads` (int) - Optional (keyword) - Default: 8 - Number of worker threads.

### Return
`list[str]` — one decoded string per token sequence.

### Request Example
```python
import tiktoken
enc = tiktoken.get_encoding("cl100k_base")
texts = ["hello world", "goodbye world"]
texts = enc.decode_batch(enc.encode_batch(texts))
print(texts)
```
```
