# Reference: docs_fireworks_ai_nexus_open_models
> Source: https://docs.fireworks.ai/nexus/open-models.md | Category: Agent_Frameworks_AI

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

# Open Models

> Use auto, version-tracking aliases, fast tiers, or pinned Fireworks open models in coding workflows.

[Nexus Auto](https://docs.fireworks.ai/nexus/auto.md) (`auto`) is the default and picks a model for each turn. On any [plan](https://docs.fireworks.ai/nexus/plans.md), you can also choose an open model from the [list below](#current-models).

* Nexus CLI adds the coding-ready catalog to your harness's model picker when you connect it.

## Start with `auto`

`auto` picks a model for each new user turn. Nexus CLI makes it the default in every harness.

```bash wrap theme={null}
nexus claude
```

After you restart Claude Code, **Nexus Auto** is the default model in `/model`, and no `--model` flag is required.

In Claude Code, the Opus, Sonnet, and Haiku slots keep Claude's own models, and `/model` also lists **Nexus Auto** and the Fireworks models.

## Choose a family, tier, or version

To skip Auto, select a model in your tool's model picker if available, pass its ID as `model` in your API request, or set the CLI default:

```bash wrap theme={null}
nexus claude --model glm-latest # replace glm-latest with an open model ID or alias
```

### Current models

Use a model ID or an alias:

| Model | Model ID | Aliases | Input |
| - | - | - | - |
| DeepSeek V4.1 Flash 1214 | `deepseek-v4p1-flash-1214` | — | Text and images |
| DeepSeek V4.1 Flash 1017 | `deepseek-v4p1-flash-1017` | `deepseek-flash-latest` | Text and images |
| DeepSeek V4.1 Flash | `deepseek-v4p1-flash` | — | Text and images |
| Ember-1 | `ember-1` | — | Text and images |
| GLM-5.3 | `glm-5p3` | `glm-latest`, `glm-fast-latest` | Text |
| GLM 5.3 Flash | `glm-5p3-flash` | `glm-flash-latest` | Text and images |
| Kimi K3.1 Pro | `kimi-k3p1-pro` | `kimi-latest` | Text and images |
| Kimi K3 | `kimi-k3` | `kimi-fast-latest` | Text and images |
| MiniMax M4 | `minimax-m4` | — | Text and images |
| MiniMax M3.1 Flash | `minimax-m3p1-flash` | — | Text and images |
| MiniMax M3 | `minimax-m3` | `minimax-latest` | Text |
| Muse Spark Open | `muse-spark-open` | — | Text and images |

### Aliases and pinned versions

| Kind | Example IDs | Behavior |
| - | - | - |
| **Latest** | `kimi-latest`, `glm-latest`, `deepseek-flash-latest` | Tracks the current version in the model family |
| **Fast** | `kimi-fast-latest`, `glm-fast-latest` | Favors lower latency at a higher token price |
| **Pinned** | `kimi-k3`, `glm-5p3`, `glm-5p3-flash` | Stays on the named version |

Prefer `*-latest` unless you need a pinned version. Aliases can move to newer models or be retired, so check the [current list](#find-a-model-id) before you hard-code one.

`deepseek-pro-latest` is retired.

## Find a model ID

List current models and aliases with Nexus CLI:

```bash wrap theme={null}
nexus model list
nexus model list --search glm
```

Without Nexus CLI, call the serverless models endpoint:

```bash wrap theme={null}
curl "https://api.fireworks.ai/v1/serverless/models?use_cases=coding" \
  -H "Authorization: Bearer $FIREWORKS_API_KEY"
```

[Nexus Auto](https://docs.fireworks.ai/nexus/auto.md) has its own setting for which models it can use.

* The catalog is cached for one hour. `nexus model list --refresh` fetches the latest copy. Offline, `nexus model list` shows the last cached list.
* Each endpoint entry's `aliases` field lists the aliases that point to that model, such as `accounts/fireworks/routers/glm-latest` for `glm-5p3`. Use the last part, `glm-latest`, as the model ID.
* Remove `use_cases=coding` to list every serverless model.

## Use Nexus Auto with only open models

You can keep Nexus Auto on Fireworks-hosted open models without removing your provider credentials. This is one setting on your computer for all supported tools, not a separate setting for each tool.

In Cursor IDE, Nexus Auto uses Fireworks-hosted open models unless your account has a Provider Key. The CLI's open-only setting doesn't apply to Cursor IDE.

### Nexus Desktop

1. Open **Connect** in the sidebar, then click the tile for a supported tool, such as Claude Code, to open its settings.
2. Turn on **Nexus Auto with Fireworks-hosted models**.
3. Use **Nexus Auto** in your tool. Nexus reapplies the setting to connected tools. If an open app blocks the update, quit it and turn the tool on again in **Connect** before using Auto.

![Claude Code settings in Nexus Desktop with Nexus Auto with Fireworks-hosted models turned on](https://mintcdn.com/fireworksai/e7FpT2sG9jUG6gwK/images/nexus/nexus-desktop-open-models.png?fit=max\&auto=format\&n=e7FpT2sG9jUG6gwK\&q=85\&s=1d199e57d96f509713a5e26b8f5a96df)

The open-models setting in Claude Code's Nexus Desktop settings

### Nexus CLI

Run the following commands, replacing `claude` with the command for each supported tool you use:

```bash wrap theme={null}
nexus auto --providers fireworks
nexus claude # or use nexus codex, nexus opencode, or another supported tool
```

Select **Nexus Auto** in the tool. Claude Desktop reads the setting on its next request without running its command again. Run `nexus auto` to check the setting. To restore the default, turn off the Desktop switch or run `nexus auto --reset` and rerun your tool commands.

### What the setting affects

* While the setting is active, Auto uses only Fireworks-hosted open models, even if you've connected closed-model providers. Nexus keeps your saved credentials. Your account's model restrictions still apply.
* Open-only Auto turns bill to Fireworks and don't incur closed-model spend. The setting doesn't block separately selected closed models or change what those requests cost. See [Usage and Cost](https://docs.fireworks.ai/nexus/metrics.md) to distinguish Fireworks spend from estimated closed-model spend.
* On the web, Enterprise **Settings → Governance → Model access** controls which Fireworks models the account can use. It isn't an open-only switch for Auto.

## Check image support

`glm-latest` and `glm-fast-latest` are text-only. If an image reaches a text-only model in Claude Code, use `/rewind`, then switch to a vision-capable model such as Kimi or `glm-5p3-flash`.

* Image support for other aliases depends on the model currently behind each alias. See the Input column in [Current models](#current-models), and check `nexus model list` before sending images.
* In Claude Code, `nexus claude status` marks each model `vision` or `text-only`.
* An image sent to a text-only model in Claude Code can break the session.

## Pricing

Open models bill to your Fireworks account at [Serverless Pricing](https://docs.fireworks.ai/serverless/pricing.md). Per-session estimates and account usage are in [Usage and Cost](https://docs.fireworks.ai/nexus/metrics.md). US-only model IDs, the endpoint, and pricing are in [US-only Serverless](https://docs.fireworks.ai/serverless/us-only-serverless.md#available-models).
