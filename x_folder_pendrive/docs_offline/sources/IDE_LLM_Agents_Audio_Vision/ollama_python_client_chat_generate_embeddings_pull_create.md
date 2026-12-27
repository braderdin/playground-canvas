# ollama — python client chat generate embeddings pull create

- Category: IDE_LLM_Agents_Audio_Vision
- Library ID: /ollama/ollama-python
- Source: Context7 MCP

### Client.pull method signature

Source: https://github.com/ollama/ollama-python

Signature for the pull method that pulls a model from a registry via POST /api/pull. Raises ResponseError if the request could not be fulfilled. Returns ProgressResponse if stream is False, otherwise a ProgressResponse generator.

```python
  def pull(
    self,
    model: str,
    *,
    insecure: bool = False,
    stream: bool = False,
  ) -> Union[ProgressResponse, Iterator[ProgressResponse]]:
```

--------------------------------

### Client.chat method signature

Source: https://github.com/ollama/ollama-python

Signature for the chat method that creates a chat response using the requested model. Calls POST /api/chat. Returns ChatResponse if stream is False, otherwise a ChatResponse generator. Raises RequestError if a model is not provided and ResponseError if the request could not be fulfilled.

```python
  def chat(
    self,
    model: str = '',
    messages: Optional[Sequence[Union[Mapping[str, Any], Message]]] = None,
    *,
    tools: Optional[Sequence[Union[Mapping[str, Any], Tool, Callable]]] = None,
    stream: bool = False,
    think: Optional[Union[bool, str]] = None,
    logprobs: Optional[bool] = None,
    top_logprobs: Optional[int] = None,
    format: Optional[Union[Literal['', 'json'], JsonSchemaValue]] = None,
    options: Optional[Union[Mapping[str, Any], Options]] = None,
    keep_alive: Optional[Union[float, str]] = None,
  ) -> Union[ChatResponse, Iterator[ChatResponse]]:
```

--------------------------------

### Client.chat

Source: https://github.com/ollama/ollama-python

Create a chat response using the requested model. Returns a ChatResponse if stream is False, otherwise a ChatResponse generator. Raises RequestError if a model is not provided and ResponseError if the request could not be fulfilled.

```APIDOC
## Client.chat

### Description
Create a chat response using the requested model. Returns `ChatResponse` if `stream` is `False`, otherwise a `ChatResponse` generator. Raises `RequestError` if a model is not provided and `ResponseError` if the request could not be fulfilled.

### Method
POST

### Endpoint
/api/chat

### Parameters
#### Request Body
- **model** (str) - Required - The model to use for the chat response.
- **messages** (Optional[Sequence[Union[Mapping[str, Any], Message]]]) - Optional - The messages to send to the model.
- **tools** (Optional[Sequence[Union[Mapping[str, Any], Tool, Callable]]]) - Optional - Tools available to the model.
- **stream** (bool) - Optional - Whether to stream the response.
- **think** (Optional[Union[bool, str]]) - Optional - Whether to enable thinking mode.
- **logprobs** (Optional[bool]) - Optional - Whether to return log probabilities.
- **top_logprobs** (Optional[int]) - Optional - Number of top log probabilities to return.
- **format** (Optional[Union[Literal['', 'json'], JsonSchemaValue]]) - Optional - Response format.
- **options** (Optional[Union[Mapping[str, Any], Options]]) - Optional - Model options.
- **keep_alive** (Optional[Union[float, str]]) - Optional - How long to keep the model loaded.

### Response
#### Success Response (200)
- **ChatResponse** - The chat response.
- **Iterator[ChatResponse]** - A generator of chat responses when streaming.
```

--------------------------------

### Client.embed method signature

Source: https://github.com/ollama/ollama-python

Signature for the embed method that generates embeddings for one string or a batch of strings via POST /api/embed.

```python
  def embed(
    self,
    model: str = '',
    input: Union[str, Sequence[str]] = '',
    truncate: Optional[bool] = None,
    options: Optional[Union[Mapping[str, Any], Options]] = None,
    keep_alive: Optional[Union[float, str]] = None,
    dimensions: Optional[int] = None,
  ) -> EmbedResponse:
```

--------------------------------

### Client.generate method signature

Source: https://github.com/ollama/ollama-python

Creates a response using the requested model via POST /api/generate. Returns GenerateResponse if stream is False, otherwise a generator. Raises RequestError if no model is provided and ResponseError if the request fails.

```python
  def generate(
    self,
    model: str = '',
    prompt: Optional[str] = None,
    suffix: Optional[str] = None,
    *,
    system: Optional[str] = None,
    template: Optional[str] = None,
    context: Optional[Sequence[int]] = None,
    stream: bool = False,
    think: Optional[Union[bool, str]] = None,
    logprobs: Optional[bool] = None,
    top_logprobs: Optional[int] = None,
    raw: Optional[bool] = None,
    format: Optional[Union[Literal['', 'json'], JsonSchemaValue]] = None,
    images: Optional[Sequence[Union[str, bytes, Image]]] = None,
    options: Optional[Union[Mapping[str, Any], Options]] = None,
    keep_alive: Optional[Union[float, str]] = None,
    width: Optional[int] = None,
    height: Optional[int] = None,
    steps: Optional[int] = None,
  ) -> Union[GenerateResponse, Iterator[GenerateResponse]]:
```
