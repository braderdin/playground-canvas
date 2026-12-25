# Reference: docs_fireworks_ai_nexus_quickstart
> Source: https://docs.fireworks.ai/nexus/quickstart.md | Category: Agent_Frameworks_AI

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

# Quickstart

> Connect Nexus to Claude Code, ChatGPT, or another AI tool you already use, in a few minutes.

## Create a Nexus account

Sign up at [nexus.fireworks.ai](https://nexus.fireworks.ai) and choose a [plan](https://docs.fireworks.ai/nexus/plans.md): Pro, Max, Ultra, Team, or Enterprise. Nexus accounts are separate from Fireworks platform accounts.

## Set up with Nexus Desktop or Nexus CLI

> [tab] Nexus Desktop
>
> [Download and set up Nexus Desktop](https://docs.fireworks.ai/nexus/desktop.md) on macOS or Windows. After you sign in, open **Connect**, turn on your tool, and restart it.

> [tab] Nexus CLI
>
> ```bash wrap theme={null}
> curl -fsSL https://nexus.fireworks.ai/install.sh | bash
> ```
>
> You need Node.js 22 or later and `bash`. You don't need git or a GitHub account. On Windows, run the installer from Git Bash. PowerShell breaks the script's line endings.
>
> ```bash wrap theme={null}
> nexus login
> ```
>
> Choose your Nexus or Fireworks Platform account, then sign in with your browser.
>
> Then choose your tool under [Featured connections](#featured-connections) and follow its setup steps.

### Supported systems

| | macOS | Linux | Windows |
| - | - | - | - |
| **Nexus Desktop** | Yes | Use Nexus CLI | Yes (x64). Claude Desktop isn't supported |
| **Nexus CLI** | Yes | Yes. Claude Desktop is coming soon | Limited. Install and run it from Git Bash. Claude Desktop isn't supported |

## Featured connections

> [card] [Claude Code CLI](https://docs.fireworks.ai/nexus/harnesses/claude-code.md)
>
> Nexus Auto sends each turn to an open model or an Anthropic model. Anthropic turns use your Claude login.

> [card] [ChatGPT](https://docs.fireworks.ai/nexus/harnesses/chatgpt.md)
>
> Nexus Auto appears next to your ChatGPT models. The same connection sets up the Codex CLI.

### Code

> [card] [Claude Code CLI](https://docs.fireworks.ai/nexus/harnesses/claude-code.md)

> [card] [Claude Agent SDK](https://docs.fireworks.ai/nexus/harnesses/claude-code.md#claude-agent-sdk)

> [card] [Codex CLI](https://docs.fireworks.ai/nexus/harnesses/codex.md)

> [card] [OpenCode](https://docs.fireworks.ai/nexus/harnesses/opencode.md)

> [card] [Pi](https://docs.fireworks.ai/nexus/harnesses/pi.md)

> [card] [Hermes Agent](https://docs.fireworks.ai/nexus/harnesses/hermes.md)

> [card] [DeepSeek Harness](https://docs.fireworks.ai/nexus/harnesses/deepseek.md)

> [card] [Cursor IDE](https://docs.fireworks.ai/nexus/harnesses/cursor.md)

> [card] [VS Code](https://docs.fireworks.ai/nexus/harnesses/vscode.md)

> [card] [Copilot App](https://docs.fireworks.ai/nexus/harnesses/copilot-app.md)

> [card] [Copilot CLI](https://docs.fireworks.ai/nexus/harnesses/copilot-cli.md)

### Cowork

> [card] [ChatGPT](https://docs.fireworks.ai/nexus/harnesses/chatgpt.md)

> [card] [Claude Desktop (Limited)](https://docs.fireworks.ai/nexus/harnesses/claude-desktop.md)
>
> Opens a separate workspace without your claude.ai chats, connectors, or skills.
