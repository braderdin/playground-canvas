# Reference: docs_fireworks_ai_nexus_release_notes
> Source: https://docs.fireworks.ai/nexus/release-notes.md | Category: Agent_Frameworks_AI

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

# Release Notes

> What's new in each Nexus CLI release: new harnesses and commands, fixes, and what was deprecated or removed.

Nexus CLI releases are listed newest first. To update, run:

```bash wrap theme={null}
nexus update
```

Then restart your harnesses so they load the new settings.

* Run `nexus --version` to see which version you have.
* For every deprecated or removed command in one table, see [Deprecated and removed](https://docs.fireworks.ai/nexus/cli-reference.md#deprecated-and-removed).
* Versions before 0.10.0 shipped as FireConnect, with the `fireconnect` command, and Nexus Auto was called FireRouter. Their notes use today's command names. See [Upgrading from FireConnect](https://docs.fireworks.ai/nexus/cli.md#upgrading-from-fireconnect).

**0.12.12**

December 22, 2026

**New**

* **`--model` accepts any model enabled on your Fireworks account,** even one that isn't tagged for coding. So does Claude Code's `--sonnet`. Running `on` again keeps the model you pinned. Automatic picks and `nexus model list` still use the coding catalog. In Codex, a Fireworks model outside that catalog needs tool calling: without it, `nexus codex on --model` refuses the model and the picker doesn't list it.
* **Codex's `/model` picker marks GPT models your ChatGPT plan doesn't include** as "Billed by Fireworks: your ChatGPT plan doesn't include this model." Nexus checks against the plan model list Codex last saved. Billing and routing are unchanged.

**Improved**

* Claude Code: the dismissible `/rate good|bad` tip in Nexus Auto sessions now appears only while Feedback Mode is on (`nexus feedback on`), at most once a day, during one random hour between 9am and 6pm local time. `/rate` itself works anytime.
* `nexus feedback --json`: `cadence.rateTipWindowStartHour`, `cadence.rateTipWindowEndHour`, `window.rateTipShownToday`, and `window.rateTipWindowHour` replace `cadence.rateTipIntervalMinutes` and `window.rateTipRemainingMs`.
* Codex: `nexus codex on` stops with an error and leaves your Codex configuration unchanged when it can't load the Fireworks model list and has no usable saved copy, instead of reporting success with no Fireworks models. Run the same command again in a moment.
* Claude Code live usage meter: a call whose requested model and token counts arrive in separate records is counted once, so Ultra-fast estimates track `nexus claude usage` more closely.

**0.12.11**

December 21, 2026

**Improved**

* Claude Code 2.1.287 or newer: the Nexus mod loads on startup again. This restores the Ultra-fast banner, `/ultrafast-demo`, Feedback Mode surveys, and the `/rate good|bad` tip.
* Claude Code: `/rate` no longer echoes `Original prompt: /rate ...` above the input line.
* Pi on Linux: `nexus pi` recognizes the distro-packaged Pi at `/usr/bin/pi`, such as on Arch and Omarchy.
* Usage and status line: Google models are priced from published list rates and count toward combined totals in `nexus claude usage` and its live meter. The Claude Code status line marks Google estimates with `~$`, shows known spend plus `+ n/a` when some calls are unpriced, and shows `cost n/a` when none are priced.
* Usage pricing: usage reports and live meters for Claude Code and Codex estimate a model you pinned to Ultra-fast at the Ultra-fast rate. They use the base rate only when the transcript shows an automatic drop from Ultra-fast.

**0.12.10**

December 19, 2026

**New**

* **Provider models your Fireworks account can route appear in harness pickers.** Claude and GPT models, including models on your own provider keys, are listed in `nexus model list` under `PROVIDER MODELS`, and `--model` accepts them. Claude Desktop keeps its current lineup. Plans limited to Nexus Auto still show only Auto.
* **`nexus feedback on` turns on short Good/Bad surveys in Claude Code** (2.1.287 or newer). They appear every few turns in Nexus Auto sessions and pause after 4 answers in a rolling hour; `--cooldown <minutes>` changes the window. Surveys need the Nexus mod that `nexus claude on` installs. Each answer sends the rating with its session ID to Fireworks, like `/rate`. `nexus feedback off` turns them off and `nexus feedback status` shows the current state.
* **Nexus Auto sessions in Claude Code show a dismissible `/rate good|bad` tip** at most once an hour. `NEXUS_RATE_REMINDER=0` hides the tip and the surveys.
* **Claude Code gets a `/retry` command.** `nexus claude on` and `nexus update` add it. It asks Claude to re-check and redo its last response, with optional guidance (`/retry focus on the failing test`). `nexus claude off` and `nexus uninstall` remove it, and a `retry.md` command of your own is left alone.

**Improved**

* Company SSO: new keys expire after 7 days, and `nexus status` shows the date when Fireworks reports it. Keys for Nexus accounts are limited to Nexus. If Nexus can't verify your account, sign-in leaves your existing key in place.
* Expired keys: `nexus login` offers to replace a key it knows has expired when verification fails. `nexus logout` no longer asks to revoke a key it knows has already expired.
* Codex on macOS: `nexus codex on` reads the model list from a Homebrew-installed Codex instead of falling back to a short fixed GPT list. If Nexus gets no model list because an installed Codex fails its ownership or permission checks, it says the GPT models shown may be out of date.
* Codex: automatic upgrades keep your custom `model_catalog_json` and the model you picked from it, instead of switching the picker back to Nexus's generated catalog.
* Pi: on plans limited to Nexus Auto, when Pi's default model is Auto, Pi's `/model` picker shows only Auto for Fireworks instead of models the plan would refuse.
* OpenCode: signing in no longer reports a failed key sync when OpenCode already uses your current Fireworks key.
* OpenCode: removing a saved Anthropic or OpenAI key (`nexus auto --unset`, `nexus configure --unset`, or `nexus logout`) also removes its copies from OpenCode model rows whose endpoint you edited. If OpenCode's settings can't be updated, the key is still removed from Nexus, and running the same command again finishes the cleanup.
* Help: `nexus <command> <subcommand> --help`, such as `nexus codex status --help`, shows that command's help instead of another command's.

**0.12.9**

December 15, 2026

**New**

* **`nexus claude usage` snapshots split the total by who bills it.** `--last-n`, `--plain`, and `--verbose` show Fireworks-billed, billed by your provider (BYOK, Bedrock), and combined totals, so you can compare the Fireworks share with your Fireworks dashboard. `--json` reports the split as `billingTotals`. The live meter still shows the combined total only.
* **`nexus claude usage --nexus-only` keeps only sessions that Nexus's status line recorded** in the last 90 days. A session resumed after its record expires is recorded again. Sessions run with your own status line have no record and are left out. `--json` reports which sessions the report covers in `scope`. Export `NEXUS_SESSION_RECORDS=0` before you start Claude Code to stop new records. Earlier records stay until you delete `~/.nexus/statusline-refresh/sessions`.
* **Bedrock and Foundry copies of a model are priced at that model's list rate** instead of showing `n/a`. This covers Claude Code usage, its status line and live meter, and Codex usage. The status line and meter list each copy separately from the direct model.
* **Switching Nexus off in Codex and ChatGPT keeps your own changes:** project trust decisions, providers you added, and unrelated config edits. A model you picked while Nexus was on is not kept. Both commands follow `CODEX_HOME` unless you pass `--home` or `--config-path`.

**Improved**

* Claude Code: `nexus claude on` shows how to pin the Sonnet and subagent slots when they are left on Claude's defaults: `nexus claude --sonnet auto --subagent auto`. Pin them if your account has no Sonnet credential.
* Codex: Nexus recognizes Codex from its standalone installer again, so it can keep your Fireworks key in Nexus's key store. Switching back to OpenAI restores your earlier model and catalog when it can, and reconnecting offline can reuse a saved catalog.
* Codex security: removing a saved key cleans it from every Nexus-managed Codex config, including inactive profiles. Personal providers are left alone, and Nexus names any file you need to clean up by hand.
* Pi: Nexus detects Pi from its managed installer, so `nexus pi on` works there, including before Pi's first run and when `pi` is only in `~/.pi/agent/bin` and that folder is not on `PATH`. If Nexus still can't check Pi, it says to run the command from a terminal where `pi` works instead of suggesting a second install. When Nexus disconnects Pi because of unsafe project trust settings, it keeps later edits to Pi's settings where it can, and keeps any key it cannot safely restore in its recovery backups.
* Models: ultra-fast routers for coding models no longer go missing from `nexus model list` and harness pickers.
* Update: when the `nexus` your shell runs is an older copy that `nexus update` does not replace (an old launcher or npm link earlier on `PATH`), Nexus names that copy, and the command that removes it when its path needs no quoting, instead of offering the same update again.
* Pricing: `nexus model list` shows prices for DeepSeek V4.1 Flash 1214 (US), and downloaded pricing labels no longer print terminal control sequences.

**0.12.8**

December 12, 2026

**New**

* **Factory Droid connects to Fireworks** with `nexus factory` (or `nexus droid`), starting on Nexus Auto. It covers the `droid` CLI and the Factory desktop app. Choose models in Droid with `/model`. On supported installs, Droid reads your key from Nexus's key store.
* **VS Code Copilot shows an Effort Level picker** for Fireworks models, starting on high. Nexus updates your VS Code setup when it updates. If VS Code was open, quit it and run the command the update showed (`nexus vscode`, with `--vscode-path` for a profile elsewhere).
* **Pro and Teams plans that allow model choice** see the Fireworks coding models and Auto routers instead of Nexus Auto only.
* **Claude Code on Windows can keep your Fireworks API key out of `settings.json`.** Opt in with `NEXUS_CLAUDE_KEY_HELPER=1`, as on macOS and Linux. See [Keep the API key out of Claude Code settings](https://docs.fireworks.ai/nexus/harnesses/claude-code.md#keep-the-api-key-out-of-claude-code-settings).

**Improved**

* Claude Desktop: `nexus login` updates Claude Desktop's token across key renewals, even after Claude Desktop rewrites its settings file. Quit and reopen Claude Desktop to pick up the updated token.
* DeepSeek Harness: Nexus stores its provider settings and key in a dedicated `~/.dsh/nexus/profiles/nexus/` profile, so other profiles don't inherit them. Open it with `nexus deepseek launch` (pass `--config-path` if you used one). If you set up DeepSeek with an unrecorded `--data-dir`, run `nexus deepseek on` with that `--data-dir` to migrate. If a backup is missing, remove stale keys from the old shared settings and rotate them.
* Pi: Nexus requires Pi's per-project trust protection before it keeps or saves your Fireworks key. Existing Pi connections that fail the check are disconnected on update or key refresh. Update Pi, enable project trust, and run `nexus pi on` to reconnect.
* OpenCode: rating uses a single `/rate` command, matching Claude Code and Pi. `/rate-good` and `/rate-bad` are removed.
* Codex: the picker reads bundled models from a trusted install without signing in, and falls back to the cached or default list if discovery fails.
* `nexus uninstall` restores recorded custom configs for Factory Droid and Hermes, and names other recorded custom configs still routed through Fireworks.
* Security and reliability: `~/.nexus` and OpenCode backup restores are hardened against symlink attacks, and restoring Claude Code, Codex, and OpenCode configs preserves their saved POSIX permissions.

**0.12.7**

December 6, 2026

**New**

* **Claude Code on macOS and Linux can keep your Fireworks API key out of `settings.json`.** Opt in with `NEXUS_CLAUDE_KEY_HELPER=1`. See [Keep the API key out of Claude Code settings](https://docs.fireworks.ai/nexus/harnesses/claude-code.md#keep-the-api-key-out-of-claude-code-settings).

**Improved**

* Codex: the experimental rating hook is opt-in, so it no longer triggers approval prompts by default.

**0.12.6**

December 5, 2026

This release includes code cleanup and small reliability fixes.

**0.12.5**

December 3, 2026

**Improved**

* VS Code Copilot: Fireworks models get their earlier reasoning back on every turn, which stops reasoning models from looping or repeating tool calls. Nexus updates your VS Code setup when it updates. If VS Code was open, quit it and run the command the update showed (`nexus vscode`, with `--vscode-path` for a profile elsewhere).
* Codex on Windows: Nexus reads the ChatGPT app's model list, so the picker can show every GPT version your account can use, not just the newest of each family.
* Windows: `on` commands no longer show a false key self-check warning on Git Bash installs, and Nexus ignores relative folders in `PATH` when it looks for harness programs.
* Sign-in: Nexus ignores a browser callback that arrives after `nexus login` stops waiting.

**0.12.4**

December 2, 2026

**New**

* **The Grok Build app, Cursor's new name, connects** with `nexus cursor` or `nexus grok`. On macOS, Nexus asks you to quit Grok Build before changing its settings, as it does for Cursor.
* **Pi's footer shows which model Nexus Auto picked.** Restart Pi after updating.

**Improved**

* OpenCode: Nexus uses its own `nexus-fireworks` provider, so a Fireworks login you saved in OpenCode can't replace your Nexus key. Restart OpenCode. If OpenCode still uses the old provider or is missing models, re-run `nexus opencode on` (with `--config-path` for a config elsewhere).
* Pricing: usage covers Kimi K3.1 Pro and its Ultra-fast router, and published serverless models you run directly that aren't in the coding model list. Past sessions can still show the last known rate for models that leave serverless.

**0.12.3**

November 28, 2026

This release includes code cleanup and small reliability fixes. The Claude Code status line's background price refresh always uses `api.fireworks.ai`, so a project's Claude Code settings can't send your Fireworks key to another server.

**0.12.2**

November 26, 2026

This release includes reliability fixes. If you're upgrading from 0.11.0 or earlier, see the 0.12.0 and 0.12.1 notes below for the changes across 0.12. For current commands, see the [CLI Reference](https://docs.fireworks.ai/nexus/cli-reference.md).

**0.12.1**

November 25, 2026

**Improved**

* `nexus login --force` also updates known harness configs at custom paths. If Nexus can't verify that a config uses the new key, it keeps the old key and tells you how to reconnect.
* `nexus codex usage` now includes estimated costs for Nexus Auto calls that ran longer than a minute.
* Claude Desktop rejects outdated local tokens, and stalled uploads time out.

**0.12.0**

November 22, 2026

**New**

* **[Hermes Agent](https://docs.fireworks.ai/nexus/harnesses/hermes.md) connects to Fireworks** with `nexus hermes`, starting on Nexus Auto.
* **`nexus codex usage` shows session tokens and estimated cost**, with a live meter and Nexus Auto costs attributed to the serving model.
* **Sign-in asks which account you use** and remembers company SSO. Use `nexus login --paste-code` over SSH if you can't forward the sign-in port.
* **Keys from Nexus account browser sign-in expire after 7 days by default.** `nexus login` and `nexus status` show expiry, and the Claude Code status line warns on the last day.
* **Claude Code's status line shows generated tokens per second (TPS)** for the latest call.
* **US-residency accounts connect through `us.api.fireworks.ai`**, with available US-only routers and US rates in model pickers.

**Improved**

* Claude Code [auto mode safety checks](https://docs.fireworks.ai/nexus/harnesses/claude-code.md#auto-mode-safety-checks) run on Fireworks. Eligible sessions no longer show the "this session isn't eligible" notice. `/status` shows **Auto mode server: Enabled**.
* Windows CLI: uninstall, Codex and Claude Code setup, and Claude Code's status line work more reliably. The CLI detects VS Code Insiders, Cursor IDE, OpenCode Desktop, and the GitHub Copilot app in their Windows install locations.
* Codex reads the ChatGPT model list. Nexus CLI disables image generation by default but preserves any image-generation setting you've explicitly configured.
* Claude Desktop uses a token for this computer instead of holding your Fireworks key. `nexus claude-desktop restart` reconnects it without changing its profile.
* `nexus status` flags models your account can't use. Switching accounts offline no longer shows the previous account's catalog.
* For Fireworks Platform and SSO accounts, `nexus login --force` replaces this machine's previous key. Nexus deletes the old key only after verifying the new one and refreshing connected harnesses.
* Updates validate downloads, show progress, and restore the previous install if an update fails.
* Nexus stops rather than saving a key in plaintext if it can't decrypt the key file. Logout reports keychain copies it couldn't remove and tells you where to revoke a key left active.

**0.11.0**

November 11, 2026

**New**

* **`nexus login` opens the Nexus sign-in page**, with Google, GitHub, LinkedIn, or email.
* **New installs download over HTTPS**, without git or a GitHub account.
* **Model pickers label `auto` as Nexus Auto.** Codex adds `xhigh` and `max` effort for it.
* **Bare `nexus` lists models in its menu.**

**Improved**

* Model pickers and `nexus model list` show only models your account can use. Sign-in refreshes the catalog after an account switch.
* Slow model lookups fall back to the cached catalog, and `nexus model list` explains when it uses a cached copy.
* Connecting a harness validates your saved key and tells you to sign in again if Fireworks rejects it.
* Claude Desktop is labeled Limited. `nexus login` and `nexus update` refresh the key it uses. Connector sync reports which connectors were copied into Claude Desktop's Fireworks setup.
* OpenCode sends your selected reasoning effort. Codex no longer gets duplicate config keys.
* Uninstall keeps your backup if disconnecting a harness fails, and logout lists harnesses that still hold a key copy.

**Deprecated and removed**

* Removed `--api-key` from Fireworks harness connection commands. Sign in with `nexus login` first.
* Nexus CLI no longer reads `FIREWORKS_API_KEY` from your shell for sign-in or harness connections.

**0.10.1**

October 22, 2026

**New**

* **Bring your own Anthropic and OpenAI keys to Nexus Auto** with `nexus auto`.
* **`nexus auto` shows every key**, both your saved keys and your account's Provider Keys.
* **`nexus status` lists installed harnesses** as well as connected ones.
* **`nexus update` updates Nexus CLI.**

**Improved**

* Connecting a harness that isn't installed stops and writes nothing.
* Claude Code: the Artifact tool, `/model` picker, and status line work better.
* Nexus CLI prompts for keychain access less often.
* Sign-in no longer tells account members that they aren't members.
* `nexus logout` also clears the Anthropic and OpenAI keys saved on this machine.
* `nexus update` no longer modifies a `~/.nexus` directory that Nexus CLI didn't create.
* The installer now requires Node.js 22 or later.

**Deprecated and removed**

* Removed `nexus claude live`.
* Removed the Anthropic and OpenAI key flags from harness commands.
* Deprecated `nexus harnesses` in favor of `nexus status`.
* Deprecated the Anthropic and OpenAI key flags on `nexus configure`.

- Bring your own keys: run `nexus auto --anthropic-api-key` or `nexus auto --openai-api-key`. Each prompts for the key, so it stays out of your shell history. Then run your harness command again. See [Nexus Auto](https://docs.fireworks.ai/nexus/auto.md#nexus-cli).
- `nexus auto` shows the keys saved on this machine next to the [Provider Keys](https://docs.fireworks.ai/nexus/provider-keys.md) on your Fireworks account. Provider Keys work in every harness, and a key saved on your machine wins for its provider.
- `nexus upgrade` still works.
- Uninstalled harness: connect stops with an explanation. Pass `--skip-install-check` if the tool lives somewhere Nexus CLI doesn't look.
- Claude Code: the Artifact tool shows up, a Claude Code older than 2.1.242 gets a warning instead of an empty `/model` picker, and the status line names the model that served the latest turn. Run `nexus claude` again to refresh the picker.
- Keychain: Nexus CLI reads your keychain only when a command needs your key.
- Safer updates: if `~/.nexus` wasn't created by Nexus CLI, `nexus update` stops before changing anything.
- `nexus claude live` replacement: the Claude Code status line shows the model and spend on every turn, and `nexus claude usage` gives the full breakdown.
- Removed `--anthropic-api-key` and `--openai-api-key` from harness commands such as `nexus opencode`. Save keys with `nexus auto` instead.
- Deprecated `--anthropic-api-key`, `--openai-api-key`, and `--unset` on `nexus configure`. Use the same flags on `nexus auto`.

**0.10.0**

October 20, 2026

**New**

* **FireConnect is now Nexus CLI.** The command is `nexus`, and your harnesses, key, and settings carry over.
* **FireRouter is now Nexus Auto**, with the model ID `auto` in every harness.
* **Keep Nexus Auto on Fireworks models** with `nexus auto --providers fireworks`.
* **[Claude Desktop](https://docs.fireworks.ai/nexus/harnesses/claude-desktop.md) runs on Linux** as well as macOS.

**Deprecated and removed**

* Removed FireRouter models and the `auto-instant` mix.
* Deprecated `FIRECONNECT_*` environment variables.
* Deprecated `--routing-preference`.

- Rename: your data moves from `~/.fireconnect` to `~/.nexus`. The old path stays as a link. Try `nexus status`.
- The update moves every harness on a FireRouter route to `auto`.
- `nexus auto --providers fireworks` is global, and `nexus auto --reset` restores the default. See [Nexus Auto](https://docs.fireworks.ai/nexus/auto.md#which-models-auto-can-use).
- Removed models: `firerouter`, `firerouter/...`, and `auto-instant`. Picking one fails and points you to `auto`.
- `FIRECONNECT_*` variables still work. Rename them to `NEXUS_*` in your scripts and shell profile.
- `--routing-preference` has no effect. Set [effort](https://docs.fireworks.ai/nexus/orchestration-preferences.md) in your harness instead.

**0.9.9**

October 12, 2026

**New**

* **[Codex](https://docs.fireworks.ai/nexus/harnesses/codex.md) starts on FireRouter (now Nexus Auto)**, and OpenAI turns use your own sign-in.
* **MCP servers and ChatGPT app connectors work in Codex.**
* **Rotating your Fireworks key no longer breaks connected harnesses.**
* **OpenCode v2 lists your Fireworks models.**

**Fixed**

* OpenCode's `/models` no longer lists models twice.
* Claude Desktop works behind TLS-inspecting corporate proxies.
* Node.js from fnm no longer goes missing in new shells.
* When the model catalog can't load, you see the gateway's actual error.

**Deprecated and removed**

* Removed `--anthropic-api-key` from `nexus claude`.

- Codex OpenAI sign-in: run `codex login` with ChatGPT or an OpenAI key. Easy turns stay on open models, and the OpenAI models your sign-in offers sit above the Fireworks catalog in `/model`.
- Codex MCP servers and ChatGPT app connectors: their tools now reach the model.
- Key rotation: `nexus login` saves the new key into every connected harness, VS Code included, even when you're already signed in.
- OpenCode v2: when `opencode.json` uses the v2 `providers` map, Nexus CLI writes Fireworks there too.
- OpenCode duplicate models: for example `glm-latest`.
- Claude Desktop proxy fix covers proxies such as Zscaler. Run `nexus claude-desktop on` again to pick it up.
- fnm fix: the CLI could stop finding Node in new shells. Re-run the installer once to fix it.
- Anthropic turns in Claude Code use Claude Code's own sign-in.

**0.9.8**

October 4, 2026

**New**

* **Claude Desktop runs on Fireworks** with `nexus claude-desktop on`.
* **Pin Claude Code tiers** to open models, such as for subagents.
* **FireRouter (now Nexus Auto) can use OpenAI models** with your own OpenAI key.
* **New Anthropic and OpenAI models show real prices.**
* **`nexus models`** is a shortcut for `nexus model list`.

**Fixed**

* `nexus claude --model <id>` now makes the model your default.
* Codex auto-review runs on the model you picked.
* `--model` on a first Codex connection keeps the full catalog.
* DeepSeek Harness 0.1.7 and later skip the DeepSeek key prompt.

If you use Codex auto-review or DeepSeek Harness, run `nexus codex` or `nexus deepseek` once after updating.

* Claude Desktop (macOS): sends Chat, Cowork, and Code through Fireworks, starting on `auto`. `off` puts your previous setup back exactly as it was.
* Tier pinning keeps Claude as your main model and hands subagents to an open model: `nexus claude --sonnet deepseek-flash-latest --subagent deepseek-flash-latest`. Pass `native` to release a slot.
* FireRouter with OpenAI: Cursor IDE, the Copilot harnesses, and DeepSeek Harness can pick it too.
* Prices appear as soon as models.dev lists them. Prices come from a cached snapshot, so session estimates still work offline.
* `nexus claude --model <id>` also adds the model to `/model`.
* Codex auto-review previously denied every approval.
* DeepSeek Harness 0.1.7 and later go straight to Fireworks.

**0.9.7**

September 21, 2026

**New**

* **GitHub Copilot works with Fireworks.** `nexus copilot-app` connects the desktop app, and `nexus copilot-cli` connects the CLI.
* **Claude Code keeps its own tier models.**
* **Every other harness starts on `auto`.**
* **Claude Code gets native [web search](https://docs.fireworks.ai/nexus/auto.md#web-search) and fetch.**
* **Codex web search works again.**

**Improved**

* The built-in Explore agent follows your session model again.
* Connecting again refreshes the picker.
* Codex compacts long sessions so they can continue.
* GLM 5.3 models unlock the max reasoning effort.

**Removed**

* The `fireworks-websearch` MCP server.

- Copilot: your own models stay, and `off` removes only what Nexus CLI added.
- Claude Code tiers: the Fireworks catalog joins the `/model` picker instead of replacing slots.
- Claude Code web search and fetch are served by Fireworks.
- Explore agent previously always used Opus.
- Refreshing the picker: retired models go, new ones arrive, and pricing updates.
- Codex compacts at 80% of the context window.
- The update removes `fireworks-websearch` and leaves your own MCP servers alone.

**0.9.6**

September 3, 2026

**Fixed**

* Codex 0.153 works with Fireworks again.
* The status line and session meter name each model once, instead of listing it twice.
* Claude Fable 5.1 pricing is in estimates and `nexus model list`.
* A routed subagent slot keeps its `[1m]` tag.
* `nexus model list` lines up prices across models.
* `nexus claude demo` turns off your own MCP servers so they can't skew the race.

**0.9.5**

August 31, 2026

**New**

* **Session cost in Claude Code.** A [status line](https://docs.fireworks.ai/nexus/metrics.md) shows which models ran and what they cost.
* **Support for the [ChatGPT desktop app](https://docs.fireworks.ai/nexus/harnesses/chatgpt.md).**
* **Pick a model for each Claude Code slot** in the setup wizard.
* **Faster `nexus model list`.**

**Improved**

* MCP tool search works through the Fireworks gateway again.
* `nexus claude demo` and the status line use the same prices.
* The update repairs missing dependencies.
* Better key storage on Linux over SSH or WSL.
* `nexus claude status` shows every slot.
* GLM 5.3 and GLM 5.3 Flash are in the catalog.

- Status line: costs at Fireworks rates plus your cache savings. If you already have a status line, Nexus CLI leaves it alone.
- ChatGPT: `nexus chatgpt` and `nexus codex` share one config, so one command connects both.
- `nexus model list`: results are cached for an hour, work offline, and show when they were last updated. `--refresh` pulls the latest.
- Demo and status line numbers now match.
- Repairing dependencies lets a partial install recover.
- Linux over SSH or WSL: keys go to an encrypted file, with timeouts on keyring and network calls.
- `nexus claude status` includes defaults you never set.

**0.9.4**

August 20, 2026

**Improved**

* `nexus claude demo` estimates cost more accurately.
* Connecting and disconnecting Cursor IDE is more reliable.
* `nexus uninstall` restores one harness at a time and waits for open IDEs to quit.

**0.9.3**

August 18, 2026

**New**

* **Claude Code can use Anthropic and Fireworks models side by side.**
* **`nexus claude demo`** races two live Claude Code sessions side by side.
* **[DeepSeek Harness](https://docs.fireworks.ai/nexus/harnesses/deepseek.md) replaces Deep Agents.** Connect it with `nexus deepseek`.

**Fixed**

* `nexus status` no longer reports "All off" while models are connected.
* OpenCode shows the cost of each model.

**Deprecated**

* `nexus demo`, replaced by `nexus claude demo`.

**0.9.2**

August 9, 2026

**New**

* **VS Code uses the Chat Completions API** for better compatibility.
* **Cursor IDE's picker hides the built-in models** while connected.
* **A live session cost meter for Claude Code**, now opened with `nexus claude usage`.

**Fixed**

* Kimi K3 lists its 1M-token context window.
* On Linux, quit detection ignores VS Code's Electron helper processes.

**0.9.1**

August 1, 2026

**New**

* **Claude Code stays connected** when you reinstall or update.
* **Update in place.** When a newer version is available, interactive terminals offer to update.
* **Claude Code model choices persist** across sessions, with a guided setup.

**Improved**

* More reliable setup for Cursor IDE, OpenCode, and VS Code.
* Clearer Claude Code model defaults and catalog labels.

- Update prompt: answer No to snooze for a day.
- Catalog labels include Kimi K3 naming and pricing.

**0.9.0**

July 26, 2026

**New**

* **`nexus model list`** shows the coding model catalog in one place.
* **FireRouter (now Nexus Auto) works like any other model** through `--model`.
* **Claude Code usage reports** show session tokens and estimated Fireworks cost.

**Improved**

* Sign-in supports enterprise SSO and stores your key securely.
* Your own settings, headers, and model selections are kept when you connect and disconnect.
* More reliable Windows installs and error messages.

- `nexus model list` covers standard and fast options across model families.
