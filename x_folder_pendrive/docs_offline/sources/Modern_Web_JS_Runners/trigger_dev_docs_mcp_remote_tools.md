# Reference: trigger_dev_docs_mcp_remote_tools
> Source: https://trigger.dev/docs/mcp-remote-tools.md | Category: Modern_Web_JS_Runners

---
title: "Remote MCP server tools"
description: "Every tool on the remote MCP server, and the tools only it has: logs, errors, queues, schedules, deployments, bulk actions, alerts, webhooks and more."
url: "https://trigger.dev/docs/mcp-remote-tools"
last_updated: 2026-12-07
section: "Documentation"
group: "AI coding assistants"
related:
  - title: "Remote MCP server"
    url: "https://trigger.dev/docs/mcp-remote"
    rel: previous
  - title: "Skills"
    url: "https://trigger.dev/docs/skills"
    rel: next
  - title: "MCP servers"
    url: "https://trigger.dev/docs/mcp-introduction"
    rel: sibling
  - title: "MCP tools"
    url: "https://trigger.dev/docs/mcp-tools"
    rel: sibling
  - title: "Agent rules"
    url: "https://trigger.dev/docs/mcp-agent-rules"
    rel: sibling
---

# Remote MCP server tools

> Every tool on the remote MCP server, and the tools only it has: logs, errors, queues, schedules, deployments, bulk actions, alerts, webhooks and more.

