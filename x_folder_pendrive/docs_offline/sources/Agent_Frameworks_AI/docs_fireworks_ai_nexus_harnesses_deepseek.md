# Reference: docs_fireworks_ai_nexus_harnesses_deepseek
> Source: https://docs.fireworks.ai/nexus/harnesses/deepseek.md | Category: Agent_Frameworks_AI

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

# DeepSeek Harness

> Connect DeepSeek Harness (dsh) to Fireworks models and Nexus Auto with the Nexus CLI or manual setup.

Support summary:

* API the harness speaks to Fireworks: OpenAI Chat Completions
* Nexus Auto: Supported
* Native web search: Not added by Nexus. See [Web search](https://docs.fireworks.ai/nexus/auto.md#web-search).

`dsh` runs named profiles, such as `tui`, `web`, and `headless`, under `$DSH_HOME`, which defaults to `~/.dsh`. Nexus CLI connects its own `nexus` profile and leaves your other profiles alone. Open it with `nexus deepseek launch`.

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

**2. Connect DeepSeek Harness**

```bash wrap theme={null}
nexus deepseek
```

Nexus Auto is the default model. To pick another one, run `nexus deepseek --model <id>`, such as `--model glm-latest`.

`nexus deepseek status` shows the provider, where the key comes from, and the configured model.

**3. Open the Nexus profile**

```bash wrap theme={null}
nexus deepseek launch
```

`dsh` opens the Nexus profile, which connects to Fireworks without prompting for a DeepSeek key.

* Only the Nexus profile uses Fireworks. Running `dsh` on its own opens your other profiles, which keep their own provider and key.
* `nexus deepseek launch` needs `nexus deepseek on` to have run first. `nexus deepseek` is short for it.
* Launch looks for `dsh` in standard install directories, not your `PATH`. Install `dsh` globally with npm, or in your user bin directory such as `~/.local/bin`.

To disconnect, run `nexus deepseek off`. It removes the Nexus profile and its key.

## Use Nexus Auto

* **Anthropic and OpenAI model turns** need a [Provider Key](https://docs.fireworks.ai/nexus/provider-keys.md) from your admin.

- Instead of a Provider Key, a developer can save their own key with `nexus auto --anthropic-api-key` or `--openai-api-key` (each prompts for the key) and run `nexus deepseek` again. Nexus CLI adds the saved key to the Nexus profile's `fireworks` provider headers. A Provider Key needs nothing saved locally.
- Nexus CLI never sends `ANTHROPIC_API_KEY` or `OPENAI_API_KEY` from your environment.
- Nexus Auto (`auto`) is supported on the Chat Completions API.
- Manual setup sends `x-anthropic-api-key` and `x-openai-api-key` headers itself. See [Manual setup (advanced)](#manual-setup-advanced).

## MCP and tools

* Nexus CLI doesn't change your MCP servers.
* Nexus CLI doesn't add [web search](https://docs.fireworks.ai/nexus/auto.md#web-search) to DeepSeek Harness.

## Troubleshooting

Fixes for issues that affect every harness are in [Nexus Auto troubleshooting](https://docs.fireworks.ai/nexus/auto.md#troubleshooting).

* Upgrading from an earlier version: see [Upgrading from earlier versions](https://docs.fireworks.ai/nexus/cli.md#upgrading-from-earlier-versions).

## Manual setup (advanced)

Create the profile folder once, then add a patch to it. Repeat for each profile you use.

```bash wrap theme={null}
dsh --profile tui --dump-config > /dev/null
```

```yaml ~/.dsh/profiles/tui/cordis.patch.yml theme={null}
- id: llm-pi-ai
  name: "@deepseek-ai/dsh-llm-pi-ai"
  config:
    providers:
      fireworks:
        displayName: Fireworks
        apiKeyEnv: FIREWORKS_API_KEY
        api: openai-completions
        baseURL: https://api.fireworks.ai/inference/v1
        models:
          - id: glm-latest
            name: GLM (Latest)
            reasoning: true
            contextWindow: 1048576
            maxTokens: 131072
- id: agent-default-model
  name: "@deepseek-ai/dsh-agent-default-model"
  config:
    provider: fireworks
    model: glm-latest
```

```bash wrap theme={null}
export FIREWORKS_API_KEY="fw_..."
dsh tui
```

Without the Nexus CLI, you take over [the tasks it otherwise performs](https://docs.fireworks.ai/nexus/manual-setup.md#what-changes-without-the-nexus-cli), such as undo and updates.

* On `dsh` 0.2 and later, you can put the same patch in `~/.dsh/cordis.patch.yml` instead to cover every profile.
* To use Nexus Auto with Anthropic or OpenAI model turns, add `headers` to the provider, such as `x-anthropic-api-key: sk-ant-...`, and use `auto` as the model. The [harness setup](https://docs.fireworks.ai/nexus/auto.md#nexus-cli) generates the full patch.

## What the Nexus CLI writes

Nexus CLI writes one dedicated profile, named `nexus`, in its own `dsh` home at `~/.dsh/nexus`. Your other profiles, `~/.dsh/settings.yaml`, and `~/.dsh/.credentials.yaml` are not changed, and they don't get the Fireworks provider or key.

| File in `~/.dsh/nexus/profiles/nexus/` | What it holds |
| - | - |
| `cordis.patch.yml` | The `fireworks` provider, the model catalog, and the default model |
| `.credentials.yaml` | Your key, as `NEXUS_DSH_FIREWORKS_API_KEY` |
| `package.json` | The profile definition |
| `.nexus-managed` | A marker that Nexus CLI owns the profile |

```yaml ~/.dsh/nexus/profiles/nexus/cordis.patch.yml theme={null}
- id: llm-pi-ai
  name: "@deepseek-ai/dsh-llm-pi-ai"
  config:
    providers:
      fireworks:
        displayName: Fireworks
        apiKeyEnv: NEXUS_DSH_FIREWORKS_API_KEY
        api: openai-completions
        baseURL: https://api.fireworks.ai/inference/v1
        headers:
          x-anthropic-api-key: sk-ant-...
        models:
          - id: auto
            name: Nexus Auto
            reasoning: true
            input: [text, image]
            contextWindow: 1048575
            maxTokens: 131072
- id: agent-default-model
  name: "@deepseek-ai/dsh-agent-default-model"
  config:
    provider: fireworks
    model: auto
- id: credentials
  config:
    path: /Users/you/.dsh/nexus/profiles/nexus/.credentials.yaml
```

```yaml ~/.dsh/nexus/profiles/nexus/.credentials.yaml theme={null}
version: 1
refs:
  NEXUS_DSH_FIREWORKS_API_KEY: fw_...
```

* The `x-anthropic-api-key` and `x-openai-api-key` headers appear only for keys you saved with `nexus auto`. Nexus CLI also adds its own attribution headers.
* Every file is saved with mode `0600`.
* `nexus deepseek launch` runs `dsh --profile nexus` with `DSH_HOME` set to the Nexus home.
* `off` removes the Nexus profile and its key.
* Nexus CLI honors `DSH_HOME`. Use `--config-path` for a `settings.yaml` stored elsewhere: Nexus CLI then creates the Nexus home in that folder. Pass the same `--config-path` to `nexus deepseek launch`.
* Nexus CLI before 0.12.8 wrote the provider and key to the shared `~/.dsh/settings.yaml`, `cordis.patch.yml` files, `.credentials.yaml`, and `.env`. When you update, Nexus CLI moves the connection into the Nexus profile and removes the shared entries, but only where its snapshot under `~/.nexus/deepseek/` shows that it wrote them. Without a snapshot, it leaves the shared files alone: check them for a stale Fireworks key, remove it, and rotate the key.
