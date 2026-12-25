# Reference: docs_fireworks_ai_nexus
> Source: https://docs.fireworks.ai/nexus.md | Category: Agent_Frameworks_AI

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

# Use coding agents with Fireworks

> Use Nexus Auto in Claude Code, ChatGPT, Codex, and the tools you already use. Every task gets the right model, open or closed, at the lowest cost.

> [card] [Connect your tool](https://docs.fireworks.ai/nexus/quickstart.md)
>
> Choose Claude Code, ChatGPT, Cursor IDE, or another harness, and follow its setup steps.

## Who Nexus is for

* **Developers:** a Nexus CLI command adds Nexus Auto to your tool's model picker next to the models you use today. A second command restores your original settings.
* **Team admins:** connect an Anthropic, OpenAI, or Amazon Bedrock account once for the whole team, and view usage by model and by user. On Enterprise, admins can also cap each person's spend on Fireworks models, and keep Fireworks inference in the US with [Inference and Dedicated Training Location](https://docs.fireworks.ai/nexus/enterprise-controls.md#inference-and-dedicated-training-location).

Nexus has its own app at [nexus.fireworks.ai](https://nexus.fireworks.ai), with Pro, Max, Ultra, Team, and Enterprise [plans](https://docs.fireworks.ai/nexus/plans.md). A Nexus account is separate from a Fireworks platform account.

## How Nexus works

Your tool connects through [Nexus Desktop](https://docs.fireworks.ai/nexus/desktop.md), [Nexus CLI](https://docs.fireworks.ai/nexus/cli.md), an SDK, or an LLM gateway. By default, [Nexus Auto](https://docs.fireworks.ai/nexus/auto.md) (`auto`) picks a model for each turn. It can use Fireworks open models or closed models available through a [Claude or ChatGPT subscription, a local API key, or a shared Provider Key](https://docs.fireworks.ai/nexus/auto.md#provide-anthropic-and-openai-credentials). On any plan, you can also [choose a specific open model](https://docs.fireworks.ai/nexus/open-models.md).

```mermaid theme={null}
flowchart LR
  H[Coding harnesses] --> CLI[Nexus CLI]
  A[Apps and agents] --> API[Fireworks API]
  G[LLM gateways] --> API
  CLI --> API
  API --> OM[Open models]
  API --> NA[Nexus Auto]
  NA --> OM
  NA --> CM[Anthropic and OpenAI models<br/>on your provider account]
```

To connect your own agent, use [APIs and SDKs](https://docs.fireworks.ai/nexus/apis-and-sdks.md). To connect a gateway, use [LLM Gateways](https://docs.fireworks.ai/nexus/llm-gateways.md).

## Pull savings into your own reports

The cost and [estimated savings](https://docs.fireworks.ai/nexus/estimated-savings.md) figures from Nexus are also available from the Fireworks API, so you can add them to your own dashboards. This request returns November 2026 savings for each model your account used:

```bash theme={null}
curl -X POST "https://api.fireworks.ai/v1/accounts/$ACCOUNT_ID/usageSavings:query" \
  -H "Authorization: Bearer $FIREWORKS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "startDate": {"year": 2026, "month": 11, "day": 1},
    "endDate": {"year": 2026, "month": 12, "day": 1},
    "groupBy": ["MODEL"]
  }'
```

Each row has the actual cost, the cost of the same tokens on Claude Opus 5.5, the estimated savings, the cache hit rate, and token counts. You can also break results down by day or by user, or query only your own usage. Account-wide results need an admin API key. Available on all Nexus plans.

For every parameter and response field, see [Query Usage Savings](https://docs.fireworks.ai/api-reference/query-usage-savings.md).

Nexus components:

* [Nexus CLI](https://docs.fireworks.ai/nexus/cli.md): one command connects a coding harness to Fireworks. Another restores your settings when you're done.
* [Nexus Auto](https://docs.fireworks.ai/nexus/auto.md): one model ID, `auto`.
* [Open models](https://docs.fireworks.ai/nexus/open-models.md): choose GLM, Kimi, DeepSeek, and other open models on any plan.
* [Harness support](https://docs.fireworks.ai/nexus/harnesses.md): setup steps and answers for Claude Code, ChatGPT, Codex, Claude Desktop, Cursor IDE, VS Code, OpenCode, Pi, Hermes Agent, Copilot, and DeepSeek Harness.
* [Model providers](https://docs.fireworks.ai/nexus/provider-keys.md): store Anthropic, OpenAI, or Amazon Bedrock credentials once, so developers only need a Fireworks key.
* [Spend limits](https://docs.fireworks.ai/nexus/usage-limits.md): set an account default, group limits, and per-user caps on covered Fireworks spend.
* [Enterprise Controls](https://docs.fireworks.ai/nexus/enterprise-controls.md): SSO, SCIM, roles, model access, and inference and training location. The location setting covers models Fireworks serves, `auto` included, and supports US only; Anthropic, OpenAI, and Amazon Bedrock calls run on your own provider account, in the region you configured with them.
