# Reference: trigger_dev_docs_mcp_introduction
> Source: https://trigger.dev/docs/mcp-introduction.md | Category: Modern_Web_JS_Runners

---
title: "MCP servers"
description: "Connect AI assistants to Trigger.dev: the CLI MCP server for local development and deployment, the remote MCP server for monitoring, troubleshooting and managing your projects."
url: "https://trigger.dev/docs/mcp-introduction"
last_updated: 2026-12-09
section: "Documentation"
group: "AI coding assistants"
related:
  - title: "Custom OIDC integrations"
    url: "https://trigger.dev/docs/oidc/custom"
    rel: previous
  - title: "MCP tools"
    url: "https://trigger.dev/docs/mcp-tools"
    rel: next
  - title: "Remote MCP server"
    url: "https://trigger.dev/docs/mcp-remote"
    rel: sibling
  - title: "Remote MCP server tools"
    url: "https://trigger.dev/docs/mcp-remote-tools"
    rel: sibling
  - title: "Skills"
    url: "https://trigger.dev/docs/skills"
    rel: sibling
  - title: "Agent rules"
    url: "https://trigger.dev/docs/mcp-agent-rules"
    rel: sibling
---

# MCP servers

> Connect AI assistants to Trigger.dev: the CLI MCP server for local development and deployment, the remote MCP server for monitoring, troubleshooting and managing your projects.

**Trigger.dev has two MCP (Model Context Protocol) servers that give AI assistants tools to work with your projects.**

