# llama.cpp — openai compatible api tool calling

- Category: LLM_LlamaCpp_GGUF_HF
- Library ID: /ggml-org/llama.cpp
- Source: Context7 MCP

### Start llama-server for OpenAI-compatible tool calls (--jinja)

Source: https://github.com/ggml-org/llama.cpp/blob/master/docs/function-calling.md

OpenAI-style function calling (tools) is served through the OpenAI-compatible /v1/chat/completions endpoint. The server must be started with --jinja enabled (plus a tool-aware --chat-template-file or --chat-template override if the model's built-in template is not tool-aware); a tool-capable chat template can be verified via the /props endpoint.

```bash
# Native support:

llama-server --jinja -fa -hf bartowski/Qwen2.5-7B-Instruct-GGUF:Q4_K_M
llama-server --jinja -fa -hf bartowski/Mistral-Nemo-Instruct-2407-GGUF:Q6_K_L
llama-server --jinja -fa -hf bartowski/Llama-3.3-70B-Instruct-GGUF:Q4_K_M
llama-server --jinja -fa -hf ibm-granite/granite-4.1-3b-GGUF:Q4_K_M
```

--------------------------------

### POST `/v1/chat/completions`: OpenAI-compatible Chat Completions API > Tool call support

Source: https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md

[OpenAI-style function calling](https://platform.openai.com/docs/guides/function-calling) is supported with the `--jinja` flag (and may require a `--chat-template-file` override to get the right tool-use compatible Jinja template; worst case, `--chat-template chatml` may also work).

**See our [Function calling](../../docs/function-calling.md) docs** for more details, supported native tool call styles (generic tool call style is used as fallback) / examples of use.

--------------------------------

### POST `/v1/chat/completions`: OpenAI-compatible Chat Completions API > Options

Source: https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md

`parallel_tool_calls` : Whether to enable parallel/multiple tool calls (only supported on some models, verification is based on jinja template).

--------------------------------

### Sample function calling response

Source: https://github.com/ggml-org/llama.cpp/blob/master/docs/function-calling.md

Example JSON response from the server showing a tool call to the python function with arguments.

```json
{
"choices": [
    {
    "finish_reason": "tool",
    "index": 0,
    "message": {
        "content": null,
        "tool_calls": [
        {
            "name": "python",
            "arguments": "{\"code\":\" \\nprint(\\\"Hello, World!\\\")\"}"
        }
        ],
        "role": "assistant"
    }
    }
],
"created": 1727287211,
"model": "gpt-3.5-turbo",
"object": "chat.completion",
"usage": {
    "completion_tokens": 16,
    "prompt_tokens": 44,
    "total_tokens": 60
},
"id": "chatcmpl-Htbgh9feMmGM0LEH2hmQvwsCxq3c6Ni8"
}
```

--------------------------------

### LLaMA.cpp HTTP Server

Source: https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md

**Features:**
 * LLM inference of F16 and quantized models on GPU and CPU
 * [OpenAI API](https://github.com/openai/openai-openapi) compatible chat completions, responses, and embeddings routes
 * [Anthropic Messages API](https://docs.anthropic.com/en/api/messages) compatible chat completions
 * Reranking endpoint (https://github.com/ggml-org/llama.cpp/pull/9510)
 * Parallel decoding with multi-user support
 * Continuous batching
 * Multimodal ([documentation](../../docs/multimodal.md)) / with OpenAI-compatible API support
 * Monitoring endpoints
 * Schema-constrained JSON response format
 * Prefilling of assistant messages similar to the Claude API
 * [Function calling](../../docs/function-calling.md) / tool use for ~any model
 * Speculative decoding
 * Llama Chat, an easy-to-use built-in chat app

For the full list of features, please refer to [server's changelog](https://github.com/ggml-org/llama.cpp/issues/9291)
