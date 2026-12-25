# Reference: docs_fireworks_ai_nexus_cli_reference
> Source: https://docs.fireworks.ai/nexus/cli-reference.md | Category: Agent_Frameworks_AI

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

# CLI Reference

> Nexus CLI reference: global commands, harness commands, model selection, Anthropic and OpenAI keys, and sign-in and key storage.

Run `nexus help` for an overview of Nexus CLI commands, or `nexus <harness> help` for every option on one harness.

For model selection, see [Open Models](https://docs.fireworks.ai/nexus/open-models.md). For Nexus Auto behavior and account-level credentials, see [Nexus Auto](https://docs.fireworks.ai/nexus/auto.md) and [Provider Keys](https://docs.fireworks.ai/nexus/provider-keys.md). For cross-harness support, see [Coding Harnesses](https://docs.fireworks.ai/nexus/harnesses.md).

## Global commands

| Command | What it does |
| - | - |
| `nexus login` | Choose your account and sign in with your browser |
| `nexus logout` | Clear the stored Fireworks key and saved Anthropic and OpenAI keys |
| `nexus status` | Show your sign-in state and every harness |
| `nexus model list` | Browse the coding model catalog |
| `nexus auto` | Show Nexus Auto's providers, saved keys, and Provider Keys |
| `nexus feedback` | Show, turn on, or turn off Good/Bad rating surveys in Claude Code |
| `nexus update` | Update Nexus CLI |
| `nexus uninstall` | Restore every connected harness, then remove Nexus CLI |
| `nexus help` | Show help |
| `nexus --version` | Print the installed version |

* `nexus login`: browser sign-in creates a key.
* `nexus status` also shows the environment, key storage, and each harness as connected or installed. `nexus status --json` returns the same details for scripts. `nexus status` exits non-zero when you're signed out.
* `nexus harnesses` still works but is deprecated. `nexus status` lists every harness.
* `nexus model list` alias: `nexus models`.
* `nexus update` alias: `nexus upgrade`. It works for curl and git installs only.
* `nexus uninstall` also removes `~/.nexus`. It asks you to quit open IDEs before it restores them. `nexus uninstall --force` skips the questions, for CI and scripts.
* `nexus help <topic>` shows help for one command.
* `nexus --version`: `-V` also works. Add `--json` for machine-readable output.
* `nexus logout` does not unset `FIREWORKS_API_KEY` in your shell.
* `nexus auto --providers` accepts only `fireworks` today. `nexus auto --reset` returns to the default. The setting is global and takes effect in each harness the next time you connect it. It has no effect in Cursor IDE. Your account's model restrictions always apply first.
* `nexus feedback on` (Nexus CLI `v0.12.10`+, Claude Code 2.1.287 or newer) shows short Good/Bad surveys every few turns in Nexus Auto sessions and pauses after 4 answers in a rolling hour. `--cooldown <minutes>` changes the window (1 to 1440, default 60). `nexus feedback off` turns them off, and `nexus feedback status` (the default) shows the current state. `NEXUS_RATE_REMINDER=0` hides the surveys and the `/rate` tip. On Nexus CLI `v0.12.12`+, the tip appears only while surveys are on, at most once a day.
* `nexus key export` prints your stored Fireworks key for scripts. Add `--openai` or `--anthropic` to print a provider key instead, and `--stored-only` to prefer the saved key over environment variables.

Options for `model list`:

```bash wrap theme={null}
nexus model list --search glm    # filter by name
nexus model list --refresh       # bypass the 1-hour cache (keeps the cached list if offline)
nexus model list --json          # machine-readable output
```

The list opens with Nexus Auto (`auto`), which picks an open or closed model for each turn.

## Harness commands

| Command | What it does |
| - | - |
| `nexus <harness>` | Connect a harness. `nexus <harness> on` is the same |
| `nexus <harness> off` | Restore its previous settings |
| `nexus <harness> status` | Inspect the connection |
| `nexus <harness> help` | Show every option for that harness |
| `nexus claude usage` | Pick a Claude Code session and open its live cost meter |
| `nexus codex usage` | Pick a local Codex session and open its live token and estimated-cost meter |
| `nexus hermes on` | Connect Hermes Agent to Fireworks with Nexus Auto as the default model |
| `nexus claude demo` | Race two models on one prompt through Claude Code |
| `nexus claude-desktop on` | Connect Claude Desktop. Quit and reopen it after `on` or `off` |

* Quit Cursor IDE, VS Code, the Copilot App, and the ChatGPT desktop app before you connect or run `off`.
* `nexus codex` and `nexus chatgpt` switch both apps at once.
* Connect refuses a harness that isn't installed and writes nothing.

- `nexus codex` and `nexus chatgpt` take the same options, because the Codex CLI and the ChatGPT desktop app share `~/.codex/config.toml`.
- `nexus claude usage` snapshots (`--last-n`, `--plain`, `--verbose`) split the total into Fireworks-billed, billed by your provider (BYOK, Bedrock), and combined. `--json` reports the split as `billingTotals`. The live meter shows the combined total only. Needs Nexus CLI `v0.12.9`+.
- `nexus claude usage --nexus-only` (off by default, Nexus CLI `v0.12.9`+) keeps only sessions that Nexus's status line recorded in the last 90 days. Sessions from before Nexus recorded them, or run with your own status line, are left out. `--json` reports the coverage in `scope`. The flag works only with `nexus claude usage`. Set `NEXUS_SESSION_RECORDS=0` before you start Claude Code to stop new records.
- `status` is read-only. `status --json` returns the same state for scripts.
- `nexus claude demo clean` removes demo output. Run `nexus help demo` for demo options. See [Usage and Cost](https://docs.fireworks.ai/nexus/metrics.md#inspect-a-session) for `usage` options.
- Claude Desktop (macOS) uses `nexus claude-desktop on`, `off`, and `status`, plus `mcp list`, `mcp add`, `mcp remove`, and `mcp sync` for connectors.
- If Cursor IDE, VS Code, the Copilot App, or the ChatGPT desktop app is open, Nexus CLI waits for you to quit it. `--force` writes anyway, which isn't recommended.
- Harness commands accept `--home <path>` to read configs under another home directory. Most also accept a path flag for the harness's own config, such as `--settings-path` or `--config-path`. Run `nexus <harness> help` to see it.
- Install check: Nexus CLI counts any sign of the tool: its command, its app, its editor extension, or data only the tool writes. If the tool is installed somewhere Nexus CLI doesn't look, pass `--skip-install-check`. The check is skipped for a harness that is already connected, and when you point at a config with a path flag.
- See [Coding Harnesses](https://docs.fireworks.ai/nexus/harnesses.md) for app-specific commands and restart rules.

## Choose a model

Pass `--model <id>` to set the default model for new sessions. Nexus Auto (`auto`) is the default in every harness. The rest of the catalog stays in the picker.

To restrict Auto to Fireworks-hosted models, follow the [CLI steps in Open Models](https://docs.fireworks.ai/nexus/open-models.md#nexus-cli).

```bash wrap theme={null}
nexus model list --search glm # replace glm with your search term
nexus claude --model glm-fast-latest # replace glm-fast-latest with a model ID
```

* `--model` works the same on every harness, such as `nexus opencode --model glm-fast-latest`.

* `--opus`, `--sonnet`, `--haiku`, `--fable`, `--subagent`: Claude Code only. Pin a tier slot to a model, or pass `native` to release it. See [Claude Code](https://docs.fireworks.ai/nexus/harnesses/claude-code.md).

  ```bash wrap theme={null}
  nexus claude --sonnet deepseek-flash-latest --subagent deepseek-flash-latest
  nexus claude --sonnet native
  ```

* `--model auto`: Claude Code's tier slots keep Claude's own defaults.

* `--anthropic-api-key` and `--openai-api-key`: harness commands don't accept them. Save the key with [`nexus auto`](#save-anthropic-and-openai-keys-for-nexus-auto), or connect a [Provider Key](https://docs.fireworks.ai/nexus/provider-keys.md).

* `--routing-preference`: deprecated, with no effect. `nexus update` removes the `x-routing-preference` header that earlier versions wrote into harness configs. Set [effort](https://docs.fireworks.ai/nexus/orchestration-preferences.md) in the harness instead.

* See [Which harnesses can send provider keys](https://docs.fireworks.ai/nexus/auto.md#connect-your-tool) for each harness's credentials.

## Save Anthropic and OpenAI keys for Nexus Auto

Save your own Anthropic or OpenAI key so Nexus Auto can use those models, then run your harness command again.

```bash wrap theme={null}
nexus auto --anthropic-api-key     # prompts for the key (or --openai-api-key)
nexus opencode
nexus auto --unset openai-api-key  # removes the key here and from every harness
```

* The flag prompts for the key, so it stays out of your shell history.
* A [Provider Key](https://docs.fireworks.ai/nexus/provider-keys.md) connected by your admin works in every harness and requires no locally saved key.

- With `--json`, pass the key as the flag's value.
- See [Which harnesses can send provider keys](https://docs.fireworks.ai/nexus/auto.md#connect-your-tool) for sign-in and local key support.
- Nexus CLI never sends `ANTHROPIC_API_KEY` or `OPENAI_API_KEY` from your environment.
- While `nexus auto --providers fireworks` is set, saved keys stay saved but aren't sent.
- `--unset` also removes the key from every harness that holds a copy. Restart those harnesses afterward.
- If an IDE is open, `--unset` skips it and tells you to quit it and run the command again.
- If Claude Code signs in with an Anthropic key in its own settings, `--unset` leaves that key alone.
- `nexus logout` also removes saved Anthropic and OpenAI keys from this machine.
- `nexus auto` shows each Provider Key on your Fireworks account as connected, not connected, or not enabled on your account. A key saved with `nexus auto` takes precedence over the Provider Key for that provider. Nexus CLI only reads Provider Keys. Connect them in the dashboard.
- `nexus auto --json` returns `keys` and `keysSent` booleans and a `providerKeys` status. It never prints a key.

## Sign in and key storage

`nexus login` asks whether you use a Nexus or Fireworks Platform account and remembers company SSO. Keys from Nexus account browser sign-in expire after 7 days by default, and so do new company SSO keys (Nexus CLI `v0.12.10`+). `nexus login` and `nexus status` show the expiry date; `nexus status` and the Claude Code status line warn on the last day. Sign in again during that window to replace the key.

| Flag | Use when |
| - | - |
| `--paste-code` | When you can't forward the sign-in port over SSH, paste a code from the browser you're using right now |
| `--browser` | Skip the chooser and open browser sign-in; keep this machine's working key unless `--force` is set |
| `--api-key fw_...` | Without a terminal only: sign in with a key directly |
| `--with-token` | Without a terminal only: read a key from stdin for CI or scripts |
| `--account <id>` | Sign in with Enterprise SSO, using your Enterprise SSO account ID |
| `--force` | Request a new key even if this machine's current key still works |
| `logout --revoke` | Clear local credentials and request revocation of this machine's browser sign-in key; approve it in the browser |

After you rotate your Fireworks key, run `nexus login` again, even if you're signed in.

When you run `nexus login --force`, Nexus refreshes connected tools before revoking the old key. This includes known harness configs at custom paths, such as ones you connected with `--config-path`. If Nexus can't verify that a config uses the new key, it keeps the old key and tells you how to reconnect.

* `--account` takes the same account ID as `firectl signin`.
* After a key rotation, `nexus login` refreshes connected harnesses. Quit open IDEs first and follow any instructions to reconnect a harness that couldn't be refreshed.
* `nexus login --force` also replaces Platform and SSO keys. Nexus verifies the new key and refreshes connected harnesses before deleting the old key. If deletion fails, sign-in tells you where to revoke it.
* `nexus status --json` gives machine-readable sign-in and key-storage details.
* `~/.nexus/config.json` holds a reference to your Fireworks key (`{keychain:fireworks-api-key}`), not the key itself. The key lives in the OS keychain, or in an encrypted-file or plaintext fallback when no secret service exists. Nexus stops instead of falling back to plaintext if it can't decrypt an existing encrypted key file. Run `nexus status` to see which backend is active.
* For Claude Code (Nexus CLI `v0.12.7`+ on macOS and Linux, `v0.12.8`+ on Windows), set `NEXUS_CLAUDE_KEY_HELPER=1` (or `=always` when signed in to `claude.ai`, `=0` to revert) with `nexus claude on` to fetch the key through `apiKeyHelper` instead of writing it to `~/.claude/settings.json`. See [Keep the API key out of Claude Code settings](https://docs.fireworks.ai/nexus/harnesses/claude-code.md#keep-the-api-key-out-of-claude-code-settings).
* Nexus CLI stores Anthropic and OpenAI keys literally when you save them with `nexus auto`. Files that contain literal keys have mode `0600`.

### API key resolution

Sign in with `nexus login`, then run `nexus <harness>`. Fireworks connection commands use the stored credential, reject `--api-key`, and ignore `FIREWORKS_API_KEY` in your shell. For CI, pipe a key to `nexus login --with-token` without a terminal before connecting the harness. Azure connections use their own [key options](https://docs.fireworks.ai/nexus/microsoft-foundry).

## Deprecated and removed

Deprecated commands still work and print a warning. Removed commands fail with a message that names the replacement. `nexus update` moves your saved settings off removed options, and the [release notes](https://docs.fireworks.ai/nexus/release-notes.md) record the version of each change.

| Old | Status | Use instead | Since |
| - | - | - | - |
| `--api-key` on Fireworks harness connection commands | Removed | `nexus login`, then connect the harness | 0.11.0 |
| `FIREWORKS_API_KEY` for Nexus CLI sign-in and connections | Ignored | `nexus login` | 0.11.0 |
| `nexus harnesses` | Deprecated | `nexus status` | 0.10.1 |
| `nexus configure --anthropic-api-key`, `--openai-api-key`, `--unset` | Deprecated | [`nexus auto`](#save-anthropic-and-openai-keys-for-nexus-auto) with the same flags | 0.10.1 |
| `--anthropic-api-key` and `--openai-api-key` on harness commands, such as `nexus opencode` | Removed | `nexus auto --anthropic-api-key` or `--openai-api-key`, then the harness command | 0.10.1 |
| `nexus claude live` | Removed | The Claude Code status line, or `nexus claude usage` | 0.10.1 |
| `--routing-preference` | Deprecated, no effect | [Effort](https://docs.fireworks.ai/nexus/orchestration-preferences.md) in your harness | 0.10.0 |
| `firerouter` and `firerouter/...` models | Removed | `auto`, or pin a model ID | 0.10.0 |
| `auto-instant` | Removed | `auto` | 0.10.0 |
| `fireconnect` command | Renamed | `nexus`. See [Upgrading from FireConnect](https://docs.fireworks.ai/nexus/cli.md#upgrading-from-fireconnect) | 0.10.0 |
| `FIRECONNECT_*` environment variables | Deprecated | `NEXUS_*` | 0.10.0 |
| `~/.fireconnect` | Moved | `~/.nexus`. The old path stays as a link | 0.10.0 |
| `fireworks-websearch` MCP server | Removed | Native web search. See [Web search](https://docs.fireworks.ai/nexus/auto.md#web-search) | 0.9.7 |
| `nexus demo` | Deprecated | `nexus claude demo` | 0.9.3 |
| Deep Agents harness | Removed | [DeepSeek Harness](https://docs.fireworks.ai/nexus/harnesses/deepseek.md), `nexus deepseek` | 0.9.3 |

These old flag names fail with the current spelling:

| Old flag | Use instead |
| - | - |
| `--main`, `--model-id` | `--model` |
| `--router` | `--model auto` |
| `--fireworks-only` | `nexus auto --providers fireworks` |
| `--anthropic-key` | `nexus auto --anthropic-api-key` |
| `--last_n` | `--last-n` |
