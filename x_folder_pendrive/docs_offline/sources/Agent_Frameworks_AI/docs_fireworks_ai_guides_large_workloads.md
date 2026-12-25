# Reference: docs_fireworks_ai_guides_large_workloads
> Source: https://docs.fireworks.ai/guides/large-workloads.md | Category: Agent_Frameworks_AI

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

# Run large, non-urgent workloads on Fireworks

> Compare Spot, Flex, and preemptible deployments for evals, data generation, and batch-style jobs on Fireworks, by models, price, and tradeoff.

> [!WARNING]
>
> Batch API is paused. To move existing Batch jobs, see [Migrating Batch API workloads to preemptible deployments](https://docs.fireworks.ai/guides/batch-migration.md).

Use these options for work that doesn't need an immediate answer, such as evals, data generation, and batch-style jobs. Each one costs less in exchange for speed or availability.

| Option | Models | Price | Tradeoff | How |
| - | - | - | - | - |
| [Spot](https://docs.fireworks.ai/guides/spot-serverless.md) | [Select serverless models](https://docs.fireworks.ai/guides/spot-serverless.md#use-spot), more to follow | 50% of Standard | Best-effort. Under high load, requests can return `429` or `503`, so retry or fall back to Standard. | `service_tier: "spot"` or the `-spot` model ID |
| [Flex](https://docs.fireworks.ai/serverless/serverless-modes.md) | DeepSeek V4.1 Flash 1017, DeepSeek V4.1 Flash 1214, GLM 5.3, and GLM 5.3 Flash, more to follow | 50% of Standard, except DeepSeek V4.1 Flash 1214 Flex ([pricing](https://docs.fireworks.ai/serverless/pricing.md)) | Slower, but not preempted | Flex `model` ID |
| [Preemptible deployment](https://docs.fireworks.ai/guides/ondemand-deployments.md#preemptible-deployments-eval-/-batch) | Any model you can deploy on demand, including custom and fine-tuned models | 50% off on-demand pricing | Can be preempted at any time, including mid-request. You manage the deployment and delete it when done. | `--preemptible` flag (see [Batch migration](https://docs.fireworks.ai/guides/batch-migration.md)) |

## Which should I use?

* **Same serverless API, no setup:** use Spot, or Flex if you'd rather have slower responses than preempted requests. Check which models each one supports.
* **Fine-tuned or custom model:** use a preemptible deployment. To run existing Batch input files, use the [Batch migration script](https://docs.fireworks.ai/guides/batch-migration.md).

## Need reliable capacity instead?

* [Reserved Throughput](https://docs.fireworks.ai/serverless/reserved-throughput.md): reserve serverless capacity at a fixed dollar-per-minute rate.
* [On-demand deployments](https://docs.fireworks.ai/guides/ondemand-deployments.md): run your own deployment that isn't preempted.
