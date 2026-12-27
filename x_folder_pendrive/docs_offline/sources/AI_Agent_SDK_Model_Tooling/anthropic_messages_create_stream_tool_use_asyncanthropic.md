# anthropic — Messages create stream tool_use AsyncAnthropic

- Category: AI_Agent_SDK_Model_Tooling
- Library ID: /anthropics/anthropic-sdk-python
- Source: Context7 MCP

### Accumulating streamed content blocks (tool_use input, thinking deltas) into the message snapshot

Source: https://github.com/anthropics/anthropic-sdk-python/blob/main/src/anthropic/lib/streaming/_messages.py

In the Messages streaming helper, each streamed content block is appended to the accumulated message snapshot, and deltas are folded in: `input_json_delta` progressively parses a tool_use block's `input`, while `thinking_delta`/`signature_delta` accumulate a thinking block's text and signature. Thinking/redacted_thinking/tool_use blocks all arrive as `content_block_start` events and are captured verbatim in `message.content`.

```python
    elif event.type == "content_block_delta":
        content = current_snapshot.content[event.index]
        if event.delta.type == "text_delta":
            if content.type == "text":
                content.text += event.delta.text
        elif event.delta.type == "input_json_delta":
            if isinstance(content, TRACKS_TOOL_INPUT):
                from jiter import from_json

                json_buf = json_bufs.get(event.index, b"")
                json_buf += bytes(event.delta.partial_json, "utf-8")

                if json_buf:
                    try:
                        content.input = from_json(json_buf, partial_mode=True)
                    except ValueError as e:
                        raise ValueError(
                            f"Unable to parse tool parameter JSON from model. Please retry your request or adjust your prompt. Error: {e}. JSON: {json_buf.decode('utf-8')}"
                        ) from e

                json_bufs[event.index] = json_buf
        elif event.delta.type == "citations_delta":
            if content.type == "text":
                if not content.citations:
                    content.citations = [event.delta.citation]
                else:
                    content.citations.append(event.delta.citation)
        elif event.delta.type == "thinking_delta":
            if content.type == "thinking":
                content.thinking += event.delta.thinking
        elif event.delta.type == "signature_delta":
            if content.type == "thinking":
                content.signature = event.delta.signature
        else:
            # we only want exhaustive checking for linters, not at runtime
            if TYPE_CHECKING:  # type: ignore[unreachable]
                assert_never(event.delta)
```

--------------------------------

### client.messages.stream()

Source: https://github.com/anthropics/anthropic-sdk-python/blob/main/helpers.md

Returns a MessageStreamManager, a context manager that yields a MessageStream which is iterable, emits events, and accumulates messages. The stream is cancelled when the context manager exits, but can be closed prematurely with stream.close(). The synchronous client has the same interface without async/await.

```APIDOC
## client.messages.stream()

### Description
Returns a `MessageStreamManager`, a context manager that yields a `MessageStream` which is iterable, emits events, and accumulates messages. The stream is cancelled when the context manager exits, but can be closed prematurely with `stream.close()`. The synchronous client has the same interface without `async/await`.

### Method
`client.messages.stream()`

### Parameters
- **max_tokens** (int) - Required - The maximum number of tokens to generate.
- **messages** (list) - Required - The conversation messages.
- **model** (string) - Required - The model to use.

### Request Example
```python
async with client.messages.stream(
    max_tokens=1024,
    messages=[
        {
            "role": "user",
            "content": "Say hello there!",
        }
    ],
    model="claude-sonnet-5-5",
) as stream:
    async for text in stream.text_stream:
        print(text, end="", flush=True)
    print()
```
```

--------------------------------

### client.messages.create(..., stream=True)

Source: https://github.com/anthropics/anthropic-sdk-python/blob/main/helpers.md

Returns an iterable of the events in the stream and uses less memory than the stream helper, most notably it does not accumulate a final message object for you.

```APIDOC
## client.messages.create(..., stream=True)

### Description
Returns an iterable of the events in the stream and uses less memory than the stream helper, most notably it does not accumulate a final message object for you.

### Method
`client.messages.create(..., stream=True)`

### Parameters
- **stream** (bool) - Required - Set to `True` to stream the response.
- Additional parameters are the same as `client.messages.create`.
```

--------------------------------

### MessageStream Events

Source: https://github.com/anthropics/anthropic-sdk-python/blob/main/helpers.md

The MessageStream is iterable and emits events. The events listed here are just the event types that the SDK extends; for a full list of the events returned by the API, see the linked docs.

```APIDOC
## MessageStream Events

### Description
The `MessageStream` is iterable and emits events. The events listed here are just the event types that the SDK extends; for a full list of the events returned by the API, see the linked docs.

### Method
`async for event in stream:`

### Request Example
```py
from anthropic import AsyncAnthropic

client = AsyncAnthropic()

async with client.messages.stream(
    max_tokens=1024,
    messages=[
        {
            "role": "user",
            "content": "Say hello there!",
        }
    ],
    model="claude-sonnet-5-5",
) as stream:
    async for event in stream:
        if event.type == "text":
            print(event.text, end="", flush=True)
        elif event.type == 'content_block_stop':
            print('\n\ncontent block finished accumulating:', event.content_block)

    print()

# you can still get the accumulated final message outside of
# the context manager, as long as the entire stream was consumed
# inside of the context manager
accumulated = await stream.get_final_message()
print("accumulated message: ", accumulated.to_json())
```
```

--------------------------------

### Iterate over stream events and get final message

Source: https://github.com/anthropics/anthropic-sdk-python/blob/main/helpers.md

Iterate over the MessageStream to handle individual events such as text and content_block_stop. After the stream is fully consumed inside the context manager, call await stream.get_final_message() to retrieve the accumulated Message.

```py
from anthropic import AsyncAnthropic

client = AsyncAnthropic()

async with client.messages.stream(
    max_tokens=1024,
    messages=[
        {
            "role": "user",
            "content": "Say hello there!",
        }
    ],
    model="claude-sonnet-5-5",
) as stream:
    async for event in stream:
        if event.type == "text":
            print(event.text, end="", flush=True)
        elif event.type == 'content_block_stop':
            print('\n\ncontent block finished accumulating:', event.content_block)

    print()

# you can still get the accumulated final message outside of
# the context manager, as long as the entire stream was consumed
# inside of the context manager
accumulated = await stream.get_final_message()
print("accumulated message: ", accumulated.to_json())
```
