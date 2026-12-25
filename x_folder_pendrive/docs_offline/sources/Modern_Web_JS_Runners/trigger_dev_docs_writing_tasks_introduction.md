# Reference: trigger_dev_docs_writing_tasks_introduction
> Source: https://trigger.dev/docs/writing-tasks-introduction.md | Category: Modern_Web_JS_Runners

---
title: "Writing tasks: Overview"
description: "Tasks are the core of Trigger.dev. They are long-running processes that are triggered by events."
url: "https://trigger.dev/docs/writing-tasks-introduction"
last_updated: 2026-09-18
section: "Documentation"
group: "Writing tasks"
related:
  - title: "Agent rules"
    url: "https://trigger.dev/docs/mcp-agent-rules"
    rel: previous
  - title: "Logging, tracing & metrics"
    url: "https://trigger.dev/docs/logging"
    rel: next
  - title: "Errors & Retrying"
    url: "https://trigger.dev/docs/errors-retrying"
    rel: sibling
  - title: "Wait: Overview"
    url: "https://trigger.dev/docs/wait"
    rel: sibling
  - title: "Wait for"
    url: "https://trigger.dev/docs/wait-for"
    rel: sibling
  - title: "Wait until"
    url: "https://trigger.dev/docs/wait-until"
    rel: sibling
  - title: "Human-in-the-loop approvals with wait tokens"
    url: "https://trigger.dev/docs/wait-for-token"
    rel: sibling
  - title: "Queues"
    url: "https://trigger.dev/docs/queues"
    rel: sibling
  - title: "Concurrency"
    url: "https://trigger.dev/docs/concurrency"
    rel: sibling
  - title: "Versioning"
    url: "https://trigger.dev/docs/versioning"
    rel: sibling
  - title: "Machines"
    url: "https://trigger.dev/docs/machines"
    rel: sibling
  - title: "Named machines"
    url: "https://trigger.dev/docs/named-machines"
    rel: sibling
---

# Writing tasks: Overview

> Tasks are the core of Trigger.dev. They are long-running processes that are triggered by events.

Before digging deeper into the details of writing tasks, you should read the [fundamentals of tasks](https://trigger.dev/docs/tasks/overview.md) to understand what tasks are and how they work.

## Writing tasks

| Topic                                                                   | Description                                                                                         |
| :---------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------- |
| [Logging](https://trigger.dev/docs/logging.md)                          | View and send logs and traces from your tasks.                                                      |
| [Errors & retrying](https://trigger.dev/docs/errors-retrying.md)        | How to deal with errors and write reliable tasks.                                                   |
| [Wait](https://trigger.dev/docs/wait.md)                                | Wait for periods of time or for external events to occur before continuing.                         |
| [Queues](https://trigger.dev/docs/queues.md)                            | Control the order your runs execute in.                                                             |
| [Concurrency](https://trigger.dev/docs/concurrency.md)                  | Limit how many runs execute at once: per task, per tenant, or shared across tasks.                  |
| [Realtime notifications](https://trigger.dev/docs/realtime/overview.md) | Send realtime notifications from your task that you can subscribe to from your backend or frontend. |
| [Versioning](https://trigger.dev/docs/versioning.md)                    | How versioning works.                                                                               |
| [Machines](https://trigger.dev/docs/machines.md)                        | Configure the CPU and RAM of the machine your task runs on                                          |
| [Idempotency](https://trigger.dev/docs/idempotency.md)                  | Protect against mutations happening twice.                                                          |
| [Replaying](https://trigger.dev/docs/replaying.md)                      | You can replay a single task or many at once with a new version of your code.                       |
| [Max duration](https://trigger.dev/docs/runs/max-duration.md)           | Set a maximum duration for your task to run.                                                        |
| [Tags](https://trigger.dev/docs/tags.md)                                | Tags allow you to easily filter runs in the dashboard and when using the SDK.                       |
| [Metadata](https://trigger.dev/docs/runs/metadata.md)                   | Attach a small amount of data to a run and update it as the run progresses.                         |
| [Usage](https://trigger.dev/docs/run-usage.md)                          | Get compute duration and cost from inside a run, or for a specific block of code.                   |
| [Context](https://trigger.dev/docs/context.md)                          | Access the context of the task run.                                                                 |
| [Bulk actions](https://trigger.dev/docs/bulk-actions.md)                | Run actions on many task runs at once.                                                              |
| [Priority](https://trigger.dev/docs/runs/priority.md)                   | Specify a priority when triggering a task.                                                          |
| [Hidden tasks](https://trigger.dev/docs/hidden-tasks.md)                | Create tasks that are not exported from your trigger files but can still be executed.               |

## Our library of examples, guides and projects

- [Walkthrough guides](https://trigger.dev/docs/guides/introduction.md): Detailed guides for setting up Trigger.dev with popular frameworks and services, including
  Next.js, Remix, Supabase and more.
- [Example tasks](https://trigger.dev/docs/guides/introduction.md#example-tasks): Task code you can copy and paste to use in your own projects, including OpenAI, Vercel AI SDK,
  Deepgram, FFmpeg, Puppeteer, Supabase and more.
- [Receiving webhooks](https://trigger.dev/docs/webhooks/providers.md): Receive webhooks from more than 40 providers, including Stripe, GitHub, Firecrawl and Supabase,
  on hosted endpoints.
- [Example projects](https://trigger.dev/docs/guides/introduction.md#example-projects): Full-stack projects demonstrating how to use Trigger.dev. Fork them in GitHub as a starting
  point for your own projects.
