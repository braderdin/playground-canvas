# Reference: trigger_dev_docs_logging
> Source: https://trigger.dev/docs/logging.md | Category: Modern_Web_JS_Runners

---
title: "Logging, tracing & metrics"
description: "How to use the built-in logging, tracing, and metrics system."
url: "https://trigger.dev/docs/logging"
last_updated: 2026-11-30
section: "Documentation"
group: "Writing tasks"
related:
  - title: "Writing tasks: Overview"
    url: "https://trigger.dev/docs/writing-tasks-introduction"
    rel: previous
  - title: "Errors & Retrying"
    url: "https://trigger.dev/docs/errors-retrying"
    rel: next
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
  - title: "Idempotency"
    url: "https://trigger.dev/docs/idempotency"
    rel: sibling
---

# Logging, tracing & metrics

> How to use the built-in logging, tracing, and metrics system.

\[Dashboard: The trace of a finished parent-task run on the run page: the span tree on the left and the timeline on the right, with a duration scale along the top (0ms to 19.3s). Under parent-task (Root, Completed) are Attempt 1 and run(), then the run's logs: "Parent task payload", a warning "You've been warned", "This is the parent task context", "This is an info message" and an error "This is an error message", each a dot on the timeline. Then wait.for() 6 seconds, and triggerAndWait() child-task with the child-task run nested inside it (Completed, its own Attempt 1, run(), a log, wait.for() 10 seconds and "Child task finished"). Last come the log "Child task response" and a trigger() span. Spans are bars on the timeline labelled with their durations.]

The run log shows you exactly what happened in every run of your tasks. It is comprised of logs, traces and spans.

## Logs

You can use `console.log()`, `console.error()`, etc as normal and they will be shown in your run log. This is the standard function so you can use it as you would in any other JavaScript or TypeScript code. Logs from any functions/packages will also be shown.

### logger

We recommend that you use our `logger` object which creates structured logs. Structured logs will make it easier for you to search the logs to quickly find runs.

To search the logs from every run in an environment, use the [Logs page](https://trigger.dev/docs/observability/logs.md) in the dashboard.

```ts /trigger/logging.ts
import { task, logger } from "@trigger.dev/sdk";

export const loggingExample = task({
  id: "logging-example",
  run: async (payload: { data: Record<string, string> }) => {
    //the first parameter is the message, the second parameter must be a key-value object (Record<string, unknown>)
    logger.debug("Debug message", payload.data);
    logger.log("Log message", payload.data);
    logger.info("Info message", payload.data);
    logger.warn("You've been warned", payload.data);
    logger.error("Error message", payload.data);
  },
});
```

## Tracing and spans

Tracing is a way to follow the flow of your code. It's very useful for debugging and understanding how your code is working, especially with long-running or complex tasks.

Trigger.dev uses OpenTelemetry tracing under the hood. With automatic tracing for many things like task triggering, task attempts, HTTP requests, and more.

| Name          | Description                      |
| :------------ | :------------------------------- |
| Task triggers | Task triggers                    |
| Task attempts | Task attempts                    |
| HTTP requests | HTTP requests made by your code. |

### Adding instrumentations

\[Dashboard: The run page for a finished fetch-todos run with a GET span selected. The trace shows fetch-todos (Root, Completed), Attempt 1 and run(), then two GET spans recorded automatically for the run's HTTP requests and the log "Fetched todo", each with its bar or dot on the timeline. On the right the span inspector for the selected GET shows Completed, its Started and Finished times (147 milliseconds apart), the Message (GET) with a Copy link, and the Properties as JSON: the request method, the response status code 200, the URL and the server address and port.]

You can [add instrumentations](https://trigger.dev/docs/config/config-file.md#instrumentations) to trace libraries like Prisma, HTTP clients or OpenAI automatically. The run above shows HTTP requests traced this way.

### Add custom traces

If you want to add custom traces to your code, you can use the `logger.trace` function. It will create a new OTEL trace and you can set attributes on it.

```ts
import { logger, task } from "@trigger.dev/sdk";

export const customTrace = task({
  id: "custom-trace",
  run: async (payload) => {
    //you can wrap code in a trace, and set attributes
    const user = await logger.trace("fetch-user", async (span) => {
      span.setAttribute("user.id", "1");

      //...do stuff

      //you can return a value
      return {
        id: "1",
        name: "John Doe",
        fetchedAt: new Date(),
      };
    });

    const usersName = user.name;
  },
});
```

## Metrics

Trigger.dev collects system and runtime metrics automatically for deployed tasks, and provides an API for recording custom metrics using OpenTelemetry.

You can view metrics in the [Dashboards](https://trigger.dev/docs/observability/dashboards.md), query them with [TRQL](https://trigger.dev/docs/observability/query.md), and export them to external services via [telemetry exporters](https://trigger.dev/docs/config/config-file.md#telemetry-exporters).

### Custom metrics API

Import `otel` from `@trigger.dev/sdk` and use the standard OpenTelemetry Metrics API to create custom instruments.

Create instruments **at module level** (outside the task `run` function) so they are reused across runs:

```ts /trigger/metrics.ts
import { task, logger, otel } from "@trigger.dev/sdk";

// Create a meter — instruments are created once at module level
const meter = otel.metrics.getMeter("my-app");

const itemsProcessed = meter.createCounter("items.processed", {
  description: "Total number of items processed",
  unit: "items",
});

const itemDuration = meter.createHistogram("item.duration", {
  description: "Time spent processing each item",
  unit: "ms",
});

const queueDepth = meter.createUpDownCounter("queue.depth", {
  description: "Current queue depth",
  unit: "items",
});

export const processQueue = task({
  id: "process-queue",
  run: async (payload: { items: string[] }) => {
    queueDepth.add(payload.items.length);

    for (const item of payload.items) {
      const start = performance.now();

      // ... process item ...

      const elapsed = performance.now() - start;

      itemsProcessed.add(1, { "item.type": "order" });
      itemDuration.record(elapsed, { "item.type": "order" });
      queueDepth.add(-1);
    }

    logger.info("Queue processed", { count: payload.items.length });
  },
});
```

#### Available instrument types

| Instrument    | Method                        | Use case                                                         |
| :------------ | :---------------------------- | :--------------------------------------------------------------- |
| Counter       | `meter.createCounter()`       | Monotonically increasing values (items processed, requests sent) |
| Histogram     | `meter.createHistogram()`     | Distributions of values (durations, sizes)                       |
| UpDownCounter | `meter.createUpDownCounter()` | Values that go up and down (queue depth, active connections)     |

All instruments accept optional attributes when recording values. Attributes let you break down metrics by dimension (e.g., by item type, status, or region).

### Automatic system and runtime metrics

Trigger.dev automatically collects the following metrics for deployed tasks. No configuration is needed. Requires SDK version **4.4.1 or later**.

| Metric name                     | Type    | Unit    | Description                  |
| :------------------------------ | :------ | :------ | :--------------------------- |
| `process.cpu.utilization`       | gauge   | ratio   | Process CPU usage (0-1)      |
| `process.cpu.time`              | counter | seconds | CPU time consumed            |
| `process.memory.usage`          | gauge   | bytes   | Process memory usage         |
| `nodejs.event_loop.utilization` | gauge   | ratio   | Event loop utilization (0-1) |
| `nodejs.event_loop.delay.p95`   | gauge   | seconds | Event loop delay p95         |
| `nodejs.event_loop.delay.max`   | gauge   | seconds | Event loop delay max         |
| `nodejs.heap.used`              | gauge   | bytes   | V8 heap used                 |
| `nodejs.heap.total`             | gauge   | bytes   | V8 heap total                |

> [!NOTE]
> In dev mode (`trigger dev`), the `process.*` and `nodejs.*` metrics above are collected, along with custom metrics.

### Context attributes

All metrics (both automatic and custom) are tagged with run context so you can filter and group them:

- `run_id` — the run that produced the metric
- `task_identifier` — the task slug
- `attempt_number` — the attempt number
- `machine_name` — the machine preset (e.g., `small-1x`)
- `worker_version` — the deployed worker version
- `environment_type` — `PRODUCTION`, `STAGING`, `DEVELOPMENT`, or `PREVIEW`

### Querying metrics

Use [TRQL](https://trigger.dev/docs/observability/query.md) to query metrics data. For example, to see average CPU utilization over time:

```sql
SELECT
  timeBucket(),
  avg(value) AS avg_cpu
FROM metrics
WHERE metric_name = 'process.cpu.utilization'
GROUP BY timeBucket
ORDER BY timeBucket
LIMIT 1000
```

See the [Query page](https://trigger.dev/docs/observability/query.md#metrics-table-columns) for the full `metrics` table schema.

### Exporting metrics

You can send metrics to external observability services (Axiom, Honeycomb, Datadog, etc.) by configuring [telemetry exporters](https://trigger.dev/docs/config/config-file.md#telemetry-exporters) in your `trigger.config.ts`.
