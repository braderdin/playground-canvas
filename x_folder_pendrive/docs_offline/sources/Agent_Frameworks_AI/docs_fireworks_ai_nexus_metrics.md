# Reference: docs_fireworks_ai_nexus_metrics
> Source: https://docs.fireworks.ai/nexus/metrics.md | Category: Agent_Frameworks_AI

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

# Usage and Cost

> Track estimated Claude Code and Codex session cost locally. In Nexus Analytics, compare Fireworks usage and spend with estimates for closed models.

| View | Shows | Open it |
| - | - | - |
| **Claude Code status line** | Live estimated session cost, model mix, cache share | Connect with `nexus claude` |
| **Session meter** | Tokens and estimated cost for a local Claude Code or Codex session | `nexus claude usage` or `nexus codex usage` |
| **Plan usage** | Included usage and when it resets | [Nexus Home](https://nexus.fireworks.ai/home) |
| **Analytics** | Nexus usage by model, user, or API key, and cost by model | [Nexus Analytics](https://nexus.fireworks.ai/routing) |
| **Spend Limits** | Current-period spend on supported Fireworks models against each user's cap | [Spend Limits](https://docs.fireworks.ai/nexus/usage-limits.md) |

## Track a local session

`nexus claude` adds a status line with the estimated session cost and which models served it. An existing status line is not replaced.

![Claude Code status line showing a session cost bar split across models, cache percentages, and the latest call at 120 tokens per second](https://mintcdn.com/fireworksai/e7FpT2sG9jUG6gwK/images/fireworks-nexus/session-cost/status-line.png?fit=max\&auto=format\&n=e7FpT2sG9jUG6gwK\&q=85\&s=f2541ccc9cea6d572ea713ec427f71c9)

Session cost, model mix, cache share, and token speed in the Claude Code status line

The session meter works for Claude Code and Codex, on the machine where the session ran. Run `nexus codex usage` for Codex sessions. For Nexus Auto calls, the meter estimates cost using the rates of the model that served each call. Claude Code's status line also shows the latest call's generated tokens per second (TPS).

* Harnesses other than Claude Code and Codex don't have this local meter yet.
* Until the first billed call, the status line shows the model name. After that, it shows two lines:

| Line | What it shows |
| - | - |
| **1** | A spend bar and the estimated session cost. Each bar segment is a model that served traffic, sized by its share of estimated cost. On Nexus Auto (`auto`), once more than one model has served the session, it adds `routed model:` and the model that served the latest turn |
| **2** | Each model's name and cache share. When more than one model has served the session, each model's estimated cost too |

* Several models can appear in one bar. See [Nexus Auto](https://docs.fireworks.ai/nexus/auto.md) for why `auto` can use more than one model in a session.
* The auto-mode line below the bar belongs to Claude Code, not the Fireworks `auto` model ID.

## Inspect a session

Run `nexus claude usage` for Claude Code or `nexus codex usage` for Codex, choose a session, and open its live meter. It shows model choices, tokens, and estimated cost per request. Press `q` to quit.

| Command | Use |
| - | - |
| `nexus claude usage` | Choose a session, then open its live meter |
| `nexus claude usage --days 7` | Search further back than the default 3 days (1 to 365) |
| `nexus claude usage --session <id>` | Open one session directly. Takes a session ID or a log file path |
| `nexus claude usage --plain` | Print a one-time plain-text snapshot |
| `nexus claude usage --last-n 5 --json` | Return the five most recent sessions as JSON |
| `nexus claude usage --verbose` | Print one row per request, with rate details |
| `nexus claude usage --nexus-only` | Keep only sessions that Nexus's status line recorded in the last 90 days. Claude Code only, Nexus CLI `v0.12.9`+ |

`--nexus-only` leaves out sessions from before Nexus recorded them, and sessions run with your own status line. Set `NEXUS_SESSION_RECORDS=0` before you start Claude Code to stop new records.

Starting in Nexus CLI `v0.12.9`, Claude Code snapshots (`--plain`, `--last-n`, `--verbose`) split the total into Fireworks-billed, billed by your provider (BYOK, Bedrock), and combined. `--json` reports the split as `billingTotals` and the sessions covered as `scope`. The live meter shows the combined total only.

Codex supports the same `--days`, `--session`, `--plain`, `--last-n`, `--json`, and `--verbose` options. For example:

```bash wrap theme={null}
nexus codex usage --days 7
nexus codex usage --last-n 5 --json
```

In the live meter:

| Key | Action |
| - | - |
| Tab | Focus the agents pane, when the session has subagents |
| ↑ and ↓, then Enter | Choose an agent in the pane and track it |
| Esc | Leave the agents pane, or return to the session list |
| `q` | Quit |

Each call is split into separate token buckets, each priced at that model's rate:

| Column | What it is | How it bills |
| - | - | - |
| `uncached` | Input tokens that missed the cache | Full input rate |
| `cached` | Input tokens served from the prompt cache | The model's cached-input rate. The discount varies by model |
| `write` | Tokens written into the cache | Anthropic charges a write premium. Fireworks models show 0 here |
| `cache%` | Share of input tokens served from the cache | Not billed separately |
| `out` | Generated tokens | Output rate |

## Break down Nexus usage and cost

Open [Nexus Analytics](https://nexus.fireworks.ai/routing) to see **Nexus Usage** by model, user, or API key. The **Cost** view breaks down spend by model.

In Analytics, **Closed Model (own key)** is a list-price estimate for closed-model usage through Nexus, whether you use a [Claude or ChatGPT subscription, a local API key, or a Provider Key](https://docs.fireworks.ai/nexus/auto.md#provide-anthropic-and-openai-credentials). It isn't a Fireworks charge, your subscription fee, or the amount on your provider's invoice.

On the Enterprise **Usage** page, see the **Closed model** column. For enforcement, see [Spend Limits](https://docs.fireworks.ai/nexus/usage-limits.md#supported-models).

Claude Code [auto mode safety checks](https://docs.fireworks.ai/nexus/harnesses/claude-code.md#auto-mode-safety-checks) run at Fireworks, so they appear in Analytics but not in the status line or session meter.

## Know which number you are reading

* **Status line and session meter:** a local estimate from token counts and published model rates.
* **Claude Code's built-in HUD:** Anthropic list prices.
* **Nexus Analytics:** account usage and cost for the selected date range.
* **Billing page:** the source of truth for your Fireworks invoice.

- The session estimate prices Fireworks models at Fireworks rates, which `nexus model list` shows.
- Anthropic and OpenAI models are priced at provider list prices, from a cached copy that also works offline.
- Tool use, service tier, and region can make the invoice differ from the estimate.
