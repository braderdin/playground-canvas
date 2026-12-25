# Reference: docs_fireworks_ai_nexus_harnesses
> Source: https://docs.fireworks.ai/nexus/harnesses.md | Category: Agent_Frameworks_AI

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

# Coding Harnesses

> Connect Claude Code, Claude Agent SDK, Claude Desktop, Codex CLI, ChatGPT, OpenCode, Pi, Hermes Agent, Cursor IDE, VS Code, Copilot, or DeepSeek Harness to Fireworks.

For manual configuration of supported harnesses, see [manual setup](https://docs.fireworks.ai/nexus/manual-setup.md).

Nexus CLI sets each harness's main model to `auto`, and a [Provider Key](https://docs.fireworks.ai/nexus/provider-keys.md) on your account works in every harness.

## Code

> [card] [Claude Code](https://docs.fireworks.ai/nexus/harnesses/claude-code.md)
>
> Messages API

> [card] [Claude Agent SDK](https://docs.fireworks.ai/nexus/harnesses/claude-code.md#claude-agent-sdk)
>
> Messages API

> [card] [Codex](https://docs.fireworks.ai/nexus/harnesses/codex.md)
>
> Responses API

> [card] [OpenCode](https://docs.fireworks.ai/nexus/harnesses/opencode.md)
>
> Chat Completions

> [card] [Pi](https://docs.fireworks.ai/nexus/harnesses/pi.md)
>
> Chat Completions

> [card] [DeepSeek Harness](https://docs.fireworks.ai/nexus/harnesses/deepseek.md)
>
> Chat Completions

> [card] [Hermes Agent](https://docs.fireworks.ai/nexus/harnesses/hermes.md)
>
> Chat Completions

> [card] [Cursor IDE](https://docs.fireworks.ai/nexus/harnesses/cursor.md)
>
> Chat Completions

> [card] [VS Code](https://docs.fireworks.ai/nexus/harnesses/vscode.md)
>
> Chat Completions

> [card] [Copilot App](https://docs.fireworks.ai/nexus/harnesses/copilot-app.md)
>
> Chat Completions

> [card] [Copilot CLI](https://docs.fireworks.ai/nexus/harnesses/copilot-cli.md)
>
> Chat Completions

## Cowork

> [card] [ChatGPT desktop app](https://docs.fireworks.ai/nexus/harnesses/chatgpt.md)
>
> Responses API

> [card] [Claude Desktop](https://docs.fireworks.ai/nexus/harnesses/claude-desktop.md)
>
> Limited support on macOS. Linux is coming soon

## What works where

| Harness | API | Nexus Auto | How Anthropic and OpenAI keys arrive | MCP | Manual setup |
| - | - | - | - | - | - |
| **Code** | | | | | |
| [Claude Code](https://docs.fireworks.ai/nexus/harnesses/claude-code.md) | Messages | Supports `auto` | Your Claude login or `ANTHROPIC_API_KEY` for Anthropic models. OpenAI models use a key saved with `nexus auto` or an OpenAI Provider Key | Servers stay in `~/.claude.json`. Nexus CLI sets `ENABLE_TOOL_SEARCH` | Yes |
| [Claude Agent SDK](https://docs.fireworks.ai/nexus/harnesses/claude-code.md#claude-agent-sdk) | Messages | Supported when the SDK reads the user settings written by Nexus CLI | Same as Claude Code | Not touched. Follows the setting sources your application loads | Through Claude Code settings |
| [Codex](https://docs.fireworks.ai/nexus/harnesses/codex.md) | Responses | Supports `auto` | Codex sign-in for OpenAI models. Anthropic models use a key saved with `nexus auto` or an Anthropic Provider Key | Servers stay in `[mcp_servers]`. Tools load through Codex's tool search | Yes |
| [OpenCode](https://docs.fireworks.ai/nexus/harnesses/opencode.md) | Chat Completions | Supports `auto`. Closed models need a key saved with `nexus auto`, Provider Keys, or manual setup | A key saved with `nexus auto`, or headers in manual setup | Servers stay in the `mcp` block of `opencode.json` | Yes |
| [Pi](https://docs.fireworks.ai/nexus/harnesses/pi.md) | Chat Completions | Supports `auto`. Closed models need a key saved with `nexus auto`, Provider Keys, or manual setup | A key saved with `nexus auto`, or headers in manual setup | Not touched | Yes |
| [Hermes Agent](https://docs.fireworks.ai/nexus/harnesses/hermes.md) | Chat Completions | Supports `auto`. Closed models need a key saved with `nexus auto` or Provider Keys | A key saved with `nexus auto`, or a Provider Key | Not touched | Yes |
| [DeepSeek Harness](https://docs.fireworks.ai/nexus/harnesses/deepseek.md) | Chat Completions | Supports `auto`. Closed models need a key saved with `nexus auto`, Provider Keys, or manual setup | A key saved with `nexus auto`, or headers in manual setup | Not touched | Yes |
| [Cursor IDE](https://docs.fireworks.ai/nexus/harnesses/cursor.md) | Chat Completions | Supports [Nexus Auto](https://docs.fireworks.ai/nexus/open-models.md#cursor-ide) | Provider Keys only | Not touched | Yes |
| [VS Code](https://docs.fireworks.ai/nexus/harnesses/vscode.md) | Chat Completions | Supports `auto`. Closed models need a key saved with `nexus auto`, Provider Keys, or manual setup | A key saved with `nexus auto`, or headers in manual setup | Not touched | Yes |
| [Copilot App](https://docs.fireworks.ai/nexus/harnesses/copilot-app.md) | Chat Completions | Supports `auto`. Closed models need Provider Keys | Provider Keys only | Not touched | Yes |
| [Copilot CLI](https://docs.fireworks.ai/nexus/harnesses/copilot-cli.md) | Chat Completions | Supports `auto`. Closed models need a key saved with `nexus auto`, Provider Keys, or manual setup | A key saved with `nexus auto`, or headers in manual setup | Not touched | Yes |
| **Cowork** | | | | | |
| [ChatGPT desktop app](https://docs.fireworks.ai/nexus/harnesses/chatgpt.md) | Responses | Supports `auto` | Same as Codex | Same as Codex | Yes |
| [Claude Desktop](https://docs.fireworks.ai/nexus/harnesses/claude-desktop.md) (Limited) | Messages | Supports `auto`. Closed models need a key saved with `nexus auto` or Provider Keys | A key saved with `nexus auto`, added to `auto` turns by the local proxy | `on` imports your connectors. It includes your claude.ai organization's when the Claude Code CLI is installed and signed in. `nexus claude-desktop mcp sync` imports ones you add later | No |
