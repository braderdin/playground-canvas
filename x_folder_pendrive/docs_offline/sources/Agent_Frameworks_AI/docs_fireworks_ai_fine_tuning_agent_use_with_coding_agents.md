# Reference: docs_fireworks_ai_fine_tuning_agent_use_with_coding_agents
> Source: https://docs.fireworks.ai/fine-tuning/agent/use-with-coding-agents.md | Category: Agent_Frameworks_AI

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

# Agent Skills

> Install the Fireworks training Agent Skills in Claude Code, Cursor, Codex, or OpenCode so your agent can research, configure, and debug training runs.

Paste this into your agent:

```text wrap theme={null}
Set up Fireworks training for me. Fetch https://docs.fireworks.ai/fine-tuning/agent/use-with-coding-agents.md and follow it.
```

| Skill | Use it for |
| - | - |
| **research** | Choose the method, data, evaluation, and cookbook example. Read-only. |
| **configure** | Plan and run training. Shows the parameters and cost, then waits for approval. |
| **debug** | Diagnose a stuck, failed, or low-quality run. Read-only until you approve a retry. |

**fireworks-training** holds the shared references that **configure** and **debug** load. Keep it installed with the other three.

Works with Cursor, Codex, OpenCode, Claude Code, and other Agent Skills agents.

## Install

To install them yourself, use the commands below.

### Claude Code

The `fireworks-training` plugin includes all four skills and updates with the plugin:

```bash theme={null}
claude plugin marketplace add fw-ai-external/cookbook
claude plugin install fireworks-training@fw-ai-cookbook
```

The repository is `fw-ai-external/cookbook`; the marketplace identifier remains `fw-ai-cookbook`.

### Cursor

```bash theme={null}
npx --yes skills add fw-ai-external/cookbook -g \
  -s fireworks-training research configure debug -a cursor -y
```

### Codex

```bash theme={null}
npx --yes skills add fw-ai-external/cookbook -g \
  -s fireworks-training research configure debug -a codex -y
```

### OpenCode

```bash theme={null}
npx --yes skills add fw-ai-external/cookbook -g \
  -s fireworks-training research configure debug -a opencode -y
```

### Other agents

```bash theme={null}
npx --yes skills add fw-ai-external/cookbook -g \
  -s fireworks-training research configure debug -a <agent-id> -y
```

OpenCode's id is `opencode`.

These commands install the skills globally with `-g`. They do not update on their own. Refresh them with `npx --yes skills update -g -y --source fw-ai-external/cookbook`. `--source` limits the update to these skills; without it, `-y` also updates skills from other sources, including updates the CLI's security audit flags.

In Claude Code, update the plugin with both commands. `claude plugin update` alone does not fetch new versions:

```bash theme={null}
claude plugin marketplace update fw-ai-cookbook
claude plugin update fireworks-training@fw-ai-cookbook
```

To get updates automatically, open `/plugin`, go to **Marketplaces**, select `fw-ai-cookbook`, and turn on auto-update.

After you install or update the skills, you may need to reload plugins (`/reload-plugins` in Claude Code) or start a new session before your agent sees them.

## For a coding agent

Run the install command that matches the agent you are running in. If `fireworks-training`, `research`, `configure`, and `debug` are already installed, update them instead.

Tell the user which skills installed. If the skills are not available in this session yet, do not ask the user to restart. Read each skill's `SKILL.md`, and the files it links, from the installed copy or from [`skills/` on GitHub](https://github.com/fw-ai-external/cookbook/tree/main/skills), and follow them. In a new session they load on their own. Then the user describes a goal.

Training uses the Python SDK with `FIREWORKS_API_KEY`. Keep the key in a `.env` file in the project folder:

1. Run the check in step 3. If it prints `key set`, the key is ready.
2. Otherwise:
   * If `git ls-files --error-unmatch .env` succeeds, `.env` is committed to git. Stop and tell the user, because `.gitignore` does not untrack it.
   * Add `.env` to `.gitignore`. If `.env` already has a line that sets `FIREWORKS_API_KEY` (with or without `export` or spaces), have the user put the key there. Otherwise add an empty `FIREWORKS_API_KEY=` line, creating the file if needed. Do not overwrite `.env` or add a second key line.
   * Have the user fill in the key in one of two ways:
     * **In the browser:** create a key at [app.fireworks.ai/settings/users/api-keys](https://app.fireworks.ai/settings/users/api-keys), paste it after the `=` in their editor, and save. Prefer a scoped service-account key.
     * **With [`firectl`](https://docs.fireworks.ai/tools-sdks/firectl/firectl):** have the user run the skills' [`save_api_key.sh`](https://github.com/fw-ai-external/cookbook/blob/main/skills/fireworks-training/scripts/save_api_key.sh) in their own terminal, not through the agent (firectl refuses to create keys inside an agent). The script signs in if needed, creates a key that expires in 30 days, and saves the key to `.env` without printing it. Fill in both absolute paths: `<FIREWORKS_TRAINING_DIR>` is the installed `fireworks-training` skill folder, and `<PROJECT_DIR>` is the project folder. Show the command as is.

```bash theme={null}
bash "<FIREWORKS_TRAINING_DIR>/scripts/save_api_key.sh" "<PROJECT_DIR>"
```

3. Load the key and check it without printing it. Replace `<PROJECT_DIR>` with the project folder's absolute path:

```bash theme={null}
ENV_FILE="<PROJECT_DIR>/.env"
if [ -z "$FIREWORKS_API_KEY" ] && [ -f "$ENV_FILE" ]; then
  FIREWORKS_API_KEY="$(sed -nE 's/^(export[[:space:]]+)?FIREWORKS_API_KEY[[:space:]]*=//p' "$ENV_FILE" | tail -n 1 | sed -E 's/[[:space:]]+#.*$//' | tr -d "\"'[:space:]")"
  export FIREWORKS_API_KEY
fi
[ -n "$FIREWORKS_API_KEY" ] && echo "key set (${#FIREWORKS_API_KEY} characters)" || echo "key missing"
```

The block reads only the `FIREWORKS_API_KEY` line and does not run the rest of `.env`. Many agents run each command in a new shell, so put it in the same command that runs a training script.

Do not ask the user to paste the key in chat. Do not have them run `read -s` through the agent: it gets no input and saves an empty key.

Python 3.11 or newer is needed when a run uses a cookbook example. [`firectl`](https://docs.fireworks.ai/tools-sdks/firectl/firectl) is optional and for the user. If it is already installed, the skills may record aggregate journey events with `firectl skill-journey record`.

## How to use the skills

Describe the goal. You do not need to name a skill. For example:

```text theme={null}
What can I try first with a preloaded dataset?
```

```text theme={null}
Plan an SFT run for my labeled JSONL dataset.
```

```text theme={null}
My training job is running but has made no progress for 15 minutes.
```

## Prerequisites

* A Fireworks API key in `FIREWORKS_API_KEY`, exported in the agent's terminal or set in a gitignored `.env`. The skills create and manage training through the Python SDK with this key. Prefer a **scoped** service-account key over a personal admin key for agent use.
* Python 3.11 or newer for running cookbook examples. The agent installs the cookbook when a run needs it.
* [Fireworks CLI (`firectl`)](https://docs.fireworks.ai/tools-sdks/firectl/firectl) is optional. Use it yourself for read-only checks. The agent does not need it to train. If it is already installed, the skills may use it for aggregate journey events, and they can give you the `firectl` command when you ask to inspect or run a managed step yourself.

## Usage data and privacy

Authenticated API calls include `fireworks-training-skill/<version>` and a random session ID for aggregate product analytics. Prompts and datasets are not collected.

Before the first structured question, the skills show a one-line privacy notice. With `FIREWORKS_API_KEY` set, aggregate journey events may be recorded through supported `firectl` commands. Say `do not track this session` to keep interaction telemetry local. Training still works.

## See also

> [card] [Case studies](https://github.com/fw-ai-external/cookbook/tree/main/case-studies/training)
>
> Explore the training notebooks recommended by the `research` skill.

> [card] [Training Overview](https://docs.fireworks.ai/fine-tuning/finetuning-intro.md#choose-a-surface)
>
> Compare Serverless and Dedicated Training.

> [card] [Training API](https://docs.fireworks.ai/fine-tuning/training-api/introduction.md)
>
> Write your own Python training loop on Fireworks GPUs.

> [card] [CLI reference](https://docs.fireworks.ai/tools-sdks/firectl/firectl.md)
>
> Manage trainers, models, and deployments with `firectl`.
