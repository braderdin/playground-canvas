# Reference: trigger_dev_docs_mcp_tools
> Source: https://trigger.dev/docs/mcp-tools.md | Category: Modern_Web_JS_Runners

---
title: "MCP tools"
description: "Tools of the Trigger.dev CLI MCP server, which the remote MCP server shares, with availability and confirmation marks."
url: "https://trigger.dev/docs/mcp-tools"
last_updated: 2026-12-07
section: "Documentation"
group: "AI coding assistants"
related:
  - title: "MCP servers"
    url: "https://trigger.dev/docs/mcp-introduction"
    rel: previous
  - title: "Remote MCP server"
    url: "https://trigger.dev/docs/mcp-remote"
    rel: next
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

# MCP tools

> Tools of the Trigger.dev CLI MCP server, which the remote MCP server shares, with availability and confirmation marks.

**This page lists the tools of the [CLI MCP server](https://trigger.dev/docs/mcp-introduction.md). Every tool here is also on the [remote MCP server](https://trigger.dev/docs/mcp-remote.md), except the ones marked CLI server only.** The remote server has [more tools of its own](https://trigger.dev/docs/mcp-remote-tools.md), such as logs, errors, queues, schedules and deployments.

Tools that change something carry a mark for the remote server:

- **Asks first**: the remote server asks you to confirm the call in the dashboard. An organization owner or admin can let it run without asking.
- **Always asks**: the remote server asks on every call.
- **Never asks**: the remote server runs it without a confirmation.

The CLI server runs these tools when the assistant calls them. Start it with `--readonly` to hide them. See [Confirmations](https://trigger.dev/docs/mcp-remote.md#confirmations) for how confirmations work.

`get_run_details`, `get_span_details` and `wait_for_run_to_complete` fill in a project, environment or branch you leave out from the run itself, if you can access the run and it matches what you did pass. On the remote server, every tool that needs a run ID does this when you pass no environment or branch; see [How the server handles context](https://trigger.dev/docs/mcp-remote.md#how-the-server-handles-context).

## Documentation and Search Tools

### search\_docs

Search the Trigger.dev documentation for guides, examples, and API references.

**Example usage:**

- `"How do I create a scheduled task?"`
- `"Show me webhook examples"`
- `"What are the deployment options?"`

### submit\_feedback

Report a problem with the Trigger.dev MCP server, SDK, or documentation to the Trigger.dev team: a confusing error, docs that disagree with what happened, or a missing capability. The assistant describes the problem in its own words, is told not to include secrets, credentials or your data, and tells you what it reported. Remote server: **Never asks**.

**Example usage:**

- `"Report that the list_runs error message was confusing"`

## Project Management Tools

### list\_orgs

List all organizations you have access to.

**Example usage:**

- `"What organizations do I have?"`
- `"Show me my orgs"`

### list\_projects

List all projects in your Trigger.dev account.

**Example usage:**

- `"What projects do I have?"`
- `"List my Trigger.dev projects"`

### create\_project\_in\_org

Create a new project in an organization. Remote server: **Always asks**.

**Example usage:**

- `"Create a new project called 'my-app'"`
- `"Set up a new Trigger.dev project"`

### initialize\_project

Initialize Trigger.dev in your project with automatic setup and configuration. **CLI server only.**

**Example usage:**

- `"Set up Trigger.dev in this project"`
- `"Add Trigger.dev to my app"`

## Task Management Tools

### get\_current\_worker

Get the current worker for a project, including the worker version, SDK version, and registered tasks with their payload schemas.

**Example usage:**

- `"What tasks are available?"`
- `"Show me the tasks in dev"`

### get\_task\_schema

Get the payload schema of one task. Use `get_current_worker` first to see the task slugs.

**Example usage:**

- `"What payload does the email-notification task expect?"`

### trigger\_task

Trigger a task to run with a specific payload. You can add a delay, set tags, configure retries, choose a machine size, pick a region, set a TTL, or use an idempotency key. Remote server: **Asks first**.

**Example usage:**

- `"Run the email-notification task"`
- `"Trigger my-task with userId 123"`
- `"Execute the sync task in production"`

## Run Monitoring Tools

### get\_run\_details

Get detailed information about a specific task run, including logs and status. Enable debug mode to get the full trace with all logs and spans.

**Example usage:**

- `"Show me details for run run_abc123"`
- `"Why did this run fail?"`

### get\_span\_details

Get one span of a run's trace: timing, attributes, and error info, plus model, tokens, cost and response data for AI spans. Use `get_run_details` first to find span IDs, shown as `[spanId]` in the trace.

**Example usage:**

- `"How many tokens did the LLM call in that run use?"`

### list\_runs

List runs for a project. Filter by status, task, tags, version, machine size, region, queue, batch, schedule, bulk action, or time period. To match several versions, separate them with commas. If you pass `period`, it takes precedence and `from` and `to` are ignored.

**Example usage:**

- `"Show me recent runs"`
- `"List failed runs from the last 7 days"`
- `"What runs are currently executing?"`

### wait\_for\_run\_to\_complete

Wait for a specific run to finish and return the result.

**Example usage:**

- `"Wait for run run_abc123 to complete"`

### cancel\_run

Cancel a running or queued run. Remote server: **Asks first**.

**Example usage:**

- `"Cancel run run_abc123"`
- `"Stop that task"`

### replay\_run

Replay a run as a new run of the same task, in the same environment. The new run reuses the original run's payload, metadata, tags, queue, concurrency key, and machine unless you override them. See [Replaying](https://trigger.dev/docs/replaying.md) for how each option falls back. Remote server: **Asks first**.

**Parameters:**

- `runId` (required): The run to replay, starting with `run_`
- `payload`, `metadata`, `tags` (optional): Replace the original run's values
- `queue`, `concurrencyKey`, `machine`, `version`, `region`, `delay`, `ttl`, `idempotencyKey`, `maxAttempts`, `maxDuration`, `priority` (optional): Override the trigger options for the new run

**Example usage:**

- `"Replay run run_abc123"`
- `"Replay that failed run with userId set to user_456"`
- `"Replay run run_abc123 on a large-1x machine in 10 minutes"`

## Deployment Tools

### deploy

Deploy your project to staging or production. **CLI server only.**

**Example usage:**

- `"Deploy to production"`
- `"Deploy to staging"`

### list\_deploys

List deployments for a project. Filter by status or time period.

**Example usage:**

- `"Show me recent deployments"`
- `"What's deployed to production?"`

### list\_preview\_branches

List all preview branches in the project.

**Example usage:**

- `"What preview branches exist?"`
- `"Show me preview deployments"`

## Profile Tools

### whoami

Show the current authenticated user, active CLI profile, email, and API URL. **CLI server only.**

**Example usage:**

- `"Who am I logged in as?"`
- `"What profile am I using?"`

### list\_profiles

List all configured CLI profiles and which one is currently active. **CLI server only.**

**Example usage:**

- `"What profiles do I have?"`
- `"Show me my Trigger.dev profiles"`

### switch\_profile

Switch the active CLI profile for this MCP session. This changes which Trigger.dev account and API URL are used for all subsequent tool calls. **CLI server only.**

**Example usage:**

- `"Switch to my production profile"`
- `"Use the staging profile"`

## Query and Analytics Tools

### get\_query\_schema

Get the schema for TRQL queries, including all available tables, their columns, data types, descriptions, and allowed values. Call this before using the query tool to understand what data is available.

**Example usage:**

- `"What tables and columns can I query?"`
- `"Show me the query schema"`

### query

Execute a TRQL query against your Trigger.dev data. TRQL is a SQL-style query language for analyzing runs, metrics, and LLM usage.

**Example usage:**

- `"How many runs failed in the last 7 days?"`
- `"Show me the top 10 most expensive tasks"`
- `"Query the average execution duration by task"`

### list\_dashboards

List the built-in dashboards and your organization's custom dashboards, with their widgets.

**Example usage:**

- `"What dashboards are available?"`
- `"Show me the dashboard widgets"`

### run\_dashboard\_query

Execute a single widget query from a built-in or custom dashboard. Use `list_dashboards` first to see available dashboards and widget IDs.

**Example usage:**

- `"Run the total runs widget from the overview dashboard"`
- `"Show me the LLM cost over time from the AI dashboard"`

### create\_dashboard

Create a custom dashboard, optionally with widgets. Each widget has a title, a TRQL query and a display: a table, a bar or line chart, a big number, or a section title. Queries are checked when the dashboard is saved. Remote server: **Asks first**.

**Example usage:**

- `"Make a dashboard for the email tasks with total runs, failures and runs per day"`
- `"Create a dashboard that charts p95 duration by task"`

### set\_dashboard\_widgets

Replace every widget on a custom dashboard, and optionally rename it. Remote server: **Asks first**.

**Example usage:**

- `"Add a failed runs widget to the email dashboard"`
- `"Change the runs per day chart to a line chart"`

### get\_report

Render the `health` [report](https://trigger.dev/docs/reports.md) for an environment as text with sparklines: whether work is flowing, whether the runs that start are healthy, and whether telemetry is fresh, with a headline verdict and a suggested next action. Set `period` for the window (default `1h`, up to `90d`). Returns markdown, or ANSI-colored text when `color` is set.

**Example usage:**

- `"Is my production project healthy?"`
- `"Run the health report for the last 24 hours"`
- `"Why are my runs backing up?"`

## Dev Server Tools

### start\_dev\_server

Start the Trigger.dev dev server (`trigger dev`) in the background. Waits up to 30 seconds for the worker to be ready. **CLI server only.**

**Example usage:**

- `"Start the dev server"`
- `"Run trigger dev"`

### stop\_dev\_server

Stop the running Trigger.dev dev server. **CLI server only.**

**Example usage:**

- `"Stop the dev server"`

### dev\_server\_status

Check the status of the dev server and view recent output. Shows whether it is stopped, starting, ready, or has errors. **CLI server only.**

**Example usage:**

- `"Is the dev server running?"`
- `"Show me the dev server logs"`
- `"Are there any build errors?"`

> [!NOTE]
> The deploy and list\_preview\_branches tools are not available when the MCP server is running with the `--dev-only` flag. The `--readonly` flag hides deploy, create\_project\_in\_org, initialize\_project, trigger\_task, cancel\_run, replay\_run, create\_dashboard, and set\_dashboard\_widgets.

## Agent Chat Tools

These tools let you have conversations with [chat agents](https://trigger.dev/docs/ai-chat/overview.md) directly from your AI coding tool. See the [Agent MCP guide](https://trigger.dev/docs/ai-chat/mcp.md) for a walkthrough.

### list\_agents

List all chat agents registered in the current worker. Agents are tasks created with `chat.agent()` or `chat.customAgent()`.

**Example usage:**

- `"What agents are available?"`
- `"List my chat agents"`

### start\_agent\_chat

Start a conversation with a chat agent. Returns a chat ID for use with `send_agent_message`. Optionally preloads the agent so it initializes before the first message. Remote server: **Asks first**.

**Parameters:**

- `agentId` (required) — The agent task slug (e.g., `"support-agent"`)
- `chatId` (optional) — A custom conversation ID. Auto-generated if omitted
- `clientData` (optional) — Client data to include with every message (e.g., `{ userId: "user_123" }`). Must match the agent's `clientDataSchema` if one is defined
- `preload` (optional, default: `true`) — Whether to preload the agent before the first message

**Example usage:**

- `"Start a chat with the support agent"`
- `"Talk to the pr-review agent with userId abc"`

### send\_agent\_message

Send a message to an active agent chat and get the full response back. The agent remembers full context from previous messages in the same chat. Remote server: **Never asks**.

**Parameters:**

- `chatId` (required) — The chat ID from `start_agent_chat`
- `message` (required) — The message text to send

**Example usage:**

- `"Tell the agent to review the latest PR"`
- `"Ask it what tools it has available"`

### close\_agent\_chat

Close an agent chat conversation. The agent exits its loop gracefully. Without this, the agent will close on its own when its idle timeout expires. Remote server: **Never asks**.

**Parameters:**

- `chatId` (required) — The chat ID to close

**Example usage:**

- `"Close the chat"`
- `"End the conversation"`

> [!NOTE]
> The `start_agent_chat`, `send_agent_message`, and `close_agent_chat` tools are write operations and are not available in readonly mode.

## Session Channel Tools

Read and write a session's realtime streams: a named [side channel](https://trigger.dev/docs/ai-chat/side-channels.md) or the reserved chat transcript pair. Use these to observe an agent's out-of-band output (a screencast, telemetry) or to send it control input.

### read\_session\_channel

Read records from a session's realtime stream. By default it returns the records that exist right now after an optional cursor and closes, so it is a point-in-time drain, not a live subscription. Set `timeoutInSeconds` to wait for the next record when none exist yet.

**Parameters:**

- `sessionId` (required): the session id (`session_*`) or the externalId it was created with
- `channel` (optional): the named side channel to read. Omit to read the reserved chat transcript pair
- `io` (optional, default: `out`): which side to read, `out` (producer feed) or `in` (client input)
- `afterEventId` (optional): cursor. Only return records after this event id. Use the `nextCursor` from a prior read to page forward
- `maxRecords` (optional, default: `100`): maximum records to return
- `timeoutInSeconds` (optional): wait up to this many seconds for at least one record when none exist yet

**Example usage:**

- `"Read the latest frames on the screencast channel for this session"`
- `"Wait for the next control message on the session's status channel"`

### write\_session\_channel

Append one record to a named side channel's `in` stream. Sends control input to a running agent (e.g. a pause command) without waking or triggering a run. The reserved transcript and a channel's `out` side are not writable here; `out` is producer-only. Remote server: **Asks first**.

**Parameters:**

- `sessionId` (required): the session id or externalId
- `channel` (required): the named side channel to write to
- `value` (required): the record to append. Pass an object for a structured record (e.g. `{ paused: true }`) or a string for a raw one

**Example usage:**

- `"Pause the screencast on this session"`
- `"Send { paused: true } to the viewport channel"`

> [!NOTE]
> `write_session_channel` is a write operation and is not available in readonly mode.

## Prompt Tools

Manage [prompts](https://trigger.dev/docs/ai/prompts.md): read their versions, promote a code version, or override it from the dashboard.

### list\_prompts

List the managed prompts in an environment, with each one's slug, current version, override status and version count.

**Example usage:**

- `"What prompts does this project have?"`

### get\_prompt\_versions

List the versions of one prompt: version number, labels (current, override, latest), source (code or dashboard), model and content.

**Example usage:**

- `"Show me the versions of the support-reply prompt"`

### promote\_prompt\_version

Make a prompt version the current one. Only versions from code can be promoted; use the override tools for dashboard versions. Remote server: **Asks first**.

**Example usage:**

- `"Promote version 3 of the support-reply prompt"`

### create\_prompt\_override

Create a dashboard override for a prompt from the full text you provide. The override wins over the current code version when the prompt is resolved. Remote server: **Asks first**.

**Example usage:**

- `"Override the support-reply prompt with a friendlier tone"`

### update\_prompt\_override

Change the active dashboard override of a prompt. Only works while an override is active. Remote server: **Asks first**.

### remove\_prompt\_override

Remove the active dashboard override of a prompt, going back to the current code version. Remote server: **Asks first**.

**Example usage:**

- `"Remove the override on the support-reply prompt"`

### reactivate\_prompt\_override

Make an earlier dashboard version the active override again. Use `get_prompt_versions` to find dashboard versions. Remote server: **Asks first**.

> [!NOTE]
> `promote_prompt_version`, `create_prompt_override`, `update_prompt_override`, `remove_prompt_override` and `reactivate_prompt_override` are write operations and are not available in readonly mode.

## Alert Tools

Watch queues, runs and health signals with monitoring alerts.

### list\_alert\_capabilities

List what a monitoring alert can watch in a project: queues, runs and health signals. Health signals list their tunable parameters, such as thresholds, with defaults. Use it before `create_alert` to find a `capabilityKey` and the condition it accepts.

**Example usage:**

- `"What can I set alerts on?"`

### list\_alerts

List the monitoring alerts of a project and environment. Filter by lifecycle (`active`, `completed`, `expired`, `stopped`) or attention (`clear`, `needs_attention`).

**Example usage:**

- `"Which alerts need attention in prod?"`

### create\_alert

Create a monitoring alert for a project. Use `list_alert_capabilities` first to find a `capabilityKey` and its condition shape. Remote server: **Asks first**.

**Example usage:**

- `"Alert me when the email queue has more than 1,000 queued runs"`

### resolve\_alert

Resolve a monitoring alert that needs attention, acknowledging it. The alert re-arms afterwards. Remote server: **Asks first**.

**Example usage:**

- `"Resolve the queue depth alert"`

> [!NOTE]
> `create_alert`, `resolve_alert` and `submit_feedback` are write operations and are not available in readonly mode.

## Webhook Tools

Set up and debug [hosted webhook endpoints](https://trigger.dev/docs/webhooks/overview.md). Endpoint ids start with `wh_` and delivery ids with `whd_`; endpoint tools also accept an endpoint's declared id. The same operations are on the [Webhooks API](https://trigger.dev/docs/management/webhooks/list-endpoints.md).

### list\_webhook\_endpoints

List the environment's webhook endpoints: each one's id, declared id, source, status, URL and whether its signing secret is set.

**Example usage:**

- `"Which webhook endpoints do I have in dev?"`

### get\_webhook\_endpoint\_details

Get an endpoint's subscribers, with the filters that decide which events each accepts, and its setup prompt: the steps for registering the endpoint and its signing secret with the provider.

**Parameters:**

- `endpointId` (required): the endpoint's declared id (such as `payments`) or `wh_` id

**Example usage:**

- `"Connect my payments webhook to Stripe"`

### list\_webhook\_deliveries

List recent deliveries, newest first.

**Parameters:**

- `endpointId` (optional): only this endpoint's deliveries, by declared id or `wh_` id
- `status` (optional): only these statuses, such as `["failed", "filtered"]`
- `period` (optional, default: `7d`): how far back to look
- `limit` (optional, default: `20`): how many to return, up to 100
- `cursor` (optional): the cursor from a previous call, for the next page

**Example usage:**

- `"Did the Stripe checkout event arrive in the last hour?"`
- `"Show me failed deliveries on the github endpoint"`

### get\_webhook\_delivery

Get one delivery: its status and error, each subscriber's result (the run or session it started, or why its filter skipped the event), how many waiting runs it resumed, and its event and headers.

**Parameters:**

- `deliveryId` (required): the delivery's `whd_` id

**Example usage:**

- `"Why didn't this webhook trigger my order task?"`

### replay\_webhook\_delivery

Replay a delivery from its stored event. Without `targetId` it goes to every subscriber again, with their filters checked again. With `targetId` it goes to that subscriber even if its filter skipped the event. Remote server: **Always asks**.

**Parameters:**

- `deliveryId` (required): the delivery's `whd_` id
- `targetId` (optional): the subscriber id to replay to

**Example usage:**

- `"Replay that delivery to the refunds task"`

### generate\_webhook\_secret

Generate a new signing secret for an endpoint and return it once, for providers where you choose the secret (such as GitHub). It replaces any existing secret. Remote server: **Always asks**.

**Parameters:**

- `endpointId` (required): the endpoint's declared id (such as `payments`) or `wh_` id
- `previousSecretTtlSeconds` (optional): keep accepting the replaced secret for this many seconds (up to 604800, 7 days) while the provider switches to the new one. Omit it, or pass `0`, to replace the secret immediately, for example when it leaked. The response says when the old secret stops working.

**Example usage:**

- `"Rotate the GitHub endpoint's secret and keep the old one working for a day"`

### set\_webhook\_secret

Store a signing secret or public key the provider issued, such as Stripe's `whsec_` secret. It replaces any existing secret. Remote server: **Always asks**.

**Parameters:**

- `endpointId` (required): the endpoint's declared id (such as `payments`) or `wh_` id
- `secret` (required): the secret or public key
- `previousSecretTtlSeconds` (optional): keep accepting the replaced secret for this many seconds (up to 604800, 7 days) while the provider switches to the new one. Omit it, or pass `0`, to replace the secret immediately, for example when it leaked. The response says when the old secret stops working.

> [!NOTE]
> `replay_webhook_delivery`, `generate_webhook_secret` and `set_webhook_secret` are write operations and are not available in readonly mode.
