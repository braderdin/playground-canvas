# Reference: trigger_dev_docs_tasks_scheduled
> Source: https://trigger.dev/docs/tasks/scheduled.md | Category: Modern_Web_JS_Runners

---
title: "Scheduled tasks (cron)"
description: "A task that is triggered on a recurring schedule using cron syntax."
url: "https://trigger.dev/docs/tasks/scheduled"
last_updated: 2026-12-16
section: "Documentation"
group: "Fundamentals"
related:
  - title: "schemaTask"
    url: "https://trigger.dev/docs/tasks/schemaTask"
    rel: previous
  - title: "Triggering"
    url: "https://trigger.dev/docs/triggering"
    rel: next
  - title: "Tasks: Overview"
    url: "https://trigger.dev/docs/tasks/overview"
    rel: sibling
  - title: "Runs"
    url: "https://trigger.dev/docs/runs"
    rel: sibling
  - title: "API keys"
    url: "https://trigger.dev/docs/apikeys"
    rel: sibling
  - title: "Custom API key access"
    url: "https://trigger.dev/docs/apikeys/custom-access"
    rel: sibling
  - title: "Leaked API keys"
    url: "https://trigger.dev/docs/apikeys/leaked-keys"
    rel: sibling
  - title: "OpenID Connect (OIDC)"
    url: "https://trigger.dev/docs/oidc"
    rel: sibling
  - title: "Connect to AWS"
    url: "https://trigger.dev/docs/oidc/aws"
    rel: sibling
  - title: "Connect to Microsoft Azure"
    url: "https://trigger.dev/docs/oidc/azure"
    rel: sibling
  - title: "Connect to Google Cloud"
    url: "https://trigger.dev/docs/oidc/gcp"
    rel: sibling
  - title: "Connect to Anthropic"
    url: "https://trigger.dev/docs/oidc/anthropic"
    rel: sibling
---

# Scheduled tasks (cron)

> A task that is triggered on a recurring schedule using cron syntax.

