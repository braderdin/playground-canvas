# Reference: docs_fireworks_ai_nexus_estimated_savings
> Source: https://docs.fireworks.ai/nexus/estimated-savings.md | Category: Agent_Frameworks_AI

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

# Estimated Savings

> Compare eligible Nexus usage at public list prices with what the same tokens would have cost on Claude Opus 5.5.

* Open [Savings](https://nexus.fireworks.ai/savings) from the Nexus sidebar.
* Admins can see account-wide savings. Members see their own savings.
* Savings includes eligible direct requests to Fireworks-hosted models and Nexus Auto turns, including turns served by closed models.

![Savings view showing total saved this month, cache hit rate, and a Spend vs Opus 5.5 chart with per-day stacked bars and a baseline line](https://mintcdn.com/fireworksai/e7FpT2sG9jUG6gwK/images/fireworks-nexus/savings/savings-view.png?fit=max\&auto=format\&n=e7FpT2sG9jUG6gwK\&q=85\&s=73a2269cfd580ce8e6db5374932c18c0)

The Savings view, with example data.

## How savings are calculated

```text theme={null}
Estimated savings = baseline cost − actual cost at public list price
Savings rate = estimated savings ÷ baseline cost
```

* **Actual cost:** the models that served the requests, at public list prices.
* **Baseline cost:** the same tokens on Claude Opus 5.5.

For example, usage that cost **\$2.45** but would have cost **\$8.15** on Opus 5.5 shows **\$5.70** saved, or **69.9%**. These amounts are illustrative.

A result can be negative when the serving model cost more than Opus 5.5 would have. Usage already served by Opus 5.5 usually saves nothing.

* The calculation runs for each comparable token category.
* Baseline cost covers the same uncached input, cached input, cache-write, and output tokens.
* Estimated savings can be positive, zero, or negative, and all are shown. A negative amount is not rounded to zero.
* The Savings view names the baseline model it compares against. Today that is Claude Opus 5.5. The baseline can change when the comparison is updated.

| Result | What it means |
| - | - |
| **Positive** | The serving models cost less than Claude Opus 5.5 for the same tokens |
| **Zero** | The usage cost the same as Claude Opus 5.5 |
| **Negative** | The serving model cost more than Claude Opus 5.5 would have |

Worked example: `Estimated savings = $8.15 − $2.45 = $5.70`, `Savings rate = $5.70 ÷ $8.15 = 69.9%`.

## What's included

* **Included:** Eligible direct requests to Fireworks-hosted models and Nexus Auto requests, including requests served by closed models.
* **Not included:** dedicated deployments, and discounts, credits, taxes, negotiated rates, or other invoice adjustments.

- Included tokens: priced uncached input, cached input, cache-write, and output tokens from eligible usage recorded for the account.
- Not included: token categories without both an actual price and a baseline price, and unpriced token quantities.
- Groups with no comparable priced usage are omitted.
- When you group usage by user or model, usage without a recorded user or model appears as unattributed.
- Variants of a Fireworks-hosted model are grouped under that model where possible.

## Savings are estimates

Savings figures are for comparison, not invoice amounts. For your Fireworks invoice, go to [Billing](https://nexus.fireworks.ai/settings/billing).

To pull these figures into your own reports, use the [Query Usage Savings](https://docs.fireworks.ai/api-reference/query-usage-savings.md) API.

* Actual cost uses public list prices, not your account's contracted pricing.
* Closed-model provider costs are estimates too, and can differ from the provider's invoice.
* Recent usage can take a while to appear in Savings.

Related: [Nexus Auto](https://docs.fireworks.ai/nexus/auto.md), [Effort](https://docs.fireworks.ai/nexus/orchestration-preferences.md), [Usage and Cost](https://docs.fireworks.ai/nexus/metrics.md), [Spend Limits](https://docs.fireworks.ai/nexus/usage-limits.md), [Provider Keys](https://docs.fireworks.ai/nexus/provider-keys.md).