**The [remote MCP server](https://trigger.dev/docs/mcp-remote.md) has every tool on the [tools page](https://trigger.dev/docs/mcp-tools.md) except those marked CLI server only, plus the tools below.** Apart from the first section, the tools on this page exist only on the remote server. [All tools](https://trigger.dev/docs/mcp-remote-tools.md#all-tools) lists every tool the remote server has, with its confirmation mark and a link to its description.

By default, tools that change something ask you to [approve the call](https://trigger.dev/docs/mcp-remote.md#confirm-a-call) in the dashboard first. Each one carries a mark:

- **Asks first**: asks by default. An organization owner or admin can let it run without asking on the [Access page](https://trigger.dev/docs/mcp-remote.md#let-tools-run-without-asking).
- **Always asks**: asks on every call, whatever the organization settings.

The tools that never ask are listed under [Which tools ask](https://trigger.dev/docs/mcp-remote.md#which-tools-ask).

Tools without a mark only read. For the scope each tool needs, see [Scopes and permissions](https://trigger.dev/docs/mcp-remote.md#scopes-and-permissions).

## All tools

**Every tool on the remote MCP server**

**Documentation and feedback**

| Tool                                                                       | Confirmation |
| -------------------------------------------------------------------------- | ------------ |
| [`search_docs`](https://trigger.dev/docs/mcp-tools.md#search_docs)         |              |
| [`submit_feedback`](https://trigger.dev/docs/mcp-tools.md#submit_feedback) | Never asks   |

**Task and schedule**

| Tool                                                                                                            | Confirmation |
| --------------------------------------------------------------------------------------------------------------- | ------------ |
| [`activate_schedule`](https://trigger.dev/docs/mcp-remote-tools.md#activate_schedule-and-deactivate_schedule)   | Asks first   |
| [`batch_trigger_tasks`](https://trigger.dev/docs/mcp-remote-tools.md#batch_trigger_tasks)                       | Always asks  |
| [`create_schedule`](https://trigger.dev/docs/mcp-remote-tools.md#create_schedule)                               | Asks first   |
| [`deactivate_schedule`](https://trigger.dev/docs/mcp-remote-tools.md#activate_schedule-and-deactivate_schedule) | Asks first   |
| [`delete_schedule`](https://trigger.dev/docs/mcp-remote-tools.md#delete_schedule)                               | Always asks  |
| [`get_schedule_details`](https://trigger.dev/docs/mcp-remote-tools.md#get_schedule_details)                     |              |
| [`get_task_schema`](https://trigger.dev/docs/mcp-tools.md#get_task_schema)                                      |              |
| [`list_schedules`](https://trigger.dev/docs/mcp-remote-tools.md#list_schedules)                                 |              |
| [`list_tasks`](https://trigger.dev/docs/mcp-remote-tools.md#list_tasks)                                         |              |
| [`trigger_task`](https://trigger.dev/docs/mcp-tools.md#trigger_task)                                            | Asks first   |
| [`update_schedule`](https://trigger.dev/docs/mcp-remote-tools.md#update_schedule)                               | Asks first   |

**Run monitoring**

| Tool                                                                                                  | Confirmation |
| ----------------------------------------------------------------------------------------------------- | ------------ |
| [`add_run_tags`](https://trigger.dev/docs/mcp-remote-tools.md#add_run_tags)                           | Asks first   |
| [`cancel_run`](https://trigger.dev/docs/mcp-tools.md#cancel_run)                                      | Asks first   |
| [`get_log`](https://trigger.dev/docs/mcp-remote-tools.md#get_log)                                     |              |
| [`get_run_details`](https://trigger.dev/docs/mcp-tools.md#get_run_details)                            |              |
| [`get_run_log_download`](https://trigger.dev/docs/mcp-remote-tools.md#get_run_log_download)           |              |
| [`get_span_details`](https://trigger.dev/docs/mcp-tools.md#get_span_details)                          |              |
| [`list_run_tags`](https://trigger.dev/docs/mcp-remote-tools.md#list_run_tags)                         |              |
| [`list_runs`](https://trigger.dev/docs/mcp-tools.md#list_runs)                                        |              |
| [`read_run_stream`](https://trigger.dev/docs/mcp-remote-tools.md#read_run_stream)                     |              |
| [`replay_run`](https://trigger.dev/docs/mcp-tools.md#replay_run)                                      | Asks first   |
| [`replay_run_to_environment`](https://trigger.dev/docs/mcp-remote-tools.md#replay_run_to_environment) | Always asks  |
| [`reschedule_run`](https://trigger.dev/docs/mcp-remote-tools.md#reschedule_run)                       | Asks first   |
| [`reset_run_idempotency_key`](https://trigger.dev/docs/mcp-remote-tools.md#reset_run_idempotency_key) | Asks first   |
| [`search_logs`](https://trigger.dev/docs/mcp-remote-tools.md#search_logs)                             |              |
| [`update_run_metadata`](https://trigger.dev/docs/mcp-remote-tools.md#update_run_metadata)             | Asks first   |
| [`wait_for_run_to_complete`](https://trigger.dev/docs/mcp-tools.md#wait_for_run_to_complete)          |              |

**Batch and waitpoint**

| Tool                                                                                                | Confirmation |
| --------------------------------------------------------------------------------------------------- | ------------ |
| [`complete_waitpoint_token`](https://trigger.dev/docs/mcp-remote-tools.md#complete_waitpoint_token) | Always asks  |
| [`get_batch_details`](https://trigger.dev/docs/mcp-remote-tools.md#get_batch_details)               |              |
| [`get_waitpoint_token`](https://trigger.dev/docs/mcp-remote-tools.md#get_waitpoint_token)           |              |
| [`list_batches`](https://trigger.dev/docs/mcp-remote-tools.md#list_batches)                         |              |
| [`list_waitpoint_tokens`](https://trigger.dev/docs/mcp-remote-tools.md#list_waitpoint_tokens)       |              |

**Error**

| Tool                                                                                  | Confirmation |
| ------------------------------------------------------------------------------------- | ------------ |
| [`get_error_details`](https://trigger.dev/docs/mcp-remote-tools.md#get_error_details) |              |
| [`ignore_error`](https://trigger.dev/docs/mcp-remote-tools.md#ignore_error)           | Asks first   |
| [`list_errors`](https://trigger.dev/docs/mcp-remote-tools.md#list_errors)             |              |
| [`resolve_error`](https://trigger.dev/docs/mcp-remote-tools.md#resolve_error)         | Asks first   |
| [`unresolve_error`](https://trigger.dev/docs/mcp-remote-tools.md#unresolve_error)     | Asks first   |

**Bulk action**

| Tool                                                                                    | Confirmation |
| --------------------------------------------------------------------------------------- | ------------ |
| [`abort_bulk_action`](https://trigger.dev/docs/mcp-remote-tools.md#abort_bulk_action)   | Asks first   |
| [`create_bulk_action`](https://trigger.dev/docs/mcp-remote-tools.md#create_bulk_action) | Always asks  |
| [`get_bulk_action`](https://trigger.dev/docs/mcp-remote-tools.md#get_bulk_action)       |              |
| [`list_bulk_actions`](https://trigger.dev/docs/mcp-remote-tools.md#list_bulk_actions)   |              |

**Queue and concurrency**

| Tool                                                                                                      | Confirmation |
| --------------------------------------------------------------------------------------------------------- | ------------ |
| [`archive_queue`](https://trigger.dev/docs/mcp-remote-tools.md#archive_queue-and-unarchive_queue)         | Always asks  |
| [`get_environment_concurrency`](https://trigger.dev/docs/mcp-remote-tools.md#get_environment_concurrency) |              |
| [`get_limits`](https://trigger.dev/docs/mcp-remote-tools.md#get_limits)                                   |              |
| [`get_queue_details`](https://trigger.dev/docs/mcp-remote-tools.md#get_queue_details)                     |              |
| [`list_queues`](https://trigger.dev/docs/mcp-remote-tools.md#list_queues)                                 |              |
| [`override_queue_concurrency`](https://trigger.dev/docs/mcp-remote-tools.md#override_queue_concurrency)   | Asks first   |
| [`pause_environment`](https://trigger.dev/docs/mcp-remote-tools.md#pause_environment)                     | Always asks  |
| [`pause_queue`](https://trigger.dev/docs/mcp-remote-tools.md#pause_queue-and-resume_queue)                | Asks first   |
| [`reset_queue_concurrency`](https://trigger.dev/docs/mcp-remote-tools.md#reset_queue_concurrency)         | Asks first   |
| [`resume_environment`](https://trigger.dev/docs/mcp-remote-tools.md#resume_environment)                   | Asks first   |
| [`resume_queue`](https://trigger.dev/docs/mcp-remote-tools.md#pause_queue-and-resume_queue)               | Asks first   |
| [`unarchive_queue`](https://trigger.dev/docs/mcp-remote-tools.md#archive_queue-and-unarchive_queue)       | Always asks  |

**Deployment**

| Tool                                                                                                             | Confirmation |
| ---------------------------------------------------------------------------------------------------------------- | ------------ |
| [`cancel_deployment`](https://trigger.dev/docs/mcp-remote-tools.md#cancel_deployment)                            | Asks first   |
| [`deploy_tracked_branch`](https://trigger.dev/docs/mcp-remote-tools.md#deploy_tracked_branch)                    | Always asks  |
| [`get_agent_details`](https://trigger.dev/docs/mcp-remote-tools.md#get_agent_details)                            |              |
| [`get_current_worker`](https://trigger.dev/docs/mcp-tools.md#get_current_worker)                                 |              |
| [`get_deployment_details`](https://trigger.dev/docs/mcp-remote-tools.md#get_deployment_details)                  |              |
| [`list_deploys`](https://trigger.dev/docs/mcp-tools.md#list_deploys)                                             |              |
| [`list_preview_branches`](https://trigger.dev/docs/mcp-tools.md#list_preview_branches)                           |              |
| [`promote_deployment`](https://trigger.dev/docs/mcp-remote-tools.md#promote_deployment-and-rollback_deployment)  | Asks first   |
| [`redeploy_deployment`](https://trigger.dev/docs/mcp-remote-tools.md#redeploy_deployment)                        | Always asks  |
| [`rollback_deployment`](https://trigger.dev/docs/mcp-remote-tools.md#promote_deployment-and-rollback_deployment) | Asks first   |

**Environment and project**

| Tool                                                                                                    | Confirmation |
| ------------------------------------------------------------------------------------------------------- | ------------ |
| [`archive_branch`](https://trigger.dev/docs/mcp-remote-tools.md#archive_branch)                         | Always asks  |
| [`create_branch`](https://trigger.dev/docs/mcp-remote-tools.md#create_branch)                           | Asks first   |
| [`create_project_in_org`](https://trigger.dev/docs/mcp-tools.md#create_project_in_org)                  | Always asks  |
| [`delete_project`](https://trigger.dev/docs/mcp-remote-tools.md#delete_project)                         | Always asks  |
| [`list_branches`](https://trigger.dev/docs/mcp-remote-tools.md#list_branches)                           |              |
| [`list_environment_variables`](https://trigger.dev/docs/mcp-remote-tools.md#list_environment_variables) |              |
| [`list_environments`](https://trigger.dev/docs/mcp-remote-tools.md#list_environments)                   |              |
| [`list_orgs`](https://trigger.dev/docs/mcp-tools.md#list_orgs)                                          |              |
| [`list_projects`](https://trigger.dev/docs/mcp-tools.md#list_projects)                                  |              |
| [`list_regions`](https://trigger.dev/docs/mcp-remote-tools.md#list_regions)                             |              |
| [`rename_project`](https://trigger.dev/docs/mcp-remote-tools.md#rename_project)                         | Always asks  |
| [`set_default_region`](https://trigger.dev/docs/mcp-remote-tools.md#set_default_region)                 | Asks first   |
| [`set_preview_auto_archive`](https://trigger.dev/docs/mcp-remote-tools.md#set_preview_auto_archive)     | Always asks  |

**Query, dashboard and model**

| Tool                                                                                              | Confirmation |
| ------------------------------------------------------------------------------------------------- | ------------ |
| [`create_dashboard`](https://trigger.dev/docs/mcp-tools.md#create_dashboard)                      | Asks first   |
| [`delete_dashboard`](https://trigger.dev/docs/mcp-remote-tools.md#delete_dashboard)               | Always asks  |
| [`get_dashboard`](https://trigger.dev/docs/mcp-remote-tools.md#get_dashboard)                     |              |
| [`get_model`](https://trigger.dev/docs/mcp-remote-tools.md#get_model)                             |              |
| [`get_model_usage`](https://trigger.dev/docs/mcp-remote-tools.md#get_model_usage)                 |              |
| [`get_query_schema`](https://trigger.dev/docs/mcp-tools.md#get_query_schema)                      |              |
| [`get_report`](https://trigger.dev/docs/mcp-tools.md#get_report)                                  |              |
| [`list_dashboards`](https://trigger.dev/docs/mcp-tools.md#list_dashboards)                        |              |
| [`list_models`](https://trigger.dev/docs/mcp-remote-tools.md#list_models)                         |              |
| [`list_query_history`](https://trigger.dev/docs/mcp-remote-tools.md#list_query_history)           |              |
| [`query`](https://trigger.dev/docs/mcp-tools.md#query)                                            |              |
| [`run_dashboard_query`](https://trigger.dev/docs/mcp-tools.md#run_dashboard_query)                |              |
| [`set_dashboard_widgets`](https://trigger.dev/docs/mcp-tools.md#set_dashboard_widgets)            | Asks first   |
| [`update_dashboard`](https://trigger.dev/docs/mcp-remote-tools.md#update_dashboard)               | Asks first   |
| [`update_dashboard_widget`](https://trigger.dev/docs/mcp-remote-tools.md#update_dashboard_widget) | Asks first   |

**Prompt**

| Tool                                                                                              | Confirmation |
| ------------------------------------------------------------------------------------------------- | ------------ |
| [`create_prompt_override`](https://trigger.dev/docs/mcp-tools.md#create_prompt_override)          | Asks first   |
| [`get_prompt`](https://trigger.dev/docs/mcp-remote-tools.md#get_prompt)                           |              |
| [`get_prompt_versions`](https://trigger.dev/docs/mcp-tools.md#get_prompt_versions)                |              |
| [`list_prompt_generations`](https://trigger.dev/docs/mcp-remote-tools.md#list_prompt_generations) |              |
| [`list_prompts`](https://trigger.dev/docs/mcp-tools.md#list_prompts)                              |              |
| [`promote_prompt_version`](https://trigger.dev/docs/mcp-tools.md#promote_prompt_version)          | Asks first   |
| [`reactivate_prompt_override`](https://trigger.dev/docs/mcp-tools.md#reactivate_prompt_override)  | Asks first   |
| [`remove_prompt_override`](https://trigger.dev/docs/mcp-tools.md#remove_prompt_override)          | Asks first   |
| [`update_prompt_override`](https://trigger.dev/docs/mcp-tools.md#update_prompt_override)          | Asks first   |

**Session**

| Tool                                                                                                            | Confirmation |
| --------------------------------------------------------------------------------------------------------------- | ------------ |
| [`close_agent_chat`](https://trigger.dev/docs/mcp-tools.md#close_agent_chat)                                    | Never asks   |
| [`close_session`](https://trigger.dev/docs/mcp-remote-tools.md#close_session)                                   | Asks first   |
| [`delete_playground_conversation`](https://trigger.dev/docs/mcp-remote-tools.md#delete_playground_conversation) | Always asks  |
| [`get_session_details`](https://trigger.dev/docs/mcp-remote-tools.md#get_session_details)                       |              |
| [`list_agents`](https://trigger.dev/docs/mcp-tools.md#list_agents)                                              |              |
| [`list_playground_conversations`](https://trigger.dev/docs/mcp-remote-tools.md#list_playground_conversations)   |              |
| [`list_sessions`](https://trigger.dev/docs/mcp-remote-tools.md#list_sessions)                                   |              |
| [`read_session_channel`](https://trigger.dev/docs/mcp-tools.md#read_session_channel)                            |              |
| [`read_session_transcript`](https://trigger.dev/docs/mcp-remote-tools.md#read_session_transcript)               |              |
| [`send_agent_message`](https://trigger.dev/docs/mcp-tools.md#send_agent_message)                                | Never asks   |
| [`start_agent_chat`](https://trigger.dev/docs/mcp-tools.md#start_agent_chat)                                    | Asks first   |
| [`update_session`](https://trigger.dev/docs/mcp-remote-tools.md#update_session)                                 | Asks first   |
| [`write_session_channel`](https://trigger.dev/docs/mcp-tools.md#write_session_channel)                          | Asks first   |

**Alert**

| Tool                                                                                       | Confirmation |
| ------------------------------------------------------------------------------------------ | ------------ |
| [`activate_alert`](https://trigger.dev/docs/mcp-remote-tools.md#activate_alert)            | Asks first   |
| [`create_alert`](https://trigger.dev/docs/mcp-tools.md#create_alert)                       | Asks first   |
| [`create_alert_group`](https://trigger.dev/docs/mcp-remote-tools.md#create_alert_group)    | Asks first   |
| [`delete_alert`](https://trigger.dev/docs/mcp-remote-tools.md#delete_alert)                | Always asks  |
| [`get_alert_details`](https://trigger.dev/docs/mcp-remote-tools.md#get_alert_details)      |              |
| [`list_alert_capabilities`](https://trigger.dev/docs/mcp-tools.md#list_alert_capabilities) |              |
| [`list_alert_channels`](https://trigger.dev/docs/mcp-remote-tools.md#list_alert_channels)  |              |
| [`list_alerts`](https://trigger.dev/docs/mcp-tools.md#list_alerts)                         |              |
| [`resolve_alert`](https://trigger.dev/docs/mcp-tools.md#resolve_alert)                     | Asks first   |
| [`stop_alert`](https://trigger.dev/docs/mcp-remote-tools.md#stop_alert)                    | Asks first   |
| [`ungroup_alert`](https://trigger.dev/docs/mcp-remote-tools.md#ungroup_alert)              | Always asks  |
| [`update_alert`](https://trigger.dev/docs/mcp-remote-tools.md#update_alert)                | Asks first   |

**Webhook**

| Tool                                                                                                          | Confirmation |
| ------------------------------------------------------------------------------------------------------------- | ------------ |
| [`cancel_webhook_waiter`](https://trigger.dev/docs/mcp-remote-tools.md#cancel_webhook_waiter)                 | Asks first   |
| [`generate_webhook_secret`](https://trigger.dev/docs/mcp-tools.md#generate_webhook_secret)                    | Always asks  |
| [`generate_webhook_verify_token`](https://trigger.dev/docs/mcp-remote-tools.md#generate_webhook_verify_token) | Always asks  |
| [`get_task_webhook`](https://trigger.dev/docs/mcp-remote-tools.md#get_task_webhook)                           |              |
| [`get_webhook_delivery`](https://trigger.dev/docs/mcp-tools.md#get_webhook_delivery)                          |              |
| [`get_webhook_endpoint_details`](https://trigger.dev/docs/mcp-tools.md#get_webhook_endpoint_details)          |              |
| [`list_webhook_deliveries`](https://trigger.dev/docs/mcp-tools.md#list_webhook_deliveries)                    |              |
| [`list_webhook_endpoints`](https://trigger.dev/docs/mcp-tools.md#list_webhook_endpoints)                      |              |
| [`list_webhook_waiters`](https://trigger.dev/docs/mcp-remote-tools.md#list_webhook_waiters)                   |              |
| [`pause_webhook_endpoint`](https://trigger.dev/docs/mcp-remote-tools.md#pause_webhook_endpoint)               | Asks first   |
| [`remove_webhook_secret`](https://trigger.dev/docs/mcp-remote-tools.md#remove_webhook_secret)                 | Always asks  |
| [`replay_webhook_delivery`](https://trigger.dev/docs/mcp-tools.md#replay_webhook_delivery)                    | Always asks  |
| [`resume_webhook_endpoint`](https://trigger.dev/docs/mcp-remote-tools.md#resume_webhook_endpoint)             | Asks first   |
| [`search_webhook_endpoints`](https://trigger.dev/docs/mcp-remote-tools.md#search_webhook_endpoints)           |              |
| [`set_webhook_secret`](https://trigger.dev/docs/mcp-tools.md#set_webhook_secret)                              | Always asks  |

## Tools shared with the CLI server

### get\_run\_details

On the remote MCP server, the details include the run's metadata values, cut off after 4,000 characters.

**Example usage:**

- `"What progress did run run_abc123 report in its metadata?"`

### list\_runs

On the remote MCP server, a batch, schedule or bulk action ID that does not start with lowercase `batch_`, `sched_` or `bulk_` is refused.

## Task and schedule tools

### list\_tasks

List the tasks in an environment's current version, like the Tasks page in the dashboard: each task's ID, kind (standard, scheduled, agent, webhook or buffered), file, export name and description, its runs in the last 24 hours by status, and how many are running now. Returns 50 tasks per page, up to 10,000 tasks.

### batch\_trigger\_tasks

Trigger up to 20 runs in one batch, each item with its own task, payload and the same options as `trigger_task`. Returns the batch ID and the run IDs. The approval page shows every item. **Always asks.**

**Example usage:**

- `"Trigger send-email for each of these five users"`

### list\_schedules

List the schedules in an environment, newest first, like the Schedules page in the dashboard: each schedule's task, cron, timezone, active state, next run, and whether it is declarative (defined in code) or imperative. Filter by task, type or text. Also shows how many schedules the project uses of its plan limit.

### get\_schedule\_details

Get one schedule: its task, cron with a description, timezone, active state, the next 5 runs, external ID, deduplication key and the environments it runs in. Use `list_runs` with the schedule ID to see the runs it triggered.

### create\_schedule

Create a schedule that triggers a scheduled task (one defined with `schedules.task`) on a cron, in this environment only. It is active at once. Outside development environments it counts toward the project's schedule limit. **Asks first.**

**Example usage:**

- `"Run daily-report every weekday at 9am New York time in staging"`

### update\_schedule

Change an imperative schedule's cron, timezone, external ID or window. Omitted fields keep their values. Declarative schedules and schedules that also run in another environment can't be changed here. **Asks first.**

### activate\_schedule and deactivate\_schedule

Turn an imperative schedule on or off. An activated schedule triggers again at its next fire time; missed fire times are not run. Runs a schedule already triggered are not affected. **Asks first.**

### delete\_schedule

Delete an imperative schedule so it triggers no more runs. Runs it already triggered are kept. Remove declarative schedules from your code and deploy instead. **Always asks.**

## Run monitoring tools

### list\_run\_tags

List the tags used on runs in an environment, in alphabetical order. Search by part of a tag name, choose how far back to look (the last 7 days by default), and set how many tags to return (up to 100).

**Example usage:**

- `"Which run tags did we use this week?"`
- `"List tags that contain user: from the last 30 days"`

### read\_run\_stream

Read what a run streamed (`output`), or what was sent to one of its input streams (`input`), like the streams on the run page in the dashboard. Without a stream key, lists the run's output stream keys. Returns up to 200 records per call (50 by default) with a cursor for the next ones, and can wait up to 50 seconds for a record. Each record is cut off after 4,000 characters, and one call returns at most 40,000 characters of records. Chat input streams can't be read through the MCP server (open the run in the dashboard to see them). Some runs keep their streams in an older format the MCP server can't read; for those, the tool says so and points you to the dashboard.

**Example usage:**

- `"What did run run_abc123 stream?"`
- `"Show the progress stream of that run"`

### get\_run\_log\_download

Get a link to download a run's full log as a gzip-encoded file (use `curl --compressed`). The link works once, for 60 seconds, and needs no other credentials. Debug events are left out, and very long logs are cut off with a note at the end.

**Example usage:**

- `"Give me a download link for the full log of run run_abc123"`

### search\_logs

Search the logs of an environment, newest first, like the Logs page in the dashboard. Filter by text, level (`TRACE`, `DEBUG`, `INFO`, `WARN`, `ERROR`), task (up to 50), run, and time period (the last day by default, never past your plan's log retention). Pass either `period` or `from` and `to`, not both. Returns up to 100 logs per page. One call keeps searching older logs until the page is full, starts no new read after 10 seconds, and says which part of the time range it searched; when more logs may exist it returns a cursor for the rest. A cursor that does not match the filters is not used, and the reply says the search started again from the newest logs. Messages longer than 500 characters are cut off in the list. Only for organizations that have the Logs page.

**Example usage:**

- `"Show me error logs from the last hour"`
- `"Search the logs for payment declined"`
- `"What did run run_abc123 log?"`

### get\_log

Get one log entry in full, including its attributes, using a log ID from `search_logs`. The message and the attributes are each cut off after 4,000 characters. Only for organizations that have the Logs page.

**Example usage:**

- `"Show me the full details of that error log"`

> [!NOTE]
> Logs and spans contain what your tasks record. For AI SDK calls this includes prompts and model output, unless recording is turned off in the task (for chat agents, `telemetry: { recordUserMessage: false }`, see [Redact chat content from traces](https://trigger.dev/docs/ai-chat/patterns/redacting-telemetry.md)). The MCP server returns the same data the dashboard shows.

### replay\_run\_to\_environment

Replay a run into another environment of the same project, like the replay dialog in the dashboard: a new run of the same task in the target environment (and branch, for preview), with the original payload, metadata, tags, queue, concurrency key and machine. Takes the same overrides as `replay_run`. **Always asks.**

**Example usage:**

- `"Replay run run_abc123 in staging"`

### reset\_run\_idempotency\_key

Clear the idempotency key of a run, so the next trigger with the same key starts a new run instead of returning this one. A run without an idempotency key is refused without asking for approval. **Asks first.**

**Example usage:**

- `"Reset the idempotency key on run run_abc123 so I can trigger it again"`

### update\_run\_metadata

Update the metadata of a run that has not finished. Pass `metadata` to replace it all, or `operations` to change single keys (`set`, `delete`, `append`, `remove`, `increment`), applied in order. An `update` operation replaces all metadata with the object you pass. The approval page lists every operation in order with the new value it writes, so a change too large to show in full (about 64 KB) is refused; the API's own size limit applies too. A change that would leave the metadata as it is is refused without asking for approval. **Asks first.**

**Example usage:**

- `"Set progress to 50 in the metadata of run run_abc123"`

### add\_run\_tags

Add tags to a run. A run can have up to 10 tags of up to 128 characters each. The reply names the tags added, the tags skipped because the run already had them, and any duplicate or blank entries ignored; if the run already has every tag, the call is refused without asking for approval. **Asks first.**

**Example usage:**

- `"Tag run run_abc123 with needs-review"`

### reschedule\_run

Change when a delayed run starts, as a duration like `1h30m` or an ISO 8601 date. A duration is counted from when the approved call runs, not from when it was requested. Runs that are not delayed can't be rescheduled, and are refused without asking for approval. **Asks first.**

**Example usage:**

- `"Push run run_abc123 back by two hours"`

## Batch and waitpoint tools

### list\_batches

List the batches of an environment, newest first, like the Batches page in the dashboard: each batch's status, run count, version, and when it was created and finished. Filter by status and time period.

### get\_batch\_details

Get a batch: its status, run counts, idempotency key, timestamps and run creation errors, then the runs it created with each run's status, task and error. Up to 50 runs per call, with a cursor for the next ones. The runs need the `read:runs` scope.

### list\_waitpoint\_tokens

List the waitpoint tokens of an environment, newest first, like the Waitpoint tokens page in the dashboard: each token's status, when it was created, timed out or completed, its idempotency key and tags. Filter by status, tag, idempotency key and time period.

### get\_waitpoint\_token

Get a waitpoint: its type, status, idempotency key, tags, timeout, when it completed, its output (shortened when long), and the runs that waited on it.

### complete\_waitpoint\_token

Complete a waitpoint that a run is waiting on, as the run page in the dashboard does: complete a token with output (JSON the waiting runs receive), complete it as timed out, or skip a `wait.for` or `wait.until` so it ends now. The waiting runs resume at once, and it can't be undone. A token with more than 10,000 waiting runs, or a store-kept token that 100 or more runs have waited on, must be completed from the dashboard. **Always asks.**

**Example usage:**

- `"Approve the waitpoint token waitpoint_abc123 with { approved: true }"`

## Error tools

### list\_errors

List an environment's error groups, most occurrences first, like the Errors page in the dashboard. Filter by status, task, version, text and time period (the last day by default); occurrence counts are for that period. Outside dev, if you can read deployments, the reply names the current deployed version and whether each group first appeared before or after it.

**Example usage:**

- `"What are the most common errors in prod today?"`

### get\_error\_details

Get one error group: type, message, task, status with its resolve or ignore details, total occurrences, first and last seen, the affected versions, and recent runs that failed with it (the last 7 days by default). Outside dev, if you can read deployments, it also says whether the group first appeared before or after the current deployed version.

### resolve\_error

Mark an error group resolved, like Resolve on the Errors page, optionally with the version the fix ships in. If the error occurs again, the project's error alerts report it as a regression and it becomes unresolved. **Asks first.**

### ignore\_error

Ignore an error group so it sends no error alerts. Optionally stop ignoring after a duration, once it occurs more than a rate per minute, or after a number of further occurrences, whichever comes first. **Asks first.**

### unresolve\_error

Mark a resolved or ignored error group unresolved again, removing its resolution or ignore setting. **Asks first.**

## Bulk action tools

A bulk action cancels or replays many runs at once, like the bulk actions in the dashboard.

### list\_bulk\_actions

List the bulk actions of an environment, newest first, up to 100 per page with a cursor for older ones.

**Example usage:**

- `"Show me recent bulk actions"`

### get\_bulk\_action

Get one bulk action: its type, status, how many runs it selected, succeeded and failed, the filter or run IDs it selected, and when it was created and completed.

**Example usage:**

- `"How far along is bulk action bulk_abc123?"`

### create\_bulk\_action

Cancel or replay runs, selected by up to 500 run IDs or by a filter (status, task, version, tag, queue, machine, region, batch, schedule, bulk action, error, root runs only, and a time range). Root runs only can't be combined with batch or schedule, which always include child runs. A filter field with several values matches runs that have any of them, and every field you set must match. Without a time range, only runs created in the last 7 days are selected; pass `period`, or `from` and `to`, to reach older runs. A run that no longer matches the filter when its batch is processed is skipped. Run IDs that are not in the environment, or that are older than 7 days, are skipped. The approval page shows the action, the environment, every filter value and the time window or every run ID, and how many runs match now. The number may differ by the time the action starts, because runs change status and new runs are indexed. Replaying creates a new run for every selected run, and the new runs consume compute. **Always asks**, whatever its size.

**Example usage:**

- `"Cancel the queued runs of my-task in prod from the last 7 days"`
- `"Replay every run that failed in the last day"`

### abort\_bulk\_action

Stop a bulk action that is still in progress. No new batch of runs starts, but a batch already being processed may finish. Runs it already cancelled stay cancelled, and runs it already replayed keep running. A bulk action that has already finished, or that is not in the environment, is refused without asking for approval. **Asks first.**

**Example usage:**

- `"Stop bulk action bulk_abc123"`

## Queue and concurrency tools

### list\_queues

List the queues and named concurrency limits of an environment, like the Concurrency page in the dashboard: running and queued runs, paused and archived state, and limits with any override. Where queue metrics are available, each queue also shows its scheduling delay, peak backlog and throttling over a period. 25 per page.

### get\_queue\_details

Get one queue in full: running and queued runs, limits and overrides. Where queue metrics are available, also the oldest queue position, the concurrency keys with queued runs, and the backlog and throttling over a period.

### get\_environment\_concurrency

Get an environment's concurrency now, like the header of the Concurrency page: runs running and queued across all queues, the concurrency limit and burst factor, the queued-runs limit per queue, whether the environment is paused and why, and how much of the limit queues have reserved.

### get\_limits

Get the limits that apply to an environment and its organization, like the Limits page in the dashboard: rate limits with the tokens available now, quotas with current usage, and the plan's features.

### pause\_queue and resume\_queue

Pause a queue or named concurrency limit: no new run starts on it until it is resumed. Runs already executing finish normally, and waiting or newly triggered runs stay queued. Deploys do not resume it. Resuming lets its waiting runs start again up to its limits. **Asks first.**

**Example usage:**

- `"Pause the email queue in prod"`

### override\_queue\_concurrency

Override the concurrency limits of a queue or named concurrency limit, replacing the limits set in code until `reset_queue_concurrency`. Pass a limit per key (or for the whole queue), a percent of the environment limit, and/or a total limit across all keys. Neither may exceed the environment limit. Running runs are not stopped. **Asks first.**

### reset\_queue\_concurrency

Remove the concurrency override of a queue or named concurrency limit, restoring the limits set in code. Running runs are not stopped. **Asks first.**

### archive\_queue and unarchive\_queue

Archive a queue that is no longer used, so it is hidden from the queue list; nothing else changes. Only a queue with no waiting or running runs, not paused, without a limit of 0 and not declared by the current deploy can be archived. Unarchiving shows it again. **Always asks.**

### pause\_environment

Pause a whole environment: no new run starts in any of its queues until it is resumed. Runs already executing finish normally; queued and newly triggered runs wait. **Always asks.**

### resume\_environment

Resume a paused environment so queued runs start again. An environment paused because the organization reached its billing limit, or by an administrator, can't be resumed here. **Asks first.**

## Deployment tools

### get\_deployment\_details

Get one deployment as the deployment page shows it: status, version, timings, error, git metadata, who deployed it and the tasks it contains. Pass the `deployment_` ID or the short code from `list_deploys`.

### get\_agent\_details

Get one chat agent as the agent page shows it: its file, config, and its activity over a period (runs and sessions by status, LLM cost and tokens). Use `list_agents` to find the slug.

### promote\_deployment and rollback\_deployment

Make another deployed version the current deployment of an environment, like Promote and Rollback on the Deployments page. New runs use it from then on. Identify it by its short code from `list_deploys`; for preview, pass the branch. **Asks first.**

**Example usage:**

- `"Roll prod back to the previous deployment"`

### redeploy\_deployment

Rebuild a finished deployment (deployed, failed, canceled or timed out) as a new deployment, like Redeploy on the Deployments page: from the same git commit, or from the files uploaded for it. Only recent deployments can be redeployed. By default the new deployment becomes current if its build succeeds and nothing newer is current by then. **Always asks.**

### deploy\_tracked\_branch

Build and deploy the latest commit of the branch tracked for an environment from the connected GitHub repository, like Deploy now in the dashboard. The build runs in the background. **Always asks.**

### cancel\_deployment

Cancel a deployment that is still being built or deployed. It never becomes current, and this can't be undone. **Asks first.**

## Environment and project tools

### list\_environments

List a project's environments (prod, staging, preview and your dev environment) with whether each is paused, its current deployment, the preview branch auto-archive policy and whether your dev CLI is connected.

### list\_branches

List preview branches, or your own development branches, like the Branches pages in the dashboard: archived state, last deployment, when automatic archiving is due and whether the dev CLI is connected. 25 per page.

### create\_branch

Create a preview branch, or a branch of your own dev environment. Each branch is its own environment with its own runs. **Asks first.**

### archive\_branch

Archive a preview branch, or a branch of your own dev environment. It becomes permanently read-only: no runs can be triggered or executed in it. This can't be undone. **Always asks.**

### set\_preview\_auto\_archive

Set or turn off automatic archiving of preview branches: branches are archived a number of days after their last deployment (or creation), except excluded branch names. **Always asks.**

### list\_regions

List the regions this project's runs can execute in, like the Regions page, and which one is the project's default.

### set\_default\_region

Set the project's default region. Runs triggered afterwards in deployed environments without their own region run there. **Asks first.**

### rename\_project

Rename a project. The name must be 3 to 50 characters; its ref and slug don't change. **Always asks.**

### delete\_project

Delete a project. Its schedules stop and its API keys stop working. Queued runs are cancelled when they are picked up, though one may still start. This can't be undone. **Always asks.**

### list\_environment\_variables

List the environment variable names of a project, never their values: for each name, the environments where it is set and whether it is secret there, then the names set in some environments but not others. Environments your role may not read are named but not read. Up to 100 names per call. Only through an OAuth connection with the `read:envvars` scope, which a client must ask for by name.

## Query, dashboard and model tools

### get\_dashboard

Get one custom dashboard in full: its title, description, and every widget with its display settings, grid position and TRQL query.

### list\_query\_history

List the 20 most recent queries run in the organization, newest first, as the Query page's history shows them: title, who ran it and when, scope, time range and the TRQL text.

### update\_dashboard\_widget

Change one widget of a custom dashboard: its title, TRQL query, display or grid position. Fields you leave out keep their values; a new query is checked before saving. **Asks first.**

### update\_dashboard

Rename a custom dashboard or change its description. Its widgets don't change. **Asks first.**

### delete\_dashboard

Delete a custom dashboard and all its widgets for everyone in the organization. This can't be undone. **Always asks.**

### list\_models

List the public LLM model catalogue, as the Models page shows it: each model's ID, provider, context window, prices per 1M tokens, release date and features. Filter by provider or name.

### get\_model

Get one LLM model: its description, context window and pricing tiers, plus this environment's usage of it over the last 7 days (calls, cost, tokens, latency and the tasks that called it).

### get\_model\_usage

List the LLM models this environment called over a period, most calls first: calls, cost, tokens, average latency, tokens per second and cache read rate per model.

## Prompt tools

### get\_prompt

Get a prompt's details (description, type, tags, default model and config, variables, source file, version counts) and resolve one version with its full template. By default it resolves the `current` label; pass a label or a version number to resolve another. Pass variables to also get the rendered text. An active dashboard override always wins over a label, as it does when your code resolves the prompt.

### list\_prompt\_generations

List the LLM generations that used a prompt, newest first, as the prompt's Generations tab shows them: time, run, span, task, model, prompt version, tokens, cost and duration. It doesn't return the generated text; open the run to see that.

## Session tools

### list\_sessions

List the sessions in an environment, newest first, like the Sessions page in the dashboard. Filter by status, type, agent, external ID, tags and creation time. Up to 50 per page.

### get\_session\_details

Get one session: status, agent, type, external ID, tags, metadata, timing, its current run, the runs behind it (newest 50) and the names of its channels.

### read\_session\_transcript

Read a session's saved conversation, as the session's Conversation tab shows it: what the end user sent and what the agent answered. Pages go backward from the newest message. Each message is cut off after 4,000 characters, and one call returns at most 40,000 characters. Sessions whose agent loads its history from its own store have no saved transcript.

### update\_session

Replace a session's tags, its metadata, or both. Omitted fields keep their values; this also works on a closed session. The external ID can't be changed. **Asks first.**

### close\_session

Close a session for good. It accepts no more input and starts no more runs, and its current run is asked to stop. **Asks first.**

### list\_playground\_conversations

List your own recent playground conversations with an agent, like the conversation list on the agent's Playground page. Each shows its title, chat ID and run.

### delete\_playground\_conversation

Delete one of your own playground conversations and its saved messages. The session behind it and its runs are kept. This can't be undone. **Always asks.**

## Alert tools

Inspect and manage monitoring alerts. Alert channels are created and configured in the dashboard; these tools list them and choose existing ones as notifiers. The approval page lists each field a change makes and everything else that goes with it.

### get\_alert\_details

Get one alert: its status, condition, scope, notifiers and expiry, its 20 most recent activity events and, for a group alert, up to 50 members. For those events it also shows how each notification went: delivered, pending, delivering, or failed with the reason, and how many attempts each delivery took. It lists up to 10 deliveries per event and 50 in total. The metric chart from the alert page is not included.

**Parameters:**

- `alertId` (required): the alert's id, from `list_alerts`

**Example usage:**

- `"Why is my queue depth alert firing?"`

### list\_alert\_channels

List the project's alert channels that deliver for the environment, up to 50: each one's `channelId` (the id to pass as a channel notifier), friendly id, name, type, whether it is enabled, the alert and environment types it takes, and its target. Email channels show the address and Slack channels the channel name. Webhook channels show only the host, never the full URL or signing secret. Each channel also shows its latest monitoring alert delivery among the last 200 alert events of the past 30 days.

**Example usage:**

- `"Which channels can my production alerts notify?"`

### update\_alert

Change an alert's name, notifiers or expiry, or an alert group's composite mode. Only the fields you pass change. **Asks first.**

**Parameters:**

- `alertId` (required): the alert's id
- `name`, `notifiers`, `expiresAt` (an ISO 8601 time, or `"none"`), `compositeMode` (`any` or `all`, groups only)

**Example usage:**

- `"Send my queue depth alert to the ops channel instead"`

### stop\_alert

Stop an active alert so it no longer evaluates or notifies. Stopping a group releases its members, which keep running on their own. **Asks first.**

**Example usage:**

- `"Stop the failure rate alert"`

### activate\_alert

Start a stopped, completed or expired alert again, optionally with a new `expiresAt` or `notifiers`. **Asks first.**

**Example usage:**

- `"Turn my queue depth alert back on until Friday"`

### delete\_alert

Delete a stopped, completed or expired alert with its activity history. Deleting a group releases its members. A group left with fewer than two members is deleted too. **Always asks.**

**Example usage:**

- `"Delete the stopped alerts I made for the load test"`

### create\_alert\_group

Combine 2 to 20 alerts into one group alert that notifies when any or all of them need attention. Pass `memberAlertIds` for existing active alerts, or `members` to define new alerts shaped like `create_alert`. **Asks first.**

**Example usage:**

- `"Group my queue alerts into one that notifies the ops channel"`

### ungroup\_alert

Dissolve a group: the group alert and its history are deleted, and every member keeps running on its own. **Always asks.**

**Example usage:**

- `"Ungroup the checkout alerts"`

## Webhook tools

Where the webhook engine is not enabled on the server, `list_webhook_waiters` and the write tools answer that webhooks are not enabled on this server. A pause, resume or secret removal that would change nothing is refused before a confirmation is asked.

### search\_webhook\_endpoints

Search the environment's endpoints, including per-tenant instances, the way the dashboard's endpoint list filters them. Returns up to 50 endpoints per page and the subscriber and source values you can filter by.

**Parameters:**

- `subscribers` (optional): only endpoints one of these tasks or agents subscribes to
- `sources` (optional): only these provider sources, such as `["stripe"]`
- `statuses` (optional, default: `["active"]`): any of `active`, `inactive` and `disabled`
- `search` (optional): text to find in the declared id, tenant id or external ref
- `cursor` (optional): the cursor from a previous call, for the next page

**Example usage:**

- `"Which endpoints does the order task subscribe to?"`
- `"Find the Shopify endpoint for the acme tenant"`

### get\_task\_webhook

Get a webhook task (a task defined with `webhook()`) in the environment's current version: its file path, when it was created, and the endpoints it subscribes to, each with the filter that decides which events reach the task. Lists up to 50 endpoints. Header values in filters are hidden: you see which header a filter tests, not the value it expects. Values of body fields a condition compares with a header are hidden too.

**Parameters:**

- `taskId` (required): the webhook task's id

**Example usage:**

- `"Which endpoints feed the stripe-orders task, and with what filters?"`

### list\_webhook\_waiters

List the runs waiting on an endpoint for a matching event, soonest expiry first. Each waiter shows the waitpoint id the run waits on, its match, its filter and when it expires. Header values in match and filter conditions are hidden: you see which header is tested, not the value it expects. Values of body fields a condition compares with a header are hidden too.

**Parameters:**

- `endpointId` (required): the endpoint's declared id (such as `payments`) or `wh_` id
- `limit` (optional, default: `20`): how many to return, up to 50
- `cursor` (optional): the cursor from a previous call, for the next page

**Example usage:**

- `"Which runs are waiting on the payments webhook?"`

### remove\_webhook\_secret

Remove an endpoint's signing secret, including a replaced secret still accepted during a rotation. Every delivery is then rejected and not recorded until a new secret is set. A source that sends its own secret, such as Notion, adopts the next one it sends. **Always asks.**

**Parameters:**

- `endpointId` (required): the endpoint's declared id (such as `payments`) or `wh_` id

### generate\_webhook\_verify\_token

Generate a new verification token for an endpoint whose source verifies its URL with a GET request, such as Meta's `hub.verify_token`, and return it once. It replaces the current token. **Always asks.**

**Parameters:**

- `endpointId` (required): the endpoint's declared id (such as `payments`) or `wh_` id

**Example usage:**

- `"Set up the WhatsApp webhook's verify token"`

### pause\_webhook\_endpoint

Pause an endpoint. Its URL answers `404` and records nothing, so events the provider sends while it is paused are lost unless the provider retries them. Deliveries already accepted still run. A deploy does not resume it. **Asks first.**

**Parameters:**

- `endpointId` (required): the endpoint's declared id (such as `payments`) or `wh_` id

### resume\_webhook\_endpoint

Resume a paused endpoint so its URL accepts deliveries again. Events sent while it was paused are not recovered. It also reactivates an endpoint that is inactive because the current version no longer declares it: deliveries go to the subscribers of the version that last declared it, until a deploy that still leaves it out makes it inactive again. **Asks first.**

**Parameters:**

- `endpointId` (required): the endpoint's declared id (such as `payments`) or `wh_` id

**Example usage:**

- `"Pause the Stripe webhook while I fix the order task"`

### cancel\_webhook\_waiter

Cancel a waiter on an endpoint. Its waitpoint is completed with a `WebhookWaiterCancelledError`, so every run waiting on it resumes with that error: `webhooks.waiter.wait` returns `{ ok: false }` and `.unwrap()` throws it. No event is delivered and it cannot be undone. If a delivery matched the waiter first, nothing is cancelled. Needs the `write:waitpoints` scope. **Asks first.**

**Parameters:**

- `endpointId` (required): the endpoint's declared id (such as `payments`) or `wh_` id
- `waiterId` (required): the waiter's `waitpoint_` id, from `list_webhook_waiters`

**Example usage:**

- `"Cancel the waiter that is holding the order run on the payments webhook"`