- **The CLI MCP server** runs on your machine through the Trigger.dev CLI. It is built for local development, testing and deployment: it can set up a project, run the dev server, trigger tasks and deploy.
- **The [remote MCP server](https://trigger.dev/docs/mcp-remote.md)** runs on Trigger.dev. It gives an assistant access to most of the dashboard, for monitoring, troubleshooting, analytics and managing resources, with confirmations your organization controls.

You can connect both. Tools they share have the same names.

## Choose a server

|                | CLI server                                                                                                                            | Remote server                                                                                                                                                                                       |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Built for      | Local development, testing and deployment                                                                                             | Monitoring, troubleshooting, analytics and managing resources                                                                                                                                       |
| Runs           | On your machine: `npx trigger.dev@latest mcp`                                                                                         | On Trigger.dev: `https://mcp.trigger.dev/mcp` over Streamable HTTP                                                                                                                                  |
| Signs in with  | Your CLI login, or a personal access token in `TRIGGER_ACCESS_TOKEN`                                                                  | OAuth, or a personal access token                                                                                                                                                                   |
| Tools          | The [shared tools](https://trigger.dev/docs/mcp-tools.md), plus `deploy`, the dev server tools, CLI profiles and `initialize_project` | The [shared tools](https://trigger.dev/docs/mcp-tools.md), plus [remote-only tools](https://trigger.dev/docs/mcp-remote-tools.md) for logs, errors, queues, schedules, deployments, alerts and more |
| Changes        | Run when the assistant calls them. `--readonly` hides the write tools                                                                 | Most ask for confirmation by default; owners and admins choose which can [run without asking](https://trigger.dev/docs/mcp-remote.md#which-tools-ask)                                               |
| Access control | Your role in the organization                                                                                                         | Your role, the connection's OAuth scopes, and the organization's [Access page](https://trigger.dev/docs/mcp-remote.md#organization-access-settings)                                                 |

To set up the remote server, see [Remote MCP server](https://trigger.dev/docs/mcp-remote.md). The rest of this page covers the CLI server.

## CLI MCP server

The CLI MCP server gives an assistant tools to:

- Search Trigger.dev documentation
- Initialize new Trigger.dev projects
- List and manage your projects and organizations
- Get task information and trigger task runs
- Deploy projects to different environments
- Monitor run details and list runs with filtering options
- Query your data with TRQL and run built-in dashboard metrics

### Installation

The quickest way to get set up is the interactive installer:

```bash
npx trigger.dev@latest install-mcp
```

It will detect your installed clients and configure them automatically. You can also copy-paste the config for your client below.

### Client Configuration

Each client has a slightly different config format. Copy the snippet for your client into the appropriate file.

**Claude Code**

Install using the command line:

```bash
npx trigger.dev@latest install-mcp --client claude-code
```

Or add this configuration to `~/.claude.json` (user) or `.mcp.json` (project):

```json
{
  "mcpServers": {
    "trigger": {
      "command": "npx",
      "args": ["trigger.dev@latest", "mcp"]
    }
  }
}
```

[View Claude Code MCP docs ↗](https://code.claude.com/docs/en/mcp)

**Codex CLI**

Install using the command line:

```bash
npx trigger.dev@latest install-mcp --client openai-codex
```

Or add this configuration to `~/.codex/config.toml`:

```toml
[mcp_servers.trigger]
command = "npx"
args = ["trigger.dev@latest", "mcp"]
startup_timeout_sec = 30
```

> [!NOTE]
> The `startup_timeout_sec = 30` is recommended. Codex defaults to 10 seconds, which may not be enough for `npx` to download the package on first run.

**Grok Build (Cursor)**

Grok Build (formerly Cursor) still reads its config from the `.cursor` folder.

Install using the command line:

```bash
npx trigger.dev@latest install-mcp --client cursor
```

Or add this configuration to `~/.cursor/mcp.json` (user) or `.cursor/mcp.json` (project):

```json
{
  "mcpServers": {
    "trigger": {
      "command": "npx",
      "args": ["trigger.dev@latest", "mcp"]
    }
  }
}
```

[View Grok Build MCP docs ↗](https://cursor.com/docs/context/mcp)

**VS Code**

Install using the command line:

```bash
npx trigger.dev@latest install-mcp --client vscode
```

Or add this configuration to `.vscode/mcp.json` (project) or `~/Library/Application Support/Code/User/mcp.json` (user, macOS):

```json
{
  "servers": {
    "trigger": {
      "command": "npx",
      "args": ["trigger.dev@latest", "mcp"]
    }
  }
}
```

> [!NOTE]
> VS Code uses `servers` instead of `mcpServers`.

[View VS Code MCP docs ↗](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

**Gemini CLI**

Install using the command line:

```bash
npx trigger.dev@latest install-mcp --client gemini-cli
```

Or add this configuration to `~/.gemini/settings.json` (user) or `.gemini/settings.json` (project):

```json
{
  "mcpServers": {
    "trigger": {
      "command": "npx",
      "args": ["trigger.dev@latest", "mcp"]
    }
  }
}
```

**opencode**

Install using the command line:

```bash
npx trigger.dev@latest install-mcp --client opencode
```

Or add this configuration to `~/.config/opencode/opencode.json` (user) or `./opencode.json` (project):

```json
{
  "mcp": {
    "trigger": {
      "type": "local",
      "command": ["npx", "trigger.dev@latest", "mcp"],
      "enabled": true
    }
  }
}
```

[View opencode MCP docs ↗](https://opencode.ai/docs/mcp-servers/)

**Zed**

Install using the command line:

```bash
npx trigger.dev@latest install-mcp --client zed
```

Or add this configuration to `~/.config/zed/settings.json`:

```json
{
  "context_servers": {
    "trigger": {
      "source": "custom",
      "command": "npx",
      "args": ["trigger.dev@latest", "mcp"]
    }
  }
}
```

[View Zed context servers docs ↗](https://zed.dev/docs/ai/mcp)

**Amp**

Install using the command line:

```bash
npx trigger.dev@latest install-mcp --client amp
```

Or add this configuration to `~/.config/amp/settings.json`:

```json
{
  "amp.mcpServers": {
    "trigger": {
      "command": "npx",
      "args": ["trigger.dev@latest", "mcp"]
    }
  }
}
```

[View Amp MCP docs ↗](https://ampcode.com/manual#mcp)

**Cline**

Install using the command line:

```bash
npx trigger.dev@latest install-mcp --client cline
```

Or add this configuration to `~/Library/Application Support/Code/User/globalStorage/saoudrizwan.claude-dev/settings/cline_mcp_settings.json`:

```json
{
  "mcpServers": {
    "trigger": {
      "command": "npx",
      "args": ["trigger.dev@latest", "mcp"]
    }
  }
}
```

[View Cline MCP docs ↗](https://docs.cline.bot/mcp/configuring-mcp-servers)

**Devin Desktop**

Add this configuration to `~/.config/devin/mcp_config.json`, or to `.devin/mcp_config.json` in your project to share it with your team:

```json
{
  "mcpServers": {
    "trigger": {
      "command": "npx",
      "args": ["trigger.dev@latest", "mcp"]
    }
  }
}
```

[View Devin Desktop MCP docs ↗](https://docs.devin.ai/desktop/devin-local/customizations)

**Crush**

Install using the command line:

```bash
npx trigger.dev@latest install-mcp --client crush
```

Or add this configuration to `.crush.json` (project), `crush.json`, or `~/.config/crush/crush.json` (user). Files are loaded in priority order: `.crush.json` → `crush.json` → `$HOME/.config/crush/crush.json`.

```json
{
  "mcp": {
    "trigger": {
      "type": "stdio",
      "command": "npx",
      "args": ["trigger.dev@latest", "mcp"]
    }
  }
}
```

[View Charm MCP docs ↗](https://github.com/charmbracelet/crush)

**Ruler**

Install using the command line:

```bash
npx trigger.dev@latest install-mcp --client ruler
```

Or add this configuration to `.ruler/mcp.json`:

```json
{
  "mcpServers": {
    "trigger": {
      "type": "stdio",
      "command": "npx",
      "args": ["trigger.dev@latest", "mcp"]
    }
  }
}
```

After adding the config, restart your client. You should see a server named **trigger** connect automatically.

### Authentication

The `search_docs` tool works without authentication, and so do the local-only tools `list_profiles`, `dev_server_status` and `stop_dev_server`. All other tools require you to be logged in via the [Trigger.dev CLI](https://trigger.dev/docs/cli-login-commands.md). The first time you use an authenticated tool, your MCP client prompts you to log in.

A login stops working after 7 days without use. The next authenticated tool call starts the login flow again. If your client supports confirmation prompts, it asks first. Then the browser opens, and the call continues once you approve. See [CLI login expiry](https://trigger.dev/docs/cli-login-commands.md#login-expiry).

**CLI Options**

The `install-mcp` command supports these options:

**Core Options**

- `-p, --project-ref <project ref>` — Scope the MCP server to a specific project
- `-t, --tag <package tag>` — CLI package version to use (default: latest)
- `--dev-only` — Restrict to the dev environment only
- `--yolo` — Install into all supported clients automatically
- `--scope <scope>` — `user`, `project`, or `local`
- `--client <clients...>` — Install into specific client(s)

**Configuration Options**

- `--log-file <log file>` — Write logs to a file
- `-a, --api-url <value>` — Custom Trigger.dev API URL
- `-l, --log-level <level>` — Log level (debug, info, log, warn, error, none)

**Examples**

Install for all supported clients:

```bash
npx trigger.dev@latest install-mcp --yolo
```

Install for specific clients:

```bash
npx trigger.dev@latest install-mcp --client claude-code cursor --scope user
```

Restrict to dev environment for a specific project:

```bash
npx trigger.dev@latest install-mcp --dev-only --project-ref proj_abc123
```

To add these options to a manual config, append them to the `args` array:

```json
{
  "args": ["trigger.dev@latest", "mcp", "--dev-only", "--project-ref", "proj_abc123"]
}
```

The `mcp` command also accepts `--readonly`, which hides the tools that write to your account (for example `deploy`, `trigger_task` and `cancel_run`) so the AI cannot make changes to it. It is only available as a manual config arg:

```json
{
  "args": ["trigger.dev@latest", "mcp", "--readonly"]
}
```

### Getting Started

Once installed, you can start using the CLI MCP server by asking your AI assistant questions like:

- `"Search the trigger docs for a ffmpeg example"`
- `"Initialize trigger.dev in my project"`
- `"Get all tasks in my project"`
- `"Trigger my foobar task with a sample payload"`
- `"Get the details of the latest run for my foobar task"`
- `"List all runs for my foobar task"`
- `"Deploy my project to staging"`
- `"Deploy my project to production"`
- `"How many runs failed in the last 7 days?"`
- `"Show me the overview dashboard metrics"`
- `"What tables can I query?"`

## Next Steps

- [MCP Tools](https://trigger.dev/docs/mcp-tools.md): Explore the tools of both MCP servers.
- [Remote MCP server](https://trigger.dev/docs/mcp-remote.md): Connect an assistant to the dashboard over HTTP.
- [Skills](https://trigger.dev/docs/skills.md): Portable instruction sets that teach AI assistants Trigger.dev patterns.
