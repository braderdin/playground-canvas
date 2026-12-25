# Reference: docs_fireworks_ai_serverless_us_only_serverless
> Source: https://docs.fireworks.ai/serverless/us-only-serverless.md | Category: Agent_Frameworks_AI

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

# US-only Serverless

> Run Fireworks Serverless inference exclusively on US infrastructure using US-scoped model routers like Kimi K3, for data-residency and compliance needs.

US-only Serverless serves inference exclusively from the US, making it a good fit for compliance needs.

## Available models

| Model | `model` ID |
| - | - |
| Kimi K3.1 Pro | `accounts/fireworks/routers/kimi-k3p1-pro-us` |
| Kimi K3 | `accounts/fireworks/routers/kimi-k3-us` |
| DeepSeek V4.1 Flash | `accounts/fireworks/routers/deepseek-v4p1-flash-us` |
| DeepSeek V4.1 Flash 1017 | `accounts/fireworks/routers/deepseek-v4p1-flash-1017-us` |
| DeepSeek V4.1 Flash 1214 | `accounts/fireworks/routers/deepseek-v4p1-flash-1214-us` |
| GLM 5.3 | `accounts/fireworks/routers/glm-5p3-us` |
| GLM 5.3 Flash | `accounts/fireworks/routers/glm-5p3-flash-us` |
| Muse Spark Open | `accounts/fireworks/models/muse-spark-open` |

## How to use it

Call `https://us.api.fireworks.ai` with either an explicit US model ID from the table above or a supported Standard Fireworks Serverless model ID (for example, `accounts/fireworks/models/kimi-k3`).

```bash theme={null}
curl https://us.api.fireworks.ai/inference/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $FIREWORKS_API_KEY" \
  -d '{
    "model": "accounts/fireworks/routers/kimi-k3-us",
    "messages": [{"role": "user", "content": "Hello"}]
  }'
```

```python theme={null}
from fireworks import Fireworks

client = Fireworks(base_url="https://us.api.fireworks.ai/inference")

response = client.chat.completions.create(
    model="accounts/fireworks/routers/kimi-k3-us",
    messages=[{"role": "user", "content": "Hello"}],
)

print(response.choices[0].message.content)
```

To require this for every request on your account, see [Inference and Dedicated Training Location](https://docs.fireworks.ai/accounts/inference-and-dedicated-training-location.md).

### Automatic regional routing

For Chat Completions, Completions, and Anthropic Messages, `us.api.fireworks.ai` automatically routes Standard Fireworks Serverless model IDs to their matching `-us` router when one is available. Omit `service_tier` or set it to `"auto"` or `"default"`. Auto-routed requests are billed at the [US-only Serverless rate](#pricing).

Automatic routing does not apply to Priority, Fast, Ultra-fast, Flex, [Spot](https://docs.fireworks.ai/guides/spot-serverless.md), or dedicated deployments. Use an explicit US router or a US deployment ID for these requests. Requests that already name a regional router are not remapped.

If there is no matching US router and the model can't be served in the US, the endpoint returns `403 Forbidden` instead of falling back to a location outside the US.

## Pricing

Beginning September 1, 2026, launched US-only models are priced at 1.5x the base model serverless prices. Kimi K3 (US) already includes this premium. Kimi K3.1 Pro (US) and DeepSeek V4.1 Flash 1214 (US) are priced at 1.25x the base model serverless prices. Muse Spark Open is US-only, and that premium is waived. See [Serverless pricing](https://docs.fireworks.ai/serverless/pricing.md).

## Other regions

For EU-only Serverless, contact [sales](https://fireworks.ai/company/contact-us).

## Related

* [Serverless Modes](https://docs.fireworks.ai/serverless/serverless-modes.md)
* [Serverless pricing](https://docs.fireworks.ai/serverless/pricing.md)
* [Serverless overview](https://docs.fireworks.ai/serverless/overview.md)
* [Data Security](https://docs.fireworks.ai/guides/security_compliance/data_security.md)
