# Reference: docs_fireworks_ai_nexus_harnesses_copilot_app
> Source: https://docs.fireworks.ai/nexus/harnesses/copilot-app.md | Category: Agent_Frameworks_AI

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

# Copilot App

> Add Fireworks models and Nexus Auto to the GitHub Copilot desktop app with the Nexus CLI or manual setup.

The `copilot` command is set up separately in [Copilot CLI](https://docs.fireworks.ai/nexus/harnesses/copilot-cli.md).

Support summary:

* API the harness speaks to Fireworks: OpenAI Chat Completions
* Nexus Auto: Supported. Anthropic and OpenAI model turns need Provider Keys
* Native web search: Not added by Nexus. See [Web search](https://docs.fireworks.ai/nexus/auto.md#web-search).

On any plan, use Nexus Auto (`auto`), a Fireworks [open model](https://docs.fireworks.ai/nexus/open-models.md), or your own Claude or ChatGPT models.

## Quick start

**1. Install and sign in**

```bash wrap theme={null}
curl -fsSL https://nexus.fireworks.ai/install.sh | bash
```

You need Node.js 22 or later and `bash`. You don't need git or a GitHub account. On Windows, run the installer from Git Bash. PowerShell breaks the script's line endings.

```bash wrap theme={null}
nexus login
```

Choose your Nexus or Fireworks Platform account, then sign in with your browser.

If the Nexus CLI is already installed and signed in, skip to step 2.

**2. Quit the app**

**Quit the app before you connect or run `off`.** A running app overwrites the change from memory. If it's open, Nexus CLI waits until you quit.

`--force` writes anyway, which isn't recommended.

**3. Connect the Copilot App**

```bash wrap theme={null}
nexus copilot-app
```

Nexus Auto is the default model. To pick another one, run `nexus copilot-app --model <id>`, such as `--model glm-latest`.

`nexus copilot-app status` shows the provider, where the key comes from, and the configured model.

**4. Reopen and pick a model**

Reopen the app and pick a model under **Fireworks** in the model picker.

To restore your original settings, quit the app and run `nexus copilot-app off`.

## Use Nexus Auto

* **Anthropic and OpenAI model turns** need a [Provider Key](https://docs.fireworks.ai/nexus/provider-keys.md) from your admin. Without one, Nexus Auto serves every turn with open models.
* Image input, the hover-card Context row, and AI-credits pricing don't work with the app's bring-your-own-key path.

- Nexus CLI registers `auto` in the app.
- Nexus CLI doesn't send keys saved with `nexus auto` from the app, and the app can't send extra headers, so manual setup needs Provider Keys too.
- See [Which harnesses can send provider keys](https://docs.fireworks.ai/nexus/auto.md#nexus-cli).

## MCP and tools

* Nexus CLI doesn't change your MCP servers.
* Nexus CLI doesn't add [web search](https://docs.fireworks.ai/nexus/auto.md#web-search) to the Copilot App.

## Troubleshooting

Fixes for issues that affect every harness are in [Nexus Auto troubleshooting](https://docs.fireworks.ai/nexus/auto.md#troubleshooting).

## Manual setup (advanced)

In **Settings → Model providers**, add a provider with the values Nexus CLI uses:

| Field | Value |
| - | - |
| Base URL | `https://api.fireworks.ai/inference/v1` |
| API key | Your Fireworks key |
| Models | Fireworks IDs, such as `glm-latest` or `kimi-latest` |

Without the Nexus CLI, you take over [the tasks it otherwise performs](https://docs.fireworks.ai/nexus/manual-setup.md#what-changes-without-the-nexus-cli), such as undo and updates.

## What the Nexus CLI writes

Nexus CLI writes to `~/.copilot/data.db` (SQLite, movable with `COPILOT_HOME`):

| Table | What Nexus CLI adds |
| - | - |
| `model_providers` | One `Fireworks` provider of type `openai`, with base URL `https://api.fireworks.ai/inference/v1` and your key as an `Authorization: Bearer` header |
| `provider_models` | One row per model, with token limits and reasoning efforts (`low`, `medium`, `high`, `max`) |

* The file is saved with mode `0600`.
* `off` deletes the provider and its models and leaves providers you added yourself.
* Use `--db-path` for a non-default database.
