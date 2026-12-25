# Reference: docs_fireworks_ai_serverless_overview
> Source: https://docs.fireworks.ai/serverless/overview.md | Category: Agent_Frameworks_AI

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

# Serverless inference overview

> How Serverless inference works on Fireworks: serverless modes (including Spot), per-token billing, request headers, prompt caching, model lifecycle, and when to pick Serverless.

## What is Serverless inference

Serverless Inference is multi-tenant inference for popular open models running on Fireworks-managed infrastructure. You point your client at `api.fireworks.ai`, send tokens, and pay only for what you use — no GPUs to size, no autoscaler to tune, no cold starts to wait through. Models eligible for Serverless carry the **Serverless** tag in the [model library](https://fireworks.ai/models). To make your first call, see the [Serverless quickstart](https://docs.fireworks.ai/getting-started/quickstart.md).

## Serverless products at a glance

Six modes run on the same Serverless framework. They route and price differently. Standard, Priority, Fast, and Ultra-fast share the same rate-limit policy. Preview offerings have their own limits (see [Serverless rate limits](https://docs.fireworks.ai/serverless/rate-limits.md#models-by-tier)), and Spot has its own limit that adjusts with available capacity.

| Mode | Use case | Speed vs Standard | Availability | Price vs Standard |
| - | - | - | - | - |
| **Standard** | General use. The default; no `service_tier` parameter needed. | Baseline | Baseline | Baseline |
| **Priority** | Workloads that require higher reliability during peak traffic. Set `service_tier: "priority"`. | — | Prioritized above Standard and less likely to be load shed (`503`) | Higher |
| **Fast** | Interactive applications that require fast response speeds. Use a Fast `model` ID. | Aims for 100+ tokens per second of generated throughput. Same model and quality. | — | Higher |
| **Ultra-fast** | Highly latency-sensitive applications. Use an Ultra-fast `model` ID. | Aims for 3-6x generation speed (up to 8x for agentic coding tasks). Same model and quality. | — | Higher |
| **Flex** | Cost-sensitive workloads that can tolerate slower speeds. Use a Flex `model` ID. | Slower | — | 50% of Standard, except DeepSeek V4.1 Flash 1214 Flex |
| **Spot** | Work that doesn't need an immediate answer: evals, data generation, background and batch-style jobs, and routers. Set `service_tier: "spot"`. Available on [select serverless models](https://docs.fireworks.ai/guides/spot-serverless.md#use-spot) currently. | Same model and quality as Standard | Best-effort | 50% of Standard |

For usage examples and the full list of supported models, see [Serverless Modes](https://docs.fireworks.ai/serverless/serverless-modes.md). For pricing by mode, see [Serverless pricing](https://docs.fireworks.ai/serverless/pricing.md).

## Billing

Serverless is priced per token. Three dimensions are billed:

* **Input tokens** — what you send to the model.
* **Cached input tokens** — input tokens served from prompt cache, discounted (default 50% of input on text and vision models, unless a model lists a different cached rate).
* **Generated tokens** — what the model produces.

Decision models such as [Rune 26B-A4B](https://app.fireworks.ai/models/fireworks/rune) are billed on input only: they return calibrated probabilities for typed questions and never generate tokens.

Other things to know:

* The `usage` object in each response is the source of truth for what was billed (`prompt_tokens`, `completion_tokens`, `total_tokens`).
* Your **spend tier** influences Serverless capacity caps. Your monthly spend limit is a separate account control. Higher spend tiers unlock higher TPM upper bounds. See [Account quotas](https://docs.fireworks.ai/guides/quotas_usage/account-quotas.md) and [Serverless rate limits](https://docs.fireworks.ai/serverless/rate-limits.md).

## Request and response headers

Headers a Serverless caller will set or read.

### Request headers

| Header | Notes |
| - | - |
| `Authorization: Bearer $FIREWORKS_API_KEY` | Required for all requests. |
| `x-session-affinity` | Optional sticky-routing key that pins requests with the same ID to the same replica. See [Prompt caching](https://docs.fireworks.ai/guides/prompt-caching.md). |

### Response headers

Fireworks sets the following on Serverless inference responses. The rate-limit headers are included only when that limit is known:

| Header | What it tells you |
| - | - |
| `fireworks-prompt-tokens` | Input tokens for the request. |
| `fireworks-cached-prompt-tokens` | Cached portion of the input. See [Prompt caching](https://docs.fireworks.ai/guides/prompt-caching.md#monitoring). |
| `X-Ratelimit-Limit-Tokens-Prompt` | Latest known Total Prompt TPM (tokens per minute) limit. |
| `X-Ratelimit-Limit-Tokens-Uncached-Prompt` | Latest known Uncached Prompt TPM limit. |
| `X-Ratelimit-Limit-Tokens-Generated` | Latest known Generated TPM limit. |
| `X-Ratelimit-Limit-Tokens-Cache-Adjusted-Prompt` | Latest known cache-adjusted prompt limit. This is separate from Uncached Prompt TPM. |

`X-Ratelimit-Limit-Tokens-Prompt`, `X-Ratelimit-Limit-Tokens-Uncached-Prompt`, and `X-Ratelimit-Limit-Tokens-Generated` show the latest known effective limit in tokens per minute, which can lag a recent change. [Elastic Burst](https://docs.fireworks.ai/serverless/rate-limits.md#elastic-burst) can raise those three above the [published base ceilings](https://docs.fireworks.ai/serverless/rate-limits.md#model-size-tiers). It does not apply to `X-Ratelimit-Limit-Tokens-Cache-Adjusted-Prompt`.

> [!TIP]
>
> Streaming responses don't carry per-request perf headers. To get the same metrics in the streaming response body, set the `perf_metrics_in_response` parameter on the request. See [Querying text models](https://docs.fireworks.ai/guides/querying-text-models.md#usage--performance-tracking).

## Prompt caching

Prompt caching is on by default for every Serverless model. Cached input tokens are billed at the discounted rate. If you pass a stable ID in `x-session-affinity` (or `prompt_cache_key` or `user`), Fireworks prioritizes it and routes requests with that ID to the same replica. Without one, Fireworks falls back to best-effort KV cache aware routing.

For the full guide, including how to structure prompts for cache hits and how to read cache metrics, see [Prompt caching](https://docs.fireworks.ai/guides/prompt-caching.md).

## Serverless model lifecycle

Serverless models are managed by the Fireworks team and may be updated or deprecated as new models are released. We provide **at least 2 weeks advance notice** before removing any model, with longer notice periods for popular models based on usage.

For production workloads requiring long-term model stability, we recommend [on-demand deployments](https://docs.fireworks.ai/guides/ondemand-deployments.md), which give you full control over model versions and updates.

## Serverless vs on-demand

| When Serverless fits | When On-demand fits |
| - | - |
| Pay per token, only for what you use | Pay per GPU-hour for dedicated capacity |
| You're using popular base models that Fireworks already hosts, or LoRAs on [select base models](https://docs.fireworks.ai/serverless/specialized-model-inference/overview.md#supported-models-and-limits) with [Specialized Model Inference](https://docs.fireworks.ai/serverless/specialized-model-inference/overview.md) | You're running custom base models, or LoRAs on base models that serverless doesn't support |
| You don't want to manage scaling, replicas, or hardware sizing | You have custom latency requirements and want control over hardware and replicas |

For dedicated infrastructure, see [On-demand deployments](https://docs.fireworks.ai/guides/ondemand-deployments.md).

## Next steps

> [card] [Serverless quickstart](https://docs.fireworks.ai/getting-started/quickstart.md)
>
> Make your first Serverless API call.

> [card] [Serverless Modes](https://docs.fireworks.ai/serverless/serverless-modes.md)
>
> Higher-reliability, higher-speed, and lower-cost modes.

> [card] [US-only Serverless](https://docs.fireworks.ai/serverless/us-only-serverless.md)
>
> Dedicated US routers for inference residency.

> [card] [Pricing](https://docs.fireworks.ai/serverless/pricing.md)
>
> Per-token rates for text, vision, embeddings, Priority, and Spot.

> [card] [Reserved Throughput](https://docs.fireworks.ai/serverless/reserved-throughput.md)
>
> SLA-backed throughput that adds to your adaptive rate limits.

> [card] [Rate limits](https://docs.fireworks.ai/serverless/rate-limits.md)
>
> Adaptive TPM bounds and how the limit ramps with usage.

> [card] [Prompt caching](https://docs.fireworks.ai/guides/prompt-caching.md)
>
> How caching works and how to maximize hit rate.

> [card] [On-demand deployments](https://docs.fireworks.ai/guides/ondemand-deployments.md)
>
> Dedicated GPUs for predictable throughput and custom models.
