# Reference: docs_fireworks_ai_guides_completions_api
> Source: https://docs.fireworks.ai/guides/completions-api.md | Category: Agent_Frameworks_AI

---
agent:
  instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown.
  endpoint: https://docs.fireworks.ai/.well-known/search?q={query}
  method: GET
  documentation: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/
---

> ## Documentation Index
> Fetch the complete documentation index at: https://docs.fireworks.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Completions API

> Use the completions API for raw text generation with custom prompt templates

The completions API provides raw text generation without automatic message formatting. Use this when you need full control over prompt formatting or when working with base models.

## When to use completions

**Use the completions API for:**

* Custom prompt templates with specific formatting requirements
* Base models (non-instruct/non-chat variants)
* Fine-grained control over token-level formatting
* Legacy applications that depend on raw completion format

**For most use cases, use [chat completions](https://docs.fireworks.ai/guides/querying-text-models.md) instead.** Chat completions handles message formatting automatically and works better with instruct-tuned models.

## Basic usage

> [tab] Python (Fireworks SDK)
>
> ```python theme={null}
> from fireworks import Fireworks
>
> client = Fireworks()
>
> response = client.completions.create(
>   model="accounts/fireworks/models/glm-5p3-flash",
>   prompt="Once upon a time"
> )
>
> print(response.choices[0].text)
> ```

> [tab] Python (OpenAI SDK)
>
> ```python theme={null}
> import os
> from openai import OpenAI
>
> client = OpenAI(
>     api_key=os.environ.get("FIREWORKS_API_KEY"),
>     base_url="https://api.fireworks.ai/inference/v1"
> )
>
> response = client.completions.create(
>     model="accounts/fireworks/models/glm-5p3-flash",
>     prompt="Once upon a time"
> )
>
> print(response.choices[0].text)
> ```

> [tab] JavaScript
>
> ```javascript theme={null}
> import OpenAI from "openai";
>
> const client = new OpenAI({
>   apiKey: process.env.FIREWORKS_API_KEY,
>   baseURL: "https://api.fireworks.ai/inference/v1",
> });
>
> const response = await client.completions.create({
>   model: "accounts/fireworks/models/glm-5p3-flash",
>   prompt: "Once upon a time",
> });
>
> console.log(response.choices[0].text);
> ```

> [tab] curl
>
> ```bash theme={null}
> curl https://api.fireworks.ai/inference/v1/completions \
>   -H "Content-Type: application/json" \
>   -H "Authorization: Bearer $FIREWORKS_API_KEY" \
>   -d '{
>     "model": "accounts/fireworks/models/glm-5p3-flash",
>     "prompt": "Once upon a time"
>   }'
> ```

> [!NOTE]
>
> Most models automatically prepend the beginning-of-sequence (BOS) token (e.g., `<s>`) to your prompt. Verify this with the `raw_output` parameter if needed.

## Custom prompt templates

The completions API is useful when you need to implement custom prompt formats:

```python theme={null}
# Custom few-shot prompt template
prompt = """Task: Classify the sentiment of the following text.

Text: I love this product!
Sentiment: Positive

Text: This is terrible.
Sentiment: Negative

Text: The weather is nice today.
Sentiment:"""

response = client.completions.create(
    model="accounts/fireworks/models/glm-5p3-flash",
    prompt=prompt,
    max_tokens=10,
    temperature=0
)

print(response.choices[0].text)  # Output: " Positive"
```

## Common parameters

All [chat completions parameters](https://docs.fireworks.ai/guides/querying-text-models.md) work with completions:

* `temperature` - Control randomness (0-2)
* `max_tokens` - Limit output length
* `top_p`, `top_k`, `min_p` - Sampling parameters
* `stream` - Stream responses token-by-token
* `frequency_penalty`, `presence_penalty` - Reduce repetition

See the [API reference](https://docs.fireworks.ai/api-reference/post-completions.md) for complete parameter documentation.

## Querying deployments

Use completions with [on-demand deployments](https://docs.fireworks.ai/guides/ondemand-deployments.md) by specifying the deployment identifier:

```python theme={null}
response = client.completions.create(
    model="accounts/<ACCOUNT_ID>/deployments/<DEPLOYMENT_ID>",
    prompt="Your prompt here"
)
```

## Next steps

> [card] [Chat Completions](https://docs.fireworks.ai/guides/querying-text-models.md)
>
> Use chat completions for most use cases

> [card] [Streaming](https://docs.fireworks.ai/guides/querying-text-models.md#streaming-responses)
>
> Stream responses for real-time UX

> [card] [API Reference](https://docs.fireworks.ai/api-reference/post-completions.md)
>
> Complete API documentation