> [!NOTE]
> Scheduled tasks are only for recurring tasks. If you want to trigger a one-off task at a future
> time, you should [use the delay option](https://trigger.dev/docs/triggering.md#delay).

## Defining a scheduled task

This task will run when any of the attached schedules trigger. They have a predefined payload with some useful properties:

```ts
import { schedules } from "@trigger.dev/sdk";

export const firstScheduledTask = schedules.task({
  id: "first-scheduled-task",
  run: async (payload) => {
    //when the task was scheduled to run
    //note this will be slightly different from new Date() because it takes a few ms to run the task
    console.log(payload.timestamp); //is a Date object

    //when the task was last run
    //this can be undefined if it's never been run
    console.log(payload.lastTimestamp); //is a Date object or undefined

    //the timezone the schedule was registered with, defaults to "UTC"
    //this is in IANA format, e.g. "America/New_York"
    //See the full list here: https://cloud.trigger.dev/timezones
    console.log(payload.timezone); //is a string

    //If you want to output the time in the user's timezone do this:
    const formatted = payload.timestamp.toLocaleString("en-US", {
      timeZone: payload.timezone,
    });

    //the schedule id (you can have many schedules for the same task)
    //using this you can remove the schedule, update it, etc
    console.log(payload.scheduleId); //is a string

    //you can optionally provide an external id when creating the schedule
    //usually you would set this to a userId or some other unique identifier
    //this can be undefined if you didn't provide one
    console.log(payload.externalId); //is a string or undefined

    //the next 10 dates this task is scheduled to run
    console.log(payload.upcoming); //is an array of Date objects
  },
});
```

You can see from the comments that the payload has several useful properties:

- `timestamp` - the time the task was scheduled to run, as a UTC date.
- `lastTimestamp` - the time the task was last run, as a UTC date.
- `timezone` - the timezone the schedule was registered with, defaults to "UTC". In IANA format, e.g. "America/New\_York".
- `scheduleId` - the id of the schedule that triggered the task
- `type` - the type of schedule, either "DECLARATIVE" (defined with the `cron` property on your task) or "IMPERATIVE" (created with `schedules.create` or in the dashboard)
- `externalId` - the external id you (optionally) provided when creating the schedule
- `upcoming` - the next 10 times the task is scheduled to run

> [!NOTE]
> This task will NOT get triggered on a schedule until you attach a schedule to it. Read on for how
> to do that.

Like all tasks they have a [maxDuration](https://trigger.dev/docs/runs/max-duration.md), they should be placed inside a [/trigger folder](https://trigger.dev/docs/config/config-file.md), and you [can configure them](https://trigger.dev/docs/tasks/overview.md#defining-a-task).

You can set a [TTL](https://trigger.dev/docs/runs.md#time-to-live-ttl) on a scheduled task to automatically expire runs that aren't dequeued in time. This is useful when a schedule fires while the previous run is still executing - rather than queueing up stale runs, they'll expire:

```ts
export const frequentTask = schedules.task({
  id: "frequent-task",
  ttl: "5m",
  run: async (payload) => {
    //...
  },
});
```

## How to attach a schedule

Now that we've defined a scheduled task, we need to define when it will actually run. To do this we need to attach one or more schedules.

There are two ways of doing this:

- **Declarative:** defined on your `schedules.task`. They sync when you run the dev command or deploy.
- **Imperative:** created from the dashboard or by using the imperative SDK functions like `schedules.create()`.

> [!NOTE]
> A scheduled task can have multiple schedules attached to it, including a declarative schedule
> and/or many imperative schedules.

### Declarative schedules

These sync when you run the [dev](https://trigger.dev/docs/cli-dev-commands.md) or [deploy](https://trigger.dev/docs/cli-deploy-commands.md) commands.

To create them you add the `cron` property to your `schedules.task()`. This property is optional and is only used if you want to add a declarative schedule to your task:

```ts
export const firstScheduledTask = schedules.task({
  id: "first-scheduled-task",
  //every two hours (UTC timezone)
  cron: "0 */2 * * *",
  run: async (payload, { ctx }) => {
    //do something
  },
});
```

If you use a string it will be in UTC. Alternatively, you can specify a timezone like this:

```ts
export const secondScheduledTask = schedules.task({
  id: "second-scheduled-task",
  cron: {
    //5am every day Tokyo time
    pattern: "0 5 * * *",
    timezone: "Asia/Tokyo",
    //optional, defaults to all environments
    //possible values are "PRODUCTION", "STAGING", "PREVIEW" and "DEVELOPMENT"
    environments: ["PRODUCTION", "STAGING"],
  },
  run: async (payload) => {},
});
```

When you run the [dev](https://trigger.dev/docs/cli-dev-commands.md) or [deploy](https://trigger.dev/docs/cli-deploy-commands.md) commands, declarative schedules will be synced. If you add, delete or edit the `cron` property it will be updated when you run these commands. You can view your synced schedules in the dashboard: open the task on the Tasks page and check its "Schedules" tab.

### Imperative schedules

Alternatively you can explicitly attach schedules to a `schedules.task`. You can do this in the dashboard from the scheduled task's page by pressing the "Create schedule" button, or you can use the SDK to create schedules.

The advantage of imperative schedules is that they can be created dynamically, for example, you could create a schedule for each user in your database. They can also be activated, disabled, edited, and deleted without deploying new code by using the SDK or dashboard.

To use imperative schedules you need to do two things:

1. Define a task in your code using `schedules.task()`.
2. Attach 1+ schedules to the task either using the dashboard or the SDK.

## Spreading runs with windows

When many schedules share the same cron pattern, such as a daily `0 9 * * *`, they all fire at the same time and load your downstream systems as well as ours. A **window** spreads those runs out: each schedule is assigned a stable time within the window after its cron time, so the load is smoothed while each schedule keeps firing at a predictable, repeatable moment. New schedules use a [60-minute window by default](https://trigger.dev/docs/tasks/scheduled.md#default-window).

The assigned time is deterministic. A given schedule always lands at the same offset for a given interval, so runs don't jump around between occurrences. And you can always see exactly when the next run will start.

Set a `window` as either:

- **An absolute duration** in whole minutes or hours, up to 24 hours: `"30m"`, `"2h"`, `"24h"`. Absolute windows are capped at the next cron time, so a run is never delayed past its following occurrence.
- **A percentage** of the interval between runs: `"30%"`, `"100%"`. A `"50%"` window on an hourly schedule spreads runs across the first 30 minutes of each hour.

Set `"0m"` (or `"0%"`) for no spreading — the run fires at its exact cron time. This also overrides the [default window](https://trigger.dev/docs/tasks/scheduled.md#default-window).

Declarative schedules set the window on the `cron` object:

```ts
export const dailyReport = schedules.task({
  id: "daily-report",
  cron: {
    pattern: "0 0 * * *",
    // spread this run across the 30 minutes after midnight
    window: "30m",
  },
  run: async (payload) => {},
});
```

Imperative schedules set it when creating or updating a schedule, either in the dashboard form or through the SDK:

```ts
const createdSchedule = await schedules.create({
  task: dailyReport.id,
  cron: "0 0 * * *",
  window: "30m",
  deduplicationKey: "user_123456-daily-report",
});
```

> [!NOTE]
> The payload `timestamp` and `upcoming` values are always the nominal cron times, not the assigned
> times. When you retrieve a schedule, `nextRun` is the nominal cron time and `nextRunEffectiveAt`
> is the assigned time the run will actually start.

### Default window

New schedules get a default 60-minute window unless you set one, so each run starts at a stable time within the hour after its cron time. Like any absolute window, it's capped at the next cron time: a schedule that runs every 15 minutes is spread across those 15 minutes.

To opt a new schedule out of the default window, set `window: "0m"`.

## Supported cron syntax

```
*    *    *    *    *
┬    ┬    ┬    ┬    ┬
│    │    │    │    |
│    │    │    │    └ day of week (0 - 7, 1L - 7L) (0 or 7 is Sun)
│    │    │    └───── month (1 - 12)
│    │    └────────── day of month (1 - 31, L)
│    └─────────────── hour (0 - 23)
└──────────────────── minute (0 - 59)
```

"L" means the last. In the "day of week" field, 1L means the last Monday of the month. In the "day of month" field, L means the last day of the month.

We do not support seconds in the cron syntax.

## When schedules won't trigger

There are two situations when a scheduled task won't trigger:

- For Dev environments scheduled tasks will only trigger if you're running the dev CLI.
- For Staging/Production environments scheduled tasks will only trigger if the task is in the current deployment (latest version). We won't trigger tasks from previous deployments.

## Attaching schedules in the dashboard

You need to attach a schedule to a task before it will run on a schedule. You can attach imperative schedules in the dashboard:

> [!NOTE]
> **The Schedules page has moved.** There is no longer a standalone "Schedules" page in the
> sidebar. Schedules now live on the Tasks page: open a scheduled task to create, view, edit,
> enable/disable, and delete its schedules. The old `/schedules` URL redirects to the Tasks page.
>
> The scheduled task must already exist first — define it in your code with `schedules.task()` and
> sync it to the environment by running the [dev](https://trigger.dev/docs/cli-dev-commands.md) or
> [deploy](https://trigger.dev/docs/cli-deploy-commands.md) command so it appears on the Tasks page. A project with no tasks
> yet will only show the deploy onboarding.

### 1. Open the scheduled task

In the sidebar select the "Tasks" page, then select the scheduled task you want to attach a
schedule to (scheduled tasks have a clock icon, and you can filter the list to Scheduled).

\[Dashboard: The Tasks page in the dashboard, in Development, with Tasks selected at the top of the side menu. Above the list: a Search tasks field, a filter for the task type (All, then icons for agent, standard, scheduled (a clock) and webhook tasks) and the New task button. The table lists each task's ID with its type icon, its Type (Standard or Scheduled), File, Running count and a 24-hour activity chart. The example tasks are child-task, create-embedding-for-post, first-scheduled-task (Scheduled), hello-world and parent-task.]

### 2. Create your schedule

On the task's Schedules tab, press the "Create schedule" button.

\[Dashboard: A scheduled task's page in the dashboard, for first-scheduled-task. The header shows a clock icon, the task's name, "Scheduled task", its version and how many runs are running and queued, with Watch, View runs and Test task buttons on the right. Below are the Runs, Queue and Schedules tabs; Schedules is open. It has a Create schedule button and a table with one imperative schedule: cron 0 9 \* \* \* in UTC, the next run tomorrow at 9:00, enabled. A bar at the bottom reads "You've used 1/10 of your schedules" with an Upgrade button. On the right, a rail lists the task's details and execution settings.]

Fill in the form, starting with the CRON pattern (1). "Next 5 runs" (2) shows the next times the
pattern matches. Press "Create schedule" (3) when you're done.

\[Dashboard: The New schedule dialog, titled "New schedule for first-scheduled-task", opened with the Create schedule button on a scheduled task's page. On the left: a "Describe your schedule using natural language" box with a Generate button, the CRON pattern (UTC) field containing 0 9 \* \* \* with "Valid pattern: At 09:00 AM." under it, Timezone (UTC), an optional Window, the Environment (Development), an optional External ID and an optional Deduplication key. On the right, "Next 5 runs" lists the next five runs at 9:00 am on consecutive days. Cancel and Create schedule buttons are at the bottom. Marked 1: cron, 2: next runs, 3: create.]

The form creates a schedule for the task you opened it from. These are the options:

| Name              | Description                                                                                                                                                     |
| ----------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Cron pattern      | The schedule in cron format. You can also describe it in natural language and press "Generate" to fill this in.                                                 |
| Timezone          | The timezone the schedule will run in. Defaults to "UTC"                                                                                                        |
| Window            | An optional [window](https://trigger.dev/docs/tasks/scheduled.md#spreading-runs-with-windows) to spread runs after their cron time, e.g. `30m`, `2h`, or `50%`. |
| External id       | An optional external id, usually you'd use a userId.                                                                                                            |
| Deduplication key | An optional deduplication key. If you pass the same value, it will update rather than create. Scoped per project, not per environment.                          |
| Environment       | The schedule is created in the environment you are viewing.                                                                                                     |

## Managing schedules in the dashboard

Open the scheduled task and switch to the "Schedules" tab to see every schedule attached to it — both declarative and imperative — with its type, cron pattern, external id, next and last run, and status.

Click a schedule to open the inspector, where you can **enable/disable**, **edit**, or **delete** imperative schedules without deploying new code. Declarative schedules are managed in your code, so they can't be edited or deleted from here.

To check your schedules outside the dashboard, use [`schedules.list()`](https://trigger.dev/docs/tasks/scheduled.md#listing-schedules) or the remote MCP server's [`list_schedules`](https://trigger.dev/docs/mcp-remote-tools.md#list_schedules) tool. Both return each schedule's status and next run.

## Attaching schedules with the SDK

You call `schedules.create()` to create a schedule from your code. Here's the simplest possible example:

```ts
const createdSchedule = await schedules.create({
  //The id of the scheduled task you want to attach to.
  task: firstScheduledTask.id,
  //The schedule in cron format.
  cron: "0 0 * * *",
  //this is required, it prevents you from creating duplicate schedules. It will update the schedule if it already exists.
  deduplicationKey: "my-deduplication-key",
});
```

> [!NOTE]
> The `task` id must be a task that you defined using `schedules.task()`.

You can create many schedules with the same `task`, `cron`, and `externalId` but only one with the same `deduplicationKey`.

> [!NOTE]
> The deduplication key is **per project**, not per environment. Creating a schedule with a key that is already used in another environment of the project fails with a validation error. For fixed schedules, prefer **declarative** (cron on the task). If using imperative across environments, use a different deduplication key per environment (e.g. include the env name in the key).

This means you can have thousands of schedules attached to a single task, but only one schedule per `deduplicationKey`. Here's an example with all the options:

```ts
const createdSchedule = await schedules.create({
  //The id of the scheduled task you want to attach to.
  task: firstScheduledTask.id,
  //The schedule in cron format.
  cron: "0 0 * * *",
  // Optional, it defaults to "UTC". In IANA format, e.g. "America/New_York".
  // In this case, the task will run at midnight every day in New York time.
  // If you specify a timezone it will automatically work with daylight saving time.
  timezone: "America/New_York",
  //Optionally, you can specify your own IDs (like a user ID) and then use it inside the run function of your task.
  //This allows you to have per-user cron tasks.
  externalId: "user_123456",
  //You can only create one schedule with this key.
  //If you use it twice, the second call will update the schedule.
  //This is useful because you don't want to create duplicate schedules for a user.
  deduplicationKey: "user_123456-todo_reminder",
});
```

See [the SDK reference](https://trigger.dev/docs/management/schedules/create.md) for full details.

### Dynamic schedules (or multi-tenant schedules)

By using the `externalId` you can have schedules for your users. This is useful for things like reminders, where you want to have a schedule for each user.

A reminder task:

```ts /trigger/reminder.ts
import { schedules } from "@trigger.dev/sdk";

//this task will run when any of the attached schedules trigger
export const reminderTask = schedules.task({
  id: "todo-reminder",
  run: async (payload) => {
    if (!payload.externalId) {
      throw new Error("externalId is required");
    }

    //get user using the externalId you used when creating the schedule
    const user = await db.getUser(payload.externalId);

    //send a reminder email
    await sendReminderEmail(user);
  },
});
```

Then in your backend code, you can create a schedule for each user:

```ts Next.js API route
import { reminderTask } from "~/trigger/reminder";

//app/reminders/route.ts
export async function POST(request: Request) {
  //get the JSON from the request
  const data = await request.json();

  //create a schedule for the user
  const createdSchedule = await schedules.create({
    task: reminderTask.id,
    //8am every day
    cron: "0 8 * * *",
    //the user's timezone
    timezone: data.timezone,
    //the user id
    externalId: data.userId,
    //this makes it impossible to have two reminder schedules for the same user
    deduplicationKey: `${data.userId}-reminder`,
  });

  //return a success response with the schedule
  return Response.json(createdSchedule);
}
```

You can also retrieve, list, delete, deactivate and re-activate schedules using the SDK. More on that later.

## Testing schedules

You can test a scheduled task in the dashboard. Note that the `scheduleId` will always come through as `sched_1234` to the run.

> [!WARNING]
> When you trigger a scheduled task with a plain JSON payload — such as `trigger.dev tasks trigger`
> or an MCP tool — `timestamp` and `lastTimestamp` arrive as ISO strings instead of `Date` objects.
> The dashboard test sends `Date` objects, and `tasks.trigger()` preserves any `Date` objects you
> pass via SuperJSON. Test scheduled tasks from the dashboard, pass `Date` values with
> `tasks.trigger()`, or convert string inputs while preserving an absent `lastTimestamp`
> (`new Date(payload.timestamp)` and `payload.lastTimestamp ? new Date(payload.lastTimestamp) : undefined`).

> [!NOTE]
> There is no longer a standalone "Test" page in the sidebar. You test a task from the task itself —
> open it on the Tasks page and press the "Test task" button.

### 1. Open the test page for your task

On the "Tasks" page, open your scheduled task and press the "Test task" button.
\[Dashboard: A scheduled task's page in the dashboard, for first-scheduled-task. The header shows a clock icon, the task's name, "Scheduled task", its version and how many runs are running and queued, with Watch, View runs and Test task buttons on the right. Below are the Runs, Queue and Schedules tabs; Schedules is open. It has a Create schedule button and a table with one imperative schedule: cron 0 9 \* \* \* in UTC, the next run tomorrow at 9:00, enabled. A bar at the bottom reads "You've used 1/10 of your schedules" with an Upgrade button. On the right, a rail lists the task's details and execution settings.]

### 2. Run the test

Fill in the form (1). You can select from a recent run (2) to pre-populate the fields. Press "Run
test" (3) when you're ready.

\[Dashboard: A scheduled task's test page in the dashboard, for first-scheduled-task in Development. Under the task's name are the schedule payload fields: Timestamp UTC (2026/11/25, 09:00:00 AM) with a Now button, Last timestamp UTC (2026/11/24, 09:00:00 AM) with Now and Clear, Timezone (UTC) and an empty External ID. Below a divider are the run options, starting with Machine (small-1x), with more further down the page. Templates and Recent runs are at the top right. At the bottom: "This test will run in Development", a button to save a template and the Run test button. Marked 1: payload, 2: recent runs, 3: run test.]

## Managing schedules with the SDK

### Retrieving an existing schedule

```ts
const retrievedSchedule = await schedules.retrieve(scheduleId);
```

See [the SDK reference](https://trigger.dev/docs/management/schedules/retrieve.md) for full details.

### Listing schedules

```ts
const allSchedules = await schedules.list();
```

See [the SDK reference](https://trigger.dev/docs/management/schedules/list.md) for full details.

### Updating a schedule

```ts
const updatedSchedule = await schedules.update(scheduleId, {
  task: firstScheduledTask.id,
  cron: "0 0 1 * *",
  externalId: "ext_1234444",
});
```

See [the SDK reference](https://trigger.dev/docs/management/schedules/update.md) for full details.

### Deactivating a schedule

```ts
const deactivatedSchedule = await schedules.deactivate(scheduleId);
```

See [the SDK reference](https://trigger.dev/docs/management/schedules/deactivate.md) for full details.

### Activating a schedule

```ts
const activatedSchedule = await schedules.activate(scheduleId);
```

See [the SDK reference](https://trigger.dev/docs/management/schedules/activate.md) for full details.

### Deleting a schedule

```ts
const deletedSchedule = await schedules.del(scheduleId);
```

See [the SDK reference](https://trigger.dev/docs/management/schedules/delete.md) for full details.

### Getting possible timezones

You might want to show a dropdown menu in your UI so your users can select their timezone. You can get a list of all possible timezones using the SDK:

```ts
const timezones = await schedules.timezones();
```

See [the SDK reference](https://trigger.dev/docs/management/schedules/timezones.md) for full details.
