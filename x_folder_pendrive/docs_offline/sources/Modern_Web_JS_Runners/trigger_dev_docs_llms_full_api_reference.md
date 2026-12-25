# Reference: trigger_dev_docs_llms_full_api_reference
> Source: https://trigger.dev/docs/llms-full/api-reference.txt | Category: Modern_Web_JS_Runners

# Management API overview

> Using the Trigger.dev management API

## Installation

The management API is available through the same `@trigger.dev/sdk` package used in defining and triggering tasks. If you have already installed the package in your project, you can skip this step.

**npm**

```bash npm
npm i @trigger.dev/sdk@latest
```

**pnpm**

```bash pnpm
pnpm add @trigger.dev/sdk@latest
```

**yarn**

```bash yarn
yarn add @trigger.dev/sdk@latest
```

## Usage

All functionality is provided through the `@trigger.dev/sdk` module. You can import the entire module or individual resources as needed.

```ts
import { configure, runs } from "@trigger.dev/sdk";

configure({
  // this is the default and if the `TRIGGER_SECRET_KEY` environment variable is set, can omit calling configure
  accessToken: process.env["TRIGGER_SECRET_KEY"],
});

async function main() {
  const completedRuns = await runs.list({
    limit: 10,
    status: ["COMPLETED"],
  });
}

main().catch(console.error);
```

### Multiple clients in one process

If a single process needs to talk to more than one Trigger.dev project, environment, or preview branch, use `new TriggerClient({...})` for each target instead of `configure()`. Each instance owns its own auth and config, with no shared global state. See [Multiple SDK clients](https://trigger.dev/docs/management/multiple-clients.md) for the full pattern.

```ts
import { TriggerClient } from "@trigger.dev/sdk";

const prod = new TriggerClient({ accessToken: process.env.TRIGGER_PROD_KEY });
const preview = new TriggerClient({
  accessToken: process.env.TRIGGER_PREVIEW_KEY,
  previewBranch: "signup-flow",
});

const payload = { to: "user@example.com" };
await prod.tasks.trigger("send-email", payload);
await preview.runs.list({ status: ["COMPLETED"] });
```


Source: https://trigger.dev/docs/management/overview

---

# Authentication

> Authenticating with the Trigger.dev management API

There are two methods of authenticating with the management API: using a named API key associated with a specific environment in a project, or using a personal access token (PAT). Pass either one as the `accessToken` option (`secretKey` is a deprecated alias). Use both methods only on a backend server. An environment API key's access is limited by the preset and task restrictions selected when you create it.

> [!NOTE]
> There is a separate authentication strategy when making requests from your frontend application.
> See the [Realtime guide](https://trigger.dev/docs/realtime/overview.md) for more information. This guide is for backend usage
> only.

Certain API functions work with both authentication methods, but require different arguments depending on the method used. For example, the `runs.list` function can be called using either an environment API key or a personal access token, but the `projectRef` argument is required when using a personal access token:

```ts
import { configure, runs } from "@trigger.dev/sdk";

// Using accessToken authentication
configure({
  accessToken: process.env["TRIGGER_SECRET_KEY"], // starts with tr_dev_, tr_stg_, tr_prod_, or tr_preview_ (named keys add sk_)
});

function accessTokenExample() {
  return runs.list({
    limit: 10,
    status: ["COMPLETED"],
  });
}

// Using personal access token authentication
configure({
  accessToken: process.env["TRIGGER_ACCESS_TOKEN"], // starts with tr_pat_
});

function personalAccessTokenExample() {
  // Notice the projectRef argument is required when using a personal access token
  return runs.list("proj_1234", {
    limit: 10,
    status: ["COMPLETED"],
    env: "prod",
  });
}
```

**View endpoint support**

Consult the following table to see which endpoints support each authentication method.

| Endpoint               | Secret key | Personal Access Token |
| ---------------------- | ---------- | --------------------- |
| `task.trigger`         | ✅          |                       |
| `task.batchTrigger`    | ✅          |                       |
| `runs.list`            | ✅          | ✅                     |
| `runs.retrieve`        | ✅          |                       |
| `runs.cancel`          | ✅          |                       |
| `runs.replay`          | ✅          |                       |
| `envvars.list`         | ✅          | ✅                     |
| `envvars.retrieve`     | ✅          | ✅                     |
| `envvars.upload`       | ✅          | ✅                     |
| `envvars.create`       | ✅          | ✅                     |
| `envvars.update`       | ✅          | ✅                     |
| `envvars.del`          | ✅          | ✅                     |
| `schedules.list`       | ✅          |                       |
| `schedules.create`     | ✅          |                       |
| `schedules.retrieve`   | ✅          |                       |
| `schedules.update`     | ✅          |                       |
| `schedules.activate`   | ✅          |                       |
| `schedules.deactivate` | ✅          |                       |
| `schedules.del`        | ✅          |                       |

### Environment API key

Create a named environment API key with the narrowest access preset that supports your integration. Pass it through the `accessToken` option or `TRIGGER_SECRET_KEY` environment variable. Read the [API Keys guide](https://trigger.dev/docs/apikeys.md) for available presets and task restrictions, and [Key format](https://trigger.dev/docs/apikeys.md#key-format) to tell a key's environment from its prefix.

### Personal Access Token (PAT)

A PAT is a token associated with a specific user, and gives access to all the orgs, projects, and environments that the user has access to. You can identify a PAT by the `tr_pat_` prefix. Newer PATs have 42 characters after the prefix, ending in a checksum; earlier ones have 40 and keep working. Because a PAT does not scope access to a specific environment, you must provide the `projectRef` argument when using a PAT (and sometimes the environment as well).

For example, when uploading environment variables using a PAT, you must provide the `projectRef` and `environment` arguments:

```ts
import { configure, envvars } from "@trigger.dev/sdk";

configure({
  accessToken: process.env["TRIGGER_ACCESS_TOKEN"], // starts with tr_pat_
});

await envvars.upload("proj_1234", "dev", {
  variables: {
    MY_ENV_VAR: "MY_ENV_VAR_VALUE",
  },
  override: true,
});
```

If GitHub finds a PAT in a public repository, we revoke it and email its owner. See [Leaked API keys](https://trigger.dev/docs/apikeys/leaked-keys.md).

#### PAT expiry

A PAT you create on the [Personal Access Tokens](https://cloud.trigger.dev/account/tokens) page expires on the date you choose when you create it: 30 days, 90 days or 1 year from today, or any other day up to a year away. It stops working at the end of that day (UTC). Every new dashboard token has an expiry. Tokens created before expiry was introduced (in 4.8.4 for self-hosted instances) don't expire.

The tokens page shows when each token expires. A token that expires within 7 days is flagged, and an expired one is marked as expired. We also email you twice about each token that expires, naming it and linking to the tokens page: once 7 days before it expires, and again when it has. On a self-hosted instance, the emails are only sent when `EMAIL_TRANSPORT` is set.

The tokens the CLI and the MCP server create when you log in work differently: they stop working after 7 days without use. See [CLI login expiry](https://trigger.dev/docs/cli-login-commands.md#login-expiry).

A request made with an expired PAT gets a `401` response whose `code` says why, and whose `error` says what to do:

```json
{
  "error": "This personal access token expired on 2026-12-01 (UTC). Create a new one at https://cloud.trigger.dev/account/tokens.",
  "code": "personal_access_token_expired"
}
```

To keep an integration running, create a new token before the old one expires and replace it wherever it's stored, such as a CI secret. An expired CLI or MCP login gets `code: "cli_login_expired"` instead, and the CLI and MCP server log in again by themselves.

A user-actor token from `trigger.dev mint-token`, or an environment JWT exchanged from a PAT, expires no later than the PAT.

If you self-host, you can change the offered PAT lifetimes, the longest of which is also the latest date you can pick, and turn the expiry emails off. See the [webapp environment variables](https://trigger.dev/docs/self-hosting/env/webapp.md).

### Preview branch targeting

When working with preview branches, you may need to target a specific branch when making API calls. This is particularly useful for managing environment variables or other resources that are scoped to individual preview branches.

**SDK**

To target a specific preview branch, include the `previewBranch` option in your SDK configuration:

```ts
import { configure, envvars } from "@trigger.dev/sdk";

configure({
  accessToken: process.env["TRIGGER_ACCESS_TOKEN"], // starts with tr_pat_
  previewBranch: "feature-xyz",
});

await envvars.update("proj_1234", "preview", "DATABASE_URL", {
  value: "your_preview_database_url",
});
```

**cURL**

To target a specific preview or development branch, include the `x-trigger-branch` header in your API requests with the branch name as the value:

```bash
curl --request PUT \
  --url https://api.trigger.dev/api/v1/projects/{projectRef}/envvars/preview/DATABASE_URL \
  --header 'Authorization: Bearer <token>' \
  --header 'x-trigger-branch: feature-xyz' \
  --header 'Content-Type: application/json' \
  --data '{
    "value": "your_preview_database_url"
  }'
```

This will set the `DATABASE_URL` environment variable specifically for the `feature-xyz` preview branch.

> [!NOTE]
> The `x-trigger-branch` header is only relevant when working with the `preview` or `dev` environments (`{env}` parameter set to `preview` or `dev`). It has no effect when working with `staging`, or `prod`
> environments.

#### SDK usage with preview branches

When using the SDK to manage preview branch environment variables, the branch targeting is handled automatically when you're running in a preview environment with the `TRIGGER_PREVIEW_BRANCH` environment variable set. However, you can also specify the branch explicitly:

```ts
import { configure, envvars } from "@trigger.dev/sdk";

configure({
  accessToken: process.env["TRIGGER_ACCESS_TOKEN"], // starts with tr_pat_
  previewBranch: "feature-xyz", // Optional: specify the branch
});

await envvars.update("proj_1234", "preview", "DATABASE_URL", {
  value: "your_preview_database_url",
});
```

### Talking to multiple projects, environments, or branches

A long-running process often needs to talk to more than one Trigger.dev target. There are two patterns:

- **`new TriggerClient({...})`** — an explicit instance that owns its own auth, baseURL, and preview branch. Use this when the targets are long-lived (a dashboard that watches prod + preview, a worker that triggers across multiple projects, etc.). Each instance is fully isolated and concurrent calls don't interfere. See [Multiple SDK clients](https://trigger.dev/docs/management/multiple-clients.md) for details.
- **`auth.withAuth(config, fn)`** — runs a single callback under a temporary config override, then restores. Use this for short, sequential overrides (e.g. one batch under a different token) where keeping a dedicated client around is overkill.

```ts
import { auth, runs } from "@trigger.dev/sdk";

const projectBRuns = await auth.withAuth(
  { accessToken: process.env.TRIGGER_SECRET_KEY_PROJECT_B },
  async () => {
    return runs.list({ limit: 10 });
  },
);
```

Any SDK call inside the callback uses the overridden config. Calls outside the callback continue to use whatever was set by `configure` (or picked up from `TRIGGER_SECRET_KEY`).

The override is scoped via [AsyncLocalStorage](https://nodejs.org/api/async_context.html), so concurrent `auth.withAuth` calls (including overlapping calls inside `Promise.all` with different tokens) do not interfere. Nested calls compose — an inner `auth.withAuth({ accessToken })` inside an outer `auth.withAuth({ baseURL })` runs with both fields applied.

Unlike `TriggerClient` instances (which stay isolated unless you opt in), `auth.withAuth` keeps the surrounding task context: a call made inside a task still inherits `parentRunId`, version locking, and the test flag, the same as a direct SDK call. See the [isolation contract](https://trigger.dev/docs/management/multiple-clients.md#isolation-contract).

> [!NOTE]
> On runtimes without AsyncLocalStorage (browsers and some edge runtimes), the SDK falls back to
> swapping the global config in place for the duration of the callback, which is not safe under
> concurrency. If you need concurrent multi-target calls there, use
> [`new TriggerClient({...})`](https://trigger.dev/docs/management/multiple-clients.md) instances instead.

## Session scopes

[Sessions](https://trigger.dev/docs/ai-chat/sessions.md) are addressed by a session-scoped public access token — a short-lived JWT you mint in your backend and pass to frontend or server-side clients. The token carries one or both of two scopes, each pinned to a session by its friendly ID (`session_…`) or your `externalId`:

| Scope                    | Grants                                                                                                                                                                    |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `read:sessions:{id}`     | Retrieve the session, list its runs, and subscribe to and drain its `.out` [channel](https://trigger.dev/docs/management/sessions/channels.md) (and every named channel). |
| `read:sessions:{id}:out` | Subscribe to and drain the session's `.out` channel only. The bearer cannot retrieve the session row or read named channels.                                              |
| `write:sessions:{id}`    | Append to the session's `.in` channel, and create runs on the session (including the create call itself).                                                                 |

Three boundaries follow from the table, and all are enforced server-side:

- **`write:sessions` does not grant `.out` append.** The `.out` channel is the task's to write. Appending to `.out` requires a **secret key**; a public token gets `403`.
- **No public token grants `.in` read.** The `.in` channel is the task's to read. Subscribing to or draining `.in` requires a **secret key**; a public token gets `403`, whichever session scopes it carries.
- **Updating or closing a session requires a secret key.** A session public token cannot call `PATCH /api/v1/sessions/{session}` or `POST /api/v1/sessions/{session}/close` — those are admin operations.

Mint a token with `auth.createPublicToken` in your backend:

```ts Your backend
import { auth } from "@trigger.dev/sdk";

const publicToken = await auth.createPublicToken({
  scopes: {
    read: { sessions: "session_123" },
    write: { sessions: "session_123" },
  },
});
```

`sessions` accepts a single ID or an array. When you mint the token with `auth.createPublicToken()`, the default TTL is 15 minutes (pass `expirationTime` to change it). Tokens returned by `sessions.start()` default to 1 hour. One token authorizes **both** URL forms — pass either your `externalId` or the `session_…` ID in the path.

The `publicAccessToken` returned by [`sessions.start()`](https://trigger.dev/docs/management/sessions/create.md) already carries both scopes for the session it created, so you usually don't mint one by hand for the create flow.

For the full channel HTTP surface these scopes authorize, see [Session channels](https://trigger.dev/docs/management/sessions/channels.md). For the SDK side, see [Sessions](https://trigger.dev/docs/ai-chat/sessions.md). For general public-token usage (expiration formats, trigger tokens, scoping to runs and tasks), see [Realtime authentication](https://trigger.dev/docs/realtime/auth.md).


Source: https://trigger.dev/docs/management/authentication

---

# Multiple SDK clients

> Use TriggerClient to talk to multiple Trigger.dev projects, environments, or preview branches from a single process.

The global `configure()` API binds the SDK to one set of credentials per process. When a single process needs to talk to more than one Trigger.dev project, environment, or preview branch, use `new TriggerClient({...})` for each target instead. Each instance owns its own auth, baseURL, and preview branch, and concurrent calls across instances stay isolated.

```ts
import { TriggerClient } from "@trigger.dev/sdk";

const prod = new TriggerClient({ accessToken: process.env.TRIGGER_PROD_KEY });
const preview = new TriggerClient({
  accessToken: process.env.TRIGGER_PREVIEW_KEY,
  previewBranch: "signup-flow",
});

const payload = { to: "user@example.com" };
await prod.tasks.trigger("send-email", payload);
await preview.runs.list({ status: ["COMPLETED"] });
```

## Configuration

`TriggerClient` accepts the same fields as `configure()`:

| Field            | Description                                                                                                   | Env-var fallback                                                                  |
| ---------------- | ------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- |
| `accessToken`    | Environment API key (`tr_dev_sk_*`, `tr_prod_sk_*`, `tr_preview_sk_*`) or personal access token (`tr_pat_*`). | `TRIGGER_SECRET_KEY`, then `TRIGGER_ACCESS_TOKEN`                                 |
| `previewBranch`  | Preview branch name when using a `tr_preview_sk_*` key, or dev branch name for a dev environment.             | `TRIGGER_PREVIEW_BRANCH`, then `VERCEL_GIT_COMMIT_REF`, then `TRIGGER_DEV_BRANCH` |
| `baseURL`        | Override the Trigger.dev API URL. Defaults to `https://api.trigger.dev`.                                      | `TRIGGER_API_URL`                                                                 |
| `requestOptions` | Request-level options (retry policy, additional headers, etc.) — see the `ApiRequestOptions` type.            | —                                                                                 |

Fields not passed to the constructor fall back to the matching env var (and then to a sensible default for `baseURL`). Explicit constructor values always win, so you can mix env-var-backed clients and fully explicit clients in the same process.

```ts
// Picks up TRIGGER_SECRET_KEY / TRIGGER_PREVIEW_BRANCH from env.
const fromEnv = new TriggerClient();

// Explicit values override env entirely.
const explicit = new TriggerClient({
  accessToken: process.env.OTHER_PROJECT_KEY,
  previewBranch: "feature-x",
});
```

If no `accessToken` resolves from either the constructor or env vars, the first API call throws an `ApiClientMissingError` with a clear message.

## What's on a TriggerClient instance

Each instance exposes the management surface as namespaced properties: `tasks`, `runs`, `batch`, `schedules`, `envvars`, `queues`, `deployments`, `prompts`, and `auth`.

```ts
import type { emailTask } from "./trigger/email";

const client = new TriggerClient();

await client.tasks.trigger<typeof emailTask>("send-email", { to: "user@example.com" });
await client.runs.list({ status: ["COMPLETED"], limit: 10 });
await client.schedules.create({ task: "daily-report", cron: "0 9 * * *", deduplicationKey: "daily-report-production" });
await client.envvars.update("proj_1234", "preview", "DATABASE_URL", { value: "..." });
```

Methods that only make sense inside a running task are not on the instance surface: `tasks.triggerAndWait`, `tasks.batchTriggerAndWait`, `tasks.triggerAndSubscribe`, `batch.triggerAndWait`, `batch.triggerByTaskAndWait`, and the task-definition helpers (`schedules.task`, `prompts.define`).

## Isolation contract

When you make a call through a `TriggerClient` instance, the SDK does not look at the process-wide global config, env vars (other than the constructor-time fallback), or the ambient task context. Two instances pointing at different projects can run in the same process — including in parallel under `Promise.all` — without interfering with each other.

That isolation also means a call from inside a task does not automatically inherit the surrounding task's `parentRunId`, `lockToVersion`, or test flag. If you specifically want a call to inherit those (rare — usually you want a clean external trigger), opt in with `inheritContext: true`:

```ts
const sameProject = new TriggerClient({
  accessToken: process.env.TRIGGER_PROJECT_API_KEY, // a named API key you add to the task's environment variables
  inheritContext: true,
});
```

## When to use what

| Scenario                                                            | Recommended                           |
| ------------------------------------------------------------------- | ------------------------------------- |
| Single process, single project/env                                  | `configure()` (or env vars only)      |
| Single process talking to multiple projects, envs, or branches      | `new TriggerClient({...})` per target |
| Short, sequential override (e.g. one batch under a different token) | `auth.withAuth(config, fn)`           |
| Inside a task, trigger a run in a different project                 | `new TriggerClient({...})`            |

See [Authentication](https://trigger.dev/docs/management/authentication.md) for the underlying token types and the `auth.withAuth` helper.


Source: https://trigger.dev/docs/management/multiple-clients

---

# Errors and retries

> Handling errors and retries with the Trigger.dev management API

## Handling errors

When the SDK method is unable to connect to the API server, or the API server returns a non-successful response, the SDK will throw an `ApiError` that you can catch and handle:

```ts
import { runs, ApiError } from "@trigger.dev/sdk";

async function main() {
  try {
    const run = await runs.retrieve("run_1234");
  } catch (error) {
    if (error instanceof ApiError) {
      console.error(`API error: ${error.status} ${error.message}`, error.error);
    } else {
      console.error(`Unknown error: ${error.message}`);
    }
  }
}
```

## Retries

The SDK will automatically retry requests that fail due to network errors, `5xx` responses, and `408`, `409` and `429` responses. By default, the SDK makes up to 5 attempts per request (`maxAttempts: 5`, so up to 4 retries) with exponential backoff (`minTimeoutInMs` 1000, `maxTimeoutInMs` 30000, `factor` 1.6, `randomize` false). Any retry fields you pass are merged over these defaults.

You can customize the retry behavior by passing a `requestOptions` option to the `configure` function:

```ts
import { configure } from "@trigger.dev/sdk";

configure({
  requestOptions: {
    retry: {
      maxAttempts: 5,
      minTimeoutInMs: 1000,
      maxTimeoutInMs: 5000,
      factor: 1.8,
      randomize: true,
    },
  },
});
```

All SDK functions also take a `requestOptions` parameter as the last argument, which can be used to customize the request options. You can use this to disable retries for a specific request:

```ts
import { runs } from "@trigger.dev/sdk";

async function main() {
  const run = await runs.retrieve("run_1234", {
    retry: {
      maxAttempts: 1, // Disable retries
    },
  });
}
```


Source: https://trigger.dev/docs/management/errors-and-retries

---

# Auto-pagination

> Using auto-pagination with the Trigger.dev management API

Paginated list methods in the management API (`runs`, `schedules`, `queues`, `deployments`, and others) support auto-pagination.
You can use `for await … of` syntax to iterate through items across all pages:

```ts
import { runs } from "@trigger.dev/sdk";

async function fetchAllRuns() {
  const allRuns = [];

  for await (const run of runs.list({ limit: 10 })) {
    allRuns.push(run);
  }

  return allRuns;
}
```

You can also use helpers on the return value from any `list` method to get the next/previous page of results:

```ts
import { runs } from "@trigger.dev/sdk";

async function main() {
  let page = await runs.list({ limit: 10 });

  for (const run of page.data) {
    console.log(run);
  }

  while (page.hasNextPage()) {
    page = await page.getNextPage();
    // ... do something with the next page
  }
}
```


Source: https://trigger.dev/docs/management/auto-pagination

---

# Advanced usage

> Advanced usage of the Trigger.dev management API

### Accessing raw HTTP responses

All API methods return a `Promise` subclass `ApiPromise` that includes helpers for accessing the underlying HTTP response:

```ts
import { runs } from "@trigger.dev/sdk";

async function main() {
  const { data: run, response: raw } = await runs.retrieve("run_1234").withResponse();

  console.log(raw.status);
  console.log(raw.headers);

  const response = await runs.retrieve("run_1234").asResponse(); // Returns a Response object

  console.log(response.status);
  console.log(response.headers);
}
```


Source: https://trigger.dev/docs/management/advanced-usage

---

# Trigger

> Trigger a task by its identifier.

## OpenAPI

````json v3-openapi POST /api/v1/tasks/{taskIdentifier}/trigger
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/tasks/{taskIdentifier}/trigger": {
      "parameters": [
        {
          "$ref": "#/components/parameters/taskIdentifier"
        }
      ],
      "post": {
        "x-trigger-access": "trigger:tasks",
        "operationId": "trigger_task_v1",
        "summary": "Trigger a task",
        "description": "Trigger a task by its identifier.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/TriggerTaskRequestBody"
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Task triggered successfully",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/TriggerTaskResponse"
                }
              }
            }
          },
          "400": {
            "description": "Invalid request parameters or body",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          },
          "404": {
            "description": "Resource not found",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          }
        },
        "tags": [
          "tasks"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { task } from \"@trigger.dev/sdk\";\n\nexport const myTask = await task({\n  id: \"my-task\",\n  run: async (payload: { message: string }) => {\n    console.log(\"Hello, world!\");\n  }\n});\n\n// Somewhere else in your code\nawait myTask.trigger({ message: \"Hello, world!\" }, {\n  idempotencyKey: \"unique-key-123\",\n  concurrencyKey: \"user123-task\",\n  queue: \"my-task-queue\",\n});"
          },
          {
            "lang": "curl",
            "source": "curl -X POST \"https://api.trigger.dev/api/v1/tasks/my-task/trigger\" \\\n  -H \"Content-Type: application/json\" \\\n  -H \"Authorization: Bearer tr_dev_sk_1234\" \\\n  -d '{\n        \"payload\": {\n          \"message\": \"Hello, world!\"\n        },\n        \"context\": {\n          \"user\": \"user123\"\n        },\n        \"options\": {\n          \"queue\": {\n            \"name\": \"default\"\n          },\n          \"concurrencyKey\": \"user123-task\",\n          \"idempotencyKey\": \"unique-key-123\"\n        }\n      }'"
          },
          {
            "lang": "python",
            "source": "import requests\n\nurl = \"https://api.trigger.dev/api/v1/tasks/my-task/trigger\"\nheaders = {\n    \"Content-Type\": \"application/json\",\n    \"Authorization\": \"Bearer tr_dev_sk_1234\"\n}\ndata = {\n    \"payload\": {\n        \"message\": \"Hello, world!\"\n    },\n    \"context\": {\n        \"user\": \"user123\"\n    },\n    \"options\": {\n        \"queue\": {\n            \"name\": \"default\"\n        },\n        \"concurrencyKey\": \"user123-task\",\n        \"idempotencyKey\": \"unique-key-123\"\n    }\n}\n\nresponse = requests.post(url, headers=headers, json=data)\nprint(response.json())"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "TriggerTaskRequestBody": {
        "type": "object",
        "properties": {
          "payload": {
            "description": "The payload can include any valid JSON"
          },
          "context": {
            "description": "The context can include any valid JSON"
          },
          "options": {
            "type": "object",
            "properties": {
              "queue": {
                "$ref": "#/components/schemas/QueueOptions"
              },
              "concurrencyKey": {
                "type": "string",
                "description": "Scope the concurrency limit to a specific key."
              },
              "idempotencyKey": {
                "type": "string",
                "description": "An optional property that specifies the idempotency key used to prevent creating duplicate runs. If you provide an existing idempotency key, we will return the existing run ID."
              },
              "ttl": {
                "$ref": "#/components/schemas/TTL"
              },
              "delay": {
                "$ref": "#/components/schemas/Delay"
              },
              "tags": {
                "allOf": [
                  {
                    "$ref": "#/components/schemas/RunTags"
                  }
                ],
                "description": "Tags to attach to the run. Tags can be used to filter runs in the dashboard and using the SDK.\n\nYou can set up to 10 tags per run, each must be less than 128 characters.\n\nWe recommend prefixing tags with a namespace using an underscore or colon, like `user_1234567` or `org:9876543`. Stripe uses underscores.\n"
              },
              "machine": {
                "type": "string",
                "enum": [
                  "micro",
                  "small-1x",
                  "small-2x",
                  "medium-1x",
                  "medium-2x",
                  "large-1x",
                  "large-2x"
                ],
                "example": "small-2x",
                "description": "The machine preset to use for this run. This will override the task's machine preset and any defaults."
              }
            }
          }
        }
      },
      "QueueOptions": {
        "type": "object",
        "properties": {
          "name": {
            "type": "string",
            "description": "You can define a shared queue and then pass the name in to your task."
          }
        }
      },
      "TTL": {
        "type": [
          "string",
          "number"
        ],
        "description": "The time-to-live for this run. If the run is not executed within this time, it will be removed from the queue and never execute. You can use a string in this format: `1h`, `1m`, `1h42m` or a number of seconds (min. 1).",
        "example": "1h42m"
      },
      "Delay": {
        "type": "string",
        "description": "The delay before the task is executed. This can be a Date object, a string like `1h` or a date-time string.\n\n* \"1h\" - 1 hour\n* \"30d\" - 30 days\n* \"15m\" - 15 minutes\n* \"2w\" - 2 weeks\n* \"60s\" - 60 seconds\n* new Date(\"2025-01-01T00:00:00Z\")\n"
      },
      "RunTags": {
        "oneOf": [
          {
            "$ref": "#/components/schemas/RunTag"
          },
          {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/RunTag"
            },
            "maxItems": 10,
            "uniqueItems": true,
            "example": [
              "user_123456",
              "product_4629101"
            ]
          }
        ],
        "description": "One or more tags to attach to a run. Runs can have a maximum of 10 tags."
      },
      "RunTag": {
        "type": "string",
        "maxLength": 128,
        "description": "A single run tag. Must be less than 128 characters.",
        "example": "user_123456"
      },
      "TriggerTaskResponse": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "description": "The ID of the run that was triggered.",
            "example": "run_1234"
          }
        }
      },
      "ErrorResponse": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "example": "Something went wrong"
          }
        },
        "required": [
          "error"
        ]
      }
    },
    "parameters": {
      "taskIdentifier": {
        "in": "path",
        "name": "taskIdentifier",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The id of a task. If the id contains characters that are reserved in a URL path, such as a\nslash (`/`), percent-encode it when building the request path (e.g. `types/zod` becomes\n`types%2Fzod`).\n",
        "example": "my-task"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/tasks/trigger

---

# Batch trigger

> Batch trigger tasks with up to 1,000 payloads with SDK 4.3.1+ (500 in prior versions).

## OpenAPI

````json v3-openapi POST /api/v1/tasks/batch
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/tasks/batch": {
      "post": {
        "x-trigger-access": "batchTrigger:tasks",
        "operationId": "batch_trigger_task_v1",
        "summary": "Batch trigger tasks",
        "description": "Batch trigger tasks with up to 1,000 payloads with SDK 4.3.1+ (500 in prior versions).",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/BatchTriggerV2RequestBody"
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Task batch triggered successfully",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/BatchTriggerTaskResponse"
                }
              }
            }
          },
          "400": {
            "description": "Invalid request parameters or body",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          },
          "404": {
            "description": "Resource not found",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          }
        },
        "tags": [
          "tasks"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { task } from \"@trigger.dev/sdk\";\n\nexport const myTask = await task({\n  id: \"my-task\",\n  run: async (payload: { message: string }) => {\n    console.log(\"Hello, world!\");\n  }\n});\n\n// Somewhere else in your code\nawait myTask.batchTrigger([\n  {\n    payload: { message: \"Hello, world!\" },\n    options: {\n      idempotencyKey: \"unique-key-123\",\n      concurrencyKey: \"user-123-task\",\n      queue: \"my-task-queue\"\n    }\n  }\n]);"
          },
          {
            "lang": "curl",
            "source": "curl -X POST \"https://api.trigger.dev/api/v1/tasks/batch\" \\\n  -H \"Content-Type: application/json\" \\\n  -H \"Authorization: Bearer tr_dev_sk_1234\" \\\n  -d '{\n        \"items\": [\n          {\n            \"task\": \"my-task\",\n            \"payload\": {\n              \"message\": \"Hello, world!\"\n            },\n            \"context\": {\n              \"user\": \"user123\"\n            },\n            \"options\": {\n              \"queue\": {\n                \"name\": \"default\"\n              },\n              \"concurrencyKey\": \"user123-task\",\n              \"idempotencyKey\": \"unique-key-123\"\n            }\n          }\n        ]\n      }'"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "BatchTriggerV2RequestBody": {
        "type": "object",
        "properties": {
          "items": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/BatchTriggerTaskRequestBodyItem"
            },
            "description": "An array of payloads to trigger the task with"
          }
        },
        "required": [
          "items"
        ]
      },
      "BatchTriggerTaskRequestBodyItem": {
        "type": "object",
        "allOf": [
          {
            "$ref": "#/components/schemas/TriggerTaskRequestBody"
          },
          {
            "type": "object",
            "properties": {
              "task": {
                "type": "string",
                "description": "The task identifier to trigger. This is the `id` set in your `task()` functions."
              }
            },
            "required": [
              "task"
            ]
          }
        ]
      },
      "TriggerTaskRequestBody": {
        "type": "object",
        "properties": {
          "payload": {
            "description": "The payload can include any valid JSON"
          },
          "context": {
            "description": "The context can include any valid JSON"
          },
          "options": {
            "type": "object",
            "properties": {
              "queue": {
                "$ref": "#/components/schemas/QueueOptions"
              },
              "concurrencyKey": {
                "type": "string",
                "description": "Scope the concurrency limit to a specific key."
              },
              "idempotencyKey": {
                "type": "string",
                "description": "An optional property that specifies the idempotency key used to prevent creating duplicate runs. If you provide an existing idempotency key, we will return the existing run ID."
              },
              "ttl": {
                "$ref": "#/components/schemas/TTL"
              },
              "delay": {
                "$ref": "#/components/schemas/Delay"
              },
              "tags": {
                "allOf": [
                  {
                    "$ref": "#/components/schemas/RunTags"
                  }
                ],
                "description": "Tags to attach to the run. Tags can be used to filter runs in the dashboard and using the SDK.\n\nYou can set up to 10 tags per run, each must be less than 128 characters.\n\nWe recommend prefixing tags with a namespace using an underscore or colon, like `user_1234567` or `org:9876543`. Stripe uses underscores.\n"
              },
              "machine": {
                "type": "string",
                "enum": [
                  "micro",
                  "small-1x",
                  "small-2x",
                  "medium-1x",
                  "medium-2x",
                  "large-1x",
                  "large-2x"
                ],
                "example": "small-2x",
                "description": "The machine preset to use for this run. This will override the task's machine preset and any defaults."
              }
            }
          }
        }
      },
      "QueueOptions": {
        "type": "object",
        "properties": {
          "name": {
            "type": "string",
            "description": "You can define a shared queue and then pass the name in to your task."
          }
        }
      },
      "TTL": {
        "type": [
          "string",
          "number"
        ],
        "description": "The time-to-live for this run. If the run is not executed within this time, it will be removed from the queue and never execute. You can use a string in this format: `1h`, `1m`, `1h42m` or a number of seconds (min. 1).",
        "example": "1h42m"
      },
      "Delay": {
        "type": "string",
        "description": "The delay before the task is executed. This can be a Date object, a string like `1h` or a date-time string.\n\n* \"1h\" - 1 hour\n* \"30d\" - 30 days\n* \"15m\" - 15 minutes\n* \"2w\" - 2 weeks\n* \"60s\" - 60 seconds\n* new Date(\"2025-01-01T00:00:00Z\")\n"
      },
      "RunTags": {
        "oneOf": [
          {
            "$ref": "#/components/schemas/RunTag"
          },
          {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/RunTag"
            },
            "maxItems": 10,
            "uniqueItems": true,
            "example": [
              "user_123456",
              "product_4629101"
            ]
          }
        ],
        "description": "One or more tags to attach to a run. Runs can have a maximum of 10 tags."
      },
      "RunTag": {
        "type": "string",
        "maxLength": 128,
        "description": "A single run tag. Must be less than 128 characters.",
        "example": "user_123456"
      },
      "BatchTriggerTaskResponse": {
        "type": "object",
        "required": [
          "batchId",
          "runs"
        ],
        "properties": {
          "batchId": {
            "type": "string",
            "description": "The ID of the batch that was triggered",
            "example": "batch_1234"
          },
          "runs": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "description": "An array of run IDs that were triggered"
          }
        }
      },
      "ErrorResponse": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "example": "Something went wrong"
          }
        },
        "required": [
          "error"
        ]
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/tasks/batch-trigger

---

# Trigger task batch

> Batch trigger a specific task with up to 100 payloads. All items in the batch run the same task. The request body can be at most 3MB. To trigger up to 1,000 items, use `batchTrigger()` in SDK 4.3.1+.

## OpenAPI

````json v3-openapi POST /api/v1/tasks/{taskIdentifier}/batch
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/tasks/{taskIdentifier}/batch": {
      "parameters": [
        {
          "$ref": "#/components/parameters/taskIdentifier"
        }
      ],
      "post": {
        "x-trigger-access": "batchTrigger:tasks",
        "operationId": "batch_trigger_task_by_id_v1",
        "summary": "Batch trigger a specific task",
        "description": "Batch trigger a specific task with up to 100 payloads. All items in the batch run the same task. The request body can be at most 3MB. To trigger up to 1,000 items, use `batchTrigger()` in SDK 4.3.1+.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "required": [
                  "items"
                ],
                "properties": {
                  "items": {
                    "type": "array",
                    "description": "An array of payloads to trigger the task with (max 100 items).",
                    "maxItems": 100,
                    "items": {
                      "$ref": "#/components/schemas/TriggerTaskRequestBody"
                    }
                  }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Batch triggered successfully",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/BatchTriggerTaskResponse"
                }
              }
            }
          },
          "400": {
            "description": "Invalid request parameters or body",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          },
          "404": {
            "description": "Task not found",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          }
        },
        "tags": [
          "tasks"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { task } from \"@trigger.dev/sdk\";\n\nexport const myTask = task({\n  id: \"my-task\",\n  run: async (payload: { message: string }) => {\n    console.log(\"Hello, world!\");\n  }\n});\n\n// Somewhere else in your code\nawait myTask.batchTrigger([\n  { payload: { message: \"Hello, world!\" } },\n  { payload: { message: \"Hello again!\" } },\n]);"
          },
          {
            "lang": "curl",
            "source": "curl -X POST \"https://api.trigger.dev/api/v1/tasks/my-task/batch\" \\\n  -H \"Content-Type: application/json\" \\\n  -H \"Authorization: Bearer tr_dev_sk_1234\" \\\n  -d '{\n        \"items\": [\n          { \"payload\": { \"message\": \"Hello, world!\" } },\n          { \"payload\": { \"message\": \"Hello again!\" } }\n        ]\n      }'"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "TriggerTaskRequestBody": {
        "type": "object",
        "properties": {
          "payload": {
            "description": "The payload can include any valid JSON"
          },
          "context": {
            "description": "The context can include any valid JSON"
          },
          "options": {
            "type": "object",
            "properties": {
              "queue": {
                "$ref": "#/components/schemas/QueueOptions"
              },
              "concurrencyKey": {
                "type": "string",
                "description": "Scope the concurrency limit to a specific key."
              },
              "idempotencyKey": {
                "type": "string",
                "description": "An optional property that specifies the idempotency key used to prevent creating duplicate runs. If you provide an existing idempotency key, we will return the existing run ID."
              },
              "ttl": {
                "$ref": "#/components/schemas/TTL"
              },
              "delay": {
                "$ref": "#/components/schemas/Delay"
              },
              "tags": {
                "allOf": [
                  {
                    "$ref": "#/components/schemas/RunTags"
                  }
                ],
                "description": "Tags to attach to the run. Tags can be used to filter runs in the dashboard and using the SDK.\n\nYou can set up to 10 tags per run, each must be less than 128 characters.\n\nWe recommend prefixing tags with a namespace using an underscore or colon, like `user_1234567` or `org:9876543`. Stripe uses underscores.\n"
              },
              "machine": {
                "type": "string",
                "enum": [
                  "micro",
                  "small-1x",
                  "small-2x",
                  "medium-1x",
                  "medium-2x",
                  "large-1x",
                  "large-2x"
                ],
                "example": "small-2x",
                "description": "The machine preset to use for this run. This will override the task's machine preset and any defaults."
              }
            }
          }
        }
      },
      "QueueOptions": {
        "type": "object",
        "properties": {
          "name": {
            "type": "string",
            "description": "You can define a shared queue and then pass the name in to your task."
          }
        }
      },
      "TTL": {
        "type": [
          "string",
          "number"
        ],
        "description": "The time-to-live for this run. If the run is not executed within this time, it will be removed from the queue and never execute. You can use a string in this format: `1h`, `1m`, `1h42m` or a number of seconds (min. 1).",
        "example": "1h42m"
      },
      "Delay": {
        "type": "string",
        "description": "The delay before the task is executed. This can be a Date object, a string like `1h` or a date-time string.\n\n* \"1h\" - 1 hour\n* \"30d\" - 30 days\n* \"15m\" - 15 minutes\n* \"2w\" - 2 weeks\n* \"60s\" - 60 seconds\n* new Date(\"2025-01-01T00:00:00Z\")\n"
      },
      "RunTags": {
        "oneOf": [
          {
            "$ref": "#/components/schemas/RunTag"
          },
          {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/RunTag"
            },
            "maxItems": 10,
            "uniqueItems": true,
            "example": [
              "user_123456",
              "product_4629101"
            ]
          }
        ],
        "description": "One or more tags to attach to a run. Runs can have a maximum of 10 tags."
      },
      "RunTag": {
        "type": "string",
        "maxLength": 128,
        "description": "A single run tag. Must be less than 128 characters.",
        "example": "user_123456"
      },
      "BatchTriggerTaskResponse": {
        "type": "object",
        "required": [
          "batchId",
          "runs"
        ],
        "properties": {
          "batchId": {
            "type": "string",
            "description": "The ID of the batch that was triggered",
            "example": "batch_1234"
          },
          "runs": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "description": "An array of run IDs that were triggered"
          }
        }
      },
      "ErrorResponse": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "example": "Something went wrong"
          }
        },
        "required": [
          "error"
        ]
      }
    },
    "parameters": {
      "taskIdentifier": {
        "in": "path",
        "name": "taskIdentifier",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The id of a task. If the id contains characters that are reserved in a URL path, such as a\nslash (`/`), percent-encode it when building the request path (e.g. `types/zod` becomes\n`types%2Fzod`).\n",
        "example": "my-task"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/tasks/trigger-batch

---

# Create batch

> Phase 1 of 2-phase batch API. Creates a batch record and optionally blocks the parent run for batchTriggerAndWait.
> After creating a batch, stream items via POST /api/v3/batches/{batchId}/items.

## OpenAPI

```json openapi POST /api/v3/batches
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev API",
    "description": "API for triggering events in Trigger.dev",
    "version": "1.0.0"
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API server"
    }
  ],
  "security": [
    {
      "BearerAuth": []
    }
  ],
  "paths": {
    "/api/v3/batches": {
      "post": {
        "x-trigger-access": "batchTrigger:batch",
        "operationId": "createBatch",
        "externalDocs": {
          "description": "Find more info here",
          "url": "https://trigger.dev/docs/triggering"
        },
        "tags": [
          "Batches"
        ],
        "summary": "Create a batch (Phase 1)",
        "description": "Phase 1 of 2-phase batch API. Creates a batch record and optionally blocks the parent run for batchTriggerAndWait.\nAfter creating a batch, stream items via POST /api/v3/batches/{batchId}/items.\n",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/CreateBatchRequest"
              }
            }
          }
        },
        "responses": {
          "202": {
            "description": "Batch successfully created",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/CreateBatchResponse"
                }
              }
            },
            "headers": {
              "x-trigger-jwt-claims": {
                "description": "JWT claims for the batch",
                "schema": {
                  "type": "string"
                }
              },
              "x-trigger-jwt": {
                "description": "JWT token for browser clients",
                "schema": {
                  "type": "string"
                }
              }
            }
          },
          "400": {
            "description": "Invalid request (e.g., runCount <= 0 or exceeds maximum)",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/Error"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized - API key is missing or invalid"
          },
          "422": {
            "description": "Validation error",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/Error"
                }
              }
            }
          },
          "429": {
            "description": "Rate limit exceeded",
            "headers": {
              "X-RateLimit-Limit": {
                "description": "Maximum number of requests allowed",
                "schema": {
                  "type": "integer"
                }
              },
              "X-RateLimit-Remaining": {
                "description": "Number of requests remaining",
                "schema": {
                  "type": "integer"
                }
              },
              "X-RateLimit-Reset": {
                "description": "Unix timestamp when the rate limit resets",
                "schema": {
                  "type": "integer"
                }
              },
              "Retry-After": {
                "description": "Seconds to wait before retrying",
                "schema": {
                  "type": "integer"
                }
              }
            },
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/Error"
                }
              }
            }
          },
          "500": {
            "description": "Internal server error",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/Error"
                }
              }
            }
          }
        }
      }
    }
  },
  "components": {
    "schemas": {
      "CreateBatchRequest": {
        "type": "object",
        "required": [
          "runCount"
        ],
        "properties": {
          "runCount": {
            "type": "integer",
            "minimum": 1,
            "description": "Expected number of items in the batch. Must be a positive integer, up to the server's maximum batch size (1,000 by default; self-hosted instances can configure it). Requests above the maximum return a 400."
          },
          "taskIdentifiers": {
            "type": "array",
            "minItems": 1,
            "items": {
              "type": "string"
            },
            "description": "Distinct task identifiers of the items in the batch. Used to authorize tokens scoped to specific tasks. If omitted, only credentials with broad task access are accepted."
          },
          "parentRunId": {
            "type": "string",
            "description": "Parent run ID (friendly ID) for batchTriggerAndWait."
          },
          "resumeParentOnCompletion": {
            "type": "boolean",
            "description": "Whether to resume parent on completion. Set to true for batchTriggerAndWait."
          },
          "idempotencyKey": {
            "type": "string",
            "description": "Idempotency key for the batch. If provided and a batch with this key already exists, the existing batch will be returned."
          }
        }
      },
      "CreateBatchResponse": {
        "type": "object",
        "required": [
          "id",
          "runCount",
          "isCached"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The batch ID (friendly ID). Use this to stream items via POST /api/v3/batches/{batchId}/items."
          },
          "runCount": {
            "type": "integer",
            "description": "The expected run count."
          },
          "isCached": {
            "type": "boolean",
            "description": "Whether this response came from a cached/idempotent batch."
          },
          "idempotencyKey": {
            "type": "string",
            "description": "The idempotency key if provided."
          }
        }
      },
      "Error": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string"
          }
        }
      }
    },
    "securitySchemes": {
      "BearerAuth": {
        "type": "http",
        "scheme": "bearer",
        "bearerFormat": "JWT"
      }
    }
  }
}
```


Source: https://trigger.dev/docs/management/batches/create

---

# Retrieve a batch

> Retrieve a batch by its ID, including its status and the IDs of all runs in the batch.

## OpenAPI

````json v3-openapi GET /api/v1/batches/{batchId}
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/batches/{batchId}": {
      "parameters": [
        {
          "$ref": "#/components/parameters/batchId"
        }
      ],
      "get": {
        "x-trigger-access": "read:batch",
        "operationId": "retrieve_batch_v1",
        "summary": "Retrieve a batch",
        "description": "Retrieve a batch by its ID, including its status and the IDs of all runs in the batch.",
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "id": {
                      "type": "string",
                      "description": "The batch ID."
                    },
                    "status": {
                      "type": "string",
                      "enum": [
                        "PENDING",
                        "PROCESSING",
                        "COMPLETED",
                        "PARTIAL_FAILED",
                        "ABORTED"
                      ],
                      "description": "The current status of the batch."
                    },
                    "idempotencyKey": {
                      "type": "string",
                      "nullable": true,
                      "description": "The idempotency key provided when triggering, if any."
                    },
                    "createdAt": {
                      "type": "string",
                      "format": "date-time"
                    },
                    "updatedAt": {
                      "type": "string",
                      "format": "date-time"
                    },
                    "runCount": {
                      "type": "integer",
                      "description": "The total number of runs in the batch."
                    },
                    "runs": {
                      "type": "array",
                      "items": {
                        "type": "string"
                      },
                      "description": "Array of run IDs in the batch."
                    },
                    "successfulRunCount": {
                      "type": "integer",
                      "nullable": true,
                      "description": "Number of successful runs (populated after completion)."
                    },
                    "failedRunCount": {
                      "type": "integer",
                      "nullable": true,
                      "description": "Number of failed runs (populated after completion)."
                    },
                    "errors": {
                      "type": "array",
                      "nullable": true,
                      "description": "Error details for failed items (present for PARTIAL_FAILED batches).",
                      "items": {
                        "type": "object",
                        "properties": {
                          "index": {
                            "type": "integer",
                            "description": "The index of the failed item."
                          },
                          "taskIdentifier": {
                            "type": "string",
                            "description": "The task identifier of the failed item."
                          },
                          "error": {
                            "type": "object",
                            "description": "The error details."
                          },
                          "errorCode": {
                            "type": "string",
                            "nullable": true,
                            "description": "An optional error code."
                          }
                        }
                      }
                    }
                  }
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          },
          "404": {
            "description": "Batch not found",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          }
        },
        "tags": [
          "batches"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "label": "Fetch",
            "source": "const response = await fetch(\"https://api.trigger.dev/api/v1/batches/batch_1234\", {\n  headers: {\n    \"Authorization\": `Bearer ${process.env.TRIGGER_SECRET_KEY}`,\n  },\n});\nconst batch = await response.json();"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "ErrorResponse": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "example": "Something went wrong"
          }
        },
        "required": [
          "error"
        ]
      }
    },
    "parameters": {
      "batchId": {
        "in": "path",
        "name": "batchId",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The ID of the batch, starts with `batch_`.",
        "example": "batch_1234"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/batches/retrieve

---

# Retrieve batch results

> Returns the execution results of all completed runs in a batch. Only finished runs (successful or failed) are included in the items array — runs that are still executing are omitted. Returns 404 if the batch doesn't exist.

## OpenAPI

````json v3-openapi GET /api/v1/batches/{batchId}/results
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/batches/{batchId}/results": {
      "parameters": [
        {
          "$ref": "#/components/parameters/batchId"
        }
      ],
      "get": {
        "x-trigger-access": "read:batch",
        "operationId": "get_batch_results_v1",
        "summary": "Retrieve batch results",
        "description": "Returns the execution results of all completed runs in a batch. Only finished runs (successful or failed) are included in the items array — runs that are still executing are omitted. Returns 404 if the batch doesn't exist.",
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "id": {
                      "type": "string",
                      "description": "The batch ID."
                    },
                    "items": {
                      "type": "array",
                      "description": "Execution results for each run in the batch.",
                      "items": {
                        "type": "object",
                        "required": [
                          "ok",
                          "id"
                        ],
                        "properties": {
                          "ok": {
                            "type": "boolean",
                            "description": "Whether this run completed successfully."
                          },
                          "id": {
                            "type": "string",
                            "description": "The run ID."
                          },
                          "output": {
                            "type": "string",
                            "description": "The serialized output as a string (present when ok is true). Use outputType to determine how to parse it — for \"application/json\" use JSON.parse()."
                          },
                          "outputType": {
                            "type": "string",
                            "description": "The content type of the serialized output, e.g. \"application/json\"."
                          },
                          "error": {
                            "type": "object",
                            "description": "Error details (present when ok is false)."
                          },
                          "usage": {
                            "type": "object",
                            "properties": {
                              "durationMs": {
                                "type": "number",
                                "description": "Duration of the run in milliseconds."
                              }
                            }
                          },
                          "taskIdentifier": {
                            "type": "string",
                            "description": "The task identifier."
                          }
                        }
                      }
                    }
                  }
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          },
          "404": {
            "description": "Batch not found",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          }
        },
        "tags": [
          "batches"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "label": "Fetch",
            "source": "const response = await fetch(\"https://api.trigger.dev/api/v1/batches/batch_1234/results\", {\n  headers: {\n    \"Authorization\": `Bearer ${process.env.TRIGGER_SECRET_KEY}`,\n  },\n});\nconst results = await response.json();"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "ErrorResponse": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "example": "Something went wrong"
          }
        },
        "required": [
          "error"
        ]
      }
    },
    "parameters": {
      "batchId": {
        "in": "path",
        "name": "batchId",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The ID of the batch, starts with `batch_`.",
        "example": "batch_1234"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/batches/retrieve-results

---

# Stream batch items

> Phase 2 of 2-phase batch API. Accepts an NDJSON stream of batch items and enqueues them.
> Each line in the body should be a valid BatchItemNDJSON object.
> The stream is processed with backpressure - items are enqueued as they arrive.
> The batch is sealed when the stream completes successfully.

## OpenAPI

```json openapi POST /api/v3/batches/{batchId}/items
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev API",
    "description": "API for triggering events in Trigger.dev",
    "version": "1.0.0"
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API server"
    }
  ],
  "security": [
    {
      "BearerAuth": []
    }
  ],
  "paths": {
    "/api/v3/batches/{batchId}/items": {
      "post": {
        "x-trigger-access": "trigger:tasks",
        "operationId": "streamBatchItems",
        "externalDocs": {
          "description": "Find more info here",
          "url": "https://trigger.dev/docs/triggering"
        },
        "tags": [
          "Batches"
        ],
        "summary": "Stream batch items (Phase 2)",
        "description": "Phase 2 of 2-phase batch API. Accepts an NDJSON stream of batch items and enqueues them.\nEach line in the body should be a valid BatchItemNDJSON object.\nThe stream is processed with backpressure - items are enqueued as they arrive.\nThe batch is sealed when the stream completes successfully.\n",
        "parameters": [
          {
            "name": "batchId",
            "in": "path",
            "required": true,
            "description": "The batch ID returned from POST /api/v3/batches",
            "schema": {
              "type": "string"
            }
          }
        ],
        "requestBody": {
          "required": true,
          "content": {
            "application/x-ndjson": {
              "schema": {
                "type": "string",
                "description": "NDJSON (newline-delimited JSON) stream where each line is a BatchItemNDJSON object.\nExample:\n{\"index\":0,\"task\":\"my-task\",\"payload\":{\"key\":\"value1\"}}\n{\"index\":1,\"task\":\"my-task\",\"payload\":{\"key\":\"value2\"}}\n"
              }
            },
            "application/ndjson": {
              "schema": {
                "type": "string",
                "description": "NDJSON (newline-delimited JSON) stream where each line is a BatchItemNDJSON object.\n"
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Items successfully processed",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/StreamBatchItemsResponse"
                }
              }
            }
          },
          "400": {
            "description": "Invalid request (e.g., invalid JSON, item exceeds maximum size)",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/Error"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized - API key is missing or invalid",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/Error"
                }
              }
            }
          },
          "415": {
            "description": "Unsupported Media Type - Content-Type must be application/x-ndjson or application/ndjson",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/Error"
                }
              }
            }
          },
          "422": {
            "description": "Validation error",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/Error"
                }
              }
            }
          },
          "500": {
            "description": "Internal server error",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/Error"
                }
              }
            }
          }
        }
      }
    }
  },
  "components": {
    "schemas": {
      "StreamBatchItemsResponse": {
        "type": "object",
        "required": [
          "id",
          "itemsAccepted",
          "itemsDeduplicated",
          "sealed"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The batch ID."
          },
          "itemsAccepted": {
            "type": "integer",
            "description": "Number of items successfully accepted."
          },
          "itemsDeduplicated": {
            "type": "integer",
            "description": "Number of items that were deduplicated (already enqueued)."
          },
          "sealed": {
            "type": "boolean",
            "description": "Whether the batch was sealed and is ready for processing.\nIf false, the batch needs more items before processing can start.\nClients should check this field and retry with missing items if needed.\n"
          },
          "enqueuedCount": {
            "type": "integer",
            "description": "Total items currently enqueued. Only present when sealed=false to help with retries."
          },
          "expectedCount": {
            "type": "integer",
            "description": "Expected total item count. Only present when sealed=false to help with retries."
          }
        }
      },
      "Error": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string"
          }
        }
      }
    },
    "securitySchemes": {
      "BearerAuth": {
        "type": "http",
        "scheme": "bearer",
        "bearerFormat": "JWT"
      }
    }
  }
}
```


Source: https://trigger.dev/docs/management/batches/stream-items

---

# List runs

> List runs in a specific environment. You can filter the runs by status, created at, task identifier, version, and more. Without a `filter[createdAt]` value, only runs created in the last 7 days are returned. This endpoint is for browsing, reporting, and bulk operations, not for coordinating runs, so don't call it before every trigger or poll it in a loop. See [runs.list() best practices](https://trigger.dev/docs/runs/list-best-practices.md).

## OpenAPI

````json v3-openapi GET /api/v1/runs
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/runs": {
      "get": {
        "x-trigger-access": "read:runs",
        "operationId": "list_runs_v1",
        "summary": "List runs",
        "description": "List runs in a specific environment. You can filter the runs by status, created at, task identifier, version, and more. Without a `filter[createdAt]` value, only runs created in the last 7 days are returned. This endpoint is for browsing, reporting, and bulk operations, not for coordinating runs, so don't call it before every trigger or poll it in a loop. See [runs.list() best practices](/runs/list-best-practices).",
        "parameters": [
          {
            "$ref": "#/components/parameters/cursorPagination"
          },
          {
            "$ref": "#/components/parameters/runsFilter"
          }
        ],
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ListRunsResult"
                }
              }
            }
          },
          "400": {
            "description": "Invalid query parameters",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorWithDetailsResponse"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          }
        },
        "tags": [
          "runs"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "label": "List runs",
            "source": "import { runs } from \"@trigger.dev/sdk\";\n\n// Get the first page of runs created in the last day\nlet page = await runs.list({ period: \"1d\", limit: 20 });\n\nfor (const run of page.data) {\n  console.log(`Run ID: ${run.id}, Status: ${run.status}`);\n}\n\n// Convenience methods are provided for manually paginating:\nwhile (page.hasNextPage()) {\n  page = await page.getNextPage();\n  // Do something with the next page of runs\n}\n\n// Auto-paginate through all runs created in the last day\nconst allRuns = [];\n\nfor await (const run of runs.list({ period: \"1d\", limit: 20 })) {\n  allRuns.push(run);\n}"
          },
          {
            "lang": "typescript",
            "label": "Filter runs",
            "source": "import { runs } from \"@trigger.dev/sdk\";\n\nconst response = await runs.list({\n  status: [\"QUEUED\", \"EXECUTING\"],\n  taskIdentifier: [\"my-task\", \"my-other-task\"],\n  from: new Date(Date.now() - 24 * 60 * 60 * 1000), // last 24 hours\n  to: new Date(),\n});\n\nfor (const run of response.data) {\n  console.log(`Run ID: ${run.id}, Status: ${run.status}`);\n}"
          }
        ]
      }
    }
  },
  "components": {
    "parameters": {
      "cursorPagination": {
        "in": "query",
        "name": "page",
        "style": "deepObject",
        "explode": true,
        "description": "Use this parameter to paginate the results. You can specify the number of runs per page, and the ID of the run to start the page after or before.\n\nFor object fields like `page`, you should use the \"form\" encoding style. For example, to get the next page of runs, you can use `page[after]=run_1234`.\n",
        "schema": {
          "type": "object",
          "properties": {
            "size": {
              "type": "integer",
              "maximum": 100,
              "minimum": 10,
              "default": 25,
              "description": "Number of runs per page. Maximum is 100."
            },
            "after": {
              "type": "string",
              "description": "The ID of the run to start the page after. This will set the direction of the pagination to forward."
            },
            "before": {
              "type": "string",
              "description": "The ID of the run to start the page before. This will set the direction of the pagination to backward."
            }
          }
        }
      },
      "runsFilter": {
        "in": "query",
        "name": "filter",
        "style": "deepObject",
        "explode": true,
        "description": "Use this parameter to filter the runs. You can filter by created at, status, task identifier, and version.\n\nFor array fields, you can provide multiple values to filter by using a comma-separated list. For example, to get QUEUED and EXECUTING runs, you can use `filter[status]=QUEUED,EXECUTING`.\n\nFor object fields, you should use the \"form\" encoding style. For example, to filter by the period, you can use `filter[createdAt][period]=1d`.\n",
        "schema": {
          "$ref": "#/components/schemas/CommonRunsFilter"
        }
      }
    },
    "schemas": {
      "CommonRunsFilter": {
        "type": "object",
        "properties": {
          "createdAt": {
            "type": "object",
            "description": "Without `period`, `from` or `to`, only runs created in the last 7 days are listed. The response's `appliedFilters.createdAt` says which window was used.",
            "properties": {
              "from": {
                "type": "string",
                "format": "date-time",
                "description": "The start date to filter the runs by"
              },
              "to": {
                "type": "string",
                "format": "date-time",
                "description": "The end date to filter the runs by"
              },
              "period": {
                "type": "string",
                "description": "The period to filter the runs by",
                "example": "1d"
              }
            }
          },
          "status": {
            "type": "array",
            "items": {
              "type": "string",
              "description": "The status of the run",
              "enum": [
                "PENDING_VERSION",
                "QUEUED",
                "EXECUTING",
                "REATTEMPTING",
                "FROZEN",
                "COMPLETED",
                "CANCELED",
                "FAILED",
                "CRASHED",
                "INTERRUPTED",
                "SYSTEM_FAILURE"
              ]
            }
          },
          "taskIdentifier": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "description": "The identifier of the task that was run"
          },
          "version": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "description": "The version of the worker that executed the run"
          },
          "bulkAction": {
            "type": "string",
            "description": "The bulk action ID to filter the runs by",
            "example": "bulk_1234"
          },
          "schedule": {
            "type": "string",
            "description": "The schedule ID to filter the runs by",
            "example": "schedule_1234"
          },
          "isTest": {
            "type": "boolean",
            "description": "Whether the run is a test run or not",
            "example": false
          },
          "tag": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "description": "The tags that are attached to the run"
          },
          "error": {
            "type": "string",
            "description": "An error group ID (starts with `error_`). Lists the runs behind that error group.",
            "example": "error_8f3b2a1c9d4e5f60"
          }
        }
      },
      "ListRunsResult": {
        "type": "object",
        "properties": {
          "data": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/ListRunItem"
            }
          },
          "pagination": {
            "type": "object",
            "properties": {
              "next": {
                "type": "string",
                "description": "The run ID to start the next page after. This should be used as the `page[after]` parameter in the next request.",
                "example": "run_1234"
              },
              "previous": {
                "type": "string",
                "description": "The run ID to start the previous page before. This should be used as the `page[before]` parameter in the next request.",
                "example": "run_5678"
              }
            }
          },
          "appliedFilters": {
            "type": "object",
            "description": "The filters the list was run with, including defaults the request didn't set.",
            "properties": {
              "createdAt": {
                "type": "object",
                "description": "The creation-time window the list used.",
                "properties": {
                  "period": {
                    "type": "string",
                    "description": "The period, when the list used one.",
                    "example": "7d"
                  },
                  "from": {
                    "type": "string",
                    "format": "date-time",
                    "description": "The start of the window, when the request set `filter[createdAt][from]`."
                  },
                  "to": {
                    "type": "string",
                    "format": "date-time",
                    "description": "The end of the window, when the request set `filter[createdAt][to]`."
                  },
                  "isDefault": {
                    "type": "boolean",
                    "description": "True when the request set no period, from or to, so the default 7-day period applied."
                  }
                }
              }
            }
          }
        }
      },
      "ListRunItem": {
        "type": "object",
        "required": [
          "id",
          "status",
          "taskIdentifier",
          "createdAt",
          "updatedAt",
          "isTest",
          "env"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The unique ID of the run, prefixed with `run_`",
            "example": "run_1234"
          },
          "status": {
            "type": "string",
            "description": "The status of the run",
            "enum": [
              "PENDING_VERSION",
              "QUEUED",
              "EXECUTING",
              "REATTEMPTING",
              "FROZEN",
              "COMPLETED",
              "CANCELED",
              "FAILED",
              "CRASHED",
              "INTERRUPTED",
              "SYSTEM_FAILURE"
            ]
          },
          "taskIdentifier": {
            "type": "string",
            "description": "The identifier of the task that was run",
            "example": "my-task"
          },
          "version": {
            "type": "string",
            "example": 20240523.1,
            "description": "The version of the worker that executed the run"
          },
          "env": {
            "type": "object",
            "description": "The environment of the run",
            "required": [
              "id",
              "name"
            ],
            "properties": {
              "id": {
                "type": "string",
                "description": "The unique ID of the environment",
                "example": "cl1234"
              },
              "name": {
                "type": "string",
                "description": "The name of the environment",
                "example": "dev"
              },
              "user": {
                "type": "string",
                "description": "If this is a dev environment, the username of the user represented by this environment",
                "example": "Anna"
              }
            }
          },
          "idempotencyKey": {
            "type": "string",
            "description": "The idempotency key used to prevent creating duplicate runs, if provided",
            "example": "idempotency_key_1234"
          },
          "isTest": {
            "type": "boolean",
            "description": "Whether the run is a test run or not",
            "example": false
          },
          "createdAt": {
            "type": "string",
            "format": "date-time"
          },
          "updatedAt": {
            "type": "string",
            "format": "date-time"
          },
          "startedAt": {
            "type": "string",
            "format": "date-time",
            "description": "The time the run started"
          },
          "finishedAt": {
            "type": "string",
            "format": "date-time",
            "description": "The time the run finished"
          },
          "delayedUntil": {
            "type": "string",
            "format": "date-time",
            "description": "If the run was triggered with a delay, this will be the time the run will be enqueued to execute"
          },
          "ttl": {
            "$ref": "#/components/schemas/TTL"
          },
          "expiredAt": {
            "type": "string",
            "format": "date-time",
            "description": "If the run had a TTL and that time has passed, when the run \"expired\"."
          },
          "tags": {
            "type": "array",
            "description": "Tags can be attached to a run to make it easy to find runs (in the dashboard or using SDK functions like `runs.list`)",
            "example": [
              "user_5df987al13",
              "org_c6b7dycmxw"
            ],
            "items": {
              "type": "string",
              "description": "A tag must be between 1 and 128 characters, a run can have up to 10 tags attached to it."
            }
          },
          "costInCents": {
            "type": "number",
            "example": 0.00292,
            "description": "The compute cost of the run (so far) in cents. This cost does not apply to DEV runs."
          },
          "baseCostInCents": {
            "type": "number",
            "example": 0.0025,
            "description": "The invocation cost of the run in cents. This cost does not apply to DEV runs."
          },
          "durationMs": {
            "type": "number",
            "example": 491,
            "description": "The duration of compute (so far) in milliseconds. This does not include waits."
          }
        }
      },
      "TTL": {
        "type": [
          "string",
          "number"
        ],
        "description": "The time-to-live for this run. If the run is not executed within this time, it will be removed from the queue and never execute. You can use a string in this format: `1h`, `1m`, `1h42m` or a number of seconds (min. 1).",
        "example": "1h42m"
      },
      "ErrorWithDetailsResponse": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "example": "Query Error"
          },
          "details": {
            "type": "array",
            "items": {
              "type": "object",
              "required": [
                "code",
                "message"
              ],
              "properties": {
                "code": {
                  "type": "string",
                  "description": "The error code",
                  "example": "custom"
                },
                "message": {
                  "type": "string",
                  "description": "The error message",
                  "example": "Invalid status values: FOOBAR"
                },
                "path": {
                  "type": "array",
                  "items": {
                    "type": "string"
                  },
                  "description": "The relevant path in the request",
                  "example": [
                    "filter[status]"
                  ]
                }
              }
            }
          }
        },
        "required": [
          "error"
        ]
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/runs/list

---

# Retrieve run

> Retrieve information about a run, including its status, payload, output, and attempts. If you authenticate with a Public API key, we will omit the payload and output fields for security reasons.

## OpenAPI

````json v3-openapi GET /api/v3/runs/{runId}
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v3/runs/{runId}": {
      "parameters": [
        {
          "$ref": "#/components/parameters/runId"
        }
      ],
      "get": {
        "x-trigger-access": "read:runs",
        "operationId": "retrieve_run_v1",
        "summary": "Retrieve a run",
        "description": "Retrieve information about a run, including its status, payload, output, and attempts. If you authenticate with a Public API key, we will omit the payload and output fields for security reasons.\n",
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/RetrieveRunResponse"
                }
              }
            }
          },
          "400": {
            "description": "Invalid request",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string",
                      "enum": [
                        "Invalid or missing run ID"
                      ]
                    }
                  }
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string",
                      "enum": [
                        "Invalid or Missing API key"
                      ]
                    }
                  }
                }
              }
            }
          },
          "404": {
            "description": "Resource not found",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string",
                      "enum": [
                        "Run not found"
                      ]
                    }
                  }
                }
              }
            }
          }
        },
        "tags": [
          "run"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { runs } from \"@trigger.dev/sdk\";\n\nconst result = await runs.retrieve(\"run_1234\");\n\n// We include boolean helpers to check the status of the run\n// (isSuccess, isFailed, isCompleted, etc.)\nif (result.isSuccess) {\n  console.log(\"Run was successful with output\", result.output);\n}\n\n// You also have access to the run status that includes more granular information\nconsole.log(\"Run status:\", result.status);\n\n// You can access the payload and output\nconsole.log(\"Payload:\", result.payload);\nconsole.log(\"Output:\", result.output);\n\n// You can see how many attempts the run has made, and the error if it failed\nconsole.log(\"Attempts:\", result.attemptCount);\n\nif (result.error) {\n  console.log(\"Run failed with error:\", result.error);\n}"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "RetrieveRunResponse": {
        "allOf": [
          {
            "$ref": "#/components/schemas/CommonRunObject"
          },
          {
            "type": "object",
            "required": [
              "attemptCount",
              "attempts"
            ],
            "properties": {
              "payload": {
                "type": "object",
                "description": "The payload that was sent to the task. Will be omitted if the request was made with a Public API key",
                "example": {
                  "foo": "bar"
                }
              },
              "payloadPresignedUrl": {
                "type": "string",
                "description": "The presigned URL to download the payload. Will only be included if the payload is too large to be included in the response. Expires in 5 minutes.",
                "example": "https://r2.cloudflarestorage.com/packets/yubjwjsfkxnylobaqvqz/dev/run_p4omhh45hgxxnq1re6ovy/payload.json?X-Amz-Expires=300&X-Amz-Date=20240625T154526Z&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=10b064e58a0680db5b5e077be2be3b2a%2F20240625%2Fauto%2Fs3%2Faws4_request&X-Amz-SignedHeaders=host&X-Amz-Signature=88604cb993ffc151b4d73f2439da431d9928488e4b3dcfa4a7c8f1819"
              },
              "output": {
                "type": "object",
                "description": "The output of the run. Will be omitted if the request was made with a Public API key",
                "example": {
                  "foo": "bar"
                }
              },
              "outputPresignedUrl": {
                "type": "string",
                "description": "The presigned URL to download the output. Will only be included if the output is too large to be included in the response. Expires in 5 minutes.",
                "example": "https://r2.cloudflarestorage.com/packets/yubjwjsfkxnylobaqvqz/dev/run_p4omhh45hgxxnq1re6ovy/payload.json?X-Amz-Expires=300&X-Amz-Date=20240625T154526Z&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=10b064e58a0680db5b5e077be2be3b2a%2F20240625%2Fauto%2Fs3%2Faws4_request&X-Amz-SignedHeaders=host&X-Amz-Signature=88604cb993ffc151b4d73f2439da431d9928488e4b3dcfa4a7c8f1819"
              },
              "relatedRuns": {
                "type": "object",
                "properties": {
                  "root": {
                    "$ref": "#/components/schemas/CommonRunObject",
                    "description": "The root run of the run hierarchy. Will be omitted if the run is the root run"
                  },
                  "parent": {
                    "$ref": "#/components/schemas/CommonRunObject",
                    "description": "The parent run of the run. Will be omitted if the run is the root run"
                  },
                  "children": {
                    "description": "The immediate children of the run. Will be omitted if the run has no children",
                    "type": "array",
                    "items": {
                      "$ref": "#/components/schemas/CommonRunObject"
                    }
                  }
                }
              },
              "schedule": {
                "type": "object",
                "description": "The schedule that triggered the run. Will be omitted if the run was not triggered by a schedule",
                "required": [
                  "id",
                  "generator"
                ],
                "properties": {
                  "id": {
                    "type": "string",
                    "description": "The unique ID of the schedule, prefixed with `sched_`",
                    "example": "sched_1234"
                  },
                  "externalId": {
                    "type": "string",
                    "description": "The external ID of the schedule. Can be anything that is useful to you (e.g., user ID, org ID, etc.)",
                    "example": "user_1234"
                  },
                  "deduplicationKey": {
                    "type": "string",
                    "description": "The deduplication key used to prevent creating duplicate schedules",
                    "example": "dedup_key_1234"
                  },
                  "generator": {
                    "type": "object",
                    "properties": {
                      "type": {
                        "type": "string",
                        "enum": [
                          "CRON"
                        ]
                      },
                      "expression": {
                        "type": "string",
                        "description": "The cron expression used to generate the schedule",
                        "example": "0 0 * * *"
                      },
                      "description": {
                        "type": "string",
                        "description": "The description of the generator in plain english",
                        "example": "Every day at midnight"
                      }
                    }
                  }
                }
              },
              "attemptCount": {
                "type": "integer",
                "description": "The number of attempts the run has made.",
                "example": 1
              },
              "error": {
                "$ref": "#/components/schemas/SerializedError",
                "description": "The error from the run, if it failed."
              },
              "attempts": {
                "type": "array",
                "deprecated": true,
                "description": "Always an empty array. Use `attemptCount` and `error` instead.",
                "items": {
                  "type": "object",
                  "required": [
                    "id",
                    "status",
                    "createdAt",
                    "updatedAt"
                  ],
                  "properties": {
                    "id": {
                      "type": "string",
                      "description": "The unique ID of the attempt, prefixed with `attempt_`",
                      "example": "attempt_1234"
                    },
                    "status": {
                      "type": "string",
                      "enum": [
                        "PENDING",
                        "EXECUTING",
                        "PAUSED",
                        "COMPLETED",
                        "FAILED",
                        "CANCELED"
                      ]
                    },
                    "error": {
                      "$ref": "#/components/schemas/SerializedError"
                    },
                    "createdAt": {
                      "type": "string",
                      "format": "date-time"
                    },
                    "updatedAt": {
                      "type": "string",
                      "format": "date-time"
                    },
                    "startedAt": {
                      "type": "string",
                      "format": "date-time"
                    },
                    "completedAt": {
                      "type": "string",
                      "format": "date-time"
                    }
                  }
                }
              }
            }
          }
        ]
      },
      "CommonRunObject": {
        "type": "object",
        "required": [
          "id",
          "status",
          "taskIdentifier",
          "createdAt",
          "updatedAt"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The unique ID of the run, prefixed with `run_`",
            "example": "run_1234"
          },
          "status": {
            "type": "string",
            "description": "The status of the run",
            "enum": [
              "PENDING_VERSION",
              "DELAYED",
              "QUEUED",
              "EXECUTING",
              "REATTEMPTING",
              "FROZEN",
              "COMPLETED",
              "CANCELED",
              "FAILED",
              "CRASHED",
              "INTERRUPTED",
              "SYSTEM_FAILURE"
            ]
          },
          "taskIdentifier": {
            "type": "string",
            "description": "The identifier of the task that was run",
            "example": "my-task"
          },
          "version": {
            "type": "string",
            "example": 20240523.1,
            "description": "The version of the worker that executed the run"
          },
          "idempotencyKey": {
            "type": "string",
            "description": "The idempotency key used to prevent creating duplicate runs, if provided",
            "example": "idempotency_key_1234"
          },
          "createdAt": {
            "type": "string",
            "format": "date-time"
          },
          "updatedAt": {
            "type": "string",
            "format": "date-time"
          },
          "isTest": {
            "type": "boolean",
            "description": "Whether the run is a test run or not",
            "example": false
          },
          "startedAt": {
            "type": "string",
            "format": "date-time",
            "description": "The time the run started"
          },
          "finishedAt": {
            "type": "string",
            "format": "date-time",
            "description": "The time the run finished"
          },
          "delayedUntil": {
            "type": "string",
            "format": "date-time",
            "description": "If the run was triggered with a delay, this will be the time the run will be enqueued to execute"
          },
          "ttl": {
            "$ref": "#/components/schemas/TTL"
          },
          "expiredAt": {
            "type": "string",
            "format": "date-time",
            "description": "If the run had a TTL and that time has passed, when the run \"expired\"."
          },
          "tags": {
            "type": "array",
            "description": "Tags can be attached to a run to make it easy to find runs (in the dashboard or using SDK functions like `runs.list`)",
            "example": [
              "user_5df987al13",
              "org_c6b7dycmxw"
            ],
            "items": {
              "type": "string",
              "description": "A tag must be between 1 and 128 characters, a run can have up to 10 tags attached to it."
            }
          },
          "metadata": {
            "type": "object",
            "description": "The metadata of the run. See [Metadata](/runs/metadata) for more information.",
            "example": {
              "foo": "bar"
            }
          },
          "costInCents": {
            "type": "number",
            "example": 0.00292,
            "description": "The compute cost of the run (so far) in cents. This cost does not apply to DEV runs."
          },
          "baseCostInCents": {
            "type": "number",
            "example": 0.0025,
            "description": "The invocation cost of the run in cents. This cost does not apply to DEV runs."
          },
          "durationMs": {
            "type": "number",
            "example": 491,
            "description": "The duration of compute (so far) in milliseconds. This does not include waits."
          },
          "depth": {
            "type": "integer",
            "example": 0,
            "description": "The depth of the run in the task run hierarchy. The root run has a depth of 0."
          },
          "batchId": {
            "type": "string",
            "description": "The ID of the batch that this run belongs to",
            "example": "batch_1234"
          },
          "triggerFunction": {
            "type": "string",
            "description": "The name of the function that triggered the run",
            "enum": [
              "trigger",
              "triggerAndWait",
              "batchTrigger",
              "batchTriggerAndWait"
            ]
          }
        }
      },
      "TTL": {
        "type": [
          "string",
          "number"
        ],
        "description": "The time-to-live for this run. If the run is not executed within this time, it will be removed from the queue and never execute. You can use a string in this format: `1h`, `1m`, `1h42m` or a number of seconds (min. 1).",
        "example": "1h42m"
      },
      "SerializedError": {
        "type": "object",
        "required": [
          "message"
        ],
        "properties": {
          "message": {
            "type": "string",
            "example": "Something went wrong"
          },
          "name": {
            "type": "string",
            "example": "Error"
          },
          "stackTrace": {
            "type": "string",
            "example": "Error: Something went wrong"
          }
        }
      }
    },
    "parameters": {
      "runId": {
        "in": "path",
        "name": "runId",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The ID of an run, starts with `run_`. The run ID will be returned when you trigger a run on a task.\n",
        "example": "run_1234"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/runs/retrieve

---

# Replay run

> Creates a new run with the same payload and options as the original run, in the same environment. Send a body to override the payload, metadata, or trigger options for the new run. The body is optional; an empty body replays the run unchanged.

## OpenAPI

````json v3-openapi POST /api/v1/runs/{runId}/replay
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/runs/{runId}/replay": {
      "parameters": [
        {
          "$ref": "#/components/parameters/runId"
        }
      ],
      "post": {
        "x-trigger-access": "write:runs",
        "operationId": "replay_run_v1",
        "summary": "Replay a run",
        "description": "Creates a new run with the same payload and options as the original run, in the same environment. Send a body to override the payload, metadata, or trigger options for the new run. The body is optional; an empty body replays the run unchanged.",
        "requestBody": {
          "required": false,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "additionalProperties": false,
                "properties": {
                  "payload": {
                    "description": "The payload for the new run. Omit it to reuse the original run's payload."
                  },
                  "payloadType": {
                    "type": "string",
                    "enum": [
                      "application/json",
                      "application/super+json"
                    ],
                    "description": "How `payload` is encoded. Defaults to `application/json`. With `application/super+json`, `payload` must be a SuperJSON string, which keeps types like `Date` and `BigInt`. The SDK sends this automatically."
                  },
                  "metadata": {
                    "type": "object",
                    "additionalProperties": true,
                    "description": "Metadata for the new run. Omit it to reuse the original run's metadata."
                  },
                  "tags": {
                    "allOf": [
                      {
                        "$ref": "#/components/schemas/RunTags"
                      }
                    ],
                    "description": "Tags for the new run. Replaces the original run's tags."
                  },
                  "queue": {
                    "type": "string",
                    "description": "The name of an existing queue in the environment to run on."
                  },
                  "concurrencyKey": {
                    "type": "string",
                    "description": "The concurrency key for the new run."
                  },
                  "machine": {
                    "type": "string",
                    "enum": [
                      "micro",
                      "small-1x",
                      "small-2x",
                      "medium-1x",
                      "medium-2x",
                      "large-1x",
                      "large-2x"
                    ],
                    "example": "small-2x",
                    "description": "The machine preset for the new run."
                  },
                  "version": {
                    "type": "string",
                    "description": "Lock the new run to this deployed version, for example `20250101.1`. Defaults to the current version."
                  },
                  "region": {
                    "type": "string",
                    "description": "The region to run in. Defaults to the original run's region."
                  },
                  "delay": {
                    "type": "string",
                    "description": "Delay the new run, as a duration (`1h30m`) or an ISO 8601 date."
                  },
                  "ttl": {
                    "oneOf": [
                      {
                        "type": "string"
                      },
                      {
                        "type": "integer"
                      }
                    ],
                    "description": "How long the new run can stay queued before it expires, as a duration string (`10m`) or a number of seconds."
                  },
                  "idempotencyKey": {
                    "type": "string",
                    "maxLength": 2048,
                    "description": "An idempotency key for the new run. A repeated request with the same key returns the same run."
                  },
                  "idempotencyKeyTTL": {
                    "type": "string",
                    "description": "How long the idempotency key is valid, as a duration (`1h`)."
                  },
                  "maxAttempts": {
                    "type": "integer",
                    "minimum": 1,
                    "description": "The maximum number of attempts for the new run."
                  },
                  "maxDuration": {
                    "type": "number",
                    "description": "The maximum duration of the new run in seconds."
                  },
                  "priority": {
                    "type": "number",
                    "description": "Priority offset in seconds. Higher values are dequeued sooner."
                  }
                }
              },
              "example": {
                "payload": {
                  "userId": "user_456"
                },
                "tags": [
                  "replayed"
                ],
                "delay": "10m"
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "id": {
                      "type": "string",
                      "description": "The ID of the new run."
                    }
                  }
                }
              }
            }
          },
          "400": {
            "description": "Invalid request, for example an unknown body field, an unknown queue, or a version that is not deployed to the environment.",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string",
                      "description": "What was wrong with the request."
                    }
                  }
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string",
                      "enum": [
                        "Invalid or Missing API key"
                      ]
                    }
                  }
                }
              }
            }
          },
          "403": {
            "description": "The credentials can't trigger the run's task. A replay starts a new run, so it needs permission to trigger the task as well as write access to the run.",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string"
                    }
                  }
                }
              }
            }
          },
          "404": {
            "description": "Resource not found",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string",
                      "enum": [
                        "Run not found"
                      ]
                    }
                  }
                }
              }
            }
          },
          "413": {
            "description": "The request body is larger than the maximum payload size."
          }
        },
        "tags": [
          "runs"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { runs } from \"@trigger.dev/sdk\";\n\nconst handle = await runs.replay(\"run_1234\");\n\nconst withOverrides = await runs.replay(\"run_1234\", {\n  payload: { userId: \"user_456\" },\n  tags: [\"replayed\"],\n  delay: \"10m\",\n});"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "RunTags": {
        "oneOf": [
          {
            "$ref": "#/components/schemas/RunTag"
          },
          {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/RunTag"
            },
            "maxItems": 10,
            "uniqueItems": true,
            "example": [
              "user_123456",
              "product_4629101"
            ]
          }
        ],
        "description": "One or more tags to attach to a run. Runs can have a maximum of 10 tags."
      },
      "RunTag": {
        "type": "string",
        "maxLength": 128,
        "description": "A single run tag. Must be less than 128 characters.",
        "example": "user_123456"
      }
    },
    "parameters": {
      "runId": {
        "in": "path",
        "name": "runId",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The ID of an run, starts with `run_`. The run ID will be returned when you trigger a run on a task.\n",
        "example": "run_1234"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/runs/replay

---

# Cancel run

> Cancels an in-progress run. If the run is already completed, this will have no effect.

## OpenAPI

````json v3-openapi POST /api/v2/runs/{runId}/cancel
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v2/runs/{runId}/cancel": {
      "parameters": [
        {
          "$ref": "#/components/parameters/runId"
        }
      ],
      "post": {
        "x-trigger-access": "write:runs",
        "operationId": "cancel_run_v1",
        "summary": "Cancel a run",
        "description": "Cancels an in-progress run. If the run is already completed, this will have no effect.",
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "id": {
                      "type": "string",
                      "description": "The ID of the run that was canceled.",
                      "example": "run_1234"
                    }
                  }
                }
              }
            }
          },
          "400": {
            "description": "Invalid request",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string",
                      "enum": [
                        "Invalid or missing run ID",
                        "Failed to create new run"
                      ]
                    }
                  }
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string",
                      "enum": [
                        "Invalid or Missing API key"
                      ]
                    }
                  }
                }
              }
            }
          },
          "404": {
            "description": "Resource not found",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string",
                      "enum": [
                        "Run not found"
                      ]
                    }
                  }
                }
              }
            }
          }
        },
        "tags": [
          "runs"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { runs } from \"@trigger.dev/sdk\";\n\nawait runs.cancel(\"run_1234\");"
          }
        ]
      }
    }
  },
  "components": {
    "parameters": {
      "runId": {
        "in": "path",
        "name": "runId",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The ID of an run, starts with `run_`. The run ID will be returned when you trigger a run on a task.\n",
        "example": "run_1234"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/runs/cancel

---

# Reschedule run

> Updates a delayed run with a new delay. Only valid when the run is in the DELAYED state.

## OpenAPI

````json v3-openapi POST /api/v1/runs/{runId}/reschedule
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/runs/{runId}/reschedule": {
      "parameters": [
        {
          "$ref": "#/components/parameters/runId"
        }
      ],
      "post": {
        "x-trigger-access": "write:runs",
        "operationId": "reschedule_run_v1",
        "summary": "Rescheduled a delayed run",
        "description": "Updates a delayed run with a new delay. Only valid when the run is in the DELAYED state.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/RescheduleRunRequestBody"
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/RetrieveRunResponse"
                }
              }
            }
          },
          "400": {
            "description": "Invalid request",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string",
                      "enum": [
                        "Invalid or missing run ID",
                        "Failed to create new run"
                      ]
                    }
                  }
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string",
                      "enum": [
                        "Invalid or Missing API key"
                      ]
                    }
                  }
                }
              }
            }
          },
          "404": {
            "description": "Resource not found",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string",
                      "enum": [
                        "Run not found"
                      ]
                    }
                  }
                }
              }
            }
          }
        },
        "tags": [
          "runs"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { runs } from \"@trigger.dev/sdk\";\n\nconst handle = await runs.reschedule(\"run_1234\", { delay: new Date(\"2024-06-29T20:45:56.340Z\") });"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "RescheduleRunRequestBody": {
        "type": "object",
        "properties": {
          "delay": {
            "oneOf": [
              {
                "type": "string",
                "description": "The duration to delay the run by. The duration should be in the format of `1d`, `6h`, `10m`, `11s`, etc.",
                "example": "1hr"
              },
              {
                "type": "string",
                "format": "date-time",
                "description": "The Date to delay the run until, e.g. `new Date()` or `\"2024-06-25T15:45:26Z\"`",
                "example": "2024-06-25T15:45:26Z"
              }
            ]
          }
        }
      },
      "RetrieveRunResponse": {
        "allOf": [
          {
            "$ref": "#/components/schemas/CommonRunObject"
          },
          {
            "type": "object",
            "required": [
              "attemptCount",
              "attempts"
            ],
            "properties": {
              "payload": {
                "type": "object",
                "description": "The payload that was sent to the task. Will be omitted if the request was made with a Public API key",
                "example": {
                  "foo": "bar"
                }
              },
              "payloadPresignedUrl": {
                "type": "string",
                "description": "The presigned URL to download the payload. Will only be included if the payload is too large to be included in the response. Expires in 5 minutes.",
                "example": "https://r2.cloudflarestorage.com/packets/yubjwjsfkxnylobaqvqz/dev/run_p4omhh45hgxxnq1re6ovy/payload.json?X-Amz-Expires=300&X-Amz-Date=20240625T154526Z&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=10b064e58a0680db5b5e077be2be3b2a%2F20240625%2Fauto%2Fs3%2Faws4_request&X-Amz-SignedHeaders=host&X-Amz-Signature=88604cb993ffc151b4d73f2439da431d9928488e4b3dcfa4a7c8f1819"
              },
              "output": {
                "type": "object",
                "description": "The output of the run. Will be omitted if the request was made with a Public API key",
                "example": {
                  "foo": "bar"
                }
              },
              "outputPresignedUrl": {
                "type": "string",
                "description": "The presigned URL to download the output. Will only be included if the output is too large to be included in the response. Expires in 5 minutes.",
                "example": "https://r2.cloudflarestorage.com/packets/yubjwjsfkxnylobaqvqz/dev/run_p4omhh45hgxxnq1re6ovy/payload.json?X-Amz-Expires=300&X-Amz-Date=20240625T154526Z&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=10b064e58a0680db5b5e077be2be3b2a%2F20240625%2Fauto%2Fs3%2Faws4_request&X-Amz-SignedHeaders=host&X-Amz-Signature=88604cb993ffc151b4d73f2439da431d9928488e4b3dcfa4a7c8f1819"
              },
              "relatedRuns": {
                "type": "object",
                "properties": {
                  "root": {
                    "$ref": "#/components/schemas/CommonRunObject",
                    "description": "The root run of the run hierarchy. Will be omitted if the run is the root run"
                  },
                  "parent": {
                    "$ref": "#/components/schemas/CommonRunObject",
                    "description": "The parent run of the run. Will be omitted if the run is the root run"
                  },
                  "children": {
                    "description": "The immediate children of the run. Will be omitted if the run has no children",
                    "type": "array",
                    "items": {
                      "$ref": "#/components/schemas/CommonRunObject"
                    }
                  }
                }
              },
              "schedule": {
                "type": "object",
                "description": "The schedule that triggered the run. Will be omitted if the run was not triggered by a schedule",
                "required": [
                  "id",
                  "generator"
                ],
                "properties": {
                  "id": {
                    "type": "string",
                    "description": "The unique ID of the schedule, prefixed with `sched_`",
                    "example": "sched_1234"
                  },
                  "externalId": {
                    "type": "string",
                    "description": "The external ID of the schedule. Can be anything that is useful to you (e.g., user ID, org ID, etc.)",
                    "example": "user_1234"
                  },
                  "deduplicationKey": {
                    "type": "string",
                    "description": "The deduplication key used to prevent creating duplicate schedules",
                    "example": "dedup_key_1234"
                  },
                  "generator": {
                    "type": "object",
                    "properties": {
                      "type": {
                        "type": "string",
                        "enum": [
                          "CRON"
                        ]
                      },
                      "expression": {
                        "type": "string",
                        "description": "The cron expression used to generate the schedule",
                        "example": "0 0 * * *"
                      },
                      "description": {
                        "type": "string",
                        "description": "The description of the generator in plain english",
                        "example": "Every day at midnight"
                      }
                    }
                  }
                }
              },
              "attemptCount": {
                "type": "integer",
                "description": "The number of attempts the run has made.",
                "example": 1
              },
              "error": {
                "$ref": "#/components/schemas/SerializedError",
                "description": "The error from the run, if it failed."
              },
              "attempts": {
                "type": "array",
                "deprecated": true,
                "description": "Always an empty array. Use `attemptCount` and `error` instead.",
                "items": {
                  "type": "object",
                  "required": [
                    "id",
                    "status",
                    "createdAt",
                    "updatedAt"
                  ],
                  "properties": {
                    "id": {
                      "type": "string",
                      "description": "The unique ID of the attempt, prefixed with `attempt_`",
                      "example": "attempt_1234"
                    },
                    "status": {
                      "type": "string",
                      "enum": [
                        "PENDING",
                        "EXECUTING",
                        "PAUSED",
                        "COMPLETED",
                        "FAILED",
                        "CANCELED"
                      ]
                    },
                    "error": {
                      "$ref": "#/components/schemas/SerializedError"
                    },
                    "createdAt": {
                      "type": "string",
                      "format": "date-time"
                    },
                    "updatedAt": {
                      "type": "string",
                      "format": "date-time"
                    },
                    "startedAt": {
                      "type": "string",
                      "format": "date-time"
                    },
                    "completedAt": {
                      "type": "string",
                      "format": "date-time"
                    }
                  }
                }
              }
            }
          }
        ]
      },
      "CommonRunObject": {
        "type": "object",
        "required": [
          "id",
          "status",
          "taskIdentifier",
          "createdAt",
          "updatedAt"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The unique ID of the run, prefixed with `run_`",
            "example": "run_1234"
          },
          "status": {
            "type": "string",
            "description": "The status of the run",
            "enum": [
              "PENDING_VERSION",
              "DELAYED",
              "QUEUED",
              "EXECUTING",
              "REATTEMPTING",
              "FROZEN",
              "COMPLETED",
              "CANCELED",
              "FAILED",
              "CRASHED",
              "INTERRUPTED",
              "SYSTEM_FAILURE"
            ]
          },
          "taskIdentifier": {
            "type": "string",
            "description": "The identifier of the task that was run",
            "example": "my-task"
          },
          "version": {
            "type": "string",
            "example": 20240523.1,
            "description": "The version of the worker that executed the run"
          },
          "idempotencyKey": {
            "type": "string",
            "description": "The idempotency key used to prevent creating duplicate runs, if provided",
            "example": "idempotency_key_1234"
          },
          "createdAt": {
            "type": "string",
            "format": "date-time"
          },
          "updatedAt": {
            "type": "string",
            "format": "date-time"
          },
          "isTest": {
            "type": "boolean",
            "description": "Whether the run is a test run or not",
            "example": false
          },
          "startedAt": {
            "type": "string",
            "format": "date-time",
            "description": "The time the run started"
          },
          "finishedAt": {
            "type": "string",
            "format": "date-time",
            "description": "The time the run finished"
          },
          "delayedUntil": {
            "type": "string",
            "format": "date-time",
            "description": "If the run was triggered with a delay, this will be the time the run will be enqueued to execute"
          },
          "ttl": {
            "$ref": "#/components/schemas/TTL"
          },
          "expiredAt": {
            "type": "string",
            "format": "date-time",
            "description": "If the run had a TTL and that time has passed, when the run \"expired\"."
          },
          "tags": {
            "type": "array",
            "description": "Tags can be attached to a run to make it easy to find runs (in the dashboard or using SDK functions like `runs.list`)",
            "example": [
              "user_5df987al13",
              "org_c6b7dycmxw"
            ],
            "items": {
              "type": "string",
              "description": "A tag must be between 1 and 128 characters, a run can have up to 10 tags attached to it."
            }
          },
          "metadata": {
            "type": "object",
            "description": "The metadata of the run. See [Metadata](/runs/metadata) for more information.",
            "example": {
              "foo": "bar"
            }
          },
          "costInCents": {
            "type": "number",
            "example": 0.00292,
            "description": "The compute cost of the run (so far) in cents. This cost does not apply to DEV runs."
          },
          "baseCostInCents": {
            "type": "number",
            "example": 0.0025,
            "description": "The invocation cost of the run in cents. This cost does not apply to DEV runs."
          },
          "durationMs": {
            "type": "number",
            "example": 491,
            "description": "The duration of compute (so far) in milliseconds. This does not include waits."
          },
          "depth": {
            "type": "integer",
            "example": 0,
            "description": "The depth of the run in the task run hierarchy. The root run has a depth of 0."
          },
          "batchId": {
            "type": "string",
            "description": "The ID of the batch that this run belongs to",
            "example": "batch_1234"
          },
          "triggerFunction": {
            "type": "string",
            "description": "The name of the function that triggered the run",
            "enum": [
              "trigger",
              "triggerAndWait",
              "batchTrigger",
              "batchTriggerAndWait"
            ]
          }
        }
      },
      "TTL": {
        "type": [
          "string",
          "number"
        ],
        "description": "The time-to-live for this run. If the run is not executed within this time, it will be removed from the queue and never execute. You can use a string in this format: `1h`, `1m`, `1h42m` or a number of seconds (min. 1).",
        "example": "1h42m"
      },
      "SerializedError": {
        "type": "object",
        "required": [
          "message"
        ],
        "properties": {
          "message": {
            "type": "string",
            "example": "Something went wrong"
          },
          "name": {
            "type": "string",
            "example": "Error"
          },
          "stackTrace": {
            "type": "string",
            "example": "Error: Something went wrong"
          }
        }
      }
    },
    "parameters": {
      "runId": {
        "in": "path",
        "name": "runId",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The ID of an run, starts with `run_`. The run ID will be returned when you trigger a run on a task.\n",
        "example": "run_1234"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/runs/reschedule

---

# Update metadata

> Update the metadata of a run.

## OpenAPI

````json v3-openapi PUT /api/v1/runs/{runId}/metadata
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/runs/{runId}/metadata": {
      "parameters": [
        {
          "$ref": "#/components/parameters/runId"
        }
      ],
      "put": {
        "x-trigger-access": "write:runs",
        "operationId": "update_run_metadata_v1",
        "summary": "Update run metadata",
        "description": "Update the metadata of a run.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "properties": {
                  "metadata": {
                    "type": "object",
                    "description": "The new metadata to set on the run.",
                    "example": {
                      "key": "value"
                    }
                  }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "metadata": {
                      "type": "object",
                      "description": "The updated metadata of the run."
                    }
                  }
                }
              }
            }
          },
          "400": {
            "description": "Invalid request",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string",
                      "enum": [
                        "Invalid or missing run ID",
                        "Invalid metadata"
                      ]
                    }
                  }
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string",
                      "enum": [
                        "Invalid or Missing API key"
                      ]
                    }
                  }
                }
              }
            }
          },
          "404": {
            "description": "Resource not found",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string",
                      "enum": [
                        "Task Run not found"
                      ]
                    }
                  }
                }
              }
            }
          }
        },
        "tags": [
          "runs"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "label": "Save metadata",
            "source": "import { metadata, task } from \"@trigger.dev/sdk\";\n\nexport const myTask = task({\n  id: \"my-task\",\n  run: async () => {\n    await metadata.save({ key: \"value\" });\n  }\n});"
          }
        ]
      }
    }
  },
  "components": {
    "parameters": {
      "runId": {
        "in": "path",
        "name": "runId",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The ID of an run, starts with `run_`. The run ID will be returned when you trigger a run on a task.\n",
        "example": "run_1234"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/runs/update-metadata

---

# Add tags to a run

> Adds one or more tags to a run. Runs can have a maximum of 10 tags. Duplicate tags are ignored.

## OpenAPI

````json v3-openapi POST /api/v1/runs/{runId}/tags
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/runs/{runId}/tags": {
      "parameters": [
        {
          "$ref": "#/components/parameters/runId"
        }
      ],
      "post": {
        "x-trigger-access": "write:runs",
        "operationId": "add_run_tags_v1",
        "summary": "Add tags to a run",
        "description": "Adds one or more tags to a run. Runs can have a maximum of 10 tags. Duplicate tags are ignored.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "required": [
                  "tags"
                ],
                "properties": {
                  "tags": {
                    "$ref": "#/components/schemas/RunTags"
                  }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "message": {
                      "type": "string",
                      "example": "Successfully set 2 new tags."
                    }
                  }
                }
              }
            }
          },
          "400": {
            "description": "Invalid request",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string"
                    }
                  }
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string",
                      "enum": [
                        "Invalid or Missing API Key"
                      ]
                    }
                  }
                }
              }
            }
          },
          "422": {
            "description": "Too many tags",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string",
                      "description": "Runs can only have 10 tags."
                    }
                  }
                }
              }
            }
          }
        },
        "tags": [
          "runs"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "label": "Fetch",
            "source": "await fetch(\"https://api.trigger.dev/api/v1/runs/run_1234/tags\", {\n  method: \"POST\",\n  headers: {\n    \"Authorization\": `Bearer ${process.env.TRIGGER_SECRET_KEY}`,\n    \"Content-Type\": \"application/json\",\n  },\n  body: JSON.stringify({ tags: [\"tag-1\", \"tag-2\"] }),\n});"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "RunTags": {
        "oneOf": [
          {
            "$ref": "#/components/schemas/RunTag"
          },
          {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/RunTag"
            },
            "maxItems": 10,
            "uniqueItems": true,
            "example": [
              "user_123456",
              "product_4629101"
            ]
          }
        ],
        "description": "One or more tags to attach to a run. Runs can have a maximum of 10 tags."
      },
      "RunTag": {
        "type": "string",
        "maxLength": 128,
        "description": "A single run tag. Must be less than 128 characters.",
        "example": "user_123456"
      }
    },
    "parameters": {
      "runId": {
        "in": "path",
        "name": "runId",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The ID of an run, starts with `run_`. The run ID will be returned when you trigger a run on a task.\n",
        "example": "run_1234"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/runs/add-tags

---

# Retrieve run events

> Returns all OTel span events for a run. Useful for debugging and observability.

## OpenAPI

````json v3-openapi GET /api/v1/runs/{runId}/events
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/runs/{runId}/events": {
      "parameters": [
        {
          "$ref": "#/components/parameters/runId"
        }
      ],
      "get": {
        "x-trigger-access": "read:runs",
        "operationId": "get_run_events_v1",
        "summary": "Retrieve run events",
        "description": "Returns all OTel span events for a run. Useful for debugging and observability.",
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "events": {
                      "type": "array",
                      "items": {
                        "type": "object",
                        "properties": {
                          "spanId": {
                            "type": "string",
                            "description": "The span ID of the event."
                          },
                          "parentId": {
                            "type": "string",
                            "nullable": true,
                            "description": "The parent span ID, if any."
                          },
                          "runId": {
                            "type": "string",
                            "nullable": true,
                            "description": "The run ID associated with this event."
                          },
                          "message": {
                            "type": "string",
                            "description": "The event message."
                          },
                          "startTime": {
                            "type": "string",
                            "description": "The start time of the event as a bigint string (nanoseconds since epoch)."
                          },
                          "duration": {
                            "type": "number",
                            "description": "The duration of the event in nanoseconds."
                          },
                          "isError": {
                            "type": "boolean",
                            "description": "Whether this event represents an error."
                          },
                          "isPartial": {
                            "type": "boolean",
                            "description": "Whether this event is partial (still in progress)."
                          },
                          "isCancelled": {
                            "type": "boolean",
                            "description": "Whether this event was cancelled."
                          },
                          "level": {
                            "type": "string",
                            "enum": [
                              "TRACE",
                              "DEBUG",
                              "LOG",
                              "INFO",
                              "WARN",
                              "ERROR"
                            ],
                            "description": "The log level of the event."
                          },
                          "kind": {
                            "type": "string",
                            "enum": [
                              "UNSPECIFIED",
                              "INTERNAL",
                              "SERVER",
                              "CLIENT",
                              "PRODUCER",
                              "CONSUMER",
                              "UNRECOGNIZED",
                              "LOG"
                            ],
                            "description": "The kind of span event."
                          },
                          "attemptNumber": {
                            "type": "number",
                            "nullable": true,
                            "description": "The attempt number this event belongs to."
                          },
                          "taskSlug": {
                            "type": "string",
                            "description": "The task identifier."
                          },
                          "events": {
                            "type": "array",
                            "description": "Span events (e.g. exceptions, cancellations) that occurred during this event.",
                            "items": {
                              "type": "object",
                              "properties": {
                                "name": {
                                  "type": "string",
                                  "description": "The event name (e.g. \"exception\", \"cancellation\", \"attempt_failed\")."
                                },
                                "time": {
                                  "type": "string",
                                  "format": "date-time",
                                  "description": "The time the event occurred."
                                },
                                "properties": {
                                  "type": "object",
                                  "description": "Event-specific properties."
                                }
                              }
                            }
                          },
                          "style": {
                            "type": "object",
                            "description": "Display style metadata for the event.",
                            "properties": {
                              "icon": {
                                "type": "string",
                                "description": "Icon identifier for display."
                              },
                              "variant": {
                                "type": "string",
                                "description": "Visual variant (e.g. \"success\", \"failure\")."
                              },
                              "accessory": {
                                "type": "object",
                                "description": "Accessory display element.",
                                "properties": {
                                  "text": {
                                    "type": "string"
                                  },
                                  "style": {
                                    "type": "string",
                                    "enum": [
                                      "codepath"
                                    ]
                                  }
                                }
                              }
                            }
                          }
                        }
                      }
                    }
                  }
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string",
                      "enum": [
                        "Invalid or Missing API key"
                      ]
                    }
                  }
                }
              }
            }
          },
          "404": {
            "description": "Resource not found",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string",
                      "enum": [
                        "Run not found"
                      ]
                    }
                  }
                }
              }
            }
          }
        },
        "tags": [
          "runs"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "const response = await fetch(\"https://api.trigger.dev/api/v1/runs/run_1234/events\", {\n  headers: {\n    Authorization: `Bearer ${process.env.TRIGGER_SECRET_KEY}`,\n  },\n});\n\nconst { events } = await response.json();"
          }
        ]
      }
    }
  },
  "components": {
    "parameters": {
      "runId": {
        "in": "path",
        "name": "runId",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The ID of an run, starts with `run_`. The run ID will be returned when you trigger a run on a task.\n",
        "example": "run_1234"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/runs/retrieve-events

---

# Retrieve run trace

> Returns the OTel trace subtree for the requested run — the run's span as `rootSpan`, its ancestor chain, and its descendant spans. For child or nested runs in a large trace, this is scoped to that run rather than the trace-wide root. Pass `page[size]` or `page[after]` to page the trace as flat spans instead; paging works for runs at the root of their trace.

Returns the OpenTelemetry trace subtree for the run you request. The response `trace.rootSpan` is that run's span — not necessarily the trace-wide root — with its descendant spans nested under `children`.

For a child or nested run inside a large trace, this endpoint scopes the tree to that run so you still get a useful subtree even when the full trace has more spans than the platform can return in one response.

For a finished run, spans that finish more than 7 days after the run are returned in their last recorded state.

## Page large traces

The tree response stops at a size limit. To get every span of a large trace, page it: send `page[size]` (1,000–10,000) on the first request, then pass each response's `pagination.next` back as `page[after]` until it's absent.

```ts Your backend code
const spans = [];
let after: string | undefined;

do {
  const query = new URLSearchParams({ "page[size]": "10000" });
  if (after) query.set("page[after]", after);

  const response = await fetch(`https://api.trigger.dev/api/v1/runs/run_1234/trace?${query}`, {
    headers: { Authorization: `Bearer ${process.env.TRIGGER_SECRET_KEY}` },
  });
  const page = await response.json();

  spans.push(...page.data);
  after = page.pagination.next;
} while (after);
```

- Paging works for runs at the root of their trace. Other runs return `400`; request their trace without page parameters.
- Pages contain flat spans without events or properties. Rebuild the tree from `parentId`, or use `assembleRunTracePages` from `@trigger.dev/core/v3`, which also marks unfinished spans under a cancelled or failed parent the way the tree response does.
- A span can appear on two pages, once in progress and once finished. Keep the finished one.
- `pagination.truncated` means some spans or records were left out: paging stopped early (for example while an emergency span limit is in place), or a span had more records than one read allows.
- Send `Accept-Encoding: gzip` when you call the endpoint directly.

## OpenAPI

````json v3-openapi GET /api/v1/runs/{runId}/trace
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/runs/{runId}/trace": {
      "parameters": [
        {
          "$ref": "#/components/parameters/runId"
        }
      ],
      "get": {
        "x-trigger-access": "read:runs",
        "operationId": "get_run_trace_v1",
        "summary": "Retrieve run trace",
        "description": "Returns the OTel trace subtree for the requested run — the run's span as `rootSpan`, its ancestor chain, and its descendant spans. For child or nested runs in a large trace, this is scoped to that run rather than the trace-wide root. Pass `page[size]` or `page[after]` to page the trace as flat spans instead; paging works for runs at the root of their trace.",
        "parameters": [
          {
            "in": "query",
            "name": "page[size]",
            "required": false,
            "schema": {
              "type": "integer",
              "minimum": 1
            },
            "description": "Turns on paging. Spans per page; values are clamped to 1,000–10,000. Defaults to 10,000 when only `page[after]` is sent."
          },
          {
            "in": "query",
            "name": "page[after]",
            "required": false,
            "schema": {
              "type": "string"
            },
            "description": "Turns on paging. The `pagination.next` cursor from the previous page, passed back unchanged. Omit it for the first page."
          }
        ],
        "responses": {
          "200": {
            "description": "Successful request. Without page parameters, the nested trace tree. With them, one page of flat spans.",
            "content": {
              "application/json": {
                "schema": {
                  "oneOf": [
                    {
                      "type": "object",
                      "title": "Trace tree",
                      "properties": {
                        "trace": {
                          "type": "object",
                          "properties": {
                            "traceId": {
                              "type": "string",
                              "description": "The OTel trace ID."
                            },
                            "rootSpan": {
                              "allOf": [
                                {
                                  "$ref": "#/components/schemas/SpanDetailedSummary"
                                }
                              ],
                              "description": "The requested run's span, with nested descendant spans as `children`. Not necessarily the trace-wide root span."
                            }
                          }
                        }
                      }
                    },
                    {
                      "type": "object",
                      "title": "Trace page",
                      "properties": {
                        "data": {
                          "type": "array",
                          "description": "Spans on this page, in start-time order. A span can appear on two pages (in progress, then finished); keep the finished one.",
                          "items": {
                            "type": "object",
                            "properties": {
                              "id": {
                                "type": "string"
                              },
                              "parentId": {
                                "type": "string"
                              },
                              "runId": {
                                "type": "string"
                              },
                              "message": {
                                "type": "string"
                              },
                              "startTime": {
                                "type": "string",
                                "format": "date-time"
                              },
                              "duration": {
                                "type": "number",
                                "description": "Duration in nanoseconds."
                              },
                              "isError": {
                                "type": "boolean"
                              },
                              "isPartial": {
                                "type": "boolean",
                                "description": "Still in progress."
                              },
                              "isCancelled": {
                                "type": "boolean"
                              },
                              "level": {
                                "type": "string",
                                "enum": [
                                  "TRACE",
                                  "DEBUG",
                                  "LOG",
                                  "INFO",
                                  "WARN",
                                  "ERROR"
                                ]
                              },
                              "attemptNumber": {
                                "type": "number"
                              }
                            }
                          }
                        },
                        "attemptFailures": {
                          "type": "array",
                          "description": "Failed-attempt records on this page. A span still in progress under a failed attempt of its run counts as errored.",
                          "items": {
                            "type": "object",
                            "properties": {
                              "spanId": {
                                "type": "string"
                              },
                              "attemptNumber": {
                                "type": "number"
                              },
                              "runId": {
                                "type": "string"
                              }
                            }
                          }
                        },
                        "pagination": {
                          "type": "object",
                          "properties": {
                            "next": {
                              "type": "string",
                              "description": "Cursor for the next page. Absent on the last page."
                            },
                            "truncated": {
                              "type": "boolean",
                              "description": "Some spans or records were left out. Either paging stopped early (for example while an emergency span limit is in place) or a span had more records than one read allows; `next` is still returned in that case."
                            }
                          }
                        }
                      }
                    }
                  ]
                }
              }
            }
          },
          "400": {
            "description": "Invalid page parameters, or page parameters on a run that isn't at the root of its trace",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string"
                    }
                  }
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string",
                      "enum": [
                        "Invalid or Missing API key"
                      ]
                    }
                  }
                }
              }
            }
          },
          "404": {
            "description": "Resource not found",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string",
                      "enum": [
                        "Run not found",
                        "Trace not found"
                      ]
                    }
                  }
                }
              }
            }
          },
          "501": {
            "description": "Paging isn't supported by this deployment's trace store",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string"
                    }
                  }
                }
              }
            }
          },
          "503": {
            "description": "The trace store is temporarily unavailable, or paging is temporarily limited to the first page. Back off and retry later (see `Retry-After`).",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string"
                    }
                  }
                }
              }
            }
          }
        },
        "tags": [
          "runs"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "label": "Trace tree",
            "source": "const response = await fetch(\"https://api.trigger.dev/api/v1/runs/run_1234/trace\", {\n  headers: {\n    Authorization: `Bearer ${process.env.TRIGGER_SECRET_KEY}`,\n  },\n});\n\nconst { trace } = await response.json();"
          },
          {
            "lang": "typescript",
            "label": "Paged",
            "source": "const spans = [];\nlet after;\n\ndo {\n  const query = new URLSearchParams({ \"page[size]\": \"10000\" });\n  if (after) query.set(\"page[after]\", after);\n\n  const response = await fetch(\n    `https://api.trigger.dev/api/v1/runs/run_1234/trace?${query}`,\n    { headers: { Authorization: `Bearer ${process.env.TRIGGER_SECRET_KEY}` } }\n  );\n  const page = await response.json();\n\n  spans.push(...page.data);\n  after = page.pagination.next;\n} while (after);"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "SpanDetailedSummary": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "description": "The span ID."
          },
          "parentId": {
            "type": "string",
            "nullable": true,
            "description": "The parent span ID, if any."
          },
          "runId": {
            "type": "string",
            "description": "The run ID this span belongs to."
          },
          "data": {
            "type": "object",
            "properties": {
              "message": {
                "type": "string",
                "description": "The span message."
              },
              "taskSlug": {
                "type": "string",
                "description": "The task identifier, if applicable."
              },
              "startTime": {
                "type": "string",
                "format": "date-time",
                "description": "The start time of the span."
              },
              "duration": {
                "type": "number",
                "description": "The duration of the span in nanoseconds."
              },
              "isError": {
                "type": "boolean"
              },
              "isPartial": {
                "type": "boolean"
              },
              "isCancelled": {
                "type": "boolean"
              },
              "level": {
                "type": "string",
                "enum": [
                  "TRACE",
                  "DEBUG",
                  "LOG",
                  "INFO",
                  "WARN",
                  "ERROR"
                ]
              },
              "attemptNumber": {
                "type": "number",
                "nullable": true
              },
              "properties": {
                "type": "object",
                "description": "Arbitrary OTel attributes attached to the span."
              },
              "events": {
                "type": "array",
                "description": "Span events (e.g. exceptions, cancellations) that occurred during this span.",
                "items": {
                  "type": "object",
                  "properties": {
                    "name": {
                      "type": "string",
                      "description": "The event name (e.g. \"exception\", \"cancellation\", \"attempt_failed\")."
                    },
                    "time": {
                      "type": "string",
                      "format": "date-time",
                      "description": "The time the event occurred."
                    },
                    "properties": {
                      "type": "object",
                      "description": "Event-specific properties."
                    }
                  }
                }
              }
            }
          },
          "children": {
            "type": "array",
            "description": "Nested child spans. Each child has the same structure as the parent span.",
            "items": {
              "$ref": "#/components/schemas/SpanDetailedSummary"
            }
          }
        }
      }
    },
    "parameters": {
      "runId": {
        "in": "path",
        "name": "runId",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The ID of an run, starts with `run_`. The run ID will be returned when you trigger a run on a task.\n",
        "example": "run_1234"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/runs/retrieve-trace

---

# Retrieve run result

> Returns the execution result of a completed run. Returns 404 if the run doesn't exist or hasn't finished yet.

## OpenAPI

````json v3-openapi GET /api/v1/runs/{runId}/result
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/runs/{runId}/result": {
      "parameters": [
        {
          "$ref": "#/components/parameters/runId"
        }
      ],
      "get": {
        "x-trigger-access": "read:runs",
        "operationId": "get_run_result_v1",
        "summary": "Retrieve run result",
        "description": "Returns the execution result of a completed run. Returns 404 if the run doesn't exist or hasn't finished yet.",
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "required": [
                    "ok",
                    "id"
                  ],
                  "properties": {
                    "ok": {
                      "type": "boolean",
                      "description": "Whether the run completed successfully."
                    },
                    "id": {
                      "type": "string",
                      "description": "The run ID."
                    },
                    "output": {
                      "type": "string",
                      "description": "The serialized output as a string (present when ok is true). Use outputType to determine how to parse it — for \"application/json\" use JSON.parse()."
                    },
                    "outputType": {
                      "type": "string",
                      "description": "The content type of the serialized output, e.g. \"application/json\"."
                    },
                    "error": {
                      "type": "object",
                      "description": "Error details (present when ok is false)."
                    },
                    "usage": {
                      "type": "object",
                      "description": "Execution usage stats.",
                      "properties": {
                        "durationMs": {
                          "type": "number",
                          "description": "Duration of the run in milliseconds."
                        }
                      }
                    },
                    "taskIdentifier": {
                      "type": "string",
                      "description": "The task identifier."
                    }
                  }
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string",
                      "enum": [
                        "Invalid or Missing API Key"
                      ]
                    }
                  }
                }
              }
            }
          },
          "404": {
            "description": "Run not found or not yet finished",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string",
                      "enum": [
                        "Run either doesn't exist or is not finished"
                      ]
                    }
                  }
                }
              }
            }
          }
        },
        "tags": [
          "runs"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "label": "Fetch",
            "source": "const response = await fetch(\"https://api.trigger.dev/api/v1/runs/run_1234/result\", {\n  headers: {\n    \"Authorization\": `Bearer ${process.env.TRIGGER_SECRET_KEY}`,\n  },\n});\nconst result = await response.json();"
          }
        ]
      }
    }
  },
  "components": {
    "parameters": {
      "runId": {
        "in": "path",
        "name": "runId",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The ID of an run, starts with `run_`. The run ID will be returned when you trigger a run on a task.\n",
        "example": "run_1234"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/runs/retrieve-result

---

# Create bulk action

> Create an asynchronous bulk action to cancel or replay runs selected by run IDs or filters.

## OpenAPI

````json v3-openapi POST /api/v1/bulk-actions
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/bulk-actions": {
      "post": {
        "x-trigger-access": "write:runs",
        "operationId": "create_bulk_action_v1",
        "summary": "Create bulk action",
        "description": "Create an asynchronous bulk action to cancel or replay runs selected by run IDs or filters.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/CreateBulkActionRequestBody"
              }
            }
          }
        },
        "responses": {
          "202": {
            "description": "Bulk action accepted",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/CreateBulkActionResponse"
                }
              }
            }
          },
          "400": {
            "description": "Invalid request parameters or body",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          },
          "422": {
            "description": "Unprocessable entity",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          },
          "429": {
            "description": "Too many concurrent bulk replays",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          }
        },
        "tags": [
          "bulk-actions"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "label": "Replay matching runs",
            "source": "import { runs } from \"@trigger.dev/sdk\";\n\nconst action = await runs.bulk.replay({\n  filter: {\n    status: \"FAILED\",\n    taskIdentifier: \"sync-customer\",\n    period: \"24h\",\n  },\n  name: \"Replay failed customer syncs\",\n});\n\nconsole.log(action.id);"
          },
          {
            "lang": "typescript",
            "label": "Cancel selected runs",
            "source": "import { runs } from \"@trigger.dev/sdk\";\n\nconst action = await runs.bulk.cancel({\n  runIds: [\"run_1234\", \"run_5678\"],\n  name: \"Cancel selected runs\",\n});\n\nconsole.log(action.id);"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "CreateBulkActionRequestBody": {
        "oneOf": [
          {
            "title": "Cancel by filter",
            "type": "object",
            "required": [
              "action",
              "filter"
            ],
            "properties": {
              "action": {
                "type": "string",
                "enum": [
                  "cancel"
                ]
              },
              "filter": {
                "$ref": "#/components/schemas/BulkActionFilter"
              },
              "name": {
                "type": "string",
                "maxLength": 255
              }
            }
          },
          {
            "title": "Cancel by run IDs",
            "type": "object",
            "required": [
              "action",
              "runIds"
            ],
            "properties": {
              "action": {
                "type": "string",
                "enum": [
                  "cancel"
                ]
              },
              "runIds": {
                "type": "array",
                "minItems": 1,
                "maxItems": 500,
                "items": {
                  "type": "string"
                }
              },
              "name": {
                "type": "string",
                "maxLength": 255
              }
            }
          },
          {
            "title": "Replay by filter",
            "type": "object",
            "required": [
              "action",
              "filter"
            ],
            "properties": {
              "action": {
                "type": "string",
                "enum": [
                  "replay"
                ]
              },
              "filter": {
                "$ref": "#/components/schemas/BulkActionFilter"
              },
              "name": {
                "type": "string",
                "maxLength": 255
              },
              "targetRegion": {
                "type": "string",
                "description": "Region identifier to replay runs in. When omitted, each replay keeps the original run's region."
              }
            }
          },
          {
            "title": "Replay by run IDs",
            "type": "object",
            "required": [
              "action",
              "runIds"
            ],
            "properties": {
              "action": {
                "type": "string",
                "enum": [
                  "replay"
                ]
              },
              "runIds": {
                "type": "array",
                "minItems": 1,
                "maxItems": 500,
                "items": {
                  "type": "string"
                }
              },
              "name": {
                "type": "string",
                "maxLength": 255
              },
              "targetRegion": {
                "type": "string",
                "description": "Region identifier to replay runs in. When omitted, each replay keeps the original run's region."
              }
            }
          }
        ]
      },
      "BulkActionFilter": {
        "type": "object",
        "description": "Selects runs using SDK-style run-list filter fields, excluding pagination fields. In HTTP requests these fields are sent as JSON body properties, so time fields are top-level (`from`, `to`, `period`) instead of nested under `createdAt`. Provide at least one property.",
        "minProperties": 1,
        "properties": {
          "status": {
            "oneOf": [
              {
                "type": "string",
                "enum": [
                  "PENDING_VERSION",
                  "QUEUED",
                  "DEQUEUED",
                  "EXECUTING",
                  "WAITING",
                  "COMPLETED",
                  "CANCELED",
                  "FAILED",
                  "CRASHED",
                  "SYSTEM_FAILURE",
                  "DELAYED",
                  "EXPIRED",
                  "TIMED_OUT"
                ]
              },
              {
                "type": "array",
                "items": {
                  "type": "string",
                  "enum": [
                    "PENDING_VERSION",
                    "QUEUED",
                    "DEQUEUED",
                    "EXECUTING",
                    "WAITING",
                    "COMPLETED",
                    "CANCELED",
                    "FAILED",
                    "CRASHED",
                    "SYSTEM_FAILURE",
                    "DELAYED",
                    "EXPIRED",
                    "TIMED_OUT"
                  ]
                }
              }
            ]
          },
          "taskIdentifier": {
            "oneOf": [
              {
                "type": "string"
              },
              {
                "type": "array",
                "items": {
                  "type": "string"
                }
              }
            ],
            "description": "The identifier of the task that was run."
          },
          "version": {
            "oneOf": [
              {
                "type": "string"
              },
              {
                "type": "array",
                "items": {
                  "type": "string"
                }
              }
            ],
            "description": "The worker version that executed the run."
          },
          "from": {
            "oneOf": [
              {
                "type": "string",
                "format": "date-time"
              },
              {
                "type": "number"
              }
            ],
            "description": "Start of the time range as an ISO date string or Unix timestamp in milliseconds."
          },
          "to": {
            "oneOf": [
              {
                "type": "string",
                "format": "date-time"
              },
              {
                "type": "number"
              }
            ],
            "description": "End of the time range as an ISO date string or Unix timestamp in milliseconds."
          },
          "period": {
            "type": "string",
            "description": "Relative time period to select, such as `24h` or `30d`.",
            "example": "24h"
          },
          "bulkAction": {
            "type": "string",
            "description": "Select runs that were processed by another bulk action.",
            "example": "bulk_1234"
          },
          "tag": {
            "oneOf": [
              {
                "type": "string"
              },
              {
                "type": "array",
                "items": {
                  "type": "string"
                }
              }
            ],
            "description": "Select runs with one or more tags."
          },
          "schedule": {
            "type": "string",
            "description": "Select runs created by a schedule.",
            "example": "sched_1234"
          },
          "isTest": {
            "type": "boolean",
            "description": "Select test or non-test runs."
          },
          "batch": {
            "type": "string",
            "description": "Select runs in a batch.",
            "example": "batch_1234"
          },
          "queue": {
            "oneOf": [
              {
                "$ref": "#/components/schemas/QueueTypeName"
              },
              {
                "type": "array",
                "items": {
                  "$ref": "#/components/schemas/QueueTypeName"
                }
              }
            ]
          },
          "machine": {
            "oneOf": [
              {
                "type": "string"
              },
              {
                "type": "array",
                "items": {
                  "type": "string"
                }
              }
            ],
            "description": "Select runs by machine preset."
          },
          "region": {
            "oneOf": [
              {
                "type": "string"
              },
              {
                "type": "array",
                "items": {
                  "type": "string"
                }
              }
            ],
            "description": "Select runs by region."
          }
        }
      },
      "QueueTypeName": {
        "type": "object",
        "required": [
          "type",
          "name"
        ],
        "properties": {
          "type": {
            "type": "string",
            "enum": [
              "task",
              "custom"
            ]
          },
          "name": {
            "type": "string"
          }
        }
      },
      "CreateBulkActionResponse": {
        "type": "object",
        "required": [
          "id"
        ],
        "properties": {
          "id": {
            "type": "string",
            "example": "bulk_1234"
          }
        }
      },
      "ErrorResponse": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "example": "Something went wrong"
          }
        },
        "required": [
          "error"
        ]
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/bulk-actions/create

---

# List bulk actions

> List bulk actions in the current environment. Bulk actions are returned newest first and can be paginated with cursor pagination.

## OpenAPI

````json v3-openapi GET /api/v1/bulk-actions
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/bulk-actions": {
      "get": {
        "x-trigger-access": "read:runs",
        "operationId": "list_bulk_actions_v1",
        "summary": "List bulk actions",
        "description": "List bulk actions in the current environment. Bulk actions are returned newest first and can be paginated with cursor pagination.",
        "parameters": [
          {
            "$ref": "#/components/parameters/bulkActionsCursorPagination"
          }
        ],
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ListBulkActionsResult"
                }
              }
            }
          },
          "400": {
            "description": "Invalid query parameters",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          }
        },
        "tags": [
          "bulk-actions"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "label": "List bulk actions",
            "source": "import { runs } from \"@trigger.dev/sdk\";\n\nlet page = await runs.bulk.list({ limit: 20 });\n\nfor (const action of page.data) {\n  console.log(action.id, action.type, action.status);\n}"
          }
        ]
      }
    }
  },
  "components": {
    "parameters": {
      "bulkActionsCursorPagination": {
        "in": "query",
        "name": "page",
        "style": "deepObject",
        "explode": true,
        "description": "Use this parameter to paginate bulk actions. Pass `page[after]` or `page[before]` using the cursor returned in the previous response.\n",
        "schema": {
          "type": "object",
          "properties": {
            "size": {
              "type": "integer",
              "maximum": 100,
              "minimum": 1,
              "default": 25,
              "description": "Number of bulk actions per page. Maximum is 100."
            },
            "after": {
              "type": "string",
              "description": "The cursor to start the page after."
            },
            "before": {
              "type": "string",
              "description": "The cursor to start the page before."
            }
          }
        }
      }
    },
    "schemas": {
      "ListBulkActionsResult": {
        "type": "object",
        "required": [
          "data",
          "pagination"
        ],
        "properties": {
          "data": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/BulkActionObject"
            }
          },
          "pagination": {
            "type": "object",
            "properties": {
              "next": {
                "type": "string",
                "description": "Pass this cursor as `page[after]` to retrieve the next page."
              },
              "previous": {
                "type": "string",
                "description": "Pass this cursor as `page[before]` to retrieve the previous page."
              }
            }
          }
        }
      },
      "BulkActionObject": {
        "type": "object",
        "required": [
          "id",
          "type",
          "status",
          "counts",
          "createdAt"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The bulk action ID, prefixed with `bulk_`.",
            "example": "bulk_1234"
          },
          "name": {
            "type": "string",
            "description": "The name provided when the bulk action was created."
          },
          "type": {
            "type": "string",
            "enum": [
              "CANCEL",
              "REPLAY"
            ]
          },
          "status": {
            "type": "string",
            "enum": [
              "PENDING",
              "COMPLETED",
              "ABORTED"
            ]
          },
          "counts": {
            "type": "object",
            "required": [
              "total",
              "success",
              "failure"
            ],
            "properties": {
              "total": {
                "type": "integer",
                "description": "The number of runs selected when the bulk action was created."
              },
              "success": {
                "type": "integer",
                "description": "The number of runs processed successfully."
              },
              "failure": {
                "type": "integer",
                "description": "The number of runs that could not be processed."
              }
            }
          },
          "createdAt": {
            "type": "string",
            "format": "date-time"
          },
          "completedAt": {
            "type": "string",
            "format": "date-time"
          }
        }
      },
      "ErrorResponse": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "example": "Something went wrong"
          }
        },
        "required": [
          "error"
        ]
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/bulk-actions/list

---

# Retrieve bulk action

> Retrieve the status and aggregate processing counts for a bulk action.

## OpenAPI

````json v3-openapi GET /api/v1/bulk-actions/{bulkActionId}
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/bulk-actions/{bulkActionId}": {
      "get": {
        "x-trigger-access": "read:runs",
        "operationId": "retrieve_bulk_action_v1",
        "summary": "Retrieve bulk action",
        "description": "Retrieve the status and aggregate processing counts for a bulk action.",
        "parameters": [
          {
            "$ref": "#/components/parameters/bulkActionId"
          }
        ],
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/BulkActionObject"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          },
          "404": {
            "description": "Resource not found"
          }
        },
        "tags": [
          "bulk-actions"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { runs } from \"@trigger.dev/sdk\";\n\nconst action = await runs.bulk.retrieve(\"bulk_1234\");\n\nconsole.log(action.status, action.counts);"
          }
        ]
      }
    }
  },
  "components": {
    "parameters": {
      "bulkActionId": {
        "in": "path",
        "name": "bulkActionId",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The ID of a bulk action, starts with `bulk_`.",
        "example": "bulk_1234"
      }
    },
    "schemas": {
      "BulkActionObject": {
        "type": "object",
        "required": [
          "id",
          "type",
          "status",
          "counts",
          "createdAt"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The bulk action ID, prefixed with `bulk_`.",
            "example": "bulk_1234"
          },
          "name": {
            "type": "string",
            "description": "The name provided when the bulk action was created."
          },
          "type": {
            "type": "string",
            "enum": [
              "CANCEL",
              "REPLAY"
            ]
          },
          "status": {
            "type": "string",
            "enum": [
              "PENDING",
              "COMPLETED",
              "ABORTED"
            ]
          },
          "counts": {
            "type": "object",
            "required": [
              "total",
              "success",
              "failure"
            ],
            "properties": {
              "total": {
                "type": "integer",
                "description": "The number of runs selected when the bulk action was created."
              },
              "success": {
                "type": "integer",
                "description": "The number of runs processed successfully."
              },
              "failure": {
                "type": "integer",
                "description": "The number of runs that could not be processed."
              }
            }
          },
          "createdAt": {
            "type": "string",
            "format": "date-time"
          },
          "completedAt": {
            "type": "string",
            "format": "date-time"
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/bulk-actions/retrieve

---

# Abort bulk action

> Abort a pending bulk action so it stops processing additional runs. Runs already processed by the action are not undone.

## OpenAPI

````json v3-openapi POST /api/v1/bulk-actions/{bulkActionId}/abort
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/bulk-actions/{bulkActionId}/abort": {
      "post": {
        "x-trigger-access": "write:runs",
        "operationId": "abort_bulk_action_v1",
        "summary": "Abort bulk action",
        "description": "Abort a pending bulk action so it stops processing additional runs. Runs already processed by the action are not undone.",
        "parameters": [
          {
            "$ref": "#/components/parameters/bulkActionId"
          }
        ],
        "responses": {
          "200": {
            "description": "Bulk action aborted",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/AbortBulkActionResponse"
                }
              }
            }
          },
          "400": {
            "description": "Invalid request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          },
          "404": {
            "description": "Resource not found"
          }
        },
        "tags": [
          "bulk-actions"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { runs } from \"@trigger.dev/sdk\";\n\nconst aborted = await runs.bulk.abort(\"bulk_1234\");\n\nconsole.log(aborted.id);"
          }
        ]
      }
    }
  },
  "components": {
    "parameters": {
      "bulkActionId": {
        "in": "path",
        "name": "bulkActionId",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The ID of a bulk action, starts with `bulk_`.",
        "example": "bulk_1234"
      }
    },
    "schemas": {
      "AbortBulkActionResponse": {
        "type": "object",
        "required": [
          "id"
        ],
        "properties": {
          "id": {
            "type": "string",
            "example": "bulk_1234"
          }
        }
      },
      "ErrorResponse": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "example": "Something went wrong"
          }
        },
        "required": [
          "error"
        ]
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/bulk-actions/abort

---

# Create an alert

> Create a monitoring alert for a project, including Limits alerts.

Authenticate with a [personal access token](https://trigger.dev/docs/management/authentication.md).

## Body

- `capabilityKey` (string, required): What to alert on. Use `limits.all` for a combined Limits alert, or a single limit such as `limits.api`,
  `limits.concurrency`, `limits.queue`, `limits.webhooks.processing`,
  `limits.webhooks.env_rate`, `limits.webhooks.endpoint_rate` or `limits.webhooks.waiters`.
- `environment` (string, required): One of `dev`, `staging`, `prod` or `preview`.
- `branch` (string): Preview branch. Only valid when `environment` is `preview`.
- `params` (object, required)
  - `windowSec` (number): Evaluation window in seconds.
- `condition` (object, required): For Limits alerts, set `kind` to `state` and `stateKey` to the same value as `capabilityKey`.
  - `components` (string\[]): `limits.all` only. The limits to watch. Defaults to all of them. Values are the single limit
    capability keys above.
  - `compositeMode` ("any" | "all"): `limits.all` only. Raise when any selected limit is true, or only when all are.
  - `signals` (("approaching" | "limited")\[]): Which limit signals to watch. `approaching` means usage has reached the utilisation share;
    `limited` means the limit is already affecting traffic. `limits.queue` only supports
    `approaching`.
  - `params` (object): Thresholds, for example `utilisationPct` (default 80, from 1 to 100).
- `notifiers` (object\[], required): At least one notifier, for example `{ "type": "channel", "channelId": "..." }`.
- `behavior` (object, required): Optional `expiresAt` (ISO 8601 date in the future).
- `name` (string): A name for the alert.

Invalid `components` or `signals` return a `400` with an error message.

## Group alerts

Set `capabilityKey` to `alerts.group` to group alerts. The group raises when `compositeMode` is `any` or `all` of its members fire. Members keep evaluating but notify only through the group.

- `condition`: `{ "kind": "state", "stateKey": "group", "compositeMode": "any" | "all", "memberAlertIds": ["alert_1234"] }`.
- `members` (optional): alerts to create with the group. Each has the same body as a single alert, without `environment` or `branch`. The group and its members are created in one transaction, so a validation error fails the whole request.
- A group holds at most 20 alerts, existing and inline combined. Members must be active, not already in a group, and in the same environment.
- `action: "ungroup"` on the alert endpoint dissolves the group. It requires delete permission.

## Examples

Watch every limit and raise when any is true:

```bash
curl -X POST "https://api.trigger.dev/api/v1/projects/proj_1234/monitoring-alerts" \
  -H "Authorization: Bearer $TRIGGER_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "capabilityKey": "limits.all",
    "environment": "prod",
    "params": { "windowSec": 300 },
    "condition": {
      "kind": "state",
      "stateKey": "limits.all",
      "compositeMode": "any",
      "signals": ["approaching", "limited"],
      "params": { "utilisationPct": 80 }
    },
    "behavior": {},
    "notifiers": [{ "type": "channel", "channelId": "channel_1234" }]
  }'
```

Watch only the API rate limit, when usage reaches 90%:

```bash
curl -X POST "https://api.trigger.dev/api/v1/projects/proj_1234/monitoring-alerts" \
  -H "Authorization: Bearer $TRIGGER_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "capabilityKey": "limits.api",
    "environment": "prod",
    "params": { "windowSec": 300 },
    "condition": {
      "kind": "state",
      "stateKey": "limits.api",
      "signals": ["approaching"],
      "params": { "utilisationPct": 90 }
    },
    "behavior": {},
    "notifiers": [{ "type": "channel", "channelId": "channel_1234" }]
  }'
```


Source: https://trigger.dev/docs/management/alerts/create

---

# List errors

> List error groups in a specific environment. Runs that fail are grouped by a fingerprint derived from the error type, message, and stack trace. Filter by task identifier, version, status, search text, and time range.

## OpenAPI

````json v3-openapi GET /api/v1/errors
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/errors": {
      "get": {
        "x-trigger-access": "read:errors",
        "operationId": "list_errors_v1",
        "summary": "List errors",
        "description": "List error groups in a specific environment. Runs that fail are grouped by a fingerprint derived from the error type, message, and stack trace. Filter by task identifier, version, status, search text, and time range.\n",
        "parameters": [
          {
            "$ref": "#/components/parameters/errorsCursorPagination"
          },
          {
            "$ref": "#/components/parameters/errorsFilter"
          }
        ],
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ListErrorsResult"
                }
              }
            }
          },
          "400": {
            "description": "Invalid query parameters",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorWithDetailsResponse"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          }
        },
        "tags": [
          "errors"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "curl",
            "label": "List errors",
            "source": "curl -X GET \"https://api.trigger.dev/api/v1/errors?filter[status]=unresolved\" \\\n  -H \"Authorization: Bearer $TRIGGER_SECRET_KEY\""
          }
        ]
      }
    }
  },
  "components": {
    "parameters": {
      "errorsCursorPagination": {
        "in": "query",
        "name": "page",
        "style": "deepObject",
        "explode": true,
        "description": "Paginate the results. Specify the number of errors per page, and the ID of the error to start the page after or before.\n\nFor object fields like `page`, use the \"form\" encoding style. For example, to get the next page, use `page[after]=error_1234`.\n",
        "schema": {
          "type": "object",
          "properties": {
            "size": {
              "type": "integer",
              "maximum": 100,
              "minimum": 1,
              "default": 25,
              "description": "Number of errors per page. Maximum is 100."
            },
            "after": {
              "type": "string",
              "description": "The ID of the error to start the page after. Sets the pagination direction to forward."
            },
            "before": {
              "type": "string",
              "description": "The ID of the error to start the page before. Sets the pagination direction to backward."
            }
          }
        }
      },
      "errorsFilter": {
        "in": "query",
        "name": "filter",
        "style": "deepObject",
        "explode": true,
        "description": "Filter the error groups. Filter by task identifier, version, status, search text, and time range.\n\nFor array fields, provide multiple values as a comma-separated list. For example, to get unresolved and ignored errors, use `filter[status]=unresolved,ignored`.\n\nFor the time range, use `filter[period]` (e.g. `filter[period]=7d`) or `filter[from]` / `filter[to]` with ISO timestamps.\n",
        "schema": {
          "$ref": "#/components/schemas/ErrorsFilter"
        }
      }
    },
    "schemas": {
      "ErrorsFilter": {
        "type": "object",
        "properties": {
          "taskIdentifier": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "description": "The identifier of the task the error belongs to"
          },
          "version": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "description": "The worker version the error occurred in"
          },
          "status": {
            "type": "array",
            "items": {
              "type": "string",
              "enum": [
                "unresolved",
                "resolved",
                "ignored"
              ]
            },
            "description": "The lifecycle status of the error group"
          },
          "search": {
            "type": "string",
            "description": "Free-text search across the error type and message"
          },
          "from": {
            "type": "string",
            "format": "date-time",
            "description": "The start of the time range to count occurrences within"
          },
          "to": {
            "type": "string",
            "format": "date-time",
            "description": "The end of the time range to count occurrences within"
          },
          "period": {
            "type": "string",
            "description": "A relative time range to count occurrences within",
            "example": "7d"
          }
        }
      },
      "ListErrorsResult": {
        "type": "object",
        "properties": {
          "data": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/ErrorListItem"
            }
          },
          "pagination": {
            "type": "object",
            "properties": {
              "next": {
                "type": "string",
                "description": "The error ID to start the next page after. Pass it as `page[after]`.",
                "example": "error_8f3b2a1c9d4e5f60"
              },
              "previous": {
                "type": "string",
                "description": "The error ID to start the previous page before. Pass it as `page[before]`."
              }
            }
          }
        }
      },
      "ErrorListItem": {
        "type": "object",
        "required": [
          "id",
          "fingerprint",
          "taskIdentifier",
          "errorType",
          "errorMessage",
          "status",
          "count",
          "firstSeen",
          "lastSeen"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The unique ID of the error group, prefixed with `error_`",
            "example": "error_8f3b2a1c9d4e5f60"
          },
          "fingerprint": {
            "type": "string",
            "description": "The raw fingerprint the error is grouped by"
          },
          "taskIdentifier": {
            "type": "string",
            "description": "The identifier of the task the error belongs to"
          },
          "errorType": {
            "type": "string",
            "description": "The error type or name (e.g. `TypeError`)"
          },
          "errorMessage": {
            "type": "string",
            "description": "The normalized error message"
          },
          "status": {
            "type": "string",
            "enum": [
              "unresolved",
              "resolved",
              "ignored"
            ]
          },
          "count": {
            "type": "integer",
            "description": "The number of occurrences within the requested time range"
          },
          "firstSeen": {
            "type": "string",
            "format": "date-time",
            "description": "When the error group was first seen (global)"
          },
          "lastSeen": {
            "type": "string",
            "format": "date-time",
            "description": "When the error group was last seen (global)"
          },
          "resolvedAt": {
            "type": "string",
            "format": "date-time",
            "nullable": true
          },
          "ignoredUntil": {
            "type": "string",
            "format": "date-time",
            "nullable": true
          }
        }
      },
      "ErrorWithDetailsResponse": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "example": "Query Error"
          },
          "details": {
            "type": "array",
            "items": {
              "type": "object",
              "required": [
                "code",
                "message"
              ],
              "properties": {
                "code": {
                  "type": "string",
                  "description": "The error code",
                  "example": "custom"
                },
                "message": {
                  "type": "string",
                  "description": "The error message",
                  "example": "Invalid status values: FOOBAR"
                },
                "path": {
                  "type": "array",
                  "items": {
                    "type": "string"
                  },
                  "description": "The relevant path in the request",
                  "example": [
                    "filter[status]"
                  ]
                }
              }
            }
          }
        },
        "required": [
          "error"
        ]
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/errors/list

---

# Retrieve an error

> Retrieve detailed information about a single error group, including its lifecycle state and the worker versions it has affected.

## OpenAPI

````json v3-openapi GET /api/v1/errors/{errorId}
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/errors/{errorId}": {
      "parameters": [
        {
          "$ref": "#/components/parameters/errorId"
        }
      ],
      "get": {
        "x-trigger-access": "read:errors",
        "operationId": "retrieve_error_v1",
        "summary": "Retrieve an error",
        "description": "Retrieve detailed information about a single error group, including its lifecycle state and the worker versions it has affected.",
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorObject"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          },
          "404": {
            "description": "Error not found"
          }
        },
        "tags": [
          "errors"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "curl",
            "label": "Retrieve an error",
            "source": "curl -X GET \"https://api.trigger.dev/api/v1/errors/error_8f3b2a1c9d4e5f60\" \\\n  -H \"Authorization: Bearer $TRIGGER_SECRET_KEY\""
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "ErrorObject": {
        "type": "object",
        "required": [
          "id",
          "fingerprint",
          "taskIdentifier",
          "errorType",
          "errorMessage",
          "status",
          "count",
          "firstSeen",
          "lastSeen",
          "affectedVersions"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The unique ID of the error group, prefixed with `error_`",
            "example": "error_8f3b2a1c9d4e5f60"
          },
          "fingerprint": {
            "type": "string",
            "description": "The raw fingerprint the error is grouped by"
          },
          "taskIdentifier": {
            "type": "string",
            "description": "The identifier of the task the error belongs to"
          },
          "errorType": {
            "type": "string",
            "description": "The error type or name (e.g. `TypeError`)"
          },
          "errorMessage": {
            "type": "string",
            "description": "The normalized error message"
          },
          "count": {
            "type": "integer",
            "description": "The total number of occurrences of this error group"
          },
          "firstSeen": {
            "type": "string",
            "format": "date-time"
          },
          "lastSeen": {
            "type": "string",
            "format": "date-time"
          },
          "affectedVersions": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "description": "The most recent worker versions the error has occurred in (up to five)"
          },
          "status": {
            "type": "string",
            "enum": [
              "unresolved",
              "resolved",
              "ignored"
            ]
          },
          "resolvedAt": {
            "type": "string",
            "format": "date-time",
            "nullable": true
          },
          "resolvedInVersion": {
            "type": "string",
            "nullable": true
          },
          "resolvedBy": {
            "type": "string",
            "nullable": true,
            "description": "The ID of the user who resolved the error, when attributable"
          },
          "ignoredAt": {
            "type": "string",
            "format": "date-time",
            "nullable": true
          },
          "ignoredUntil": {
            "type": "string",
            "format": "date-time",
            "nullable": true
          },
          "ignoredReason": {
            "type": "string",
            "nullable": true
          },
          "ignoredByUserId": {
            "type": "string",
            "nullable": true
          },
          "ignoredUntilOccurrenceRate": {
            "type": "number",
            "nullable": true
          },
          "ignoredUntilTotalOccurrences": {
            "type": "integer",
            "nullable": true
          }
        }
      }
    },
    "parameters": {
      "errorId": {
        "in": "path",
        "name": "errorId",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The ID of an error group, starts with `error_`.",
        "example": "error_8f3b2a1c9d4e5f60"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/errors/retrieve

---

# Resolve an error

> Mark an error group as resolved. Optionally record the worker version that resolved it. Send a JSON body (use `{}` when you have no fields to set).

## OpenAPI

````json v3-openapi POST /api/v1/errors/{errorId}/resolve
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/errors/{errorId}/resolve": {
      "parameters": [
        {
          "$ref": "#/components/parameters/errorId"
        }
      ],
      "post": {
        "x-trigger-access": "write:errors",
        "operationId": "resolve_error_v1",
        "summary": "Resolve an error",
        "description": "Mark an error group as resolved. Optionally record the worker version that resolved it. Send a JSON body (use `{}` when you have no fields to set).\n",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "properties": {
                  "resolvedInVersion": {
                    "type": "string",
                    "description": "The worker version the error was resolved in.",
                    "example": 20240101.1
                  }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorObject"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          },
          "404": {
            "description": "Error not found"
          }
        },
        "tags": [
          "errors"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "curl",
            "label": "Resolve an error",
            "source": "curl -X POST \"https://api.trigger.dev/api/v1/errors/error_8f3b2a1c9d4e5f60/resolve\" \\\n  -H \"Authorization: Bearer $TRIGGER_SECRET_KEY\" \\\n  -H \"Content-Type: application/json\" \\\n  -d '{\"resolvedInVersion\": \"20240101.1\"}'"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "ErrorObject": {
        "type": "object",
        "required": [
          "id",
          "fingerprint",
          "taskIdentifier",
          "errorType",
          "errorMessage",
          "status",
          "count",
          "firstSeen",
          "lastSeen",
          "affectedVersions"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The unique ID of the error group, prefixed with `error_`",
            "example": "error_8f3b2a1c9d4e5f60"
          },
          "fingerprint": {
            "type": "string",
            "description": "The raw fingerprint the error is grouped by"
          },
          "taskIdentifier": {
            "type": "string",
            "description": "The identifier of the task the error belongs to"
          },
          "errorType": {
            "type": "string",
            "description": "The error type or name (e.g. `TypeError`)"
          },
          "errorMessage": {
            "type": "string",
            "description": "The normalized error message"
          },
          "count": {
            "type": "integer",
            "description": "The total number of occurrences of this error group"
          },
          "firstSeen": {
            "type": "string",
            "format": "date-time"
          },
          "lastSeen": {
            "type": "string",
            "format": "date-time"
          },
          "affectedVersions": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "description": "The most recent worker versions the error has occurred in (up to five)"
          },
          "status": {
            "type": "string",
            "enum": [
              "unresolved",
              "resolved",
              "ignored"
            ]
          },
          "resolvedAt": {
            "type": "string",
            "format": "date-time",
            "nullable": true
          },
          "resolvedInVersion": {
            "type": "string",
            "nullable": true
          },
          "resolvedBy": {
            "type": "string",
            "nullable": true,
            "description": "The ID of the user who resolved the error, when attributable"
          },
          "ignoredAt": {
            "type": "string",
            "format": "date-time",
            "nullable": true
          },
          "ignoredUntil": {
            "type": "string",
            "format": "date-time",
            "nullable": true
          },
          "ignoredReason": {
            "type": "string",
            "nullable": true
          },
          "ignoredByUserId": {
            "type": "string",
            "nullable": true
          },
          "ignoredUntilOccurrenceRate": {
            "type": "number",
            "nullable": true
          },
          "ignoredUntilTotalOccurrences": {
            "type": "integer",
            "nullable": true
          }
        }
      }
    },
    "parameters": {
      "errorId": {
        "in": "path",
        "name": "errorId",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The ID of an error group, starts with `error_`.",
        "example": "error_8f3b2a1c9d4e5f60"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/errors/resolve

---

# Ignore an error

> Mark an error group as ignored. Provide a `duration` to ignore it for a fixed window, and/or thresholds that re-surface the error when exceeded. Send a JSON body (use `{}` to ignore indefinitely).

## OpenAPI

````json v3-openapi POST /api/v1/errors/{errorId}/ignore
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/errors/{errorId}/ignore": {
      "parameters": [
        {
          "$ref": "#/components/parameters/errorId"
        }
      ],
      "post": {
        "x-trigger-access": "write:errors",
        "operationId": "ignore_error_v1",
        "summary": "Ignore an error",
        "description": "Mark an error group as ignored. Provide a `duration` to ignore it for a fixed window, and/or thresholds that re-surface the error when exceeded. Send a JSON body (use `{}` to ignore indefinitely).\n",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "properties": {
                  "duration": {
                    "type": "integer",
                    "description": "How long to ignore the error for, in milliseconds.",
                    "example": 86400000
                  },
                  "occurrenceRate": {
                    "type": "number",
                    "description": "Re-surface the error if its occurrence rate exceeds this many occurrences per minute."
                  },
                  "totalOccurrences": {
                    "type": "integer",
                    "description": "Re-surface the error once it accrues this many new occurrences after being ignored."
                  },
                  "reason": {
                    "type": "string",
                    "description": "An optional human-readable reason for ignoring the error."
                  }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorObject"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          },
          "404": {
            "description": "Error not found"
          }
        },
        "tags": [
          "errors"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "curl",
            "label": "Ignore an error",
            "source": "curl -X POST \"https://api.trigger.dev/api/v1/errors/error_8f3b2a1c9d4e5f60/ignore\" \\\n  -H \"Authorization: Bearer $TRIGGER_SECRET_KEY\" \\\n  -H \"Content-Type: application/json\" \\\n  -d '{\"duration\": 86400000, \"reason\": \"Known flaky dependency\"}'"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "ErrorObject": {
        "type": "object",
        "required": [
          "id",
          "fingerprint",
          "taskIdentifier",
          "errorType",
          "errorMessage",
          "status",
          "count",
          "firstSeen",
          "lastSeen",
          "affectedVersions"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The unique ID of the error group, prefixed with `error_`",
            "example": "error_8f3b2a1c9d4e5f60"
          },
          "fingerprint": {
            "type": "string",
            "description": "The raw fingerprint the error is grouped by"
          },
          "taskIdentifier": {
            "type": "string",
            "description": "The identifier of the task the error belongs to"
          },
          "errorType": {
            "type": "string",
            "description": "The error type or name (e.g. `TypeError`)"
          },
          "errorMessage": {
            "type": "string",
            "description": "The normalized error message"
          },
          "count": {
            "type": "integer",
            "description": "The total number of occurrences of this error group"
          },
          "firstSeen": {
            "type": "string",
            "format": "date-time"
          },
          "lastSeen": {
            "type": "string",
            "format": "date-time"
          },
          "affectedVersions": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "description": "The most recent worker versions the error has occurred in (up to five)"
          },
          "status": {
            "type": "string",
            "enum": [
              "unresolved",
              "resolved",
              "ignored"
            ]
          },
          "resolvedAt": {
            "type": "string",
            "format": "date-time",
            "nullable": true
          },
          "resolvedInVersion": {
            "type": "string",
            "nullable": true
          },
          "resolvedBy": {
            "type": "string",
            "nullable": true,
            "description": "The ID of the user who resolved the error, when attributable"
          },
          "ignoredAt": {
            "type": "string",
            "format": "date-time",
            "nullable": true
          },
          "ignoredUntil": {
            "type": "string",
            "format": "date-time",
            "nullable": true
          },
          "ignoredReason": {
            "type": "string",
            "nullable": true
          },
          "ignoredByUserId": {
            "type": "string",
            "nullable": true
          },
          "ignoredUntilOccurrenceRate": {
            "type": "number",
            "nullable": true
          },
          "ignoredUntilTotalOccurrences": {
            "type": "integer",
            "nullable": true
          }
        }
      }
    },
    "parameters": {
      "errorId": {
        "in": "path",
        "name": "errorId",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The ID of an error group, starts with `error_`.",
        "example": "error_8f3b2a1c9d4e5f60"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/errors/ignore

---

# Unresolve an error

> Move a resolved or ignored error group back to unresolved.

## OpenAPI

````json v3-openapi POST /api/v1/errors/{errorId}/unresolve
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/errors/{errorId}/unresolve": {
      "parameters": [
        {
          "$ref": "#/components/parameters/errorId"
        }
      ],
      "post": {
        "x-trigger-access": "write:errors",
        "operationId": "unresolve_error_v1",
        "summary": "Unresolve an error",
        "description": "Move a resolved or ignored error group back to unresolved.",
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorObject"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          },
          "404": {
            "description": "Error not found"
          }
        },
        "tags": [
          "errors"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "curl",
            "label": "Unresolve an error",
            "source": "curl -X POST \"https://api.trigger.dev/api/v1/errors/error_8f3b2a1c9d4e5f60/unresolve\" \\\n  -H \"Authorization: Bearer $TRIGGER_SECRET_KEY\""
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "ErrorObject": {
        "type": "object",
        "required": [
          "id",
          "fingerprint",
          "taskIdentifier",
          "errorType",
          "errorMessage",
          "status",
          "count",
          "firstSeen",
          "lastSeen",
          "affectedVersions"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The unique ID of the error group, prefixed with `error_`",
            "example": "error_8f3b2a1c9d4e5f60"
          },
          "fingerprint": {
            "type": "string",
            "description": "The raw fingerprint the error is grouped by"
          },
          "taskIdentifier": {
            "type": "string",
            "description": "The identifier of the task the error belongs to"
          },
          "errorType": {
            "type": "string",
            "description": "The error type or name (e.g. `TypeError`)"
          },
          "errorMessage": {
            "type": "string",
            "description": "The normalized error message"
          },
          "count": {
            "type": "integer",
            "description": "The total number of occurrences of this error group"
          },
          "firstSeen": {
            "type": "string",
            "format": "date-time"
          },
          "lastSeen": {
            "type": "string",
            "format": "date-time"
          },
          "affectedVersions": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "description": "The most recent worker versions the error has occurred in (up to five)"
          },
          "status": {
            "type": "string",
            "enum": [
              "unresolved",
              "resolved",
              "ignored"
            ]
          },
          "resolvedAt": {
            "type": "string",
            "format": "date-time",
            "nullable": true
          },
          "resolvedInVersion": {
            "type": "string",
            "nullable": true
          },
          "resolvedBy": {
            "type": "string",
            "nullable": true,
            "description": "The ID of the user who resolved the error, when attributable"
          },
          "ignoredAt": {
            "type": "string",
            "format": "date-time",
            "nullable": true
          },
          "ignoredUntil": {
            "type": "string",
            "format": "date-time",
            "nullable": true
          },
          "ignoredReason": {
            "type": "string",
            "nullable": true
          },
          "ignoredByUserId": {
            "type": "string",
            "nullable": true
          },
          "ignoredUntilOccurrenceRate": {
            "type": "number",
            "nullable": true
          },
          "ignoredUntilTotalOccurrences": {
            "type": "integer",
            "nullable": true
          }
        }
      }
    },
    "parameters": {
      "errorId": {
        "in": "path",
        "name": "errorId",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The ID of an error group, starts with `error_`.",
        "example": "error_8f3b2a1c9d4e5f60"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/errors/unresolve

---

# List webhook endpoints

> List the hosted webhook endpoints in the environment, ordered by declared id. Each endpoint includes its webhook URL and whether its signing secret is set. The secret itself is never returned.

## OpenAPI

````json v3-openapi GET /api/v1/webhooks/endpoints
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/webhooks/endpoints": {
      "get": {
        "x-trigger-access": "read:webhooks",
        "operationId": "list_webhook_endpoints_v1",
        "summary": "List webhook endpoints",
        "description": "List the hosted webhook endpoints in the environment, ordered by declared id. Each endpoint includes its webhook URL and whether its signing secret is set. The secret itself is never returned.",
        "parameters": [
          {
            "in": "query",
            "name": "filter[webhook]",
            "schema": {
              "type": "string"
            },
            "required": false,
            "description": "Comma-separated declared endpoint ids to return.",
            "example": "stripe,github"
          }
        ],
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ListWebhookEndpointsResult"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          }
        },
        "tags": [
          "webhooks"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "curl",
            "label": "List webhook endpoints",
            "source": "curl \"https://api.trigger.dev/api/v1/webhooks/endpoints\" \\\n  -H \"Authorization: Bearer $TRIGGER_SECRET_KEY\""
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "ListWebhookEndpointsResult": {
        "type": "object",
        "required": [
          "data"
        ],
        "properties": {
          "data": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/WebhookEndpointObject"
            }
          }
        }
      },
      "WebhookEndpointObject": {
        "type": "object",
        "required": [
          "id",
          "declaredId",
          "source",
          "status",
          "secretProvisioning",
          "secretSet",
          "tenantId",
          "externalRef",
          "url",
          "createdAt",
          "updatedAt"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The endpoint's id.",
            "example": "wh_cm1a2b3c4d5e6f"
          },
          "declaredId": {
            "type": "string",
            "description": "The `id` the endpoint is declared with in code (`webhooks.endpoint.define({ id })`).",
            "example": "stripe"
          },
          "source": {
            "type": "string",
            "description": "The provider source that verifies and types the endpoint's events.",
            "example": "stripe"
          },
          "status": {
            "type": "string",
            "enum": [
              "active",
              "inactive",
              "deleting"
            ],
            "description": "`active` accepts deliveries. `inactive` was disabled, or is no longer in the current deployment, and its URL responds with `404`."
          },
          "secretProvisioning": {
            "type": "string",
            "enum": [
              "provider",
              "integrator",
              "either"
            ],
            "description": "Who supplies the signing secret: `provider` issues it (store it with the set secret endpoint), `integrator` means you choose it (generate one), and `either` accepts both."
          },
          "secretSet": {
            "type": "boolean",
            "description": "Whether a signing secret or public key is set. Every delivery is rejected until it is."
          },
          "tenantId": {
            "type": [
              "string",
              "null"
            ],
            "description": "Reserved for dynamic endpoints. `null` for a declared endpoint."
          },
          "externalRef": {
            "type": [
              "string",
              "null"
            ],
            "description": "Reserved for dynamic endpoints. `null` for a declared endpoint."
          },
          "url": {
            "type": "string",
            "description": "The webhook URL to register with the provider.",
            "example": "https://api.trigger.dev/webhooks/v1/ingest/q3Xb7k2LmP9sT4vW1yZ0aQ"
          },
          "createdAt": {
            "type": "string",
            "format": "date-time"
          },
          "updatedAt": {
            "type": "string",
            "format": "date-time"
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/webhooks/list-endpoints

---

# Retrieve a webhook endpoint

> Retrieve one webhook endpoint with its subscribers, the filter each one applies, and its setup prompt: instructions for registering the endpoint and its signing secret with the provider.

## OpenAPI

````json v3-openapi GET /api/v1/webhooks/endpoints/{endpointId}
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/webhooks/endpoints/{endpointId}": {
      "parameters": [
        {
          "$ref": "#/components/parameters/webhookEndpointId"
        }
      ],
      "get": {
        "x-trigger-access": "read:webhooks",
        "operationId": "retrieve_webhook_endpoint_v1",
        "summary": "Retrieve a webhook endpoint",
        "description": "Retrieve one webhook endpoint with its subscribers, the filter each one applies, and its setup prompt: instructions for registering the endpoint and its signing secret with the provider.",
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/WebhookEndpointDetailObject"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          },
          "404": {
            "description": "Endpoint not found"
          }
        },
        "tags": [
          "webhooks"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "curl",
            "label": "Retrieve a webhook endpoint",
            "source": "curl \"https://api.trigger.dev/api/v1/webhooks/endpoints/stripe\" \\\n  -H \"Authorization: Bearer $TRIGGER_SECRET_KEY\""
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "WebhookEndpointDetailObject": {
        "allOf": [
          {
            "$ref": "#/components/schemas/WebhookEndpointObject"
          },
          {
            "type": "object",
            "required": [
              "subscribers",
              "setupPrompt"
            ],
            "properties": {
              "subscribers": {
                "type": "array",
                "description": "The tasks and agents that receive the endpoint's deliveries.",
                "items": {
                  "type": "object",
                  "required": [
                    "id",
                    "type",
                    "taskId",
                    "filter"
                  ],
                  "properties": {
                    "id": {
                      "type": "string",
                      "description": "The subscriber id, used as `targetId` when replaying: a `webhook()` task's id, or `agentId:eventId` for an agent's `chat.event` or channel.",
                      "example": "process-checkout"
                    },
                    "type": {
                      "type": "string",
                      "enum": [
                        "task",
                        "session"
                      ],
                      "description": "`task` triggers a run. `session` routes the event into an agent's session."
                    },
                    "taskId": {
                      "type": "string",
                      "description": "The subscribing task, or the agent for a `session` subscriber.",
                      "example": "process-checkout"
                    },
                    "filter": {
                      "type": [
                        "string",
                        "null"
                      ],
                      "description": "The filter that decides which events the subscriber takes. `null` takes every event.",
                      "example": "event.type == 'checkout.session.completed'"
                    }
                  }
                }
              },
              "setupPrompt": {
                "type": "string",
                "description": "Instructions for an AI coding agent to register the endpoint with its provider and set up the signing secret."
              }
            }
          }
        ]
      },
      "WebhookEndpointObject": {
        "type": "object",
        "required": [
          "id",
          "declaredId",
          "source",
          "status",
          "secretProvisioning",
          "secretSet",
          "tenantId",
          "externalRef",
          "url",
          "createdAt",
          "updatedAt"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The endpoint's id.",
            "example": "wh_cm1a2b3c4d5e6f"
          },
          "declaredId": {
            "type": "string",
            "description": "The `id` the endpoint is declared with in code (`webhooks.endpoint.define({ id })`).",
            "example": "stripe"
          },
          "source": {
            "type": "string",
            "description": "The provider source that verifies and types the endpoint's events.",
            "example": "stripe"
          },
          "status": {
            "type": "string",
            "enum": [
              "active",
              "inactive",
              "deleting"
            ],
            "description": "`active` accepts deliveries. `inactive` was disabled, or is no longer in the current deployment, and its URL responds with `404`."
          },
          "secretProvisioning": {
            "type": "string",
            "enum": [
              "provider",
              "integrator",
              "either"
            ],
            "description": "Who supplies the signing secret: `provider` issues it (store it with the set secret endpoint), `integrator` means you choose it (generate one), and `either` accepts both."
          },
          "secretSet": {
            "type": "boolean",
            "description": "Whether a signing secret or public key is set. Every delivery is rejected until it is."
          },
          "tenantId": {
            "type": [
              "string",
              "null"
            ],
            "description": "Reserved for dynamic endpoints. `null` for a declared endpoint."
          },
          "externalRef": {
            "type": [
              "string",
              "null"
            ],
            "description": "Reserved for dynamic endpoints. `null` for a declared endpoint."
          },
          "url": {
            "type": "string",
            "description": "The webhook URL to register with the provider.",
            "example": "https://api.trigger.dev/webhooks/v1/ingest/q3Xb7k2LmP9sT4vW1yZ0aQ"
          },
          "createdAt": {
            "type": "string",
            "format": "date-time"
          },
          "updatedAt": {
            "type": "string",
            "format": "date-time"
          }
        }
      }
    },
    "parameters": {
      "webhookEndpointId": {
        "in": "path",
        "name": "endpointId",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The endpoint's declared id (the `id` passed to `webhooks.endpoint.define`) or its `wh_` id. A value starting with `wh_` is always a generated id, since declared ids can't start with `wh_`. A declared id names the endpoint's declared instance in the key's environment.",
        "example": "stripe"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/webhooks/retrieve-endpoint

---

# Enable a webhook endpoint

> Resume a disabled endpoint so its URL accepts deliveries again. Returns the updated endpoint.

## OpenAPI

````json v3-openapi POST /api/v1/webhooks/endpoints/{endpointId}/enable
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/webhooks/endpoints/{endpointId}/enable": {
      "parameters": [
        {
          "$ref": "#/components/parameters/webhookEndpointId"
        }
      ],
      "post": {
        "x-trigger-access": "write:webhooks",
        "operationId": "enable_webhook_endpoint_v1",
        "summary": "Enable a webhook endpoint",
        "description": "Resume a disabled endpoint so its URL accepts deliveries again. Returns the updated endpoint.",
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/WebhookEndpointDetailObject"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          },
          "404": {
            "description": "Endpoint not found"
          }
        },
        "tags": [
          "webhooks"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "curl",
            "label": "Enable a webhook endpoint",
            "source": "curl -X POST \"https://api.trigger.dev/api/v1/webhooks/endpoints/stripe/enable\" \\\n  -H \"Authorization: Bearer $TRIGGER_SECRET_KEY\""
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "WebhookEndpointDetailObject": {
        "allOf": [
          {
            "$ref": "#/components/schemas/WebhookEndpointObject"
          },
          {
            "type": "object",
            "required": [
              "subscribers",
              "setupPrompt"
            ],
            "properties": {
              "subscribers": {
                "type": "array",
                "description": "The tasks and agents that receive the endpoint's deliveries.",
                "items": {
                  "type": "object",
                  "required": [
                    "id",
                    "type",
                    "taskId",
                    "filter"
                  ],
                  "properties": {
                    "id": {
                      "type": "string",
                      "description": "The subscriber id, used as `targetId` when replaying: a `webhook()` task's id, or `agentId:eventId` for an agent's `chat.event` or channel.",
                      "example": "process-checkout"
                    },
                    "type": {
                      "type": "string",
                      "enum": [
                        "task",
                        "session"
                      ],
                      "description": "`task` triggers a run. `session` routes the event into an agent's session."
                    },
                    "taskId": {
                      "type": "string",
                      "description": "The subscribing task, or the agent for a `session` subscriber.",
                      "example": "process-checkout"
                    },
                    "filter": {
                      "type": [
                        "string",
                        "null"
                      ],
                      "description": "The filter that decides which events the subscriber takes. `null` takes every event.",
                      "example": "event.type == 'checkout.session.completed'"
                    }
                  }
                }
              },
              "setupPrompt": {
                "type": "string",
                "description": "Instructions for an AI coding agent to register the endpoint with its provider and set up the signing secret."
              }
            }
          }
        ]
      },
      "WebhookEndpointObject": {
        "type": "object",
        "required": [
          "id",
          "declaredId",
          "source",
          "status",
          "secretProvisioning",
          "secretSet",
          "tenantId",
          "externalRef",
          "url",
          "createdAt",
          "updatedAt"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The endpoint's id.",
            "example": "wh_cm1a2b3c4d5e6f"
          },
          "declaredId": {
            "type": "string",
            "description": "The `id` the endpoint is declared with in code (`webhooks.endpoint.define({ id })`).",
            "example": "stripe"
          },
          "source": {
            "type": "string",
            "description": "The provider source that verifies and types the endpoint's events.",
            "example": "stripe"
          },
          "status": {
            "type": "string",
            "enum": [
              "active",
              "inactive",
              "deleting"
            ],
            "description": "`active` accepts deliveries. `inactive` was disabled, or is no longer in the current deployment, and its URL responds with `404`."
          },
          "secretProvisioning": {
            "type": "string",
            "enum": [
              "provider",
              "integrator",
              "either"
            ],
            "description": "Who supplies the signing secret: `provider` issues it (store it with the set secret endpoint), `integrator` means you choose it (generate one), and `either` accepts both."
          },
          "secretSet": {
            "type": "boolean",
            "description": "Whether a signing secret or public key is set. Every delivery is rejected until it is."
          },
          "tenantId": {
            "type": [
              "string",
              "null"
            ],
            "description": "Reserved for dynamic endpoints. `null` for a declared endpoint."
          },
          "externalRef": {
            "type": [
              "string",
              "null"
            ],
            "description": "Reserved for dynamic endpoints. `null` for a declared endpoint."
          },
          "url": {
            "type": "string",
            "description": "The webhook URL to register with the provider.",
            "example": "https://api.trigger.dev/webhooks/v1/ingest/q3Xb7k2LmP9sT4vW1yZ0aQ"
          },
          "createdAt": {
            "type": "string",
            "format": "date-time"
          },
          "updatedAt": {
            "type": "string",
            "format": "date-time"
          }
        }
      }
    },
    "parameters": {
      "webhookEndpointId": {
        "in": "path",
        "name": "endpointId",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The endpoint's declared id (the `id` passed to `webhooks.endpoint.define`) or its `wh_` id. A value starting with `wh_` is always a generated id, since declared ids can't start with `wh_`. A declared id names the endpoint's declared instance in the key's environment.",
        "example": "stripe"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/webhooks/enable-endpoint

---

# Disable a webhook endpoint

> Pause an endpoint. Its status becomes `inactive` and its URL responds with `404` until you enable it, so providers see failed deliveries and retry on their own schedule. Returns the updated endpoint.

## OpenAPI

````json v3-openapi POST /api/v1/webhooks/endpoints/{endpointId}/disable
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/webhooks/endpoints/{endpointId}/disable": {
      "parameters": [
        {
          "$ref": "#/components/parameters/webhookEndpointId"
        }
      ],
      "post": {
        "x-trigger-access": "write:webhooks",
        "operationId": "disable_webhook_endpoint_v1",
        "summary": "Disable a webhook endpoint",
        "description": "Pause an endpoint. Its status becomes `inactive` and its URL responds with `404` until you enable it, so providers see failed deliveries and retry on their own schedule. Returns the updated endpoint.",
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/WebhookEndpointDetailObject"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          },
          "404": {
            "description": "Endpoint not found"
          }
        },
        "tags": [
          "webhooks"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "curl",
            "label": "Disable a webhook endpoint",
            "source": "curl -X POST \"https://api.trigger.dev/api/v1/webhooks/endpoints/stripe/disable\" \\\n  -H \"Authorization: Bearer $TRIGGER_SECRET_KEY\""
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "WebhookEndpointDetailObject": {
        "allOf": [
          {
            "$ref": "#/components/schemas/WebhookEndpointObject"
          },
          {
            "type": "object",
            "required": [
              "subscribers",
              "setupPrompt"
            ],
            "properties": {
              "subscribers": {
                "type": "array",
                "description": "The tasks and agents that receive the endpoint's deliveries.",
                "items": {
                  "type": "object",
                  "required": [
                    "id",
                    "type",
                    "taskId",
                    "filter"
                  ],
                  "properties": {
                    "id": {
                      "type": "string",
                      "description": "The subscriber id, used as `targetId` when replaying: a `webhook()` task's id, or `agentId:eventId` for an agent's `chat.event` or channel.",
                      "example": "process-checkout"
                    },
                    "type": {
                      "type": "string",
                      "enum": [
                        "task",
                        "session"
                      ],
                      "description": "`task` triggers a run. `session` routes the event into an agent's session."
                    },
                    "taskId": {
                      "type": "string",
                      "description": "The subscribing task, or the agent for a `session` subscriber.",
                      "example": "process-checkout"
                    },
                    "filter": {
                      "type": [
                        "string",
                        "null"
                      ],
                      "description": "The filter that decides which events the subscriber takes. `null` takes every event.",
                      "example": "event.type == 'checkout.session.completed'"
                    }
                  }
                }
              },
              "setupPrompt": {
                "type": "string",
                "description": "Instructions for an AI coding agent to register the endpoint with its provider and set up the signing secret."
              }
            }
          }
        ]
      },
      "WebhookEndpointObject": {
        "type": "object",
        "required": [
          "id",
          "declaredId",
          "source",
          "status",
          "secretProvisioning",
          "secretSet",
          "tenantId",
          "externalRef",
          "url",
          "createdAt",
          "updatedAt"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The endpoint's id.",
            "example": "wh_cm1a2b3c4d5e6f"
          },
          "declaredId": {
            "type": "string",
            "description": "The `id` the endpoint is declared with in code (`webhooks.endpoint.define({ id })`).",
            "example": "stripe"
          },
          "source": {
            "type": "string",
            "description": "The provider source that verifies and types the endpoint's events.",
            "example": "stripe"
          },
          "status": {
            "type": "string",
            "enum": [
              "active",
              "inactive",
              "deleting"
            ],
            "description": "`active` accepts deliveries. `inactive` was disabled, or is no longer in the current deployment, and its URL responds with `404`."
          },
          "secretProvisioning": {
            "type": "string",
            "enum": [
              "provider",
              "integrator",
              "either"
            ],
            "description": "Who supplies the signing secret: `provider` issues it (store it with the set secret endpoint), `integrator` means you choose it (generate one), and `either` accepts both."
          },
          "secretSet": {
            "type": "boolean",
            "description": "Whether a signing secret or public key is set. Every delivery is rejected until it is."
          },
          "tenantId": {
            "type": [
              "string",
              "null"
            ],
            "description": "Reserved for dynamic endpoints. `null` for a declared endpoint."
          },
          "externalRef": {
            "type": [
              "string",
              "null"
            ],
            "description": "Reserved for dynamic endpoints. `null` for a declared endpoint."
          },
          "url": {
            "type": "string",
            "description": "The webhook URL to register with the provider.",
            "example": "https://api.trigger.dev/webhooks/v1/ingest/q3Xb7k2LmP9sT4vW1yZ0aQ"
          },
          "createdAt": {
            "type": "string",
            "format": "date-time"
          },
          "updatedAt": {
            "type": "string",
            "format": "date-time"
          }
        }
      }
    },
    "parameters": {
      "webhookEndpointId": {
        "in": "path",
        "name": "endpointId",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The endpoint's declared id (the `id` passed to `webhooks.endpoint.define`) or its `wh_` id. A value starting with `wh_` is always a generated id, since declared ids can't start with `wh_`. A declared id names the endpoint's declared instance in the key's environment.",
        "example": "stripe"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/webhooks/disable-endpoint

---

# Generate a webhook signing secret

> Generate a new signing secret for the endpoint, store it, and return it once. Use this for providers where you choose the secret, such as GitHub. It replaces the existing secret. Pass `previousSecretTtlSeconds` to keep accepting the old secret while you update the provider; without it, deliveries signed with the old secret fail verification straight away. Endpoints whose source verifies with a public key refuse this; set the provider's key with the set secret endpoint instead.

## OpenAPI

````json v3-openapi POST /api/v1/webhooks/endpoints/{endpointId}/rotate-secret
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/webhooks/endpoints/{endpointId}/rotate-secret": {
      "parameters": [
        {
          "$ref": "#/components/parameters/webhookEndpointId"
        }
      ],
      "post": {
        "x-trigger-access": "write:webhooks",
        "operationId": "rotate_webhook_endpoint_secret_v1",
        "summary": "Generate a webhook signing secret",
        "description": "Generate a new signing secret for the endpoint, store it, and return it once. Use this for providers where you choose the secret, such as GitHub. It replaces the existing secret. Pass `previousSecretTtlSeconds` to keep accepting the old secret while you update the provider; without it, deliveries signed with the old secret fail verification straight away. Endpoints whose source verifies with a public key refuse this; set the provider's key with the set secret endpoint instead.",
        "requestBody": {
          "required": false,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "properties": {
                  "previousSecretTtlSeconds": {
                    "$ref": "#/components/schemas/WebhookPreviousSecretTtlSeconds"
                  }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/RotateWebhookEndpointSecretResponse"
                }
              }
            }
          },
          "400": {
            "description": "The endpoint's source verifies with a public key, so a secret can't be generated, or the body is invalid",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          },
          "404": {
            "description": "Endpoint not found"
          }
        },
        "tags": [
          "webhooks"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "curl",
            "label": "Generate a signing secret",
            "source": "curl -X POST \"https://api.trigger.dev/api/v1/webhooks/endpoints/github/rotate-secret\" \\\n  -H \"Authorization: Bearer $TRIGGER_SECRET_KEY\" \\\n  -H \"Content-Type: application/json\" \\\n  -d '{ \"previousSecretTtlSeconds\": 3600 }'"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "WebhookPreviousSecretTtlSeconds": {
        "type": "integer",
        "minimum": 0,
        "maximum": 604800,
        "description": "How long, in seconds, the secret being replaced keeps verifying deliveries (at most 7 days). Omit it or pass 0 to replace the secret immediately, for example when it leaked.",
        "example": 3600
      },
      "RotateWebhookEndpointSecretResponse": {
        "type": "object",
        "required": [
          "id",
          "secretSet",
          "secret"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The endpoint's `wh_` id.",
            "example": "wh_cm1a2b3c4d5e6f"
          },
          "secretSet": {
            "type": "boolean",
            "const": true
          },
          "secret": {
            "type": "string",
            "description": "The new signing secret. It is returned only in this response and can't be read again.",
            "example": "whsec_5f2b..."
          },
          "previousSecretExpiresAt": {
            "type": "string",
            "format": "date-time",
            "description": "When the replaced secret stops verifying deliveries. Absent when it was replaced immediately.",
            "example": "2026-10-21T12:00:00.000Z"
          }
        }
      },
      "ErrorResponse": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "example": "Something went wrong"
          }
        },
        "required": [
          "error"
        ]
      }
    },
    "parameters": {
      "webhookEndpointId": {
        "in": "path",
        "name": "endpointId",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The endpoint's declared id (the `id` passed to `webhooks.endpoint.define`) or its `wh_` id. A value starting with `wh_` is always a generated id, since declared ids can't start with `wh_`. A declared id names the endpoint's declared instance in the key's environment.",
        "example": "stripe"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/webhooks/generate-secret

---

# Set a webhook signing secret

> Store the signing secret or public key the provider issued for this endpoint, such as the `whsec_` secret Stripe returns when you create a webhook endpoint. It replaces the existing secret. Pass `previousSecretTtlSeconds` to keep accepting the old secret for a while, for example while the provider rolls its secret.

## OpenAPI

````json v3-openapi PUT /api/v1/webhooks/endpoints/{endpointId}/secret
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/webhooks/endpoints/{endpointId}/secret": {
      "parameters": [
        {
          "$ref": "#/components/parameters/webhookEndpointId"
        }
      ],
      "put": {
        "x-trigger-access": "write:webhooks",
        "operationId": "set_webhook_endpoint_secret_v1",
        "summary": "Set a webhook signing secret",
        "description": "Store the signing secret or public key the provider issued for this endpoint, such as the `whsec_` secret Stripe returns when you create a webhook endpoint. It replaces the existing secret. Pass `previousSecretTtlSeconds` to keep accepting the old secret for a while, for example while the provider rolls its secret.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "required": [
                  "secret"
                ],
                "properties": {
                  "secret": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 4096,
                    "description": "The signing secret or public key. Leading and trailing whitespace is trimmed.",
                    "example": "whsec_5f2b..."
                  },
                  "previousSecretTtlSeconds": {
                    "$ref": "#/components/schemas/WebhookPreviousSecretTtlSeconds"
                  }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/SetWebhookEndpointSecretResponse"
                }
              }
            }
          },
          "400": {
            "description": "Invalid request body"
          },
          "401": {
            "description": "Unauthorized request"
          },
          "404": {
            "description": "Endpoint not found"
          }
        },
        "tags": [
          "webhooks"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "curl",
            "label": "Set a signing secret",
            "source": "curl -X PUT \"https://api.trigger.dev/api/v1/webhooks/endpoints/stripe/secret\" \\\n  -H \"Authorization: Bearer $TRIGGER_SECRET_KEY\" \\\n  -H \"Content-Type: application/json\" \\\n  -d '{\"secret\": \"whsec_...\"}'"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "WebhookPreviousSecretTtlSeconds": {
        "type": "integer",
        "minimum": 0,
        "maximum": 604800,
        "description": "How long, in seconds, the secret being replaced keeps verifying deliveries (at most 7 days). Omit it or pass 0 to replace the secret immediately, for example when it leaked.",
        "example": 3600
      },
      "SetWebhookEndpointSecretResponse": {
        "type": "object",
        "required": [
          "id",
          "secretSet"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The endpoint's `wh_` id.",
            "example": "wh_cm1a2b3c4d5e6f"
          },
          "secretSet": {
            "type": "boolean",
            "const": true
          },
          "previousSecretExpiresAt": {
            "type": "string",
            "format": "date-time",
            "description": "When the replaced secret stops verifying deliveries. Absent when it was replaced immediately.",
            "example": "2026-10-21T12:00:00.000Z"
          }
        }
      }
    },
    "parameters": {
      "webhookEndpointId": {
        "in": "path",
        "name": "endpointId",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The endpoint's declared id (the `id` passed to `webhooks.endpoint.define`) or its `wh_` id. A value starting with `wh_` is always a generated id, since declared ids can't start with `wh_`. A declared id names the endpoint's declared instance in the key's environment.",
        "example": "stripe"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/webhooks/set-secret

---

# List webhook deliveries

> List the verified events providers sent to the environment's endpoints, newest first. Filter by endpoint, status and time range, and page with `page[after]` and `page[before]`.

## OpenAPI

````json v3-openapi GET /api/v1/webhooks/deliveries
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/webhooks/deliveries": {
      "get": {
        "x-trigger-access": "read:webhooks",
        "operationId": "list_webhook_deliveries_v1",
        "summary": "List webhook deliveries",
        "description": "List the verified events providers sent to the environment's endpoints, newest first. Filter by endpoint, status and time range, and page with `page[after]` and `page[before]`.",
        "parameters": [
          {
            "in": "query",
            "name": "page[size]",
            "schema": {
              "type": "integer",
              "minimum": 1,
              "maximum": 100
            },
            "required": false,
            "description": "Number of deliveries to return per page (1 to 100)."
          },
          {
            "in": "query",
            "name": "page[after]",
            "schema": {
              "type": "string"
            },
            "required": false,
            "description": "Return older deliveries, after this cursor (from `pagination.next` in a previous response)."
          },
          {
            "in": "query",
            "name": "page[before]",
            "schema": {
              "type": "string"
            },
            "required": false,
            "description": "Return newer deliveries, before this cursor (from `pagination.previous` in a previous response)."
          },
          {
            "in": "query",
            "name": "filter[endpoint]",
            "schema": {
              "type": "string"
            },
            "required": false,
            "description": "Comma-separated endpoints, each a declared id or a `wh_` id.",
            "example": "stripe,github"
          },
          {
            "in": "query",
            "name": "filter[status]",
            "schema": {
              "type": "string"
            },
            "required": false,
            "description": "Comma-separated statuses. Allowed values: `pending`, `processing`, `succeeded`, `failed`, `filtered`, `unmatched`.",
            "example": "failed,filtered"
          },
          {
            "in": "query",
            "name": "filter[period]",
            "schema": {
              "type": "string"
            },
            "required": false,
            "description": "A duration back from now, such as `1h` or `7d`.",
            "example": "24h"
          },
          {
            "in": "query",
            "name": "filter[from]",
            "schema": {
              "type": "string",
              "format": "date-time"
            },
            "required": false,
            "description": "Only deliveries created at or after this ISO 8601 timestamp."
          },
          {
            "in": "query",
            "name": "filter[to]",
            "schema": {
              "type": "string",
              "format": "date-time"
            },
            "required": false,
            "description": "Only deliveries created at or before this ISO 8601 timestamp."
          }
        ],
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ListWebhookDeliveriesResult"
                }
              }
            }
          },
          "400": {
            "description": "Invalid query parameters, such as an unknown status"
          },
          "401": {
            "description": "Unauthorized request"
          }
        },
        "tags": [
          "webhooks"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "curl",
            "label": "List failed deliveries",
            "source": "curl -G \"https://api.trigger.dev/api/v1/webhooks/deliveries\" \\\n  -H \"Authorization: Bearer $TRIGGER_SECRET_KEY\" \\\n  --data-urlencode \"filter[endpoint]=stripe\" \\\n  --data-urlencode \"filter[status]=failed,filtered\" \\\n  --data-urlencode \"filter[period]=24h\""
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "ListWebhookDeliveriesResult": {
        "type": "object",
        "required": [
          "data",
          "pagination"
        ],
        "properties": {
          "data": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/WebhookDeliveryListItem"
            }
          },
          "pagination": {
            "type": "object",
            "properties": {
              "next": {
                "type": "string",
                "description": "Pass as `page[after]` to get the next, older page."
              },
              "previous": {
                "type": "string",
                "description": "Pass as `page[before]` to get the previous, newer page."
              }
            }
          }
        }
      },
      "WebhookDeliveryListItem": {
        "type": "object",
        "required": [
          "id",
          "endpoint",
          "status",
          "externalDeliveryId",
          "isTest",
          "createdAt",
          "processedAt"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The delivery's id.",
            "example": "whd_1234"
          },
          "endpoint": {
            "type": [
              "object",
              "null"
            ],
            "description": "The endpoint the delivery arrived on, or `null` if it has since been removed.",
            "required": [
              "id",
              "declaredId"
            ],
            "properties": {
              "id": {
                "type": "string",
                "example": "wh_cm1a2b3c4d5e6f"
              },
              "declaredId": {
                "type": "string",
                "example": "stripe"
              }
            }
          },
          "status": {
            "$ref": "#/components/schemas/WebhookDeliveryStatus"
          },
          "externalDeliveryId": {
            "type": "string",
            "description": "The provider's id for the delivery, such as a Stripe event id or GitHub's `X-GitHub-Delivery` header.",
            "example": "evt_1PqR2s3T4u5V6w"
          },
          "isTest": {
            "type": "boolean",
            "description": "Whether the request carried an `x-trigger-test` header, as test sends from the dashboard do."
          },
          "createdAt": {
            "type": "string",
            "format": "date-time"
          },
          "processedAt": {
            "type": [
              "string",
              "null"
            ],
            "format": "date-time"
          }
        }
      },
      "WebhookDeliveryStatus": {
        "type": "string",
        "enum": [
          "pending",
          "processing",
          "succeeded",
          "failed",
          "filtered",
          "unmatched"
        ],
        "description": "`pending` is waiting to be routed (including after a retryable error), `processing` is being routed, `succeeded` reached at least one subscriber or waiting run with nothing failed, `failed` means a subscriber failed after its retries, `filtered` means no subscriber's filter took it, and `unmatched` means runs were waiting on the endpoint but none matched and no subscriber took it."
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/webhooks/list-deliveries

---

# Retrieve a webhook delivery

> Retrieve one delivery: its status and error, the event body and headers it carried, and a `targets` entry per subscriber with the run or session it started or why its filter skipped the event. When the delivery resumed waiting runs, one more entry summarizes them.

## OpenAPI

````json v3-openapi GET /api/v1/webhooks/deliveries/{deliveryId}
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/webhooks/deliveries/{deliveryId}": {
      "parameters": [
        {
          "$ref": "#/components/parameters/webhookDeliveryId"
        }
      ],
      "get": {
        "x-trigger-access": "read:webhooks",
        "operationId": "retrieve_webhook_delivery_v1",
        "summary": "Retrieve a webhook delivery",
        "description": "Retrieve one delivery: its status and error, the event body and headers it carried, and a `targets` entry per subscriber with the run or session it started or why its filter skipped the event. When the delivery resumed waiting runs, one more entry summarizes them.",
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/WebhookDeliveryObject"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          },
          "404": {
            "description": "Delivery not found"
          }
        },
        "tags": [
          "webhooks"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "curl",
            "label": "Retrieve a webhook delivery",
            "source": "curl \"https://api.trigger.dev/api/v1/webhooks/deliveries/whd_1234\" \\\n  -H \"Authorization: Bearer $TRIGGER_SECRET_KEY\""
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "WebhookDeliveryObject": {
        "allOf": [
          {
            "$ref": "#/components/schemas/WebhookDeliveryListItem"
          },
          {
            "type": "object",
            "required": [
              "idempotencyKey",
              "event",
              "headers",
              "rawBodyHash",
              "error",
              "filterReason",
              "targets",
              "updatedAt"
            ],
            "properties": {
              "idempotencyKey": {
                "type": "string",
                "description": "The key the delivery was deduplicated on."
              },
              "event": {
                "description": "The verified event body, capped in size."
              },
              "headers": {
                "type": [
                  "object",
                  "null"
                ],
                "additionalProperties": {
                  "type": "string"
                },
                "description": "The request headers, with credentials such as signatures removed."
              },
              "rawBodyHash": {
                "type": [
                  "string",
                  "null"
                ],
                "description": "A hash of the raw request body."
              },
              "error": {
                "type": [
                  "string",
                  "null"
                ],
                "description": "For a `failed` delivery, the error and the subscriber it came from."
              },
              "filterReason": {
                "type": [
                  "string",
                  "null"
                ],
                "description": "For a `filtered` delivery, why no subscriber took it."
              },
              "targets": {
                "type": "array",
                "description": "One entry per subscriber, plus a `waiter` entry when the delivery matched waiting runs.",
                "items": {
                  "$ref": "#/components/schemas/WebhookDeliveryTarget"
                }
              },
              "updatedAt": {
                "type": "string",
                "format": "date-time"
              }
            }
          }
        ]
      },
      "WebhookDeliveryListItem": {
        "type": "object",
        "required": [
          "id",
          "endpoint",
          "status",
          "externalDeliveryId",
          "isTest",
          "createdAt",
          "processedAt"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The delivery's id.",
            "example": "whd_1234"
          },
          "endpoint": {
            "type": [
              "object",
              "null"
            ],
            "description": "The endpoint the delivery arrived on, or `null` if it has since been removed.",
            "required": [
              "id",
              "declaredId"
            ],
            "properties": {
              "id": {
                "type": "string",
                "example": "wh_cm1a2b3c4d5e6f"
              },
              "declaredId": {
                "type": "string",
                "example": "stripe"
              }
            }
          },
          "status": {
            "$ref": "#/components/schemas/WebhookDeliveryStatus"
          },
          "externalDeliveryId": {
            "type": "string",
            "description": "The provider's id for the delivery, such as a Stripe event id or GitHub's `X-GitHub-Delivery` header.",
            "example": "evt_1PqR2s3T4u5V6w"
          },
          "isTest": {
            "type": "boolean",
            "description": "Whether the request carried an `x-trigger-test` header, as test sends from the dashboard do."
          },
          "createdAt": {
            "type": "string",
            "format": "date-time"
          },
          "processedAt": {
            "type": [
              "string",
              "null"
            ],
            "format": "date-time"
          }
        }
      },
      "WebhookDeliveryStatus": {
        "type": "string",
        "enum": [
          "pending",
          "processing",
          "succeeded",
          "failed",
          "filtered",
          "unmatched"
        ],
        "description": "`pending` is waiting to be routed (including after a retryable error), `processing` is being routed, `succeeded` reached at least one subscriber or waiting run with nothing failed, `failed` means a subscriber failed after its retries, `filtered` means no subscriber's filter took it, and `unmatched` means runs were waiting on the endpoint but none matched and no subscriber took it."
      },
      "WebhookDeliveryTarget": {
        "type": "object",
        "required": [
          "id",
          "type",
          "status",
          "reason",
          "error",
          "runId",
          "sessionId",
          "waiters"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The subscriber id, or `waiters` for the waiting-runs summary.",
            "example": "process-checkout"
          },
          "type": {
            "type": "string",
            "enum": [
              "task",
              "session",
              "waiter"
            ]
          },
          "status": {
            "type": "string",
            "enum": [
              "pending",
              "succeeded",
              "failed",
              "filtered"
            ]
          },
          "reason": {
            "type": [
              "string",
              "null"
            ],
            "description": "For a `filtered` target, the filter clause that failed and the value it saw."
          },
          "error": {
            "type": [
              "string",
              "null"
            ]
          },
          "runId": {
            "type": [
              "string",
              "null"
            ],
            "description": "The run the subscriber started.",
            "example": "run_cm1a2b3c4d5e6f"
          },
          "sessionId": {
            "type": [
              "string",
              "null"
            ],
            "description": "The session the event was routed into, for a `session` subscriber."
          },
          "waiters": {
            "type": [
              "object",
              "null"
            ],
            "description": "For the `waiter` summary, how many waiting runs matched, were resumed, and failed to resume.",
            "required": [
              "matched",
              "resumed",
              "failed"
            ],
            "properties": {
              "matched": {
                "type": "integer"
              },
              "resumed": {
                "type": "integer"
              },
              "failed": {
                "type": "integer"
              }
            }
          }
        }
      }
    },
    "parameters": {
      "webhookDeliveryId": {
        "in": "path",
        "name": "deliveryId",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The delivery's id, starts with `whd_`.",
        "example": "whd_1234"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/webhooks/retrieve-delivery

---

# Replay a webhook delivery

> Route a delivery's stored event again as a new delivery. Without `targetId` every current subscriber is checked against its filter again. With `targetId` the event goes to that one subscriber, even if its filter skipped it. A replay never resumes waiting runs. Replays start real runs, so the key needs permission to trigger every task the replay runs, and to write sessions if it reaches an agent's subscriber.

## OpenAPI

````json v3-openapi POST /api/v1/webhooks/deliveries/{deliveryId}/replay
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/webhooks/deliveries/{deliveryId}/replay": {
      "parameters": [
        {
          "$ref": "#/components/parameters/webhookDeliveryId"
        }
      ],
      "post": {
        "x-trigger-access": "write:webhooks",
        "x-trigger-access-also": [
          "trigger:tasks"
        ],
        "operationId": "replay_webhook_delivery_v1",
        "summary": "Replay a webhook delivery",
        "description": "Route a delivery's stored event again as a new delivery. Without `targetId` every current subscriber is checked against its filter again. With `targetId` the event goes to that one subscriber, even if its filter skipped it. A replay never resumes waiting runs. Replays start real runs, so the key needs permission to trigger every task the replay runs, and to write sessions if it reaches an agent's subscriber.",
        "parameters": [
          {
            "in": "query",
            "name": "targetId",
            "schema": {
              "type": "string"
            },
            "required": false,
            "description": "The subscriber to replay to: a `webhook()` task's id, or `agentId:eventId` for an agent's `chat.event` or channel. Listed in the endpoint's `subscribers`."
          }
        ],
        "responses": {
          "200": {
            "description": "Replay created",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ReplayWebhookDeliveryResponse"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          },
          "403": {
            "description": "The key can't trigger a task (or write sessions for an agent) that the replay would run",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          },
          "404": {
            "description": "The delivery, its endpoint, or the `targetId` subscriber doesn't exist",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          }
        },
        "tags": [
          "webhooks"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "curl",
            "label": "Replay to every subscriber",
            "source": "curl -X POST \"https://api.trigger.dev/api/v1/webhooks/deliveries/whd_1234/replay\" \\\n  -H \"Authorization: Bearer $TRIGGER_SECRET_KEY\""
          },
          {
            "lang": "curl",
            "label": "Replay to one subscriber",
            "source": "curl -X POST \"https://api.trigger.dev/api/v1/webhooks/deliveries/whd_1234/replay?targetId=process-refund\" \\\n  -H \"Authorization: Bearer $TRIGGER_SECRET_KEY\""
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "ReplayWebhookDeliveryResponse": {
        "type": "object",
        "required": [
          "deliveryId",
          "replayedFrom"
        ],
        "properties": {
          "deliveryId": {
            "type": "string",
            "description": "The new delivery. Retrieve it once it's processed to see the runs it started.",
            "example": "whd_5678"
          },
          "replayedFrom": {
            "type": "string",
            "description": "The delivery that was replayed.",
            "example": "whd_1234"
          }
        }
      },
      "ErrorResponse": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "example": "Something went wrong"
          }
        },
        "required": [
          "error"
        ]
      }
    },
    "parameters": {
      "webhookDeliveryId": {
        "in": "path",
        "name": "deliveryId",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The delivery's id, starts with `whd_`.",
        "example": "whd_1234"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/webhooks/replay-delivery

---

# Create a webhook waiter

> Create a waiter on an endpoint. A waiter is a waitpoint that completes when a matching delivery arrives on the endpoint, so a run waiting on its id resumes with the verified event. It only matches deliveries that arrive after it was created. Omit `match` to get a waiter with its own `url`, for providers that take a webhook URL per request.

## OpenAPI

````json v3-openapi POST /api/v1/webhooks/endpoints/{endpointId}/waiters
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/webhooks/endpoints/{endpointId}/waiters": {
      "parameters": [
        {
          "$ref": "#/components/parameters/webhookEndpointId"
        }
      ],
      "post": {
        "x-trigger-access": "write:waitpoints",
        "operationId": "create_webhook_waiter_v1",
        "summary": "Create a webhook waiter",
        "description": "Create a waiter on an endpoint. A waiter is a waitpoint that completes when a matching delivery arrives on the endpoint, so a run waiting on its id resumes with the verified event. It only matches deliveries that arrive after it was created. Omit `match` to get a waiter with its own `url`, for providers that take a webhook URL per request.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/CreateWebhookWaiterRequest"
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Waiter created, or the existing waiter for this idempotency key",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/CreateWebhookWaiterResponse"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          },
          "404": {
            "description": "No active endpoint with this id in the environment's current deployment",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/WebhookWaiterErrorResponse"
                }
              }
            }
          },
          "422": {
            "description": "A limit was reached (`webhook_waiter_limit`), the filter doesn't parse (`webhook_filter_invalid`), or the request is invalid (`invalid_request`), for example an unknown `match` path or a bad `timeout`",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/WebhookWaiterErrorResponse"
                }
              }
            }
          }
        },
        "tags": [
          "webhooks"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { webhooks } from \"@trigger.dev/sdk\";\nimport { stripe } from \"./trigger/stripe\";\n\nconst waiter = await webhooks.waiter.create(stripe, {\n  match: { \"event.data.object.metadata.orderId\": orderId },\n  timeout: \"1h\",\n});\n\n// Wait on it inside a task\nconst { event } = await webhooks.waiter.wait(waiter.id).unwrap();"
          },
          {
            "lang": "curl",
            "label": "Create a webhook waiter",
            "source": "curl -X POST \"https://api.trigger.dev/api/v1/webhooks/endpoints/stripe/waiters\" \\\n  -H \"Authorization: Bearer $TRIGGER_SECRET_KEY\" \\\n  -H \"Content-Type: application/json\" \\\n  -d '{\"match\": {\"event.data.object.metadata.orderId\": \"order_123\"}, \"timeout\": \"1h\"}'"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "CreateWebhookWaiterRequest": {
        "type": "object",
        "properties": {
          "match": {
            "type": "object",
            "description": "Up to five paths, each mapped to the value it must equal. `event.*` reads the event body, `header.*` a request header (case-insensitive) and `webhook.*` the endpoint (`id`, `source`, `externalRef`, `tenantId` or `deliveryId`). Omit it to create a waiter with its own `url`.",
            "additionalProperties": {
              "oneOf": [
                {
                  "type": "string"
                },
                {
                  "type": "number"
                },
                {
                  "type": "boolean"
                }
              ]
            },
            "example": {
              "event.type": "payment_intent.succeeded",
              "event.data.object.metadata.orderId": "order_123"
            }
          },
          "filter": {
            "type": "string",
            "description": "A [filter](/webhooks/filters) the event must also pass, checked after `match`.",
            "example": "event.data.object.amount > 1000"
          },
          "timeout": {
            "type": "string",
            "description": "A duration such as `30m` or `1h`, or an ISO 8601 date. Defaults to 24 hours, up to 90 days.",
            "example": "1h"
          },
          "tags": {
            "oneOf": [
              {
                "type": "string"
              },
              {
                "type": "array",
                "items": {
                  "type": "string"
                }
              }
            ],
            "description": "Up to 10 tags, added to the `webhook:<endpoint id>` tag every waiter gets."
          },
          "idempotencyKey": {
            "type": "string",
            "description": "A create with a key already used in the environment returns the original waiter with `isCached: true`, even if it has completed."
          },
          "idempotencyKeyTTL": {
            "type": "string",
            "description": "How long the idempotency key lasts, such as `1h` or `30d`."
          }
        }
      },
      "CreateWebhookWaiterResponse": {
        "type": "object",
        "required": [
          "id",
          "expiresAt",
          "isCached"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The waiter's id, which is also its waitpoint id. Wait on it with `webhooks.waiter.wait()` or `wait.forToken()`.",
            "example": "waitpoint_abc123"
          },
          "url": {
            "type": "string",
            "description": "Only for a waiter created without `match`: the URL to give the provider as its per-request webhook. A delivery to it is verified with the endpoint's source and resumes only this waiter."
          },
          "expiresAt": {
            "type": "string",
            "format": "date-time",
            "description": "When the waiter times out."
          },
          "isCached": {
            "type": "boolean",
            "description": "`true` if an existing waiter was returned for the same `idempotencyKey`."
          }
        }
      },
      "WebhookWaiterErrorResponse": {
        "type": "object",
        "required": [
          "error",
          "code"
        ],
        "properties": {
          "error": {
            "type": "string"
          },
          "code": {
            "type": "string",
            "enum": [
              "webhook_waiter_limit",
              "webhook_endpoint_not_found",
              "webhook_filter_invalid",
              "invalid_request"
            ]
          },
          "reason": {
            "type": "string",
            "enum": [
              "environment_limit",
              "endpoint_limit",
              "shape_limit",
              "timeout_too_long"
            ],
            "description": "For `webhook_waiter_limit`, which limit was reached."
          }
        }
      }
    },
    "parameters": {
      "webhookEndpointId": {
        "in": "path",
        "name": "endpointId",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The endpoint's declared id (the `id` passed to `webhooks.endpoint.define`) or its `wh_` id. A value starting with `wh_` is always a generated id, since declared ids can't start with `wh_`. A declared id names the endpoint's declared instance in the key's environment.",
        "example": "stripe"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/webhooks/create-waiter

---

# Cancel a webhook waiter

> Cancel a waiter. It stops matching deliveries, frees its slot toward the endpoint's limit, and fails the run's wait. If a delivery already claimed the waiter, the cancel is too late: the response has `cancelled: false` with `reason: "too_late"`, and the run resumes with that delivery's event.

## OpenAPI

````json v3-openapi POST /api/v1/webhooks/waiters/{waiterId}/cancel
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/webhooks/waiters/{waiterId}/cancel": {
      "parameters": [
        {
          "in": "path",
          "name": "waiterId",
          "required": true,
          "schema": {
            "type": "string"
          },
          "description": "The waiter's id, which is also its waitpoint id.",
          "example": "waitpoint_abc123"
        }
      ],
      "post": {
        "x-trigger-access": "write:waitpoints",
        "operationId": "cancel_webhook_waiter_v1",
        "summary": "Cancel a webhook waiter",
        "description": "Cancel a waiter. It stops matching deliveries, frees its slot toward the endpoint's limit, and fails the run's wait. If a delivery already claimed the waiter, the cancel is too late: the response has `cancelled: false` with `reason: \"too_late\"`, and the run resumes with that delivery's event.",
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/CancelWebhookWaiterResponse"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          },
          "404": {
            "description": "Waiter not found"
          }
        },
        "tags": [
          "webhooks"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { webhooks } from \"@trigger.dev/sdk\";\n\nconst result = await webhooks.waiter.cancel(waiterId);\nif (!result.cancelled) {\n  console.log(\"Already resumed by\", result.deliveryId);\n}"
          },
          {
            "lang": "curl",
            "label": "Cancel a webhook waiter",
            "source": "curl -X POST \"https://api.trigger.dev/api/v1/webhooks/waiters/waitpoint_abc123/cancel\" \\\n  -H \"Authorization: Bearer $TRIGGER_SECRET_KEY\""
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "CancelWebhookWaiterResponse": {
        "type": "object",
        "required": [
          "cancelled"
        ],
        "properties": {
          "cancelled": {
            "type": "boolean"
          },
          "reason": {
            "type": "string",
            "enum": [
              "too_late"
            ],
            "description": "Present when `cancelled` is `false`. A delivery already claimed the waiter."
          },
          "deliveryId": {
            "type": "string",
            "description": "With `too_late`, the delivery that resumed the run.",
            "example": "whd_1234"
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/webhooks/cancel-waiter

---

# List Queues

> List all queues in your environment with pagination support.

## OpenAPI

````json v3-openapi GET /api/v1/queues
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/queues": {
      "get": {
        "x-trigger-access": "read:queues",
        "operationId": "list_queues_v1",
        "summary": "List all queues",
        "description": "List all queues in your environment with pagination support.",
        "parameters": [
          {
            "in": "query",
            "name": "page",
            "schema": {
              "type": "integer"
            },
            "required": false,
            "description": "Page number of the queue listing (1-based)"
          },
          {
            "in": "query",
            "name": "perPage",
            "schema": {
              "type": "integer"
            },
            "required": false,
            "description": "Number of queues per page"
          }
        ],
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ListQueuesResult"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          }
        },
        "tags": [
          "queues"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { queues } from \"@trigger.dev/sdk\";\n\n// List all queues\nconst allQueues = await queues.list();\n\n// With pagination\nconst pagedQueues = await queues.list({\n  page: 1,\n  perPage: 20,\n});"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "ListQueuesResult": {
        "type": "object",
        "required": [
          "data",
          "pagination"
        ],
        "properties": {
          "data": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/QueueObject"
            },
            "description": "An array of queue objects"
          },
          "pagination": {
            "type": "object",
            "properties": {
              "currentPage": {
                "type": "integer",
                "description": "The current page number",
                "example": 1
              },
              "totalPages": {
                "type": "integer",
                "description": "The total number of pages",
                "example": 5
              },
              "count": {
                "type": "integer",
                "description": "The total number of queues",
                "example": 50
              }
            }
          }
        }
      },
      "QueueObject": {
        "type": "object",
        "required": [
          "id",
          "name",
          "type",
          "version",
          "running",
          "queued",
          "paused"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The queue ID, e.g., `queue_1234`",
            "example": "queue_1234"
          },
          "name": {
            "type": "string",
            "description": "The queue name. For task queues, this is the task ID. For custom queues, this is the name you specified.",
            "example": "my-task-id"
          },
          "type": {
            "type": "string",
            "enum": [
              "task",
              "custom"
            ],
            "description": "The type of queue:\n- `task`: Created automatically for each task\n- `custom`: Created explicitly in your code using `queue()`\n",
            "example": "task"
          },
          "version": {
            "type": "string",
            "enum": [
              "V1",
              "V2"
            ],
            "description": "Discriminates the shape:\n- `V1`: the queue carries its own `concurrencyLimit` (applied per key when runs pass a `concurrencyKey`, to the whole queue when they don't) and its `concurrency` override state\n- `V2`: the queue is only the line runs wait in; concurrency is declared with the task `concurrency` option and managed through the concurrency-limits endpoints. `concurrencyLimit` is always null and `concurrency` is absent.\n",
            "example": "V1"
          },
          "running": {
            "type": "integer",
            "description": "The number of runs currently executing",
            "example": 5
          },
          "queued": {
            "type": "integer",
            "description": "The number of runs currently queued",
            "example": 10
          },
          "paused": {
            "type": "boolean",
            "description": "Whether the queue is paused. When paused, no new runs will start.",
            "example": false
          },
          "concurrencyLimit": {
            "type": "integer",
            "nullable": true,
            "description": "The queue's own concurrency limit. Meaningful on V1 queues; always null on V2 queues.",
            "example": 10
          },
          "concurrency": {
            "type": "object",
            "description": "Detailed concurrency information. V1 queues only.",
            "properties": {
              "current": {
                "type": "integer",
                "nullable": true,
                "description": "The effective/current concurrency limit",
                "example": 10
              },
              "base": {
                "type": "integer",
                "nullable": true,
                "description": "The base concurrency limit defined in code",
                "example": 10
              },
              "override": {
                "type": "integer",
                "nullable": true,
                "description": "The override concurrency limit (if set)",
                "example": null
              },
              "overriddenAt": {
                "type": "string",
                "format": "date-time",
                "nullable": true,
                "description": "When the concurrency limit was overridden",
                "example": null
              },
              "overriddenBy": {
                "type": "string",
                "nullable": true,
                "description": "Who overrode the concurrency limit (null if via API)",
                "example": null
              }
            }
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/queues/list

---

# Retrieve Queue

> Get a queue by its ID, or by type and name.

## OpenAPI

````json v3-openapi GET /api/v1/queues/{queueParam}
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/queues/{queueParam}": {
      "get": {
        "x-trigger-access": "read:queues",
        "operationId": "retrieve_queue_v1",
        "summary": "Retrieve a queue",
        "description": "Get a queue by its ID, or by type and name.",
        "parameters": [
          {
            "in": "path",
            "name": "queueParam",
            "required": true,
            "schema": {
              "type": "string"
            },
            "description": "The queue ID (e.g., `queue_1234`), or the name of the queue when using the `type` query parameter.",
            "example": "queue_1234"
          },
          {
            "in": "query",
            "name": "type",
            "schema": {
              "type": "string",
              "enum": [
                "id",
                "task",
                "custom"
              ],
              "default": "id"
            },
            "required": false,
            "description": "How to interpret the `queueParam` path parameter:\n- `id`: Treat as a queue ID (default)\n- `task`: Treat as a task ID to get the task's default queue\n- `custom`: Treat as a custom queue name\n"
          }
        ],
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/QueueObject"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          },
          "404": {
            "description": "Queue not found"
          }
        },
        "tags": [
          "queues"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { queues } from \"@trigger.dev/sdk\";\n\n// Using queue ID\nconst queue = await queues.retrieve(\"queue_1234\");\n\n// Using type and name for a task queue\nconst taskQueue = await queues.retrieve({\n  type: \"task\",\n  name: \"my-task-id\",\n});\n\n// Using type and name for a custom queue\nconst customQueue = await queues.retrieve({\n  type: \"custom\",\n  name: \"my-custom-queue\",\n});"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "QueueObject": {
        "type": "object",
        "required": [
          "id",
          "name",
          "type",
          "version",
          "running",
          "queued",
          "paused"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The queue ID, e.g., `queue_1234`",
            "example": "queue_1234"
          },
          "name": {
            "type": "string",
            "description": "The queue name. For task queues, this is the task ID. For custom queues, this is the name you specified.",
            "example": "my-task-id"
          },
          "type": {
            "type": "string",
            "enum": [
              "task",
              "custom"
            ],
            "description": "The type of queue:\n- `task`: Created automatically for each task\n- `custom`: Created explicitly in your code using `queue()`\n",
            "example": "task"
          },
          "version": {
            "type": "string",
            "enum": [
              "V1",
              "V2"
            ],
            "description": "Discriminates the shape:\n- `V1`: the queue carries its own `concurrencyLimit` (applied per key when runs pass a `concurrencyKey`, to the whole queue when they don't) and its `concurrency` override state\n- `V2`: the queue is only the line runs wait in; concurrency is declared with the task `concurrency` option and managed through the concurrency-limits endpoints. `concurrencyLimit` is always null and `concurrency` is absent.\n",
            "example": "V1"
          },
          "running": {
            "type": "integer",
            "description": "The number of runs currently executing",
            "example": 5
          },
          "queued": {
            "type": "integer",
            "description": "The number of runs currently queued",
            "example": 10
          },
          "paused": {
            "type": "boolean",
            "description": "Whether the queue is paused. When paused, no new runs will start.",
            "example": false
          },
          "concurrencyLimit": {
            "type": "integer",
            "nullable": true,
            "description": "The queue's own concurrency limit. Meaningful on V1 queues; always null on V2 queues.",
            "example": 10
          },
          "concurrency": {
            "type": "object",
            "description": "Detailed concurrency information. V1 queues only.",
            "properties": {
              "current": {
                "type": "integer",
                "nullable": true,
                "description": "The effective/current concurrency limit",
                "example": 10
              },
              "base": {
                "type": "integer",
                "nullable": true,
                "description": "The base concurrency limit defined in code",
                "example": 10
              },
              "override": {
                "type": "integer",
                "nullable": true,
                "description": "The override concurrency limit (if set)",
                "example": null
              },
              "overriddenAt": {
                "type": "string",
                "format": "date-time",
                "nullable": true,
                "description": "When the concurrency limit was overridden",
                "example": null
              },
              "overriddenBy": {
                "type": "string",
                "nullable": true,
                "description": "Who overrode the concurrency limit (null if via API)",
                "example": null
              }
            }
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/queues/retrieve

---

# Pause or Resume Queue

> Pause a queue to prevent new runs from starting, or resume a paused queue. Runs that are currently executing will continue to completion.

## OpenAPI

````json v3-openapi POST /api/v1/queues/{queueParam}/pause
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/queues/{queueParam}/pause": {
      "post": {
        "x-trigger-access": "write:queues",
        "operationId": "pause_queue_v1",
        "summary": "Pause or resume a queue",
        "description": "Pause a queue to prevent new runs from starting, or resume a paused queue. Runs that are currently executing will continue to completion.",
        "parameters": [
          {
            "in": "path",
            "name": "queueParam",
            "required": true,
            "schema": {
              "type": "string"
            },
            "description": "The queue ID (e.g., `queue_1234`), or the name of the queue when using the `type` body parameter.",
            "example": "queue_1234"
          }
        ],
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "required": [
                  "action"
                ],
                "properties": {
                  "type": {
                    "type": "string",
                    "enum": [
                      "id",
                      "task",
                      "custom"
                    ],
                    "default": "id",
                    "description": "How to interpret the `queueParam` path parameter:\n- `id`: Treat as a queue ID (default)\n- `task`: Treat as a task ID to get the task's default queue\n- `custom`: Treat as a custom queue name\n"
                  },
                  "action": {
                    "type": "string",
                    "enum": [
                      "pause",
                      "resume"
                    ],
                    "description": "Whether to pause or resume the queue"
                  }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Queue paused or resumed successfully",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/QueueObject"
                }
              }
            }
          },
          "400": {
            "description": "Invalid request parameters"
          },
          "401": {
            "description": "Unauthorized request"
          },
          "404": {
            "description": "Queue not found"
          }
        },
        "tags": [
          "queues"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { queues } from \"@trigger.dev/sdk\";\n\n// Pause a queue\nawait queues.pause(\"queue_1234\");\nawait queues.pause({ type: \"task\", name: \"my-task-id\" });\n\n// Resume a queue\nawait queues.resume(\"queue_1234\");\nawait queues.resume({ type: \"task\", name: \"my-task-id\" });"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "QueueObject": {
        "type": "object",
        "required": [
          "id",
          "name",
          "type",
          "version",
          "running",
          "queued",
          "paused"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The queue ID, e.g., `queue_1234`",
            "example": "queue_1234"
          },
          "name": {
            "type": "string",
            "description": "The queue name. For task queues, this is the task ID. For custom queues, this is the name you specified.",
            "example": "my-task-id"
          },
          "type": {
            "type": "string",
            "enum": [
              "task",
              "custom"
            ],
            "description": "The type of queue:\n- `task`: Created automatically for each task\n- `custom`: Created explicitly in your code using `queue()`\n",
            "example": "task"
          },
          "version": {
            "type": "string",
            "enum": [
              "V1",
              "V2"
            ],
            "description": "Discriminates the shape:\n- `V1`: the queue carries its own `concurrencyLimit` (applied per key when runs pass a `concurrencyKey`, to the whole queue when they don't) and its `concurrency` override state\n- `V2`: the queue is only the line runs wait in; concurrency is declared with the task `concurrency` option and managed through the concurrency-limits endpoints. `concurrencyLimit` is always null and `concurrency` is absent.\n",
            "example": "V1"
          },
          "running": {
            "type": "integer",
            "description": "The number of runs currently executing",
            "example": 5
          },
          "queued": {
            "type": "integer",
            "description": "The number of runs currently queued",
            "example": 10
          },
          "paused": {
            "type": "boolean",
            "description": "Whether the queue is paused. When paused, no new runs will start.",
            "example": false
          },
          "concurrencyLimit": {
            "type": "integer",
            "nullable": true,
            "description": "The queue's own concurrency limit. Meaningful on V1 queues; always null on V2 queues.",
            "example": 10
          },
          "concurrency": {
            "type": "object",
            "description": "Detailed concurrency information. V1 queues only.",
            "properties": {
              "current": {
                "type": "integer",
                "nullable": true,
                "description": "The effective/current concurrency limit",
                "example": 10
              },
              "base": {
                "type": "integer",
                "nullable": true,
                "description": "The base concurrency limit defined in code",
                "example": 10
              },
              "override": {
                "type": "integer",
                "nullable": true,
                "description": "The override concurrency limit (if set)",
                "example": null
              },
              "overriddenAt": {
                "type": "string",
                "format": "date-time",
                "nullable": true,
                "description": "When the concurrency limit was overridden",
                "example": null
              },
              "overriddenBy": {
                "type": "string",
                "nullable": true,
                "description": "Who overrode the concurrency limit (null if via API)",
                "example": null
              }
            }
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/queues/pause

---

# Override Concurrency Limit

> Override the concurrency limit of a queue. This is useful for temporarily scaling up or down based on demand.

## OpenAPI

````json v3-openapi POST /api/v1/queues/{queueParam}/concurrency/override
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/queues/{queueParam}/concurrency/override": {
      "post": {
        "x-trigger-access": "write:queues",
        "operationId": "override_queue_concurrency_v1",
        "summary": "Override queue concurrency limit",
        "description": "Override the concurrency limit of a queue. This is useful for temporarily scaling up or down based on demand.",
        "parameters": [
          {
            "in": "path",
            "name": "queueParam",
            "required": true,
            "schema": {
              "type": "string"
            },
            "description": "The queue ID (e.g., `queue_1234`), or the name of the queue when using the `type` body parameter.",
            "example": "queue_1234"
          }
        ],
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "required": [
                  "concurrencyLimit"
                ],
                "properties": {
                  "type": {
                    "type": "string",
                    "enum": [
                      "id",
                      "task",
                      "custom"
                    ],
                    "default": "id",
                    "description": "How to interpret the `queueParam` path parameter:\n- `id`: Treat as a queue ID (default)\n- `task`: Treat as a task ID to get the task's default queue\n- `custom`: Treat as a custom queue name\n"
                  },
                  "concurrencyLimit": {
                    "type": "integer",
                    "minimum": 0,
                    "maximum": 100000,
                    "description": "The new concurrency limit to set for the queue. It may not exceed your\nenvironment's maximum concurrency limit: a higher value is rejected with a\n400, not capped to the maximum.\n"
                  }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Concurrency limit overridden successfully",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/QueueObject"
                }
              }
            }
          },
          "400": {
            "description": "Invalid request parameters, or the requested concurrency limit exceeds the\nenvironment's maximum concurrency limit.\n"
          },
          "401": {
            "description": "Unauthorized request"
          },
          "404": {
            "description": "Queue not found"
          }
        },
        "tags": [
          "queues"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { queues } from \"@trigger.dev/sdk\";\n\n// Override concurrency limit to 5\nawait queues.overrideConcurrencyLimit(\"queue_1234\", 5);\n\n// Using type and name\nawait queues.overrideConcurrencyLimit(\n  { type: \"task\", name: \"my-task-id\" },\n  20\n);"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "QueueObject": {
        "type": "object",
        "required": [
          "id",
          "name",
          "type",
          "version",
          "running",
          "queued",
          "paused"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The queue ID, e.g., `queue_1234`",
            "example": "queue_1234"
          },
          "name": {
            "type": "string",
            "description": "The queue name. For task queues, this is the task ID. For custom queues, this is the name you specified.",
            "example": "my-task-id"
          },
          "type": {
            "type": "string",
            "enum": [
              "task",
              "custom"
            ],
            "description": "The type of queue:\n- `task`: Created automatically for each task\n- `custom`: Created explicitly in your code using `queue()`\n",
            "example": "task"
          },
          "version": {
            "type": "string",
            "enum": [
              "V1",
              "V2"
            ],
            "description": "Discriminates the shape:\n- `V1`: the queue carries its own `concurrencyLimit` (applied per key when runs pass a `concurrencyKey`, to the whole queue when they don't) and its `concurrency` override state\n- `V2`: the queue is only the line runs wait in; concurrency is declared with the task `concurrency` option and managed through the concurrency-limits endpoints. `concurrencyLimit` is always null and `concurrency` is absent.\n",
            "example": "V1"
          },
          "running": {
            "type": "integer",
            "description": "The number of runs currently executing",
            "example": 5
          },
          "queued": {
            "type": "integer",
            "description": "The number of runs currently queued",
            "example": 10
          },
          "paused": {
            "type": "boolean",
            "description": "Whether the queue is paused. When paused, no new runs will start.",
            "example": false
          },
          "concurrencyLimit": {
            "type": "integer",
            "nullable": true,
            "description": "The queue's own concurrency limit. Meaningful on V1 queues; always null on V2 queues.",
            "example": 10
          },
          "concurrency": {
            "type": "object",
            "description": "Detailed concurrency information. V1 queues only.",
            "properties": {
              "current": {
                "type": "integer",
                "nullable": true,
                "description": "The effective/current concurrency limit",
                "example": 10
              },
              "base": {
                "type": "integer",
                "nullable": true,
                "description": "The base concurrency limit defined in code",
                "example": 10
              },
              "override": {
                "type": "integer",
                "nullable": true,
                "description": "The override concurrency limit (if set)",
                "example": null
              },
              "overriddenAt": {
                "type": "string",
                "format": "date-time",
                "nullable": true,
                "description": "When the concurrency limit was overridden",
                "example": null
              },
              "overriddenBy": {
                "type": "string",
                "nullable": true,
                "description": "Who overrode the concurrency limit (null if via API)",
                "example": null
              }
            }
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/queues/concurrency-override

---

# Reset Concurrency Limit

> Reset the concurrency limit of a queue back to its base value defined in code.

## OpenAPI

````json v3-openapi POST /api/v1/queues/{queueParam}/concurrency/reset
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/queues/{queueParam}/concurrency/reset": {
      "post": {
        "x-trigger-access": "write:queues",
        "operationId": "reset_queue_concurrency_v1",
        "summary": "Reset queue concurrency limit",
        "description": "Reset the concurrency limit of a queue back to its base value defined in code.",
        "parameters": [
          {
            "in": "path",
            "name": "queueParam",
            "required": true,
            "schema": {
              "type": "string"
            },
            "description": "The queue ID (e.g., `queue_1234`), or the name of the queue when using the `type` body parameter.",
            "example": "queue_1234"
          }
        ],
        "requestBody": {
          "required": true,
          "description": "At least an empty JSON object `{}` must be sent; a zero-length body is rejected with a 400.",
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "properties": {
                  "type": {
                    "type": "string",
                    "enum": [
                      "id",
                      "task",
                      "custom"
                    ],
                    "default": "id",
                    "description": "How to interpret the `queueParam` path parameter:\n- `id`: Treat as a queue ID (default)\n- `task`: Treat as a task ID to get the task's default queue\n- `custom`: Treat as a custom queue name\n"
                  }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Concurrency limit reset successfully",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/QueueObject"
                }
              }
            }
          },
          "400": {
            "description": "Queue is not overridden or invalid request parameters"
          },
          "401": {
            "description": "Unauthorized request"
          },
          "404": {
            "description": "Queue not found"
          }
        },
        "tags": [
          "queues"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { queues } from \"@trigger.dev/sdk\";\n\n// Reset concurrency limit to the base value\nawait queues.resetConcurrencyLimit(\"queue_1234\");\n\n// Using type and name\nawait queues.resetConcurrencyLimit({\n  type: \"task\",\n  name: \"my-task-id\",\n});"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "QueueObject": {
        "type": "object",
        "required": [
          "id",
          "name",
          "type",
          "version",
          "running",
          "queued",
          "paused"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The queue ID, e.g., `queue_1234`",
            "example": "queue_1234"
          },
          "name": {
            "type": "string",
            "description": "The queue name. For task queues, this is the task ID. For custom queues, this is the name you specified.",
            "example": "my-task-id"
          },
          "type": {
            "type": "string",
            "enum": [
              "task",
              "custom"
            ],
            "description": "The type of queue:\n- `task`: Created automatically for each task\n- `custom`: Created explicitly in your code using `queue()`\n",
            "example": "task"
          },
          "version": {
            "type": "string",
            "enum": [
              "V1",
              "V2"
            ],
            "description": "Discriminates the shape:\n- `V1`: the queue carries its own `concurrencyLimit` (applied per key when runs pass a `concurrencyKey`, to the whole queue when they don't) and its `concurrency` override state\n- `V2`: the queue is only the line runs wait in; concurrency is declared with the task `concurrency` option and managed through the concurrency-limits endpoints. `concurrencyLimit` is always null and `concurrency` is absent.\n",
            "example": "V1"
          },
          "running": {
            "type": "integer",
            "description": "The number of runs currently executing",
            "example": 5
          },
          "queued": {
            "type": "integer",
            "description": "The number of runs currently queued",
            "example": 10
          },
          "paused": {
            "type": "boolean",
            "description": "Whether the queue is paused. When paused, no new runs will start.",
            "example": false
          },
          "concurrencyLimit": {
            "type": "integer",
            "nullable": true,
            "description": "The queue's own concurrency limit. Meaningful on V1 queues; always null on V2 queues.",
            "example": 10
          },
          "concurrency": {
            "type": "object",
            "description": "Detailed concurrency information. V1 queues only.",
            "properties": {
              "current": {
                "type": "integer",
                "nullable": true,
                "description": "The effective/current concurrency limit",
                "example": 10
              },
              "base": {
                "type": "integer",
                "nullable": true,
                "description": "The base concurrency limit defined in code",
                "example": 10
              },
              "override": {
                "type": "integer",
                "nullable": true,
                "description": "The override concurrency limit (if set)",
                "example": null
              },
              "overriddenAt": {
                "type": "string",
                "format": "date-time",
                "nullable": true,
                "description": "When the concurrency limit was overridden",
                "example": null
              },
              "overriddenBy": {
                "type": "string",
                "nullable": true,
                "description": "Who overrode the concurrency limit (null if via API)",
                "example": null
              }
            }
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/queues/concurrency-reset

---

# List Concurrency Limits

> List the environment's declared concurrency limits (anonymous inline limits
> appear under their derived `task/<task-id>` names), with each limit's bounds
> and its live running and queued counts. Results are ordered by the underlying
> row name, so named limits sort before `task/`-derived inline limits.

## OpenAPI

````json v3-openapi GET /api/v1/concurrency-limits
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/concurrency-limits": {
      "get": {
        "x-trigger-access": "read:queues",
        "operationId": "list_concurrency_limits_v1",
        "summary": "List concurrency limits",
        "description": "List the environment's declared concurrency limits (anonymous inline limits\nappear under their derived `task/<task-id>` names), with each limit's bounds\nand its live running and queued counts. Results are ordered by the underlying\nrow name, so named limits sort before `task/`-derived inline limits.\n",
        "parameters": [
          {
            "name": "page",
            "in": "query",
            "required": false,
            "schema": {
              "type": "integer",
              "minimum": 1,
              "default": 1
            }
          },
          {
            "name": "perPage",
            "in": "query",
            "required": false,
            "schema": {
              "type": "integer",
              "minimum": 1,
              "default": 25,
              "maximum": 100
            }
          }
        ],
        "responses": {
          "200": {
            "description": "Concurrency limits retrieved successfully",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": {
                      "type": "array",
                      "items": {
                        "$ref": "#/components/schemas/ConcurrencyLimitObject"
                      }
                    },
                    "pagination": {
                      "type": "object",
                      "properties": {
                        "currentPage": {
                          "type": "integer"
                        },
                        "totalPages": {
                          "type": "integer"
                        },
                        "count": {
                          "type": "integer"
                        }
                      }
                    }
                  }
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          }
        },
        "tags": [
          "concurrency-limits"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { concurrencyLimits } from \"@trigger.dev/sdk\";\n\nconst limits = await concurrencyLimits.list({ page: 1, perPage: 20 });"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "ConcurrencyLimitObject": {
        "type": "object",
        "required": [
          "id",
          "name",
          "perKey",
          "total",
          "running",
          "queued"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The limit's id, starting with `climit_`",
            "example": "climit_abcdef123456"
          },
          "name": {
            "type": "string",
            "description": "The limit's name, as declared with `concurrencyLimit()`",
            "example": "openai"
          },
          "perKey": {
            "type": "object",
            "description": "Caps each concurrencyKey pool; runs without a key share one pool",
            "properties": {
              "current": {
                "type": "integer",
                "nullable": true,
                "description": "Enforced right now (null = no per-key bound). Enforcement clamps it to the environment concurrency limit at admit time.",
                "example": null
              },
              "base": {
                "type": "integer",
                "nullable": true,
                "description": "The declared value an override reverts to on reset",
                "example": null
              },
              "override": {
                "type": "integer",
                "nullable": true,
                "description": "The overridden value, when an override is active",
                "example": null
              },
              "overriddenAt": {
                "type": "string",
                "format": "date-time",
                "nullable": true,
                "description": "When the override was applied",
                "example": null
              }
            }
          },
          "total": {
            "type": "object",
            "description": "Caps every run holding this limit, keys or not",
            "properties": {
              "current": {
                "type": "integer",
                "nullable": true,
                "description": "Enforced right now (null = no total bound). Enforcement clamps it to the environment concurrency limit at admit time.",
                "example": 25
              },
              "base": {
                "type": "integer",
                "nullable": true,
                "description": "The declared value an override reverts to on reset",
                "example": 25
              },
              "override": {
                "type": "integer",
                "nullable": true,
                "description": "The overridden value, when an override is active",
                "example": null
              },
              "overriddenAt": {
                "type": "string",
                "format": "date-time",
                "nullable": true,
                "description": "When the override was applied",
                "example": null
              }
            }
          },
          "running": {
            "type": "integer",
            "description": "Runs executing that hold this limit",
            "example": 14
          },
          "queued": {
            "type": "integer",
            "description": "Runs that are queued and must clear this limit to execute",
            "example": 100
          },
          "paused": {
            "type": "boolean",
            "description": "Whether the limit is paused. A paused limit admits no runs until resumed; its configured bounds are kept.",
            "example": false
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/concurrency-limits/list

---

# Retrieve Concurrency Limit

> Retrieve a concurrency limit by name, with its bounds and live running and queued counts. With the concurrencyKey query parameter, retrieve the limit's view for that one key instead (its per-key bound, any per-key override and when it expires, and the runs executing for the key).

## OpenAPI

````json v3-openapi GET /api/v1/concurrency-limits/{name}
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/concurrency-limits/{name}": {
      "get": {
        "x-trigger-access": "read:queues",
        "operationId": "retrieve_concurrency_limit_v1",
        "summary": "Retrieve concurrency limit",
        "description": "Retrieve a concurrency limit by name, with its bounds and live running and queued counts. With the concurrencyKey query parameter, retrieve the limit's view for that one key instead (its per-key bound, any per-key override and when it expires, and the runs executing for the key).",
        "parameters": [
          {
            "name": "name",
            "in": "path",
            "required": true,
            "schema": {
              "type": "string"
            },
            "description": "The limit's name, as declared with `concurrencyLimit()`"
          },
          {
            "name": "concurrencyKey",
            "in": "query",
            "required": false,
            "schema": {
              "type": "string"
            },
            "description": "Return the view for this concurrencyKey instead of the limit itself."
          }
        ],
        "responses": {
          "200": {
            "description": "Concurrency limit retrieved successfully",
            "content": {
              "application/json": {
                "schema": {
                  "oneOf": [
                    {
                      "$ref": "#/components/schemas/ConcurrencyLimitObject"
                    },
                    {
                      "$ref": "#/components/schemas/ConcurrencyLimitKeyObject"
                    }
                  ]
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          },
          "404": {
            "description": "Concurrency limit not found"
          }
        },
        "tags": [
          "concurrency-limits"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { concurrencyLimits } from \"@trigger.dev/sdk\";\n\nconst limit = await concurrencyLimits.retrieve(\"openai\");"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "ConcurrencyLimitObject": {
        "type": "object",
        "required": [
          "id",
          "name",
          "perKey",
          "total",
          "running",
          "queued"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The limit's id, starting with `climit_`",
            "example": "climit_abcdef123456"
          },
          "name": {
            "type": "string",
            "description": "The limit's name, as declared with `concurrencyLimit()`",
            "example": "openai"
          },
          "perKey": {
            "type": "object",
            "description": "Caps each concurrencyKey pool; runs without a key share one pool",
            "properties": {
              "current": {
                "type": "integer",
                "nullable": true,
                "description": "Enforced right now (null = no per-key bound). Enforcement clamps it to the environment concurrency limit at admit time.",
                "example": null
              },
              "base": {
                "type": "integer",
                "nullable": true,
                "description": "The declared value an override reverts to on reset",
                "example": null
              },
              "override": {
                "type": "integer",
                "nullable": true,
                "description": "The overridden value, when an override is active",
                "example": null
              },
              "overriddenAt": {
                "type": "string",
                "format": "date-time",
                "nullable": true,
                "description": "When the override was applied",
                "example": null
              }
            }
          },
          "total": {
            "type": "object",
            "description": "Caps every run holding this limit, keys or not",
            "properties": {
              "current": {
                "type": "integer",
                "nullable": true,
                "description": "Enforced right now (null = no total bound). Enforcement clamps it to the environment concurrency limit at admit time.",
                "example": 25
              },
              "base": {
                "type": "integer",
                "nullable": true,
                "description": "The declared value an override reverts to on reset",
                "example": 25
              },
              "override": {
                "type": "integer",
                "nullable": true,
                "description": "The overridden value, when an override is active",
                "example": null
              },
              "overriddenAt": {
                "type": "string",
                "format": "date-time",
                "nullable": true,
                "description": "When the override was applied",
                "example": null
              }
            }
          },
          "running": {
            "type": "integer",
            "description": "Runs executing that hold this limit",
            "example": 14
          },
          "queued": {
            "type": "integer",
            "description": "Runs that are queued and must clear this limit to execute",
            "example": 100
          },
          "paused": {
            "type": "boolean",
            "description": "Whether the limit is paused. A paused limit admits no runs until resumed; its configured bounds are kept.",
            "example": false
          }
        }
      },
      "ConcurrencyLimitKeyObject": {
        "type": "object",
        "description": "A limit's view for one concurrencyKey, returned when a request names a concurrencyKey.",
        "required": [
          "name",
          "concurrencyKey",
          "perKey",
          "running",
          "paused"
        ],
        "properties": {
          "name": {
            "type": "string",
            "description": "The limit's name, as declared with `concurrencyLimit()`",
            "example": "subagents"
          },
          "concurrencyKey": {
            "type": "string",
            "description": "The concurrencyKey this view is for",
            "example": "session_abc123"
          },
          "perKey": {
            "type": "object",
            "description": "The per-key bound for this key",
            "properties": {
              "current": {
                "type": "integer",
                "nullable": true,
                "description": "Enforced right now for this key (the override when one is in force, else the limit's perKey), clamped to the environment concurrency limit",
                "example": 3
              },
              "base": {
                "type": "integer",
                "nullable": true,
                "description": "The limit's own perKey as enforced",
                "example": 1
              },
              "override": {
                "type": "integer",
                "nullable": true,
                "description": "The key's temporary override, when one is in force",
                "example": 3
              },
              "expiresAt": {
                "type": "string",
                "format": "date-time",
                "nullable": true,
                "description": "When the key's override lapses; null when there is none",
                "example": "2026-10-16T12:00:00.000Z"
              }
            }
          },
          "running": {
            "type": "integer",
            "description": "Runs executing for this key that hold this limit",
            "example": 2
          },
          "paused": {
            "type": "boolean",
            "description": "Whether the limit is paused. A paused limit admits no runs, override or not.",
            "example": false
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/concurrency-limits/retrieve

---

# Pause or Resume Concurrency Limit

> Pause a concurrency limit to prevent runs holding it from starting, or resume a
> paused limit. Runs that are currently executing will continue to completion, and
> the limit's configured bounds are kept.

## OpenAPI

````json v3-openapi POST /api/v1/concurrency-limits/{name}/pause
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/concurrency-limits/{name}/pause": {
      "post": {
        "x-trigger-access": "write:queues",
        "operationId": "pause_concurrency_limit_v1",
        "summary": "Pause or resume a concurrency limit",
        "description": "Pause a concurrency limit to prevent runs holding it from starting, or resume a\npaused limit. Runs that are currently executing will continue to completion, and\nthe limit's configured bounds are kept.\n",
        "parameters": [
          {
            "name": "name",
            "in": "path",
            "required": true,
            "schema": {
              "type": "string"
            },
            "description": "The limit's name"
          }
        ],
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "required": [
                  "action"
                ],
                "properties": {
                  "action": {
                    "type": "string",
                    "enum": [
                      "pause",
                      "resume"
                    ],
                    "description": "Whether to pause or resume the limit"
                  }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Concurrency limit paused or resumed successfully",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ConcurrencyLimitObject"
                }
              }
            }
          },
          "400": {
            "description": "Invalid request parameters"
          },
          "401": {
            "description": "Unauthorized request"
          },
          "404": {
            "description": "Concurrency limit not found"
          },
          "409": {
            "description": "The limit changed concurrently; retry the request"
          }
        },
        "tags": [
          "concurrency-limits"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { concurrencyLimits } from \"@trigger.dev/sdk\";\n\n// Pause the limit\nawait concurrencyLimits.pause(\"openai\");\n\n// Resume the limit\nawait concurrencyLimits.resume(\"openai\");"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "ConcurrencyLimitObject": {
        "type": "object",
        "required": [
          "id",
          "name",
          "perKey",
          "total",
          "running",
          "queued"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The limit's id, starting with `climit_`",
            "example": "climit_abcdef123456"
          },
          "name": {
            "type": "string",
            "description": "The limit's name, as declared with `concurrencyLimit()`",
            "example": "openai"
          },
          "perKey": {
            "type": "object",
            "description": "Caps each concurrencyKey pool; runs without a key share one pool",
            "properties": {
              "current": {
                "type": "integer",
                "nullable": true,
                "description": "Enforced right now (null = no per-key bound). Enforcement clamps it to the environment concurrency limit at admit time.",
                "example": null
              },
              "base": {
                "type": "integer",
                "nullable": true,
                "description": "The declared value an override reverts to on reset",
                "example": null
              },
              "override": {
                "type": "integer",
                "nullable": true,
                "description": "The overridden value, when an override is active",
                "example": null
              },
              "overriddenAt": {
                "type": "string",
                "format": "date-time",
                "nullable": true,
                "description": "When the override was applied",
                "example": null
              }
            }
          },
          "total": {
            "type": "object",
            "description": "Caps every run holding this limit, keys or not",
            "properties": {
              "current": {
                "type": "integer",
                "nullable": true,
                "description": "Enforced right now (null = no total bound). Enforcement clamps it to the environment concurrency limit at admit time.",
                "example": 25
              },
              "base": {
                "type": "integer",
                "nullable": true,
                "description": "The declared value an override reverts to on reset",
                "example": 25
              },
              "override": {
                "type": "integer",
                "nullable": true,
                "description": "The overridden value, when an override is active",
                "example": null
              },
              "overriddenAt": {
                "type": "string",
                "format": "date-time",
                "nullable": true,
                "description": "When the override was applied",
                "example": null
              }
            }
          },
          "running": {
            "type": "integer",
            "description": "Runs executing that hold this limit",
            "example": 14
          },
          "queued": {
            "type": "integer",
            "description": "Runs that are queued and must clear this limit to execute",
            "example": 100
          },
          "paused": {
            "type": "boolean",
            "description": "Whether the limit is paused. A paused limit admits no runs until resumed; its configured bounds are kept.",
            "example": false
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/concurrency-limits/pause

---

# Override Concurrency Limit

> Override a concurrency limit's bounds. Only the given fields change; the declared
> values are kept and restored by reset. To stop runs holding a limit, prefer the
> pause endpoint (it keeps the configured bounds); overriding `total` to `0` also
> blocks every run holding the limit.

## OpenAPI

````json v3-openapi POST /api/v1/concurrency-limits/{name}/override
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/concurrency-limits/{name}/override": {
      "post": {
        "x-trigger-access": "write:queues",
        "operationId": "override_concurrency_limit_v1",
        "summary": "Override concurrency limit",
        "description": "Override a concurrency limit's bounds. Only the given fields change; the declared\nvalues are kept and restored by reset. To stop runs holding a limit, prefer the\npause endpoint (it keeps the configured bounds); overriding `total` to `0` also\nblocks every run holding the limit.\n",
        "parameters": [
          {
            "name": "name",
            "in": "path",
            "required": true,
            "schema": {
              "type": "string"
            },
            "description": "The limit's name"
          }
        ],
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "oneOf": [
                  {
                    "type": "object",
                    "title": "Limit bounds",
                    "description": "Override the limit itself. At least one of `perKey` or `total` must be provided.",
                    "minProperties": 1,
                    "additionalProperties": false,
                    "properties": {
                      "perKey": {
                        "type": "integer",
                        "minimum": 0,
                        "maximum": 100000,
                        "description": "Caps each concurrencyKey pool; runs without a key share one pool. May not exceed the environment concurrency limit."
                      },
                      "total": {
                        "type": "integer",
                        "minimum": 0,
                        "maximum": 100000,
                        "description": "Caps every run holding this limit, keys or not. May not exceed the environment concurrency limit."
                      }
                    }
                  },
                  {
                    "type": "object",
                    "title": "Per-key cap",
                    "description": "Override the limit's `perKey` for one concurrencyKey only. The override is temporary (see `ttl`), changes no other bound, and applies to every task holding the limit. `total` cannot be given here.",
                    "required": [
                      "concurrencyKey",
                      "perKey"
                    ],
                    "additionalProperties": false,
                    "properties": {
                      "concurrencyKey": {
                        "type": "string",
                        "description": "The concurrencyKey whose cap is overridden."
                      },
                      "perKey": {
                        "type": "integer",
                        "minimum": 0,
                        "maximum": 100000,
                        "description": "The cap for this key; `0` blocks it. May not exceed the environment concurrency limit."
                      },
                      "ttl": {
                        "oneOf": [
                          {
                            "type": "string"
                          },
                          {
                            "type": "integer"
                          }
                        ],
                        "description": "How long the override lasts, as a duration such as \"7d\" or a number of seconds. Default 7 days, maximum 30 days."
                      }
                    }
                  }
                ]
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Concurrency limit overridden successfully",
            "content": {
              "application/json": {
                "schema": {
                  "oneOf": [
                    {
                      "$ref": "#/components/schemas/ConcurrencyLimitObject"
                    },
                    {
                      "$ref": "#/components/schemas/ConcurrencyLimitKeyObject"
                    }
                  ]
                }
              }
            }
          },
          "400": {
            "description": "Invalid request parameters, or a bound exceeds the environment concurrency limit"
          },
          "401": {
            "description": "Unauthorized request"
          },
          "404": {
            "description": "Concurrency limit not found"
          },
          "409": {
            "description": "The limit changed concurrently; retry the request"
          }
        },
        "tags": [
          "concurrency-limits"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { concurrencyLimits } from \"@trigger.dev/sdk\";\n\n// Raise the shared cap\nawait concurrencyLimits.override(\"openai\", { total: 50 });"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "ConcurrencyLimitObject": {
        "type": "object",
        "required": [
          "id",
          "name",
          "perKey",
          "total",
          "running",
          "queued"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The limit's id, starting with `climit_`",
            "example": "climit_abcdef123456"
          },
          "name": {
            "type": "string",
            "description": "The limit's name, as declared with `concurrencyLimit()`",
            "example": "openai"
          },
          "perKey": {
            "type": "object",
            "description": "Caps each concurrencyKey pool; runs without a key share one pool",
            "properties": {
              "current": {
                "type": "integer",
                "nullable": true,
                "description": "Enforced right now (null = no per-key bound). Enforcement clamps it to the environment concurrency limit at admit time.",
                "example": null
              },
              "base": {
                "type": "integer",
                "nullable": true,
                "description": "The declared value an override reverts to on reset",
                "example": null
              },
              "override": {
                "type": "integer",
                "nullable": true,
                "description": "The overridden value, when an override is active",
                "example": null
              },
              "overriddenAt": {
                "type": "string",
                "format": "date-time",
                "nullable": true,
                "description": "When the override was applied",
                "example": null
              }
            }
          },
          "total": {
            "type": "object",
            "description": "Caps every run holding this limit, keys or not",
            "properties": {
              "current": {
                "type": "integer",
                "nullable": true,
                "description": "Enforced right now (null = no total bound). Enforcement clamps it to the environment concurrency limit at admit time.",
                "example": 25
              },
              "base": {
                "type": "integer",
                "nullable": true,
                "description": "The declared value an override reverts to on reset",
                "example": 25
              },
              "override": {
                "type": "integer",
                "nullable": true,
                "description": "The overridden value, when an override is active",
                "example": null
              },
              "overriddenAt": {
                "type": "string",
                "format": "date-time",
                "nullable": true,
                "description": "When the override was applied",
                "example": null
              }
            }
          },
          "running": {
            "type": "integer",
            "description": "Runs executing that hold this limit",
            "example": 14
          },
          "queued": {
            "type": "integer",
            "description": "Runs that are queued and must clear this limit to execute",
            "example": 100
          },
          "paused": {
            "type": "boolean",
            "description": "Whether the limit is paused. A paused limit admits no runs until resumed; its configured bounds are kept.",
            "example": false
          }
        }
      },
      "ConcurrencyLimitKeyObject": {
        "type": "object",
        "description": "A limit's view for one concurrencyKey, returned when a request names a concurrencyKey.",
        "required": [
          "name",
          "concurrencyKey",
          "perKey",
          "running",
          "paused"
        ],
        "properties": {
          "name": {
            "type": "string",
            "description": "The limit's name, as declared with `concurrencyLimit()`",
            "example": "subagents"
          },
          "concurrencyKey": {
            "type": "string",
            "description": "The concurrencyKey this view is for",
            "example": "session_abc123"
          },
          "perKey": {
            "type": "object",
            "description": "The per-key bound for this key",
            "properties": {
              "current": {
                "type": "integer",
                "nullable": true,
                "description": "Enforced right now for this key (the override when one is in force, else the limit's perKey), clamped to the environment concurrency limit",
                "example": 3
              },
              "base": {
                "type": "integer",
                "nullable": true,
                "description": "The limit's own perKey as enforced",
                "example": 1
              },
              "override": {
                "type": "integer",
                "nullable": true,
                "description": "The key's temporary override, when one is in force",
                "example": 3
              },
              "expiresAt": {
                "type": "string",
                "format": "date-time",
                "nullable": true,
                "description": "When the key's override lapses; null when there is none",
                "example": "2026-10-16T12:00:00.000Z"
              }
            }
          },
          "running": {
            "type": "integer",
            "description": "Runs executing for this key that hold this limit",
            "example": 2
          },
          "paused": {
            "type": "boolean",
            "description": "Whether the limit is paused. A paused limit admits no runs, override or not.",
            "example": false
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/concurrency-limits/override

---

# Reset Concurrency Limit

> Reset a concurrency limit back to the values declared in your code, clearing any override. With a concurrencyKey in the body, clear that key's per-key override instead and leave the limit itself alone.

## OpenAPI

````json v3-openapi POST /api/v1/concurrency-limits/{name}/reset
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/concurrency-limits/{name}/reset": {
      "post": {
        "x-trigger-access": "write:queues",
        "operationId": "reset_concurrency_limit_v1",
        "summary": "Reset concurrency limit",
        "description": "Reset a concurrency limit back to the values declared in your code, clearing any override. With a concurrencyKey in the body, clear that key's per-key override instead and leave the limit itself alone.",
        "parameters": [
          {
            "name": "name",
            "in": "path",
            "required": true,
            "schema": {
              "type": "string"
            },
            "description": "The limit's name"
          }
        ],
        "requestBody": {
          "required": false,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "properties": {
                  "concurrencyKey": {
                    "type": "string",
                    "description": "Clear the per-key override for this concurrencyKey only."
                  }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Concurrency limit reset successfully",
            "content": {
              "application/json": {
                "schema": {
                  "oneOf": [
                    {
                      "$ref": "#/components/schemas/ConcurrencyLimitObject"
                    },
                    {
                      "$ref": "#/components/schemas/ConcurrencyLimitKeyObject"
                    }
                  ]
                }
              }
            }
          },
          "400": {
            "description": "The limit has no override to reset"
          },
          "401": {
            "description": "Unauthorized request"
          },
          "404": {
            "description": "Concurrency limit not found"
          },
          "409": {
            "description": "The limit changed concurrently; retry the request"
          }
        },
        "tags": [
          "concurrency-limits"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { concurrencyLimits } from \"@trigger.dev/sdk\";\n\nawait concurrencyLimits.reset(\"openai\");"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "ConcurrencyLimitObject": {
        "type": "object",
        "required": [
          "id",
          "name",
          "perKey",
          "total",
          "running",
          "queued"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The limit's id, starting with `climit_`",
            "example": "climit_abcdef123456"
          },
          "name": {
            "type": "string",
            "description": "The limit's name, as declared with `concurrencyLimit()`",
            "example": "openai"
          },
          "perKey": {
            "type": "object",
            "description": "Caps each concurrencyKey pool; runs without a key share one pool",
            "properties": {
              "current": {
                "type": "integer",
                "nullable": true,
                "description": "Enforced right now (null = no per-key bound). Enforcement clamps it to the environment concurrency limit at admit time.",
                "example": null
              },
              "base": {
                "type": "integer",
                "nullable": true,
                "description": "The declared value an override reverts to on reset",
                "example": null
              },
              "override": {
                "type": "integer",
                "nullable": true,
                "description": "The overridden value, when an override is active",
                "example": null
              },
              "overriddenAt": {
                "type": "string",
                "format": "date-time",
                "nullable": true,
                "description": "When the override was applied",
                "example": null
              }
            }
          },
          "total": {
            "type": "object",
            "description": "Caps every run holding this limit, keys or not",
            "properties": {
              "current": {
                "type": "integer",
                "nullable": true,
                "description": "Enforced right now (null = no total bound). Enforcement clamps it to the environment concurrency limit at admit time.",
                "example": 25
              },
              "base": {
                "type": "integer",
                "nullable": true,
                "description": "The declared value an override reverts to on reset",
                "example": 25
              },
              "override": {
                "type": "integer",
                "nullable": true,
                "description": "The overridden value, when an override is active",
                "example": null
              },
              "overriddenAt": {
                "type": "string",
                "format": "date-time",
                "nullable": true,
                "description": "When the override was applied",
                "example": null
              }
            }
          },
          "running": {
            "type": "integer",
            "description": "Runs executing that hold this limit",
            "example": 14
          },
          "queued": {
            "type": "integer",
            "description": "Runs that are queued and must clear this limit to execute",
            "example": 100
          },
          "paused": {
            "type": "boolean",
            "description": "Whether the limit is paused. A paused limit admits no runs until resumed; its configured bounds are kept.",
            "example": false
          }
        }
      },
      "ConcurrencyLimitKeyObject": {
        "type": "object",
        "description": "A limit's view for one concurrencyKey, returned when a request names a concurrencyKey.",
        "required": [
          "name",
          "concurrencyKey",
          "perKey",
          "running",
          "paused"
        ],
        "properties": {
          "name": {
            "type": "string",
            "description": "The limit's name, as declared with `concurrencyLimit()`",
            "example": "subagents"
          },
          "concurrencyKey": {
            "type": "string",
            "description": "The concurrencyKey this view is for",
            "example": "session_abc123"
          },
          "perKey": {
            "type": "object",
            "description": "The per-key bound for this key",
            "properties": {
              "current": {
                "type": "integer",
                "nullable": true,
                "description": "Enforced right now for this key (the override when one is in force, else the limit's perKey), clamped to the environment concurrency limit",
                "example": 3
              },
              "base": {
                "type": "integer",
                "nullable": true,
                "description": "The limit's own perKey as enforced",
                "example": 1
              },
              "override": {
                "type": "integer",
                "nullable": true,
                "description": "The key's temporary override, when one is in force",
                "example": 3
              },
              "expiresAt": {
                "type": "string",
                "format": "date-time",
                "nullable": true,
                "description": "When the key's override lapses; null when there is none",
                "example": "2026-10-16T12:00:00.000Z"
              }
            }
          },
          "running": {
            "type": "integer",
            "description": "Runs executing for this key that hold this limit",
            "example": 2
          },
          "paused": {
            "type": "boolean",
            "description": "Whether the limit is paused. A paused limit admits no runs, override or not.",
            "example": false
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/concurrency-limits/reset

---

# List Schedules

> List all schedules. You can also paginate the results.

## OpenAPI

````json v3-openapi GET /api/v1/schedules
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/schedules": {
      "get": {
        "x-trigger-access": "read:schedules",
        "operationId": "list_schedules_v1",
        "summary": "List all schedules",
        "description": "List all schedules. You can also paginate the results.",
        "parameters": [
          {
            "in": "query",
            "name": "page",
            "schema": {
              "type": "integer"
            },
            "required": false,
            "description": "Page number of the schedule listing"
          },
          {
            "in": "query",
            "name": "perPage",
            "schema": {
              "type": "integer"
            },
            "required": false,
            "description": "Number of schedules per page"
          }
        ],
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ListSchedulesResult"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          }
        },
        "tags": [
          "schedules"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { schedules } from \"@trigger.dev/sdk\";\n\nconst allSchedules = await schedules.list();"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "ListSchedulesResult": {
        "type": "object",
        "properties": {
          "data": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/ScheduleObject"
            }
          },
          "pagination": {
            "type": "object",
            "properties": {
              "currentPage": {
                "type": "integer"
              },
              "totalPages": {
                "type": "integer"
              },
              "count": {
                "type": "integer"
              }
            }
          }
        }
      },
      "ScheduleObject": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "example": "sched_1234",
            "description": "The unique ID of the schedule, prefixed with 'sched_'"
          },
          "task": {
            "type": "string",
            "example": "my-scheduled-task",
            "description": "The id of the scheduled task that will be triggered by this schedule"
          },
          "type": {
            "type": "string",
            "example": "IMPERATIVE",
            "description": "The type of schedule, `DECLARATIVE` or `IMPERATIVE`. Declarative schedules are declared in your code by setting the `cron` property on a `schedules.task`. Imperative schedules are created in the dashboard or by using the imperative SDK functions like `schedules.create()`."
          },
          "active": {
            "type": "boolean",
            "example": true,
            "description": "Whether the schedule is active or not"
          },
          "deduplicationKey": {
            "type": "string",
            "example": "dedup_key_1234",
            "description": "The deduplication key used to prevent creating duplicate schedules"
          },
          "externalId": {
            "type": "string",
            "example": "user_1234",
            "description": "The external ID of the schedule. Can be anything that is useful to you (e.g., user ID, org ID, etc.)"
          },
          "generator": {
            "type": "object",
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "CRON"
                ]
              },
              "expression": {
                "type": "string",
                "description": "The cron expression used to generate the schedule",
                "example": "0 0 * * *"
              },
              "description": {
                "type": "string",
                "description": "The description of the generator in plain english",
                "example": "Every day at midnight"
              }
            }
          },
          "timezone": {
            "type": "string",
            "example": "America/New_York",
            "description": "Defaults to UTC. In IANA format, if set then it will trigger at the CRON frequency in that timezone and respect daylight savings time."
          },
          "nextRun": {
            "type": "string",
            "format": "date-time",
            "description": "The next time the schedule will run",
            "example": "2024-04-01T00:00:00Z"
          },
          "environments": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/ScheduleEnvironment"
            }
          }
        }
      },
      "ScheduleEnvironment": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string"
          },
          "type": {
            "type": "string"
          },
          "userName": {
            "type": "string"
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/schedules/list

---

# Create Schedule

> Create a new `IMPERATIVE` schedule based on the specified options.

## OpenAPI

````json v3-openapi POST /api/v1/schedules
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/schedules": {
      "post": {
        "x-trigger-access": "write:schedules",
        "operationId": "create_schedule_v1",
        "summary": "Create a schedule",
        "description": "Create a new `IMPERATIVE` schedule based on the specified options.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/CreateScheduleOptions"
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Schedule created successfully",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ScheduleObject"
                }
              }
            }
          },
          "400": {
            "description": "Invalid request parameters"
          },
          "401": {
            "description": "Unauthorized"
          },
          "422": {
            "description": "Unprocessable Entity"
          }
        },
        "tags": [
          "schedules"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { schedules } from \"@trigger.dev/sdk\";\n\nconst schedule = await schedules.create({\n  task: 'my-task',\n  cron: '0 0 * * *',\n  deduplicationKey: 'my-schedule',\n  timezone: 'America/New_York'\n});"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "CreateScheduleOptions": {
        "type": "object",
        "properties": {
          "task": {
            "type": "string"
          },
          "cron": {
            "type": "string"
          },
          "deduplicationKey": {
            "type": "string"
          },
          "externalId": {
            "type": "string"
          },
          "timezone": {
            "type": "string",
            "example": "America/New_York",
            "description": "Defaults to \"UTC\". In IANA format (\"America/New_York\"). If set then it will trigger at the CRON frequency in that timezone and respect daylight savings time."
          }
        },
        "required": [
          "task",
          "cron",
          "deduplicationKey"
        ]
      },
      "ScheduleObject": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "example": "sched_1234",
            "description": "The unique ID of the schedule, prefixed with 'sched_'"
          },
          "task": {
            "type": "string",
            "example": "my-scheduled-task",
            "description": "The id of the scheduled task that will be triggered by this schedule"
          },
          "type": {
            "type": "string",
            "example": "IMPERATIVE",
            "description": "The type of schedule, `DECLARATIVE` or `IMPERATIVE`. Declarative schedules are declared in your code by setting the `cron` property on a `schedules.task`. Imperative schedules are created in the dashboard or by using the imperative SDK functions like `schedules.create()`."
          },
          "active": {
            "type": "boolean",
            "example": true,
            "description": "Whether the schedule is active or not"
          },
          "deduplicationKey": {
            "type": "string",
            "example": "dedup_key_1234",
            "description": "The deduplication key used to prevent creating duplicate schedules"
          },
          "externalId": {
            "type": "string",
            "example": "user_1234",
            "description": "The external ID of the schedule. Can be anything that is useful to you (e.g., user ID, org ID, etc.)"
          },
          "generator": {
            "type": "object",
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "CRON"
                ]
              },
              "expression": {
                "type": "string",
                "description": "The cron expression used to generate the schedule",
                "example": "0 0 * * *"
              },
              "description": {
                "type": "string",
                "description": "The description of the generator in plain english",
                "example": "Every day at midnight"
              }
            }
          },
          "timezone": {
            "type": "string",
            "example": "America/New_York",
            "description": "Defaults to UTC. In IANA format, if set then it will trigger at the CRON frequency in that timezone and respect daylight savings time."
          },
          "nextRun": {
            "type": "string",
            "format": "date-time",
            "description": "The next time the schedule will run",
            "example": "2024-04-01T00:00:00Z"
          },
          "environments": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/ScheduleEnvironment"
            }
          }
        }
      },
      "ScheduleEnvironment": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string"
          },
          "type": {
            "type": "string"
          },
          "userName": {
            "type": "string"
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/schedules/create

---

# Retrieve Schedule

> Get a schedule by its ID.

## OpenAPI

````json v3-openapi GET /api/v1/schedules/{schedule_id}
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/schedules/{schedule_id}": {
      "get": {
        "x-trigger-access": "read:schedules",
        "operationId": "get_schedule_v1",
        "summary": "Retrieve Schedule",
        "description": "Get a schedule by its ID.",
        "parameters": [
          {
            "in": "path",
            "name": "schedule_id",
            "required": true,
            "schema": {
              "type": "string"
            },
            "description": "The ID of the schedule.",
            "example": "sched_1234"
          }
        ],
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ScheduleObject"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          },
          "404": {
            "description": "Resource not found"
          }
        },
        "tags": [
          "schedules"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { schedules } from \"@trigger.dev/sdk\";\n\nconst schedule = await schedules.retrieve(scheduleId);"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "ScheduleObject": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "example": "sched_1234",
            "description": "The unique ID of the schedule, prefixed with 'sched_'"
          },
          "task": {
            "type": "string",
            "example": "my-scheduled-task",
            "description": "The id of the scheduled task that will be triggered by this schedule"
          },
          "type": {
            "type": "string",
            "example": "IMPERATIVE",
            "description": "The type of schedule, `DECLARATIVE` or `IMPERATIVE`. Declarative schedules are declared in your code by setting the `cron` property on a `schedules.task`. Imperative schedules are created in the dashboard or by using the imperative SDK functions like `schedules.create()`."
          },
          "active": {
            "type": "boolean",
            "example": true,
            "description": "Whether the schedule is active or not"
          },
          "deduplicationKey": {
            "type": "string",
            "example": "dedup_key_1234",
            "description": "The deduplication key used to prevent creating duplicate schedules"
          },
          "externalId": {
            "type": "string",
            "example": "user_1234",
            "description": "The external ID of the schedule. Can be anything that is useful to you (e.g., user ID, org ID, etc.)"
          },
          "generator": {
            "type": "object",
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "CRON"
                ]
              },
              "expression": {
                "type": "string",
                "description": "The cron expression used to generate the schedule",
                "example": "0 0 * * *"
              },
              "description": {
                "type": "string",
                "description": "The description of the generator in plain english",
                "example": "Every day at midnight"
              }
            }
          },
          "timezone": {
            "type": "string",
            "example": "America/New_York",
            "description": "Defaults to UTC. In IANA format, if set then it will trigger at the CRON frequency in that timezone and respect daylight savings time."
          },
          "nextRun": {
            "type": "string",
            "format": "date-time",
            "description": "The next time the schedule will run",
            "example": "2024-04-01T00:00:00Z"
          },
          "environments": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/ScheduleEnvironment"
            }
          }
        }
      },
      "ScheduleEnvironment": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string"
          },
          "type": {
            "type": "string"
          },
          "userName": {
            "type": "string"
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/schedules/retrieve

---

# Update Schedule

> Update a schedule by its ID. This will only work on `IMPERATIVE` schedules that were created in the dashboard or using the imperative SDK functions like `schedules.create()`.

## OpenAPI

````json v3-openapi PUT /api/v1/schedules/{schedule_id}
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/schedules/{schedule_id}": {
      "put": {
        "x-trigger-access": "write:schedules",
        "operationId": "update_schedule_v1",
        "summary": "Update Schedule",
        "description": "Update a schedule by its ID. This will only work on `IMPERATIVE` schedules that were created in the dashboard or using the imperative SDK functions like `schedules.create()`.",
        "parameters": [
          {
            "in": "path",
            "name": "schedule_id",
            "required": true,
            "schema": {
              "type": "string"
            },
            "description": "The ID of the schedule."
          }
        ],
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/UpdateScheduleOptions"
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Schedule updated successfully",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ScheduleObject"
                }
              }
            }
          },
          "400": {
            "description": "Invalid request parameters"
          },
          "401": {
            "description": "Unauthorized"
          },
          "404": {
            "description": "Resource not found"
          },
          "422": {
            "description": "Unprocessable Entity"
          }
        },
        "tags": [
          "schedules"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { schedules } from \"@trigger.dev/sdk\";\n\nconst updatedSchedule = await schedules.update(scheduleId, {\n  task: 'my-updated-task',\n  cron: '0 0 * * *'\n});"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "UpdateScheduleOptions": {
        "type": "object",
        "properties": {
          "task": {
            "type": "string"
          },
          "cron": {
            "type": "string"
          },
          "externalId": {
            "type": "string"
          },
          "timezone": {
            "type": "string",
            "example": "America/New_York",
            "description": "Defaults to \"UTC\". In IANA format (\"America/New_York\"). If set then it will trigger at the CRON frequency in that timezone and respect daylight savings time."
          }
        },
        "required": [
          "task",
          "cron"
        ]
      },
      "ScheduleObject": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "example": "sched_1234",
            "description": "The unique ID of the schedule, prefixed with 'sched_'"
          },
          "task": {
            "type": "string",
            "example": "my-scheduled-task",
            "description": "The id of the scheduled task that will be triggered by this schedule"
          },
          "type": {
            "type": "string",
            "example": "IMPERATIVE",
            "description": "The type of schedule, `DECLARATIVE` or `IMPERATIVE`. Declarative schedules are declared in your code by setting the `cron` property on a `schedules.task`. Imperative schedules are created in the dashboard or by using the imperative SDK functions like `schedules.create()`."
          },
          "active": {
            "type": "boolean",
            "example": true,
            "description": "Whether the schedule is active or not"
          },
          "deduplicationKey": {
            "type": "string",
            "example": "dedup_key_1234",
            "description": "The deduplication key used to prevent creating duplicate schedules"
          },
          "externalId": {
            "type": "string",
            "example": "user_1234",
            "description": "The external ID of the schedule. Can be anything that is useful to you (e.g., user ID, org ID, etc.)"
          },
          "generator": {
            "type": "object",
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "CRON"
                ]
              },
              "expression": {
                "type": "string",
                "description": "The cron expression used to generate the schedule",
                "example": "0 0 * * *"
              },
              "description": {
                "type": "string",
                "description": "The description of the generator in plain english",
                "example": "Every day at midnight"
              }
            }
          },
          "timezone": {
            "type": "string",
            "example": "America/New_York",
            "description": "Defaults to UTC. In IANA format, if set then it will trigger at the CRON frequency in that timezone and respect daylight savings time."
          },
          "nextRun": {
            "type": "string",
            "format": "date-time",
            "description": "The next time the schedule will run",
            "example": "2024-04-01T00:00:00Z"
          },
          "environments": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/ScheduleEnvironment"
            }
          }
        }
      },
      "ScheduleEnvironment": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string"
          },
          "type": {
            "type": "string"
          },
          "userName": {
            "type": "string"
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/schedules/update

---

# Delete Schedule

> Delete a schedule by its ID. This will only work on `IMPERATIVE` schedules that were created in the dashboard or using the imperative SDK functions like `schedules.create()`.

## OpenAPI

````json v3-openapi DELETE /api/v1/schedules/{schedule_id}
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/schedules/{schedule_id}": {
      "delete": {
        "x-trigger-access": "write:schedules",
        "operationId": "delete_schedule_v1",
        "summary": "Delete Schedule",
        "description": "Delete a schedule by its ID. This will only work on `IMPERATIVE` schedules that were created in the dashboard or using the imperative SDK functions like `schedules.create()`.",
        "parameters": [
          {
            "in": "path",
            "name": "schedule_id",
            "required": true,
            "schema": {
              "type": "string"
            },
            "description": "The ID of the schedule."
          }
        ],
        "responses": {
          "200": {
            "description": "Schedule deleted successfully"
          },
          "401": {
            "description": "Unauthorized request"
          },
          "404": {
            "description": "Resource not found"
          }
        },
        "tags": [
          "schedules"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { schedules } from \"@trigger.dev/sdk\";\n\nawait schedules.del(scheduleId);"
          }
        ]
      }
    }
  },
  "components": {
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/schedules/delete

---

# Deactivate Schedule

> Deactivate a schedule by its ID. This will only work on `IMPERATIVE` schedules that were created in the dashboard or using the imperative SDK functions like `schedules.create()`.

## OpenAPI

````json v3-openapi POST /api/v1/schedules/{schedule_id}/deactivate
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/schedules/{schedule_id}/deactivate": {
      "post": {
        "x-trigger-access": "write:schedules",
        "operationId": "deactivate_schedule_v1",
        "summary": "Deactivate Schedule.",
        "description": "Deactivate a schedule by its ID. This will only work on `IMPERATIVE` schedules that were created in the dashboard or using the imperative SDK functions like `schedules.create()`.",
        "parameters": [
          {
            "in": "path",
            "name": "schedule_id",
            "required": true,
            "schema": {
              "type": "string"
            },
            "description": "The ID of the schedule."
          }
        ],
        "responses": {
          "200": {
            "description": "Schedule updated successfully",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ScheduleObject"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          },
          "404": {
            "description": "Resource not found"
          }
        },
        "tags": [
          "schedules"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { schedules } from \"@trigger.dev/sdk\";\n\nconst schedule = await schedules.deactivate(scheduleId);"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "ScheduleObject": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "example": "sched_1234",
            "description": "The unique ID of the schedule, prefixed with 'sched_'"
          },
          "task": {
            "type": "string",
            "example": "my-scheduled-task",
            "description": "The id of the scheduled task that will be triggered by this schedule"
          },
          "type": {
            "type": "string",
            "example": "IMPERATIVE",
            "description": "The type of schedule, `DECLARATIVE` or `IMPERATIVE`. Declarative schedules are declared in your code by setting the `cron` property on a `schedules.task`. Imperative schedules are created in the dashboard or by using the imperative SDK functions like `schedules.create()`."
          },
          "active": {
            "type": "boolean",
            "example": true,
            "description": "Whether the schedule is active or not"
          },
          "deduplicationKey": {
            "type": "string",
            "example": "dedup_key_1234",
            "description": "The deduplication key used to prevent creating duplicate schedules"
          },
          "externalId": {
            "type": "string",
            "example": "user_1234",
            "description": "The external ID of the schedule. Can be anything that is useful to you (e.g., user ID, org ID, etc.)"
          },
          "generator": {
            "type": "object",
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "CRON"
                ]
              },
              "expression": {
                "type": "string",
                "description": "The cron expression used to generate the schedule",
                "example": "0 0 * * *"
              },
              "description": {
                "type": "string",
                "description": "The description of the generator in plain english",
                "example": "Every day at midnight"
              }
            }
          },
          "timezone": {
            "type": "string",
            "example": "America/New_York",
            "description": "Defaults to UTC. In IANA format, if set then it will trigger at the CRON frequency in that timezone and respect daylight savings time."
          },
          "nextRun": {
            "type": "string",
            "format": "date-time",
            "description": "The next time the schedule will run",
            "example": "2024-04-01T00:00:00Z"
          },
          "environments": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/ScheduleEnvironment"
            }
          }
        }
      },
      "ScheduleEnvironment": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string"
          },
          "type": {
            "type": "string"
          },
          "userName": {
            "type": "string"
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/schedules/deactivate

---

# Activate Schedule

> Activate a schedule by its ID. This will only work on `IMPERATIVE` schedules that were created in the dashboard or using the imperative SDK functions like `schedules.create()`.

## OpenAPI

````json v3-openapi POST /api/v1/schedules/{schedule_id}/activate
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/schedules/{schedule_id}/activate": {
      "post": {
        "x-trigger-access": "write:schedules",
        "operationId": "activate_schedule_v1",
        "summary": "Activate Schedule",
        "description": "Activate a schedule by its ID. This will only work on `IMPERATIVE` schedules that were created in the dashboard or using the imperative SDK functions like `schedules.create()`.",
        "parameters": [
          {
            "in": "path",
            "name": "schedule_id",
            "required": true,
            "schema": {
              "type": "string"
            },
            "description": "The ID of the schedule."
          }
        ],
        "responses": {
          "200": {
            "description": "Schedule updated successfully",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ScheduleObject"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          },
          "404": {
            "description": "Resource not found"
          }
        },
        "tags": [
          "schedules"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { schedules } from \"@trigger.dev/sdk\";\n\nconst schedule = await schedules.activate(scheduleId);"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "ScheduleObject": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "example": "sched_1234",
            "description": "The unique ID of the schedule, prefixed with 'sched_'"
          },
          "task": {
            "type": "string",
            "example": "my-scheduled-task",
            "description": "The id of the scheduled task that will be triggered by this schedule"
          },
          "type": {
            "type": "string",
            "example": "IMPERATIVE",
            "description": "The type of schedule, `DECLARATIVE` or `IMPERATIVE`. Declarative schedules are declared in your code by setting the `cron` property on a `schedules.task`. Imperative schedules are created in the dashboard or by using the imperative SDK functions like `schedules.create()`."
          },
          "active": {
            "type": "boolean",
            "example": true,
            "description": "Whether the schedule is active or not"
          },
          "deduplicationKey": {
            "type": "string",
            "example": "dedup_key_1234",
            "description": "The deduplication key used to prevent creating duplicate schedules"
          },
          "externalId": {
            "type": "string",
            "example": "user_1234",
            "description": "The external ID of the schedule. Can be anything that is useful to you (e.g., user ID, org ID, etc.)"
          },
          "generator": {
            "type": "object",
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "CRON"
                ]
              },
              "expression": {
                "type": "string",
                "description": "The cron expression used to generate the schedule",
                "example": "0 0 * * *"
              },
              "description": {
                "type": "string",
                "description": "The description of the generator in plain english",
                "example": "Every day at midnight"
              }
            }
          },
          "timezone": {
            "type": "string",
            "example": "America/New_York",
            "description": "Defaults to UTC. In IANA format, if set then it will trigger at the CRON frequency in that timezone and respect daylight savings time."
          },
          "nextRun": {
            "type": "string",
            "format": "date-time",
            "description": "The next time the schedule will run",
            "example": "2024-04-01T00:00:00Z"
          },
          "environments": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/ScheduleEnvironment"
            }
          }
        }
      },
      "ScheduleEnvironment": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string"
          },
          "type": {
            "type": "string"
          },
          "userName": {
            "type": "string"
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/schedules/activate

---

# Get timezones

> Get all supported timezones that schedule tasks support.

## OpenAPI

```json v3-openapi GET /api/v1/timezones
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/timezones": {
      "get": {
        "security": [],
        "operationId": "get_timezones_v1",
        "summary": "Get all supported timezones",
        "description": "Get all supported timezones that schedule tasks support.",
        "parameters": [
          {
            "in": "query",
            "name": "excludeUtc",
            "schema": {
              "type": "boolean"
            },
            "required": false,
            "description": "Defaults to false. Whether to include UTC in the results or not."
          }
        ],
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/GetTimezonesResult"
                }
              }
            }
          }
        },
        "tags": [
          "schedules"
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { schedules } from \"@trigger.dev/sdk\";\n\nconst { timezones } = await schedules.timezones();"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "GetTimezonesResult": {
        "type": "object",
        "properties": {
          "timezones": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "example": [
              "UTC",
              "Africa/Abidjan",
              "Africa/Accra",
              "Africa/Addis_Ababa",
              "Africa/Algiers",
              "Africa/Asmera",
              "Africa/Bamako",
              "Africa/Bangui",
              "Africa/Banjul",
              "Africa/Bissau",
              "Africa/Blantyre",
              "Africa/Brazzaville",
              "Africa/Bujumbura",
              "Africa/Cairo",
              "Africa/Casablanca",
              "Africa/Ceuta",
              "Africa/Conakry",
              "Africa/Dakar",
              "Africa/Dar_es_Salaam",
              "Africa/Djibouti",
              "Africa/Douala",
              "Africa/El_Aaiun",
              "Africa/Freetown",
              "Africa/Gaborone",
              "Africa/Harare",
              "Africa/Johannesburg",
              "Africa/Juba",
              "Africa/Kampala",
              "Africa/Khartoum",
              "Africa/Kigali",
              "Africa/Kinshasa",
              "Africa/Lagos",
              "Africa/Libreville",
              "Africa/Lome",
              "Africa/Luanda",
              "Africa/Lubumbashi",
              "Africa/Lusaka",
              "Africa/Malabo",
              "Africa/Maputo",
              "Africa/Maseru",
              "Africa/Mbabane",
              "Africa/Mogadishu",
              "Africa/Monrovia",
              "Africa/Nairobi",
              "Africa/Ndjamena",
              "Africa/Niamey",
              "Africa/Nouakchott",
              "Africa/Ouagadougou",
              "Africa/Porto-Novo",
              "Africa/Sao_Tome",
              "Africa/Tripoli",
              "Africa/Tunis",
              "Africa/Windhoek",
              "America/Adak",
              "America/Anchorage",
              "America/Anguilla",
              "America/Antigua",
              "America/Araguaina",
              "America/Argentina/La_Rioja",
              "America/Argentina/Rio_Gallegos",
              "America/Argentina/Salta",
              "America/Argentina/San_Juan",
              "America/Argentina/San_Luis",
              "America/Argentina/Tucuman",
              "America/Argentina/Ushuaia",
              "America/Aruba",
              "America/Asuncion",
              "America/Bahia",
              "America/Bahia_Banderas",
              "America/Barbados",
              "America/Belem",
              "America/Belize",
              "America/Blanc-Sablon",
              "America/Boa_Vista",
              "America/Bogota",
              "America/Boise",
              "America/Buenos_Aires",
              "America/Cambridge_Bay",
              "America/Campo_Grande",
              "America/Cancun",
              "America/Caracas",
              "America/Catamarca",
              "America/Cayenne",
              "America/Cayman",
              "America/Chicago",
              "America/Chihuahua",
              "America/Ciudad_Juarez",
              "America/Coral_Harbour",
              "America/Cordoba",
              "America/Costa_Rica",
              "America/Creston",
              "America/Cuiaba",
              "America/Curacao",
              "America/Danmarkshavn",
              "America/Dawson",
              "America/Dawson_Creek",
              "America/Denver",
              "America/Detroit",
              "America/Dominica",
              "America/Edmonton",
              "America/Eirunepe",
              "America/El_Salvador",
              "America/Fort_Nelson",
              "America/Fortaleza",
              "America/Glace_Bay",
              "America/Godthab",
              "America/Goose_Bay",
              "America/Grand_Turk",
              "America/Grenada",
              "America/Guadeloupe",
              "America/Guatemala",
              "America/Guayaquil",
              "America/Guyana",
              "America/Halifax",
              "America/Havana",
              "America/Hermosillo",
              "America/Indiana/Knox",
              "America/Indiana/Marengo",
              "America/Indiana/Petersburg",
              "America/Indiana/Tell_City",
              "America/Indiana/Vevay",
              "America/Indiana/Vincennes",
              "America/Indiana/Winamac",
              "America/Indianapolis",
              "America/Inuvik",
              "America/Iqaluit",
              "America/Jamaica",
              "America/Jujuy",
              "America/Juneau",
              "America/Kentucky/Monticello",
              "America/Kralendijk",
              "America/La_Paz",
              "America/Lima",
              "America/Los_Angeles",
              "America/Louisville",
              "America/Lower_Princes",
              "America/Maceio",
              "America/Managua",
              "America/Manaus",
              "America/Marigot",
              "America/Martinique",
              "America/Matamoros",
              "America/Mazatlan",
              "America/Mendoza",
              "America/Menominee",
              "America/Merida",
              "America/Metlakatla",
              "America/Mexico_City",
              "America/Miquelon",
              "America/Moncton",
              "America/Monterrey",
              "America/Montevideo",
              "America/Montserrat",
              "America/Nassau",
              "America/New_York",
              "America/Nipigon",
              "America/Nome",
              "America/Noronha",
              "America/North_Dakota/Beulah",
              "America/North_Dakota/Center",
              "America/North_Dakota/New_Salem",
              "America/Ojinaga",
              "America/Panama",
              "America/Pangnirtung",
              "America/Paramaribo",
              "America/Phoenix",
              "America/Port-au-Prince",
              "America/Port_of_Spain",
              "America/Porto_Velho",
              "America/Puerto_Rico",
              "America/Punta_Arenas",
              "America/Rainy_River",
              "America/Rankin_Inlet",
              "America/Recife",
              "America/Regina",
              "America/Resolute",
              "America/Rio_Branco",
              "America/Santa_Isabel",
              "America/Santarem",
              "America/Santiago",
              "America/Santo_Domingo",
              "America/Sao_Paulo",
              "America/Scoresbysund",
              "America/Sitka",
              "America/St_Barthelemy",
              "America/St_Johns",
              "America/St_Kitts",
              "America/St_Lucia",
              "America/St_Thomas",
              "America/St_Vincent",
              "America/Swift_Current",
              "America/Tegucigalpa",
              "America/Thule",
              "America/Thunder_Bay",
              "America/Tijuana",
              "America/Toronto",
              "America/Tortola",
              "America/Vancouver",
              "America/Whitehorse",
              "America/Winnipeg",
              "America/Yakutat",
              "America/Yellowknife",
              "Antarctica/Casey",
              "Antarctica/Davis",
              "Antarctica/DumontDUrville",
              "Antarctica/Macquarie",
              "Antarctica/Mawson",
              "Antarctica/McMurdo",
              "Antarctica/Palmer",
              "Antarctica/Rothera",
              "Antarctica/Syowa",
              "Antarctica/Troll",
              "Antarctica/Vostok",
              "Arctic/Longyearbyen",
              "Asia/Aden",
              "Asia/Almaty",
              "Asia/Amman",
              "Asia/Anadyr",
              "Asia/Aqtau",
              "Asia/Aqtobe",
              "Asia/Ashgabat",
              "Asia/Atyrau",
              "Asia/Baghdad",
              "Asia/Bahrain",
              "Asia/Baku",
              "Asia/Bangkok",
              "Asia/Barnaul",
              "Asia/Beirut",
              "Asia/Bishkek",
              "Asia/Brunei",
              "Asia/Calcutta",
              "Asia/Chita",
              "Asia/Choibalsan",
              "Asia/Colombo",
              "Asia/Damascus",
              "Asia/Dhaka",
              "Asia/Dili",
              "Asia/Dubai",
              "Asia/Dushanbe",
              "Asia/Famagusta",
              "Asia/Gaza",
              "Asia/Hebron",
              "Asia/Hong_Kong",
              "Asia/Hovd",
              "Asia/Irkutsk",
              "Asia/Jakarta",
              "Asia/Jayapura",
              "Asia/Jerusalem",
              "Asia/Kabul",
              "Asia/Kamchatka",
              "Asia/Karachi",
              "Asia/Katmandu",
              "Asia/Khandyga",
              "Asia/Krasnoyarsk",
              "Asia/Kuala_Lumpur",
              "Asia/Kuching",
              "Asia/Kuwait",
              "Asia/Macau",
              "Asia/Magadan",
              "Asia/Makassar",
              "Asia/Manila",
              "Asia/Muscat",
              "Asia/Nicosia",
              "Asia/Novokuznetsk",
              "Asia/Novosibirsk",
              "Asia/Omsk",
              "Asia/Oral",
              "Asia/Phnom_Penh",
              "Asia/Pontianak",
              "Asia/Pyongyang",
              "Asia/Qatar",
              "Asia/Qostanay",
              "Asia/Qyzylorda",
              "Asia/Rangoon",
              "Asia/Riyadh",
              "Asia/Saigon",
              "Asia/Sakhalin",
              "Asia/Samarkand",
              "Asia/Seoul",
              "Asia/Shanghai",
              "Asia/Singapore",
              "Asia/Srednekolymsk",
              "Asia/Taipei",
              "Asia/Tashkent",
              "Asia/Tbilisi",
              "Asia/Tehran",
              "Asia/Thimphu",
              "Asia/Tokyo",
              "Asia/Tomsk",
              "Asia/Ulaanbaatar",
              "Asia/Urumqi",
              "Asia/Ust-Nera",
              "Asia/Vientiane",
              "Asia/Vladivostok",
              "Asia/Yakutsk",
              "Asia/Yekaterinburg",
              "Asia/Yerevan",
              "Atlantic/Azores",
              "Atlantic/Bermuda",
              "Atlantic/Canary",
              "Atlantic/Cape_Verde",
              "Atlantic/Faeroe",
              "Atlantic/Madeira",
              "Atlantic/Reykjavik",
              "Atlantic/South_Georgia",
              "Atlantic/St_Helena",
              "Atlantic/Stanley",
              "Australia/Adelaide",
              "Australia/Brisbane",
              "Australia/Broken_Hill",
              "Australia/Currie",
              "Australia/Darwin",
              "Australia/Eucla",
              "Australia/Hobart",
              "Australia/Lindeman",
              "Australia/Lord_Howe",
              "Australia/Melbourne",
              "Australia/Perth",
              "Australia/Sydney",
              "Europe/Amsterdam",
              "Europe/Andorra",
              "Europe/Astrakhan",
              "Europe/Athens",
              "Europe/Belgrade",
              "Europe/Berlin",
              "Europe/Bratislava",
              "Europe/Brussels",
              "Europe/Bucharest",
              "Europe/Budapest",
              "Europe/Busingen",
              "Europe/Chisinau",
              "Europe/Copenhagen",
              "Europe/Dublin",
              "Europe/Gibraltar",
              "Europe/Guernsey",
              "Europe/Helsinki",
              "Europe/Isle_of_Man",
              "Europe/Istanbul",
              "Europe/Jersey",
              "Europe/Kaliningrad",
              "Europe/Kiev",
              "Europe/Kirov",
              "Europe/Lisbon",
              "Europe/Ljubljana",
              "Europe/London",
              "Europe/Luxembourg",
              "Europe/Madrid",
              "Europe/Malta",
              "Europe/Mariehamn",
              "Europe/Minsk",
              "Europe/Monaco",
              "Europe/Moscow",
              "Europe/Oslo",
              "Europe/Paris",
              "Europe/Podgorica",
              "Europe/Prague",
              "Europe/Riga",
              "Europe/Rome",
              "Europe/Samara",
              "Europe/San_Marino",
              "Europe/Sarajevo",
              "Europe/Saratov",
              "Europe/Simferopol",
              "Europe/Skopje",
              "Europe/Sofia",
              "Europe/Stockholm",
              "Europe/Tallinn",
              "Europe/Tirane",
              "Europe/Ulyanovsk",
              "Europe/Uzhgorod",
              "Europe/Vaduz",
              "Europe/Vatican",
              "Europe/Vienna",
              "Europe/Vilnius",
              "Europe/Volgograd",
              "Europe/Warsaw",
              "Europe/Zagreb",
              "Europe/Zaporozhye",
              "Europe/Zurich",
              "Indian/Antananarivo",
              "Indian/Chagos",
              "Indian/Christmas",
              "Indian/Cocos",
              "Indian/Comoro",
              "Indian/Kerguelen",
              "Indian/Mahe",
              "Indian/Maldives",
              "Indian/Mauritius",
              "Indian/Mayotte",
              "Indian/Reunion",
              "Pacific/Apia",
              "Pacific/Auckland",
              "Pacific/Bougainville",
              "Pacific/Chatham",
              "Pacific/Easter",
              "Pacific/Efate",
              "Pacific/Enderbury",
              "Pacific/Fakaofo",
              "Pacific/Fiji",
              "Pacific/Funafuti",
              "Pacific/Galapagos",
              "Pacific/Gambier",
              "Pacific/Guadalcanal",
              "Pacific/Guam",
              "Pacific/Honolulu",
              "Pacific/Johnston",
              "Pacific/Kiritimati",
              "Pacific/Kosrae",
              "Pacific/Kwajalein",
              "Pacific/Majuro",
              "Pacific/Marquesas",
              "Pacific/Midway",
              "Pacific/Nauru",
              "Pacific/Niue",
              "Pacific/Norfolk",
              "Pacific/Noumea",
              "Pacific/Pago_Pago",
              "Pacific/Palau",
              "Pacific/Pitcairn",
              "Pacific/Ponape",
              "Pacific/Port_Moresby",
              "Pacific/Rarotonga",
              "Pacific/Saipan",
              "Pacific/Tahiti",
              "Pacific/Tarawa",
              "Pacific/Tongatapu",
              "Pacific/Truk",
              "Pacific/Wake",
              "Pacific/Wallis"
            ]
          }
        }
      }
    }
  }
}
```


Source: https://trigger.dev/docs/management/schedules/timezones

---

# List Env Vars

> List all environment variables for a specific project and environment.

## OpenAPI

````json v3-openapi GET /api/v1/projects/{projectRef}/envvars/{env}
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/projects/{projectRef}/envvars/{env}": {
      "parameters": [
        {
          "$ref": "#/components/parameters/projectRef"
        },
        {
          "$ref": "#/components/parameters/env"
        }
      ],
      "get": {
        "x-trigger-access": "read:envvars",
        "operationId": "list_project_envvars_v1",
        "summary": "List environment variables",
        "description": "List all environment variables for a specific project and environment.",
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ListEnvironmentVariablesResponse"
                }
              }
            }
          },
          "400": {
            "description": "Invalid request parameters or body",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          },
          "404": {
            "description": "Resource not found",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          }
        },
        "tags": [
          "envvars"
        ],
        "security": [
          {
            "secretKey": []
          },
          {
            "personalAccessToken": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "label": "Outside of a task",
            "source": "import { envvars, configure } from \"@trigger.dev/sdk\";\n\nconst variables = await envvars.list(\"proj_yubjwjsfkxnylobaqvqz\", \"dev\");\n\nfor (const variable of variables) {\n  console.log(`Name: ${variable.name}, Value: ${variable.value}`);\n}"
          },
          {
            "lang": "typescript",
            "label": "Inside a task",
            "source": "import { envvars, task } from \"@trigger.dev/sdk\";\n\nexport const myTask = task({\n  id: \"my-task\",\n  run: async () => {\n    // projectRef and env are automatically inferred from the task context\n    const variables = await envvars.list();\n\n    for (const variable of variables) {\n      console.log(`Name: ${variable.name}, Value: ${variable.value}`);\n    }\n  }\n})"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "ListEnvironmentVariablesResponse": {
        "type": "array",
        "items": {
          "$ref": "#/components/schemas/EnvVar"
        }
      },
      "EnvVar": {
        "type": "object",
        "properties": {
          "name": {
            "type": "string",
            "example": "SLACK_API_KEY"
          },
          "value": {
            "type": "string",
            "example": "slack_123456"
          },
          "availability": {
            "$ref": "#/components/schemas/EnvVarAvailability"
          }
        },
        "required": [
          "name",
          "value"
        ]
      },
      "EnvVarAvailability": {
        "type": "object",
        "description": "Where the value is available: in runs, in builds, or both. A write needs at least one of them `true`. Runs get only values available in runs. Builds honor the setting for deploys made with a CLI that supports it; builds from older CLIs read every value.\n\nWhen you create or import a variable without it, a new value is available in runs and builds (a new Preview branch value takes its Preview value's setting), and an existing value keeps its setting. When you update a variable without it, the value keeps its setting; an update that creates the value in this environment gets the same default as a create.\n\nSome values are always available in runs only, and the field is ignored for them. List and retrieve return such a value as available in runs only. A Development value must be available in runs: a write that sets one to builds only gets a 400, and reads never report one as available in builds.\n\nA key that can only read build variables cannot set it: a create, update or import that sends it with such a key gets a 403 and changes nothing.",
        "properties": {
          "runs": {
            "type": "boolean",
            "description": "Whether runs get the value.",
            "example": true
          },
          "builds": {
            "type": "boolean",
            "description": "Whether builds read the value, for deploys made with a CLI that supports it.",
            "example": false
          }
        },
        "required": [
          "runs",
          "builds"
        ]
      },
      "ErrorResponse": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "example": "Something went wrong"
          }
        },
        "required": [
          "error"
        ]
      }
    },
    "parameters": {
      "projectRef": {
        "in": "path",
        "name": "projectRef",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The external ref of the project. You can find this in the project settings. Starts with `proj_`.",
        "example": "proj_yubjwjsfkxnylobaqvqz"
      },
      "env": {
        "in": "path",
        "name": "env",
        "required": true,
        "schema": {
          "type": "string",
          "enum": [
            "dev",
            "staging",
            "prod"
          ]
        },
        "description": "The environment of the project to list variables for.",
        "example": "dev"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      },
      "personalAccessToken": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use your user-specific Personal Access Token, which you can generate from the Trigger.dev dashboard in your account settings. (It will start with `tr_pat_`.)\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_ACCESS_TOKEN` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_pat_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/envvars/list

---

# Import Env Vars

> Upload mulitple environment variables for a specific project and environment.

## OpenAPI

````json v3-openapi POST /api/v1/projects/{projectRef}/envvars/{env}/import
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/projects/{projectRef}/envvars/{env}/import": {
      "parameters": [
        {
          "$ref": "#/components/parameters/projectRef"
        },
        {
          "$ref": "#/components/parameters/env"
        }
      ],
      "post": {
        "x-trigger-access": "write:envvars",
        "operationId": "upload_project_envvars_v1",
        "summary": "Upload environment variables",
        "description": "Upload mulitple environment variables for a specific project and environment.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "properties": {
                  "variables": {
                    "type": "object",
                    "description": "The variables to import, as a map of name to value.",
                    "additionalProperties": {
                      "type": "string"
                    },
                    "example": {
                      "SLACK_API_KEY": "slack_123456"
                    }
                  },
                  "override": {
                    "type": "boolean",
                    "description": "Whether to override existing variables or not",
                    "default": false
                  },
                  "availability": {
                    "$ref": "#/components/schemas/EnvVarAvailability"
                  }
                },
                "required": [
                  "variables"
                ]
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Environment variables imported successfully",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/SucceedResponse"
                }
              }
            }
          },
          "400": {
            "description": "Invalid request parameters or body",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/InvalidEnvVarsRequestResponse"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string"
                    }
                  }
                }
              }
            }
          },
          "403": {
            "description": "The credential may not make this write. It cannot write environment variables in this environment, it is a key that can only read build variables and the request set `availability`, or it is a run token and the request set `parentVariables`.",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          },
          "404": {
            "description": "Resource not found",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string"
                    }
                  }
                }
              }
            }
          },
          "409": {
            "description": "A variable in the import was changed or deleted by another request while it was being saved. Variables before it in the import may already have been saved, so sending the request again needs `override` set to `true`.",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string"
                    }
                  }
                }
              }
            }
          }
        },
        "tags": [
          "envvars"
        ],
        "security": [
          {
            "secretKey": []
          },
          {
            "personalAccessToken": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "label": "Import variables",
            "source": "import { envvars } from \"@trigger.dev/sdk\";\n\nawait envvars.upload(\"proj_yubjwjsfkxnylobaqvqz\", \"dev\", {\n  variables: { SLACK_API_KEY: \"slack_key_1234\" },\n  override: false\n});"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "EnvVarAvailability": {
        "type": "object",
        "description": "Where the value is available: in runs, in builds, or both. A write needs at least one of them `true`. Runs get only values available in runs. Builds honor the setting for deploys made with a CLI that supports it; builds from older CLIs read every value.\n\nWhen you create or import a variable without it, a new value is available in runs and builds (a new Preview branch value takes its Preview value's setting), and an existing value keeps its setting. When you update a variable without it, the value keeps its setting; an update that creates the value in this environment gets the same default as a create.\n\nSome values are always available in runs only, and the field is ignored for them. List and retrieve return such a value as available in runs only. A Development value must be available in runs: a write that sets one to builds only gets a 400, and reads never report one as available in builds.\n\nA key that can only read build variables cannot set it: a create, update or import that sends it with such a key gets a 403 and changes nothing.",
        "properties": {
          "runs": {
            "type": "boolean",
            "description": "Whether runs get the value.",
            "example": true
          },
          "builds": {
            "type": "boolean",
            "description": "Whether builds read the value, for deploys made with a CLI that supports it.",
            "example": false
          }
        },
        "required": [
          "runs",
          "builds"
        ]
      },
      "SucceedResponse": {
        "type": "object",
        "properties": {
          "success": {
            "type": "boolean"
          }
        },
        "required": [
          "success"
        ]
      },
      "InvalidEnvVarsRequestResponse": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string"
          },
          "issues": {
            "type": "array",
            "items": {
              "type": "object"
            }
          },
          "variableErrors": {
            "type": "array",
            "items": {
              "type": "object"
            }
          }
        }
      },
      "ErrorResponse": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "example": "Something went wrong"
          }
        },
        "required": [
          "error"
        ]
      }
    },
    "parameters": {
      "projectRef": {
        "in": "path",
        "name": "projectRef",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The external ref of the project. You can find this in the project settings. Starts with `proj_`.",
        "example": "proj_yubjwjsfkxnylobaqvqz"
      },
      "env": {
        "in": "path",
        "name": "env",
        "required": true,
        "schema": {
          "type": "string",
          "enum": [
            "dev",
            "staging",
            "prod"
          ]
        },
        "description": "The environment of the project to list variables for.",
        "example": "dev"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      },
      "personalAccessToken": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use your user-specific Personal Access Token, which you can generate from the Trigger.dev dashboard in your account settings. (It will start with `tr_pat_`.)\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_ACCESS_TOKEN` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_pat_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/envvars/import

---

# Create Env Var

> Create a new environment variable for a specific project and environment.

## OpenAPI

````json v3-openapi POST /api/v1/projects/{projectRef}/envvars/{env}
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/projects/{projectRef}/envvars/{env}": {
      "parameters": [
        {
          "$ref": "#/components/parameters/projectRef"
        },
        {
          "$ref": "#/components/parameters/env"
        }
      ],
      "post": {
        "x-trigger-access": "write:envvars",
        "operationId": "create_project_envvar_v1",
        "summary": "Create environment variable",
        "description": "Create a new environment variable for a specific project and environment.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/EnvVar"
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Environment variable created successfully",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/SucceedResponse"
                }
              }
            }
          },
          "400": {
            "description": "Invalid request parameters or body",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/InvalidEnvVarsRequestResponse"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string"
                    }
                  }
                }
              }
            }
          },
          "403": {
            "description": "The credential may not make this write. It cannot write environment variables in this environment, or it is a key that can only read build variables and either the request set `availability` or the variable is not available in builds.",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          },
          "404": {
            "description": "Resource not found",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string"
                    }
                  }
                }
              }
            }
          },
          "409": {
            "description": "The environment variable was changed or deleted by another request while this one was being saved. Nothing was written, so the request can be sent again.",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string"
                    }
                  }
                }
              }
            }
          }
        },
        "tags": [
          "envvars"
        ],
        "security": [
          {
            "secretKey": []
          },
          {
            "personalAccessToken": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "label": "Outside of a task",
            "source": "import { envvars } from \"@trigger.dev/sdk\";\n\nawait envvars.create(\"proj_yubjwjsfkxnylobaqvqz\", \"prod\", {\n  name: \"SLACK_API_KEY\",\n  value: \"slack_123456\",\n  availability: { runs: true, builds: false }\n});"
          },
          {
            "lang": "typescript",
            "label": "Inside a task",
            "source": "import { envvars, task } from \"@trigger.dev/sdk\";\n\nexport const myTask = task({\n  id: \"my-task\",\n  run: async () => {\n    // projectRef and env are automatically inferred from the task context\n    await envvars.create({\n      name: \"SLACK_API_KEY\",\n      value: \"slack_123456\"\n    });\n  }\n})"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "EnvVar": {
        "type": "object",
        "properties": {
          "name": {
            "type": "string",
            "example": "SLACK_API_KEY"
          },
          "value": {
            "type": "string",
            "example": "slack_123456"
          },
          "availability": {
            "$ref": "#/components/schemas/EnvVarAvailability"
          }
        },
        "required": [
          "name",
          "value"
        ]
      },
      "EnvVarAvailability": {
        "type": "object",
        "description": "Where the value is available: in runs, in builds, or both. A write needs at least one of them `true`. Runs get only values available in runs. Builds honor the setting for deploys made with a CLI that supports it; builds from older CLIs read every value.\n\nWhen you create or import a variable without it, a new value is available in runs and builds (a new Preview branch value takes its Preview value's setting), and an existing value keeps its setting. When you update a variable without it, the value keeps its setting; an update that creates the value in this environment gets the same default as a create.\n\nSome values are always available in runs only, and the field is ignored for them. List and retrieve return such a value as available in runs only. A Development value must be available in runs: a write that sets one to builds only gets a 400, and reads never report one as available in builds.\n\nA key that can only read build variables cannot set it: a create, update or import that sends it with such a key gets a 403 and changes nothing.",
        "properties": {
          "runs": {
            "type": "boolean",
            "description": "Whether runs get the value.",
            "example": true
          },
          "builds": {
            "type": "boolean",
            "description": "Whether builds read the value, for deploys made with a CLI that supports it.",
            "example": false
          }
        },
        "required": [
          "runs",
          "builds"
        ]
      },
      "SucceedResponse": {
        "type": "object",
        "properties": {
          "success": {
            "type": "boolean"
          }
        },
        "required": [
          "success"
        ]
      },
      "InvalidEnvVarsRequestResponse": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string"
          },
          "issues": {
            "type": "array",
            "items": {
              "type": "object"
            }
          },
          "variableErrors": {
            "type": "array",
            "items": {
              "type": "object"
            }
          }
        }
      },
      "ErrorResponse": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "example": "Something went wrong"
          }
        },
        "required": [
          "error"
        ]
      }
    },
    "parameters": {
      "projectRef": {
        "in": "path",
        "name": "projectRef",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The external ref of the project. You can find this in the project settings. Starts with `proj_`.",
        "example": "proj_yubjwjsfkxnylobaqvqz"
      },
      "env": {
        "in": "path",
        "name": "env",
        "required": true,
        "schema": {
          "type": "string",
          "enum": [
            "dev",
            "staging",
            "prod"
          ]
        },
        "description": "The environment of the project to list variables for.",
        "example": "dev"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      },
      "personalAccessToken": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use your user-specific Personal Access Token, which you can generate from the Trigger.dev dashboard in your account settings. (It will start with `tr_pat_`.)\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_ACCESS_TOKEN` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_pat_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/envvars/create

---

# Retrieve Env Var

> Retrieve a specific environment variable for a specific project and environment.

## OpenAPI

````json v3-openapi GET /api/v1/projects/{projectRef}/envvars/{env}/{name}
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/projects/{projectRef}/envvars/{env}/{name}": {
      "parameters": [
        {
          "$ref": "#/components/parameters/projectRef"
        },
        {
          "$ref": "#/components/parameters/env"
        },
        {
          "$ref": "#/components/parameters/envvarName"
        }
      ],
      "get": {
        "x-trigger-access": "read:envvars",
        "operationId": "get_project_envvar_v1",
        "summary": "Retrieve environment variable",
        "description": "Retrieve a specific environment variable for a specific project and environment.",
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/EnvVarValue"
                }
              }
            }
          },
          "400": {
            "description": "Invalid request parameters or body",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          },
          "404": {
            "description": "Resource not found",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          }
        },
        "tags": [
          "envvars"
        ],
        "security": [
          {
            "secretKey": []
          },
          {
            "personalAccessToken": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "label": "Outside of a task",
            "source": "import { envvars } from \"@trigger.dev/sdk\";\n\nconst variable = await envvars.retrieve(\"proj_yubjwjsfkxnylobaqvqz\", \"dev\", \"SLACK_API_KEY\");\n\nconsole.log(`Value: ${variable.value}`);"
          },
          {
            "lang": "typescript",
            "label": "Inside a task",
            "source": "import { envvars, task } from \"@trigger.dev/sdk\";\n\nexport const myTask = task({\n  id: \"my-task\",\n  run: async () => {\n    // projectRef and env are automatically inferred from the task context\n    const variable = await envvars.retrieve(\"SLACK_API_KEY\");\n\n    console.log(`Value: ${variable.value}`);\n  }\n})"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "EnvVarValue": {
        "type": "object",
        "properties": {
          "value": {
            "type": "string",
            "description": "The value to store. An empty string is valid and is stored as-is, not treated as a deletion.",
            "example": "slack_123456"
          },
          "availability": {
            "$ref": "#/components/schemas/EnvVarAvailability"
          }
        },
        "required": [
          "value"
        ]
      },
      "EnvVarAvailability": {
        "type": "object",
        "description": "Where the value is available: in runs, in builds, or both. A write needs at least one of them `true`. Runs get only values available in runs. Builds honor the setting for deploys made with a CLI that supports it; builds from older CLIs read every value.\n\nWhen you create or import a variable without it, a new value is available in runs and builds (a new Preview branch value takes its Preview value's setting), and an existing value keeps its setting. When you update a variable without it, the value keeps its setting; an update that creates the value in this environment gets the same default as a create.\n\nSome values are always available in runs only, and the field is ignored for them. List and retrieve return such a value as available in runs only. A Development value must be available in runs: a write that sets one to builds only gets a 400, and reads never report one as available in builds.\n\nA key that can only read build variables cannot set it: a create, update or import that sends it with such a key gets a 403 and changes nothing.",
        "properties": {
          "runs": {
            "type": "boolean",
            "description": "Whether runs get the value.",
            "example": true
          },
          "builds": {
            "type": "boolean",
            "description": "Whether builds read the value, for deploys made with a CLI that supports it.",
            "example": false
          }
        },
        "required": [
          "runs",
          "builds"
        ]
      },
      "ErrorResponse": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "example": "Something went wrong"
          }
        },
        "required": [
          "error"
        ]
      }
    },
    "parameters": {
      "projectRef": {
        "in": "path",
        "name": "projectRef",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The external ref of the project. You can find this in the project settings. Starts with `proj_`.",
        "example": "proj_yubjwjsfkxnylobaqvqz"
      },
      "env": {
        "in": "path",
        "name": "env",
        "required": true,
        "schema": {
          "type": "string",
          "enum": [
            "dev",
            "staging",
            "prod"
          ]
        },
        "description": "The environment of the project to list variables for.",
        "example": "dev"
      },
      "envvarName": {
        "in": "path",
        "name": "name",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The name of the environment variable.",
        "example": "SLACK_API_KEY"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      },
      "personalAccessToken": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use your user-specific Personal Access Token, which you can generate from the Trigger.dev dashboard in your account settings. (It will start with `tr_pat_`.)\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_ACCESS_TOKEN` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_pat_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/envvars/retrieve

---

# Update Env Var

> Update a specific environment variable for a specific project and environment.

## OpenAPI

````json v3-openapi PUT /api/v1/projects/{projectRef}/envvars/{env}/{name}
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/projects/{projectRef}/envvars/{env}/{name}": {
      "parameters": [
        {
          "$ref": "#/components/parameters/projectRef"
        },
        {
          "$ref": "#/components/parameters/env"
        },
        {
          "$ref": "#/components/parameters/envvarName"
        }
      ],
      "put": {
        "x-trigger-access": "write:envvars",
        "operationId": "update_project_envvar_v1",
        "summary": "Update environment variable",
        "description": "Update a specific environment variable for a specific project and environment.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/EnvVarValue"
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Environment variable updated successfully",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/SucceedResponse"
                }
              }
            }
          },
          "400": {
            "description": "Invalid request parameters or body",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/InvalidEnvVarsRequestResponse"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          },
          "403": {
            "description": "The credential may not make this write. It cannot write environment variables in this environment, or it is a key that can only read build variables and either the request set `availability` or the variable is not available in builds.",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          },
          "404": {
            "description": "Resource not found",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          },
          "409": {
            "description": "The environment variable was changed or deleted by another request while this one was being saved. Nothing was written, so the request can be sent again.",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string"
                    }
                  }
                }
              }
            }
          }
        },
        "tags": [
          "envvars"
        ],
        "security": [
          {
            "secretKey": []
          },
          {
            "personalAccessToken": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "label": "Outside of a task",
            "source": "import { envvars } from \"@trigger.dev/sdk\";\n\nawait envvars.update(\"proj_yubjwjsfkxnylobaqvqz\", \"dev\", \"SLACK_API_KEY\", {\n  value: \"slack_123456\"\n});"
          },
          {
            "lang": "typescript",
            "label": "Inside a task",
            "source": "import { envvars, task } from \"@trigger.dev/sdk\";\n\nexport const myTask = task({\n  id: \"my-task\",\n  run: async () => {\n    // projectRef and env are automatically inferred from the task context\n    await envvars.update(\"SLACK_API_KEY\", {\n      value: \"slack_123456\"\n    });\n  }\n})"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "EnvVarValue": {
        "type": "object",
        "properties": {
          "value": {
            "type": "string",
            "description": "The value to store. An empty string is valid and is stored as-is, not treated as a deletion.",
            "example": "slack_123456"
          },
          "availability": {
            "$ref": "#/components/schemas/EnvVarAvailability"
          }
        },
        "required": [
          "value"
        ]
      },
      "EnvVarAvailability": {
        "type": "object",
        "description": "Where the value is available: in runs, in builds, or both. A write needs at least one of them `true`. Runs get only values available in runs. Builds honor the setting for deploys made with a CLI that supports it; builds from older CLIs read every value.\n\nWhen you create or import a variable without it, a new value is available in runs and builds (a new Preview branch value takes its Preview value's setting), and an existing value keeps its setting. When you update a variable without it, the value keeps its setting; an update that creates the value in this environment gets the same default as a create.\n\nSome values are always available in runs only, and the field is ignored for them. List and retrieve return such a value as available in runs only. A Development value must be available in runs: a write that sets one to builds only gets a 400, and reads never report one as available in builds.\n\nA key that can only read build variables cannot set it: a create, update or import that sends it with such a key gets a 403 and changes nothing.",
        "properties": {
          "runs": {
            "type": "boolean",
            "description": "Whether runs get the value.",
            "example": true
          },
          "builds": {
            "type": "boolean",
            "description": "Whether builds read the value, for deploys made with a CLI that supports it.",
            "example": false
          }
        },
        "required": [
          "runs",
          "builds"
        ]
      },
      "SucceedResponse": {
        "type": "object",
        "properties": {
          "success": {
            "type": "boolean"
          }
        },
        "required": [
          "success"
        ]
      },
      "InvalidEnvVarsRequestResponse": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string"
          },
          "issues": {
            "type": "array",
            "items": {
              "type": "object"
            }
          },
          "variableErrors": {
            "type": "array",
            "items": {
              "type": "object"
            }
          }
        }
      },
      "ErrorResponse": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "example": "Something went wrong"
          }
        },
        "required": [
          "error"
        ]
      }
    },
    "parameters": {
      "projectRef": {
        "in": "path",
        "name": "projectRef",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The external ref of the project. You can find this in the project settings. Starts with `proj_`.",
        "example": "proj_yubjwjsfkxnylobaqvqz"
      },
      "env": {
        "in": "path",
        "name": "env",
        "required": true,
        "schema": {
          "type": "string",
          "enum": [
            "dev",
            "staging",
            "prod"
          ]
        },
        "description": "The environment of the project to list variables for.",
        "example": "dev"
      },
      "envvarName": {
        "in": "path",
        "name": "name",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The name of the environment variable.",
        "example": "SLACK_API_KEY"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      },
      "personalAccessToken": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use your user-specific Personal Access Token, which you can generate from the Trigger.dev dashboard in your account settings. (It will start with `tr_pat_`.)\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_ACCESS_TOKEN` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_pat_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/envvars/update

---

# Delete Env Var

> Delete a specific environment variable for a specific project and environment.

## OpenAPI

````json v3-openapi DELETE /api/v1/projects/{projectRef}/envvars/{env}/{name}
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/projects/{projectRef}/envvars/{env}/{name}": {
      "parameters": [
        {
          "$ref": "#/components/parameters/projectRef"
        },
        {
          "$ref": "#/components/parameters/env"
        },
        {
          "$ref": "#/components/parameters/envvarName"
        }
      ],
      "delete": {
        "x-trigger-access": "write:envvars",
        "operationId": "delete_project_envvar_v1",
        "summary": "Delete environment variable",
        "description": "Delete a specific environment variable for a specific project and environment.",
        "responses": {
          "200": {
            "description": "Environment variable deleted successfully",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/SucceedResponse"
                }
              }
            }
          },
          "400": {
            "description": "Invalid request parameters or body",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          },
          "404": {
            "description": "Resource not found",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          },
          "409": {
            "description": "The environment variable was changed or deleted by another request while this one was being saved. Nothing was written, so the request can be sent again.",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string"
                    }
                  }
                }
              }
            }
          }
        },
        "tags": [
          "envvars"
        ],
        "security": [
          {
            "secretKey": []
          },
          {
            "personalAccessToken": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "label": "Outside of a task",
            "source": "import { envvars } from \"@trigger.dev/sdk\";\n\nawait envvars.del(\"proj_yubjwjsfkxnylobaqvqz\", \"dev\", \"SLACK_API_KEY\");"
          },
          {
            "lang": "typescript",
            "label": "Inside a task",
            "source": "import { envvars, task } from \"@trigger.dev/sdk\";\n\nexport const myTask = task({\n  id: \"my-task\",\n  run: async () => {\n    // projectRef and env are automatically inferred from the task context\n    await envvars.del(\"SLACK_API_KEY\");\n  }\n})"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "SucceedResponse": {
        "type": "object",
        "properties": {
          "success": {
            "type": "boolean"
          }
        },
        "required": [
          "success"
        ]
      },
      "ErrorResponse": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "example": "Something went wrong"
          }
        },
        "required": [
          "error"
        ]
      }
    },
    "parameters": {
      "projectRef": {
        "in": "path",
        "name": "projectRef",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The external ref of the project. You can find this in the project settings. Starts with `proj_`.",
        "example": "proj_yubjwjsfkxnylobaqvqz"
      },
      "env": {
        "in": "path",
        "name": "env",
        "required": true,
        "schema": {
          "type": "string",
          "enum": [
            "dev",
            "staging",
            "prod"
          ]
        },
        "description": "The environment of the project to list variables for.",
        "example": "dev"
      },
      "envvarName": {
        "in": "path",
        "name": "name",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The name of the environment variable.",
        "example": "SLACK_API_KEY"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      },
      "personalAccessToken": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use your user-specific Personal Access Token, which you can generate from the Trigger.dev dashboard in your account settings. (It will start with `tr_pat_`.)\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_ACCESS_TOKEN` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_pat_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/envvars/delete

---

# List deployments

> List all deployments for the authenticated environment, ordered by most recent first.

## OpenAPI

````json v3-openapi GET /api/v1/deployments
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/deployments": {
      "get": {
        "x-trigger-access": "read:deployments",
        "operationId": "list_deployments_v1",
        "summary": "List deployments",
        "description": "List deployments for the authenticated environment, ordered by most recent first.",
        "parameters": [
          {
            "in": "query",
            "name": "page[after]",
            "schema": {
              "type": "string"
            },
            "description": "The deployment ID to start the search from, to get the next page."
          },
          {
            "in": "query",
            "name": "page[size]",
            "schema": {
              "type": "integer",
              "minimum": 5,
              "maximum": 100,
              "default": 20
            },
            "description": "The number of deployments to return (default 20, min 5, max 100)."
          },
          {
            "in": "query",
            "name": "status",
            "schema": {
              "type": "string",
              "enum": [
                "PENDING",
                "BUILDING",
                "DEPLOYING",
                "DEPLOYED",
                "FAILED",
                "CANCELED",
                "TIMED_OUT"
              ]
            },
            "description": "Filter deployments by status."
          },
          {
            "in": "query",
            "name": "period",
            "schema": {
              "type": "string"
            },
            "description": "Filter deployments created within this period (e.g. 1d, 7d, 3h)."
          },
          {
            "in": "query",
            "name": "from",
            "schema": {
              "type": "string"
            },
            "description": "Filter deployments created on or after this date (ISO 8601)."
          },
          {
            "in": "query",
            "name": "to",
            "schema": {
              "type": "string"
            },
            "description": "Filter deployments created on or before this date (ISO 8601). Only applied when `from` is also provided."
          }
        ],
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "data": {
                      "type": "array",
                      "items": {
                        "type": "object",
                        "properties": {
                          "id": {
                            "type": "string",
                            "description": "The deployment ID"
                          },
                          "createdAt": {
                            "type": "string",
                            "format": "date-time",
                            "description": "When the deployment was created"
                          },
                          "shortCode": {
                            "type": "string",
                            "description": "The short code for the deployment"
                          },
                          "version": {
                            "type": "string",
                            "description": "The deployment version (e.g., \"20250228.1\")"
                          },
                          "runtime": {
                            "type": "string",
                            "nullable": true,
                            "description": "The runtime used (e.g., \"node\")"
                          },
                          "runtimeVersion": {
                            "type": "string",
                            "nullable": true,
                            "description": "The runtime version"
                          },
                          "status": {
                            "type": "string",
                            "enum": [
                              "PENDING",
                              "BUILDING",
                              "DEPLOYING",
                              "DEPLOYED",
                              "FAILED",
                              "CANCELED",
                              "TIMED_OUT"
                            ],
                            "description": "The current status of the deployment"
                          },
                          "deployedAt": {
                            "type": "string",
                            "format": "date-time",
                            "nullable": true,
                            "description": "When the deployment was promoted to DEPLOYED"
                          },
                          "git": {
                            "type": "object",
                            "nullable": true,
                            "description": "Git metadata associated with the deployment"
                          },
                          "error": {
                            "type": "object",
                            "nullable": true,
                            "description": "Error data if the deployment failed"
                          },
                          "externalId": {
                            "type": "string",
                            "description": "The external deployment id this deployment was deployed under (`--external-id`), used by version skew protection to pin runs. Absent if the deployment was deployed without one"
                          }
                        }
                      }
                    },
                    "pagination": {
                      "type": "object",
                      "properties": {
                        "next": {
                          "type": "string",
                          "description": "Cursor for the next page. Pass as `page[after]` to get the next page. Omitted if there are no more results."
                        }
                      }
                    }
                  }
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized - Access token is missing or invalid"
          }
        },
        "tags": [
          "deployments"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "const response = await fetch(\n  \"https://api.trigger.dev/api/v1/deployments\",\n  {\n    method: \"GET\",\n    headers: {\n      \"Authorization\": `Bearer ${secretKey}`,\n    },\n  }\n);\nconst { data, pagination } = await response.json();"
          },
          {
            "lang": "curl",
            "source": "curl -X GET \"https://api.trigger.dev/api/v1/deployments\" \\\n  -H \"Authorization: Bearer tr_dev_sk_1234\""
          }
        ]
      }
    }
  },
  "components": {
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/deployments/list

---

# Get deployment

> Retrieve information about a specific deployment by its ID.

## OpenAPI

````json v3-openapi GET /api/v1/deployments/{deploymentId}
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/deployments/{deploymentId}": {
      "parameters": [
        {
          "in": "path",
          "name": "deploymentId",
          "required": true,
          "schema": {
            "type": "string"
          },
          "description": "The deployment ID."
        }
      ],
      "get": {
        "x-trigger-access": "read:deployments",
        "operationId": "get_deployment_v1",
        "summary": "Get deployment",
        "description": "Retrieve information about a specific deployment by its ID.",
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "id": {
                      "type": "string",
                      "description": "The deployment ID"
                    },
                    "status": {
                      "type": "string",
                      "enum": [
                        "PENDING",
                        "INSTALLING",
                        "BUILDING",
                        "DEPLOYING",
                        "DEPLOYED",
                        "FAILED",
                        "CANCELED",
                        "TIMED_OUT"
                      ],
                      "description": "The current status of the deployment"
                    },
                    "contentHash": {
                      "type": "string",
                      "description": "Hash of the deployment content"
                    },
                    "shortCode": {
                      "type": "string",
                      "description": "The short code for the deployment"
                    },
                    "version": {
                      "type": "string",
                      "description": "The deployment version (e.g., \"20250228.1\")"
                    },
                    "imageReference": {
                      "type": "string",
                      "nullable": true,
                      "description": "Reference to the deployment image"
                    },
                    "imagePlatform": {
                      "type": "string",
                      "description": "Platform of the deployment image"
                    },
                    "externalId": {
                      "type": "string",
                      "description": "The external deployment id this deployment was deployed under (`--external-id`), used by version skew protection to pin runs. Absent if the deployment was deployed without one"
                    },
                    "externalBuildData": {
                      "type": "object",
                      "nullable": true,
                      "description": "External build data if applicable"
                    },
                    "errorData": {
                      "type": "object",
                      "nullable": true,
                      "description": "Error data if the deployment failed"
                    },
                    "worker": {
                      "type": "object",
                      "nullable": true,
                      "description": "Worker information if available",
                      "properties": {
                        "id": {
                          "type": "string"
                        },
                        "version": {
                          "type": "string"
                        },
                        "tasks": {
                          "type": "array",
                          "items": {
                            "type": "object",
                            "properties": {
                              "id": {
                                "type": "string"
                              },
                              "slug": {
                                "type": "string"
                              },
                              "filePath": {
                                "type": "string"
                              },
                              "exportName": {
                                "type": "string"
                              }
                            }
                          }
                        }
                      }
                    }
                  }
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized - Access token is missing or invalid"
          },
          "404": {
            "description": "Deployment not found"
          }
        },
        "tags": [
          "deployments"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "const response = await fetch(\n  `https://api.trigger.dev/api/v1/deployments/${deploymentId}`,\n  {\n    method: \"GET\",\n    headers: {\n      \"Authorization\": `Bearer ${secretKey}`,\n    },\n  }\n);\nconst deployment = await response.json();"
          },
          {
            "lang": "curl",
            "source": "curl -X GET \"https://api.trigger.dev/api/v1/deployments/deployment_1234\" \\\n  -H \"Authorization: Bearer tr_dev_sk_1234\""
          }
        ]
      }
    }
  },
  "components": {
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/deployments/retrieve

---

# Get latest deployment

> Retrieve information about the latest unmanaged deployment for the authenticated project.

> [!WARNING]
> This endpoint only returns **unmanaged** deployments, which are used in self-hosted setups. It
> will return `404` for standard CLI deployments made against Trigger.dev Cloud.
>
> If you're using the CLI to deploy, use the [list deployments](https://trigger.dev/docs/management/deployments/list.md) endpoint instead.

## OpenAPI

````json v3-openapi GET /api/v1/deployments/latest
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/deployments/latest": {
      "get": {
        "x-trigger-access": "read:deployments",
        "operationId": "get_latest_deployment_v1",
        "summary": "Get latest deployment",
        "description": "Retrieve information about the latest unmanaged deployment for the authenticated project.",
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "id": {
                      "type": "string",
                      "description": "The deployment ID"
                    },
                    "status": {
                      "type": "string",
                      "enum": [
                        "PENDING",
                        "INSTALLING",
                        "BUILDING",
                        "DEPLOYING",
                        "DEPLOYED",
                        "FAILED",
                        "CANCELED",
                        "TIMED_OUT"
                      ],
                      "description": "The current status of the deployment"
                    },
                    "contentHash": {
                      "type": "string",
                      "description": "Hash of the deployment content"
                    },
                    "shortCode": {
                      "type": "string",
                      "description": "The short code for the deployment"
                    },
                    "version": {
                      "type": "string",
                      "description": "The deployment version (e.g., \"20250228.1\")"
                    },
                    "imageReference": {
                      "type": "string",
                      "nullable": true,
                      "description": "Reference to the deployment image"
                    },
                    "errorData": {
                      "type": "object",
                      "nullable": true,
                      "description": "Error data if the deployment failed"
                    }
                  }
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized - API key is missing or invalid"
          },
          "404": {
            "description": "No deployment found"
          }
        },
        "tags": [
          "deployments"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "const response = await fetch(\n  \"https://api.trigger.dev/api/v1/deployments/latest\",\n  {\n    method: \"GET\",\n    headers: {\n      \"Authorization\": `Bearer ${secretKey}`,\n    },\n  }\n);\nconst deployment = await response.json();"
          },
          {
            "lang": "curl",
            "source": "curl -X GET \"https://api.trigger.dev/api/v1/deployments/latest\" \\\n  -H \"Authorization: Bearer tr_dev_sk_1234\""
          }
        ]
      }
    }
  },
  "components": {
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/deployments/get-latest

---

# Promote deployment

> Promote a previously deployed version to be the current version for the environment. This makes the specified version active for new task runs.

## OpenAPI

````json v3-openapi POST /api/v1/deployments/{version}/promote
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/deployments/{version}/promote": {
      "parameters": [
        {
          "in": "path",
          "name": "version",
          "required": true,
          "schema": {
            "type": "string"
          },
          "description": "The deployment version to promote (e.g., \"20250228.1\")."
        }
      ],
      "post": {
        "x-trigger-access": "write:deployments",
        "operationId": "promote_deployment_v1",
        "summary": "Promote deployment",
        "description": "Promote a previously deployed version to be the current version for the environment. This makes the specified version active for new task runs.",
        "responses": {
          "200": {
            "description": "Deployment promoted successfully",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "id": {
                      "type": "string",
                      "description": "The deployment ID"
                    },
                    "version": {
                      "type": "string",
                      "description": "The deployment version (e.g., \"20250228.1\")"
                    },
                    "shortCode": {
                      "type": "string",
                      "description": "The short code for the deployment"
                    },
                    "skewProtectionThresholdCleared": {
                      "type": "object",
                      "description": "Present when the promoted version is below a skew protection threshold (the environment's, or a task's own), which the promote cleared.",
                      "properties": {
                        "threshold": {
                          "type": "object",
                          "nullable": true,
                          "description": "The environment's threshold, when it was cleared; null when only task thresholds were.",
                          "properties": {
                            "version": {
                              "type": "string",
                              "description": "The threshold's version before it was cleared"
                            }
                          }
                        },
                        "tasks": {
                          "type": "object",
                          "description": "Each task threshold that was cleared, by task id.",
                          "additionalProperties": {
                            "type": "object",
                            "properties": {
                              "version": {
                                "type": "string",
                                "description": "The task threshold's version before it was cleared"
                              }
                            }
                          }
                        }
                      }
                    }
                  }
                }
              }
            }
          },
          "400": {
            "description": "Invalid request",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string"
                    }
                  }
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized - API key is missing or invalid"
          },
          "404": {
            "description": "Deployment not found"
          }
        },
        "tags": [
          "deployments"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "const response = await fetch(\n  `https://api.trigger.dev/api/v1/deployments/${version}/promote`,\n  {\n    method: \"POST\",\n    headers: {\n      \"Authorization\": `Bearer ${secretKey}`,\n      \"Content-Type\": \"application/json\",\n    },\n  }\n);\nconst result = await response.json();"
          },
          {
            "lang": "curl",
            "source": "curl -X POST \"https://api.trigger.dev/api/v1/deployments/20250228.1/promote\" \\\n  -H \"Authorization: Bearer tr_dev_sk_1234\" \\\n  -H \"Content-Type: application/json\""
          }
        ]
      }
    }
  },
  "components": {
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/deployments/promote

---

# Get skew protection threshold

> Get the environment's skew protection threshold, each task's own threshold, and the current deployment version.

## OpenAPI

````json v3-openapi GET /api/v1/deployments/skew-protection-threshold
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/deployments/skew-protection-threshold": {
      "get": {
        "x-trigger-access": "read:deployments",
        "operationId": "get_skew_protection_threshold_v1",
        "summary": "Get skew protection threshold",
        "description": "Get the environment's skew protection threshold, each task's own threshold, and the current deployment version.",
        "responses": {
          "200": {
            "description": "The environment's skew protection state",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/SkewProtectionThresholdState"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized. The API key is missing or invalid, or isn't a secret key"
          },
          "403": {
            "description": "The API key can't read deployments"
          }
        },
        "tags": [
          "deployments"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "curl",
            "source": "curl \"https://api.trigger.dev/api/v1/deployments/skew-protection-threshold\" \\\n  -H \"Authorization: Bearer tr_prod_sk_1234\""
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "SkewProtectionThresholdState": {
        "type": "object",
        "properties": {
          "currentVersion": {
            "type": "string",
            "nullable": true,
            "description": "The current deployment's version, or null when nothing is current.",
            "example": "20261109.22"
          },
          "threshold": {
            "description": "The environment's skew protection threshold, or null when none is set.",
            "anyOf": [
              {
                "$ref": "#/components/schemas/SkewProtectionThreshold"
              },
              {
                "type": "null"
              }
            ]
          },
          "tasks": {
            "type": "object",
            "description": "Each task's own skew protection threshold, by task id. Empty when no task has one.",
            "additionalProperties": {
              "$ref": "#/components/schemas/SkewProtectionThreshold"
            }
          }
        }
      },
      "SkewProtectionThreshold": {
        "type": "object",
        "properties": {
          "version": {
            "type": "string",
            "example": "20261109.22"
          },
          "deploymentId": {
            "type": "string",
            "nullable": true,
            "description": "The ID of the deployment with this version.",
            "example": "deployment_exv9bt4gdbuun6mc24iuq"
          },
          "setAt": {
            "type": "string",
            "format": "date-time"
          },
          "setBy": {
            "type": "object",
            "nullable": true,
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "user",
                  "api",
                  "migrated"
                ],
                "description": "`user` from the dashboard, `api` through this API, `migrated` when Trigger.dev set it for you."
              }
            }
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/deployments/get-skew-protection-threshold

---

# Set skew protection threshold

> Set or move the environment's skew protection threshold, or with `task` the threshold of that one task. Sessions on versions before it move to the current deployment the next time they're used. The version must be deployed in this environment and at or below the current deployment. Setting the version that is already the threshold changes nothing. Use a secret key from a deployed environment, such as staging or production. Development environments return 400.

## OpenAPI

````json v3-openapi PUT /api/v1/deployments/skew-protection-threshold
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/deployments/skew-protection-threshold": {
      "put": {
        "x-trigger-access": "write:deployments",
        "operationId": "set_skew_protection_threshold_v1",
        "summary": "Set skew protection threshold",
        "description": "Set or move the environment's skew protection threshold, or with `task` the threshold of that one task. Sessions on versions before it move to the current deployment the next time they're used. The version must be deployed in this environment and at or below the current deployment. Setting the version that is already the threshold changes nothing. Use a secret key from a deployed environment, such as staging or production. Development environments return 400.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "required": [
                  "version"
                ],
                "properties": {
                  "version": {
                    "type": "string",
                    "maxLength": 64,
                    "description": "A deployed version in this environment, at or below the current deployment (e.g. \"20261109.22\")."
                  },
                  "task": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 256,
                    "description": "A task id. The threshold then covers only that task's sessions, and the task must exist in the current deployment. Leave it out to cover every session in the environment."
                  }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "The environment's skew protection state after the change",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/SkewProtectionThresholdState"
                }
              }
            }
          },
          "400": {
            "description": "The version isn't digits and dots or is over 64 characters, `task` is empty or over 256 characters, the body is invalid, or the key belongs to a development environment",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/SkewProtectionThresholdError"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized. The API key is missing or invalid, or isn't a secret key"
          },
          "403": {
            "description": "The API key can't write deployments"
          },
          "404": {
            "description": "No deployed deployment with this version in the environment, or `task` isn't in the current deployment",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/SkewProtectionThresholdError"
                }
              }
            }
          },
          "409": {
            "description": "The version is above the current deployment, the environment has no current deployment, or 50 tasks already have their own threshold",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/SkewProtectionThresholdError"
                }
              }
            }
          }
        },
        "tags": [
          "deployments"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "curl",
            "source": "curl -X PUT \"https://api.trigger.dev/api/v1/deployments/skew-protection-threshold\" \\\n  -H \"Authorization: Bearer tr_prod_sk_1234\" \\\n  -H \"Content-Type: application/json\" \\\n  -d '{\"version\":\"20261109.22\"}'"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "SkewProtectionThresholdState": {
        "type": "object",
        "properties": {
          "currentVersion": {
            "type": "string",
            "nullable": true,
            "description": "The current deployment's version, or null when nothing is current.",
            "example": "20261109.22"
          },
          "threshold": {
            "description": "The environment's skew protection threshold, or null when none is set.",
            "anyOf": [
              {
                "$ref": "#/components/schemas/SkewProtectionThreshold"
              },
              {
                "type": "null"
              }
            ]
          },
          "tasks": {
            "type": "object",
            "description": "Each task's own skew protection threshold, by task id. Empty when no task has one.",
            "additionalProperties": {
              "$ref": "#/components/schemas/SkewProtectionThreshold"
            }
          }
        }
      },
      "SkewProtectionThreshold": {
        "type": "object",
        "properties": {
          "version": {
            "type": "string",
            "example": "20261109.22"
          },
          "deploymentId": {
            "type": "string",
            "nullable": true,
            "description": "The ID of the deployment with this version.",
            "example": "deployment_exv9bt4gdbuun6mc24iuq"
          },
          "setAt": {
            "type": "string",
            "format": "date-time"
          },
          "setBy": {
            "type": "object",
            "nullable": true,
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "user",
                  "api",
                  "migrated"
                ],
                "description": "`user` from the dashboard, `api` through this API, `migrated` when Trigger.dev set it for you."
              }
            }
          }
        }
      },
      "SkewProtectionThresholdError": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "example": "No deployed deployment with version 99999999.1 in this environment."
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/deployments/set-skew-protection-threshold

---

# Clear skew protection threshold

> Clear the environment's skew protection threshold, or with `task` the threshold of that one task. Sessions already moved stay on their new runs; the others keep their versions and stored pins. Clearing a threshold that isn't set changes nothing. Use a secret key from a deployed environment, such as staging or production. Development environments return 400.

## OpenAPI

````json v3-openapi DELETE /api/v1/deployments/skew-protection-threshold
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/deployments/skew-protection-threshold": {
      "delete": {
        "x-trigger-access": "write:deployments",
        "operationId": "clear_skew_protection_threshold_v1",
        "summary": "Clear skew protection threshold",
        "description": "Clear the environment's skew protection threshold, or with `task` the threshold of that one task. Sessions already moved stay on their new runs; the others keep their versions and stored pins. Clearing a threshold that isn't set changes nothing. Use a secret key from a deployed environment, such as staging or production. Development environments return 400.",
        "parameters": [
          {
            "in": "query",
            "name": "task",
            "required": false,
            "schema": {
              "type": "string",
              "minLength": 1,
              "maxLength": 256
            },
            "description": "A task id. Clears that task's own threshold and leaves the environment's. Leave it out to clear the environment's threshold and leave each task's."
          }
        ],
        "responses": {
          "200": {
            "description": "The environment's skew protection state after the change",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/SkewProtectionThresholdState"
                }
              }
            }
          },
          "400": {
            "description": "The key belongs to a development environment, or `task` is empty or over 256 characters",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/SkewProtectionThresholdError"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized. The API key is missing or invalid, or isn't a secret key"
          },
          "403": {
            "description": "The API key can't write deployments"
          }
        },
        "tags": [
          "deployments"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "curl",
            "source": "curl -X DELETE \"https://api.trigger.dev/api/v1/deployments/skew-protection-threshold\" \\\n  -H \"Authorization: Bearer tr_prod_sk_1234\""
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "SkewProtectionThresholdState": {
        "type": "object",
        "properties": {
          "currentVersion": {
            "type": "string",
            "nullable": true,
            "description": "The current deployment's version, or null when nothing is current.",
            "example": "20261109.22"
          },
          "threshold": {
            "description": "The environment's skew protection threshold, or null when none is set.",
            "anyOf": [
              {
                "$ref": "#/components/schemas/SkewProtectionThreshold"
              },
              {
                "type": "null"
              }
            ]
          },
          "tasks": {
            "type": "object",
            "description": "Each task's own skew protection threshold, by task id. Empty when no task has one.",
            "additionalProperties": {
              "$ref": "#/components/schemas/SkewProtectionThreshold"
            }
          }
        }
      },
      "SkewProtectionThreshold": {
        "type": "object",
        "properties": {
          "version": {
            "type": "string",
            "example": "20261109.22"
          },
          "deploymentId": {
            "type": "string",
            "nullable": true,
            "description": "The ID of the deployment with this version.",
            "example": "deployment_exv9bt4gdbuun6mc24iuq"
          },
          "setAt": {
            "type": "string",
            "format": "date-time"
          },
          "setBy": {
            "type": "object",
            "nullable": true,
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "user",
                  "api",
                  "migrated"
                ],
                "description": "`user` from the dashboard, `api` through this API, `migrated` when Trigger.dev set it for you."
              }
            }
          }
        }
      },
      "SkewProtectionThresholdError": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "example": "No deployed deployment with version 99999999.1 in this environment."
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/deployments/clear-skew-protection-threshold

---

# Create a waitpoint token

> Creates a new waitpoint token that can be used to pause a run until an external event completes it. The token includes a `url` which can be called via HTTP POST to complete the waitpoint. Use the token ID with `wait.forToken()` inside a task to pause execution until the token is completed.

## OpenAPI

````json v3-openapi POST /api/v1/waitpoints/tokens
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/waitpoints/tokens": {
      "post": {
        "x-trigger-access": "write:waitpoints",
        "operationId": "create_waitpoint_token_v1",
        "summary": "Create a waitpoint token",
        "description": "Creates a new waitpoint token that can be used to pause a run until an external event completes it. The token includes a `url` which can be called via HTTP POST to complete the waitpoint. Use the token ID with `wait.forToken()` inside a task to pause execution until the token is completed.",
        "requestBody": {
          "required": false,
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/CreateWaitpointTokenRequest"
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Waitpoint token created successfully",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/CreateWaitpointTokenResponse"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized"
          },
          "422": {
            "description": "Unprocessable Entity"
          },
          "500": {
            "description": "Internal Server Error"
          }
        },
        "tags": [
          "waitpoints"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { wait } from \"@trigger.dev/sdk\";\n\nconst token = await wait.createToken({\n  timeout: \"1h\",\n  tags: [\"user:1234567\"],\n});\n\nconsole.log(token.id);  // e.g. \"waitpoint_abc123\"\nconsole.log(token.url); // HTTP callback URL to complete externally"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "CreateWaitpointTokenRequest": {
        "type": "object",
        "properties": {
          "idempotencyKey": {
            "type": "string",
            "description": "An optional idempotency key. If you pass the same key twice before it expires, you will receive the original token back. The returned token may already be completed, in which case `wait.forToken()` will continue immediately.",
            "example": "approval-user-1234567"
          },
          "idempotencyKeyTTL": {
            "type": "string",
            "description": "How long the idempotency key is valid, after which passing the same key creates a new waitpoint. Accepts durations like \"30s\", \"1m\", \"2h\", \"3d\".",
            "example": "1h"
          },
          "timeout": {
            "type": "string",
            "description": "How long to wait before the token times out. When a run is waiting for a timed-out token, `wait.forToken()` returns with `ok: false`. Accepts an ISO 8601 date string or duration shorthand like \"30s\", \"1m\", \"2h\", \"3d\", \"4w\".",
            "example": "1h"
          },
          "tags": {
            "oneOf": [
              {
                "type": "string"
              },
              {
                "type": "array",
                "items": {
                  "type": "string"
                }
              }
            ],
            "description": "Tags to attach to the waitpoint. You can set up to 10 tags, each under 128 characters. We recommend namespacing tags with a prefix like `user:1234567` or `org_9876543`.",
            "example": [
              "user:1234567",
              "org:9876543"
            ]
          }
        }
      },
      "CreateWaitpointTokenResponse": {
        "type": "object",
        "required": [
          "id",
          "isCached",
          "url"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The unique ID of the waitpoint token.",
            "example": "waitpoint_abc123"
          },
          "isCached": {
            "type": "boolean",
            "description": "`true` if an existing token was returned because the same `idempotencyKey` was used within its TTL window."
          },
          "url": {
            "type": "string",
            "description": "An HTTP callback URL. A POST request to this URL (with an optional JSON body) will complete the waitpoint without needing an API key.",
            "example": "https://api.trigger.dev/api/v1/waitpoints/tokens/waitpoint_abc123/callback/abc123hash"
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/waitpoints/create

---

# List waitpoint tokens

> Returns a paginated list of waitpoint tokens for the current environment. Results are ordered by creation date, newest first. Use cursor-based pagination with `page[after]` and `page[before]` to navigate pages.

## OpenAPI

````json v3-openapi GET /api/v1/waitpoints/tokens
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/waitpoints/tokens": {
      "get": {
        "x-trigger-access": "read:waitpoints",
        "operationId": "list_waitpoint_tokens_v1",
        "summary": "List waitpoint tokens",
        "description": "Returns a paginated list of waitpoint tokens for the current environment. Results are ordered by creation date, newest first. Use cursor-based pagination with `page[after]` and `page[before]` to navigate pages.",
        "parameters": [
          {
            "in": "query",
            "name": "page[size]",
            "schema": {
              "type": "integer",
              "minimum": 1,
              "maximum": 100
            },
            "required": false,
            "description": "Number of tokens to return per page (1–100)."
          },
          {
            "in": "query",
            "name": "page[after]",
            "schema": {
              "type": "string"
            },
            "required": false,
            "description": "Return tokens after this cursor (from `pagination.next` in a previous response)."
          },
          {
            "in": "query",
            "name": "page[before]",
            "schema": {
              "type": "string"
            },
            "required": false,
            "description": "Return tokens before this cursor (from `pagination.previous` in a previous response)."
          },
          {
            "in": "query",
            "name": "filter[status]",
            "schema": {
              "type": "string"
            },
            "required": false,
            "description": "Comma-separated list of statuses to filter by. Allowed values: `WAITING`, `COMPLETED`, `TIMED_OUT`.",
            "example": "WAITING,COMPLETED"
          },
          {
            "in": "query",
            "name": "filter[idempotencyKey]",
            "schema": {
              "type": "string"
            },
            "required": false,
            "description": "Filter by idempotency key."
          },
          {
            "in": "query",
            "name": "filter[tags]",
            "schema": {
              "type": "string"
            },
            "required": false,
            "description": "Comma-separated list of tags to filter by.",
            "example": "user:1234567,org:9876543"
          },
          {
            "in": "query",
            "name": "filter[createdAt][period]",
            "schema": {
              "type": "string"
            },
            "required": false,
            "description": "Shorthand time period to filter by creation date (e.g. `1h`, `24h`, `7d`). Cannot be combined with `filter[createdAt][from]` or `filter[createdAt][to]`.",
            "example": "24h"
          },
          {
            "in": "query",
            "name": "filter[createdAt][from]",
            "schema": {
              "type": "string",
              "format": "date-time"
            },
            "required": false,
            "description": "Filter tokens created at or after this ISO 8601 timestamp."
          },
          {
            "in": "query",
            "name": "filter[createdAt][to]",
            "schema": {
              "type": "string",
              "format": "date-time"
            },
            "required": false,
            "description": "Filter tokens created at or before this ISO 8601 timestamp."
          }
        ],
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ListWaitpointTokensResult"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized"
          },
          "422": {
            "description": "Invalid query parameters (e.g. unrecognised status value)"
          },
          "500": {
            "description": "Internal Server Error"
          }
        },
        "tags": [
          "waitpoints"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { wait } from \"@trigger.dev/sdk\";\n\n// Iterate over all tokens (auto-paginated)\nfor await (const token of wait.listTokens()) {\n  console.log(token.id, token.status);\n}\n\n// Filter by status and tags\nfor await (const token of wait.listTokens({\n  status: [\"WAITING\"],\n  tags: [\"user:1234567\"],\n})) {\n  console.log(token.id);\n}"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "ListWaitpointTokensResult": {
        "type": "object",
        "required": [
          "data",
          "pagination"
        ],
        "properties": {
          "data": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/WaitpointTokenObject"
            },
            "description": "An array of waitpoint token objects."
          },
          "pagination": {
            "type": "object",
            "properties": {
              "next": {
                "type": "string",
                "nullable": true,
                "description": "Cursor for the next page. Pass as `page[after]` in the next request.",
                "example": "waitpoint_abc123"
              },
              "previous": {
                "type": "string",
                "nullable": true,
                "description": "Cursor for the previous page. Pass as `page[before]` in the next request.",
                "example": "waitpoint_xyz789"
              }
            }
          }
        }
      },
      "WaitpointTokenObject": {
        "type": "object",
        "required": [
          "id",
          "url",
          "status",
          "tags",
          "createdAt"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The unique ID of the waitpoint token.",
            "example": "waitpoint_abc123"
          },
          "url": {
            "type": "string",
            "description": "An HTTP callback URL. A POST request to this URL (with an optional JSON body) will complete the waitpoint without needing an API key.",
            "example": "https://api.trigger.dev/api/v1/waitpoints/tokens/waitpoint_abc123/callback/abc123hash"
          },
          "status": {
            "type": "string",
            "enum": [
              "WAITING",
              "COMPLETED",
              "TIMED_OUT"
            ],
            "description": "The current status of the waitpoint token."
          },
          "idempotencyKey": {
            "type": "string",
            "nullable": true,
            "description": "The idempotency key used when creating the token, if any."
          },
          "idempotencyKeyExpiresAt": {
            "type": "string",
            "format": "date-time",
            "nullable": true,
            "description": "When the idempotency key expires."
          },
          "timeoutAt": {
            "type": "string",
            "format": "date-time",
            "nullable": true,
            "description": "When the token will time out, if a timeout was set."
          },
          "completedAt": {
            "type": "string",
            "format": "date-time",
            "nullable": true,
            "description": "When the token was completed, if it has been completed."
          },
          "output": {
            "type": "string",
            "nullable": true,
            "description": "The serialized output data passed when completing the token. Only present when `status` is `COMPLETED`."
          },
          "outputType": {
            "type": "string",
            "nullable": true,
            "description": "The content type of the output (e.g. `\"application/json\"`)."
          },
          "outputIsError": {
            "type": "boolean",
            "nullable": true,
            "description": "Whether the output represents an error (e.g. a timeout)."
          },
          "tags": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "description": "Tags attached to the waitpoint."
          },
          "createdAt": {
            "type": "string",
            "format": "date-time",
            "description": "When the waitpoint token was created."
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/waitpoints/list

---

# Retrieve a waitpoint token

> Retrieves a waitpoint token by its ID, including its current status and output if it has been completed.

## OpenAPI

````json v3-openapi GET /api/v1/waitpoints/tokens/{waitpointId}
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/waitpoints/tokens/{waitpointId}": {
      "get": {
        "x-trigger-access": "read:waitpoints",
        "operationId": "retrieve_waitpoint_token_v1",
        "summary": "Retrieve a waitpoint token",
        "description": "Retrieves a waitpoint token by its ID, including its current status and output if it has been completed.",
        "parameters": [
          {
            "in": "path",
            "name": "waitpointId",
            "required": true,
            "schema": {
              "type": "string"
            },
            "description": "The ID of the waitpoint token.",
            "example": "waitpoint_abc123"
          }
        ],
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/WaitpointTokenObject"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized"
          },
          "404": {
            "description": "Waitpoint token not found"
          },
          "500": {
            "description": "Internal Server Error"
          }
        },
        "tags": [
          "waitpoints"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { wait } from \"@trigger.dev/sdk\";\n\nconst token = await wait.retrieveToken(\"waitpoint_abc123\");\n\nconsole.log(token.status); // \"WAITING\" | \"COMPLETED\" | \"TIMED_OUT\"\n\nif (token.status === \"COMPLETED\") {\n  console.log(token.output);\n}"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "WaitpointTokenObject": {
        "type": "object",
        "required": [
          "id",
          "url",
          "status",
          "tags",
          "createdAt"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The unique ID of the waitpoint token.",
            "example": "waitpoint_abc123"
          },
          "url": {
            "type": "string",
            "description": "An HTTP callback URL. A POST request to this URL (with an optional JSON body) will complete the waitpoint without needing an API key.",
            "example": "https://api.trigger.dev/api/v1/waitpoints/tokens/waitpoint_abc123/callback/abc123hash"
          },
          "status": {
            "type": "string",
            "enum": [
              "WAITING",
              "COMPLETED",
              "TIMED_OUT"
            ],
            "description": "The current status of the waitpoint token."
          },
          "idempotencyKey": {
            "type": "string",
            "nullable": true,
            "description": "The idempotency key used when creating the token, if any."
          },
          "idempotencyKeyExpiresAt": {
            "type": "string",
            "format": "date-time",
            "nullable": true,
            "description": "When the idempotency key expires."
          },
          "timeoutAt": {
            "type": "string",
            "format": "date-time",
            "nullable": true,
            "description": "When the token will time out, if a timeout was set."
          },
          "completedAt": {
            "type": "string",
            "format": "date-time",
            "nullable": true,
            "description": "When the token was completed, if it has been completed."
          },
          "output": {
            "type": "string",
            "nullable": true,
            "description": "The serialized output data passed when completing the token. Only present when `status` is `COMPLETED`."
          },
          "outputType": {
            "type": "string",
            "nullable": true,
            "description": "The content type of the output (e.g. `\"application/json\"`)."
          },
          "outputIsError": {
            "type": "boolean",
            "nullable": true,
            "description": "Whether the output represents an error (e.g. a timeout)."
          },
          "tags": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "description": "Tags attached to the waitpoint."
          },
          "createdAt": {
            "type": "string",
            "format": "date-time",
            "description": "When the waitpoint token was created."
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/waitpoints/retrieve

---

# Complete a waitpoint token

> Completes a waitpoint token, unblocking any run that is waiting for it via `wait.forToken()`. An optional `data` payload can be passed and will be returned to the waiting run. If the token is already completed, this is a no-op and returns `success: true`.

This endpoint accepts both secret API keys and short-lived JWTs (public access tokens), making it safe to call from frontend clients.

## OpenAPI

````json v3-openapi POST /api/v1/waitpoints/tokens/{waitpointId}/complete
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/waitpoints/tokens/{waitpointId}/complete": {
      "post": {
        "x-trigger-access": "write:waitpoints",
        "operationId": "complete_waitpoint_token_v1",
        "summary": "Complete a waitpoint token",
        "description": "Completes a waitpoint token, unblocking any run that is waiting for it via `wait.forToken()`. An optional `data` payload can be passed and will be returned to the waiting run. If the token is already completed, this is a no-op and returns `success: true`.\n\nThis endpoint accepts both secret API keys and short-lived JWTs (public access tokens), making it safe to call from frontend clients.",
        "parameters": [
          {
            "in": "path",
            "name": "waitpointId",
            "required": true,
            "schema": {
              "type": "string"
            },
            "description": "The ID of the waitpoint token to complete.",
            "example": "waitpoint_abc123"
          }
        ],
        "requestBody": {
          "required": false,
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/CompleteWaitpointTokenRequest"
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Waitpoint token completed successfully",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/CompleteWaitpointTokenResponse"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized"
          },
          "404": {
            "description": "Waitpoint token not found"
          },
          "500": {
            "description": "Internal Server Error"
          }
        },
        "tags": [
          "waitpoints"
        ],
        "security": [
          {
            "secretKey": []
          },
          {
            "publicAccessToken": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { wait } from \"@trigger.dev/sdk\";\n\n// Complete with data (returned to the waiting run)\nawait wait.completeToken(token, {\n  status: \"approved\",\n  comment: \"Looks good to me!\",\n});\n\n// Complete with no data\nawait wait.completeToken(token, {});"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "CompleteWaitpointTokenRequest": {
        "type": "object",
        "properties": {
          "data": {
            "description": "Any JSON-serializable value to pass back to the run waiting on this token. The data will be returned from `wait.forToken()` as the result payload.",
            "example": {
              "status": "approved",
              "comment": "Looks good to me!"
            }
          }
        }
      },
      "CompleteWaitpointTokenResponse": {
        "type": "object",
        "required": [
          "success"
        ],
        "properties": {
          "success": {
            "type": "boolean",
            "enum": [
              true
            ],
            "description": "Always `true` when the request succeeds."
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      },
      "publicAccessToken": {
        "type": "http",
        "scheme": "bearer",
        "description": "A short-lived JWT scoped to specific resources, returned as `publicAccessToken` from APIs\nsuch as `wait.createToken()` / `POST /api/v1/waitpoints/tokens` and\n`sessions.start()` / `POST /api/v1/sessions`, or minted directly with `auth.createPublicToken()`.\n\nThis token is safe to embed in frontend clients — it can only act on the resources its\nscopes grant (e.g. `read:sessions:{id}`, `write:sessions:{id}`) and cannot be used for any\nother API operations. For session tokens see the [session scopes](/management/authentication#session-scopes).\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/waitpoints/complete

---

# Complete a waitpoint token via HTTP callback

> Completes a waitpoint token using the pre-signed callback URL returned in the `url` field when the token was created. No API key is required — the `callbackHash` in the URL acts as the authentication token.

This is designed to be given directly to external services (e.g. as a webhook URL) so they can unblock a waiting run without needing access to your API key. The entire request body is passed as the output data to the waiting run.

If the token is already completed, this is a no-op and returns `success: true`.

## OpenAPI

```json v3-openapi POST /api/v1/waitpoints/tokens/{waitpointId}/callback/{callbackHash}
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/waitpoints/tokens/{waitpointId}/callback/{callbackHash}": {
      "post": {
        "operationId": "complete_waitpoint_token_callback_v1",
        "summary": "Complete a waitpoint token via HTTP callback",
        "description": "Completes a waitpoint token using the pre-signed callback URL returned in the `url` field when the token was created. No API key is required — the `callbackHash` in the URL acts as the authentication token.\n\nThis is designed to be given directly to external services (e.g. as a webhook URL) so they can unblock a waiting run without needing access to your API key. The entire request body is passed as the output data to the waiting run.\n\nIf the token is already completed, this is a no-op and returns `success: true`.",
        "parameters": [
          {
            "in": "path",
            "name": "waitpointId",
            "required": true,
            "schema": {
              "type": "string"
            },
            "description": "The ID of the waitpoint token.",
            "example": "waitpoint_abc123"
          },
          {
            "in": "path",
            "name": "callbackHash",
            "required": true,
            "schema": {
              "type": "string"
            },
            "description": "The HMAC hash that authenticates the request. This is embedded in the `url` returned when creating the token — do not construct it manually."
          }
        ],
        "requestBody": {
          "required": false,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "description": "Any JSON object. The entire body is passed as the output data to the run waiting on this token. If the body is not valid JSON, an empty object is used.",
                "example": {
                  "status": "approved",
                  "comment": "Looks good to me!"
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Waitpoint token completed successfully",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/CompleteWaitpointTokenResponse"
                }
              }
            }
          },
          "401": {
            "description": "Invalid callback URL or hash mismatch"
          },
          "404": {
            "description": "Waitpoint token not found"
          },
          "405": {
            "description": "Method not allowed"
          },
          "411": {
            "description": "Content-Length header is required"
          },
          "413": {
            "description": "Request body too large"
          },
          "500": {
            "description": "Internal Server Error"
          }
        },
        "tags": [
          "waitpoints"
        ],
        "x-codeSamples": [
          {
            "lang": "Shell",
            "label": "cURL",
            "source": "# The full URL is returned as `url` when you create a token\ncurl -X POST \"https://api.trigger.dev/api/v1/waitpoints/tokens/waitpoint_abc123/callback/abc123hash\" \\\n  -H \"Content-Type: application/json\" \\\n  -d '{\"status\": \"approved\", \"comment\": \"Looks good to me!\"}'"
          },
          {
            "lang": "typescript",
            "source": "import { wait } from \"@trigger.dev/sdk\";\n\n// In your task: create the token and send the URL to an external service\nconst token = await wait.createToken({ timeout: \"1h\" });\n\nawait sendApprovalRequestEmail({\n  callbackUrl: token.url, // give this URL to the external service\n});\n\n// The external service POSTs to token.url to unblock the run\nconst result = await wait.forToken<{ status: string }>(token);"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "CompleteWaitpointTokenResponse": {
        "type": "object",
        "required": [
          "success"
        ],
        "properties": {
          "success": {
            "type": "boolean",
            "enum": [
              true
            ],
            "description": "Always `true` when the request succeeds."
          }
        }
      }
    }
  }
}
```


Source: https://trigger.dev/docs/management/waitpoints/complete-callback

---

# Create session

> Create a Session and trigger its first run in one atomic call. A Session is the durable identity for a bi-directional stream of records (the `.in` and `.out` channels) that survives across the runs processing it.

Idempotent on `externalId` within an environment. Calling create again with an `externalId` that already maps to an open session returns the existing session with `isCached: true` and `201` becomes `200`. Reusing an `externalId` whose session is already closed or expired returns `409`.

Authorize with a secret key, or a public token carrying `write:sessions` for the session you are creating.

## OpenAPI

````json v3-openapi POST /api/v1/sessions
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/sessions": {
      "post": {
        "x-trigger-access": "trigger:tasks",
        "operationId": "create_session_v1",
        "summary": "Create a session",
        "description": "Create a Session and trigger its first run in one atomic call. A Session is the durable identity for a bi-directional stream of records (the `.in` and `.out` channels) that survives across the runs processing it.\n\nIdempotent on `externalId` within an environment. Calling create again with an `externalId` that already maps to an open session returns the existing session with `isCached: true` and `201` becomes `200`. Reusing an `externalId` whose session is already closed or expired returns `409`.\n\nAuthorize with a secret key, or a public token carrying `write:sessions` for the session you are creating.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/CreateSessionRequestBody"
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "An open session already existed for this `externalId`. The existing session is returned with `isCached: true`.",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/CreatedSessionResponseBody"
                }
              }
            }
          },
          "201": {
            "description": "Session created and its first run triggered.",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/CreatedSessionResponseBody"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized"
          },
          "409": {
            "description": "An `externalId` was reused, but its session is already closed or expired. Closed and expired sessions cannot be reopened.",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorResponse"
                }
              }
            }
          },
          "422": {
            "description": "Validation failed — for example the request body exceeds 32KB, or `externalId` starts with the reserved `session_` prefix.",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorWithDetailsResponse"
                }
              }
            }
          }
        },
        "tags": [
          "sessions"
        ],
        "security": [
          {
            "secretKey": []
          },
          {
            "publicAccessToken": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "label": "Start a session",
            "source": "import { sessions } from \"@trigger.dev/sdk\";\n\nconst { id, runId, publicAccessToken, isCached } = await sessions.start({\n  type: \"chat.agent\",\n  externalId: chatId,\n  taskIdentifier: \"my-chat\",\n  triggerConfig: {\n    basePayload: { chatId },\n    tags: [`chat:${chatId}`],\n  },\n});\n\nconsole.log(id);       // e.g. \"session_abc123\"\nconsole.log(runId);    // the first run, e.g. \"run_def456\"\nconsole.log(isCached); // false on a brand-new session"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "CreateSessionRequestBody": {
        "type": "object",
        "description": "Body for `POST /api/v1/sessions`. The whole body must be 32KB or smaller.",
        "required": [
          "type",
          "taskIdentifier",
          "triggerConfig"
        ],
        "properties": {
          "type": {
            "type": "string",
            "minLength": 1,
            "maxLength": 64,
            "description": "Free-form discriminator for the session, e.g. `chat.agent`. Not validated against an enum.",
            "example": "chat.agent"
          },
          "taskIdentifier": {
            "type": "string",
            "minLength": 1,
            "maxLength": 128,
            "description": "The task this session triggers runs against.",
            "example": "my-chat"
          },
          "triggerConfig": {
            "$ref": "#/components/schemas/SessionTriggerConfig"
          },
          "externalId": {
            "type": "string",
            "minLength": 1,
            "maxLength": 256,
            "description": "Your stable identity for the session, unique per environment. Cannot start with the reserved `session_` prefix. Reusing an `externalId` makes create idempotent; reusing one whose session is closed or expired returns `409`.",
            "example": "chat_1234"
          },
          "tags": {
            "type": "array",
            "maxItems": 10,
            "items": {
              "type": "string",
              "maxLength": 128
            },
            "description": "Up to 10 tags on the session row, for dashboard filtering."
          },
          "metadata": {
            "type": "object",
            "additionalProperties": true,
            "description": "Arbitrary JSON metadata."
          },
          "expiresAt": {
            "type": "string",
            "format": "date-time",
            "description": "Absolute expiry timestamp for retention."
          }
        }
      },
      "SessionTriggerConfig": {
        "type": "object",
        "description": "Trigger options applied to every run a session schedules. `basePayload` is the wire payload merged into each run; the remaining fields map onto the standard trigger options.",
        "required": [
          "basePayload"
        ],
        "properties": {
          "basePayload": {
            "type": "object",
            "additionalProperties": true,
            "description": "Base payload passed to every run this session triggers. For `chat.agent` this carries `{ chatId, ...clientData }`."
          },
          "machine": {
            "type": "string",
            "description": "Machine preset for each run, e.g. `small-1x`.",
            "example": "small-1x"
          },
          "queue": {
            "type": "string",
            "maxLength": 128,
            "description": "Queue to schedule runs on."
          },
          "tags": {
            "type": "array",
            "maxItems": 5,
            "items": {
              "type": "string",
              "maxLength": 128
            },
            "description": "Tags applied to every run this session triggers."
          },
          "maxAttempts": {
            "type": "integer",
            "minimum": 1,
            "maximum": 10,
            "description": "Maximum retry attempts per run."
          },
          "maxDuration": {
            "type": "integer",
            "minimum": 1,
            "description": "Per-run wall-clock cap in seconds."
          },
          "lockToVersion": {
            "type": "string",
            "description": "Pin every run to a specific worker version.",
            "example": "20240523.1"
          },
          "region": {
            "type": "string",
            "description": "Region to schedule runs in."
          },
          "idleTimeoutInSeconds": {
            "type": "integer",
            "minimum": 1,
            "maximum": 3600,
            "description": "Idle timeout surfaced to `chat.agent` via the wire payload."
          }
        }
      },
      "CreatedSessionResponseBody": {
        "allOf": [
          {
            "$ref": "#/components/schemas/SessionObject"
          },
          {
            "type": "object",
            "required": [
              "runId",
              "publicAccessToken",
              "isCached"
            ],
            "properties": {
              "runId": {
                "type": "string",
                "description": "Friendly ID of the first run triggered alongside the session.",
                "example": "run_def456"
              },
              "publicAccessToken": {
                "type": "string",
                "description": "Session-scoped public access token carrying `read:sessions:{key}` and `write:sessions:{key}`. Default TTL is 1 hour. Safe to pass to frontend clients."
              },
              "isCached": {
                "type": "boolean",
                "description": "`true` if an open session already existed for this `externalId` (idempotent upsert), `false` if newly created."
              }
            }
          }
        ]
      },
      "SessionObject": {
        "type": "object",
        "description": "A session row.",
        "required": [
          "id",
          "type",
          "taskIdentifier",
          "tags",
          "createdAt",
          "updatedAt"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The session's friendly ID, prefixed with `session_`.",
            "example": "session_abc123"
          },
          "externalId": {
            "type": "string",
            "nullable": true,
            "description": "Your stable identity for the session, if one was set.",
            "example": "chat_1234"
          },
          "type": {
            "type": "string",
            "description": "The session type discriminator.",
            "example": "chat.agent"
          },
          "taskIdentifier": {
            "type": "string",
            "description": "The task this session triggers runs against.",
            "example": "my-chat"
          },
          "triggerConfig": {
            "$ref": "#/components/schemas/SessionTriggerConfig"
          },
          "currentRunId": {
            "type": "string",
            "nullable": true,
            "description": "Friendly ID of the live run for this session, if any. Prefixed with `run_`. Omitted on list rows.",
            "example": "run_def456"
          },
          "tags": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "description": "Tags on the session row.",
            "example": [
              "chat:1234"
            ]
          },
          "metadata": {
            "type": "object",
            "additionalProperties": true,
            "nullable": true,
            "description": "Arbitrary JSON metadata, or `null` if unset."
          },
          "closedAt": {
            "type": "string",
            "format": "date-time",
            "nullable": true,
            "description": "When the session was closed, or `null` if open."
          },
          "closedReason": {
            "type": "string",
            "nullable": true,
            "description": "The optional reason recorded when the session was closed."
          },
          "expiresAt": {
            "type": "string",
            "format": "date-time",
            "nullable": true,
            "description": "The session's retention deadline, or `null` if none."
          },
          "createdAt": {
            "type": "string",
            "format": "date-time"
          },
          "updatedAt": {
            "type": "string",
            "format": "date-time"
          }
        }
      },
      "ErrorResponse": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "example": "Something went wrong"
          }
        },
        "required": [
          "error"
        ]
      },
      "ErrorWithDetailsResponse": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "example": "Query Error"
          },
          "details": {
            "type": "array",
            "items": {
              "type": "object",
              "required": [
                "code",
                "message"
              ],
              "properties": {
                "code": {
                  "type": "string",
                  "description": "The error code",
                  "example": "custom"
                },
                "message": {
                  "type": "string",
                  "description": "The error message",
                  "example": "Invalid status values: FOOBAR"
                },
                "path": {
                  "type": "array",
                  "items": {
                    "type": "string"
                  },
                  "description": "The relevant path in the request",
                  "example": [
                    "filter[status]"
                  ]
                }
              }
            }
          }
        },
        "required": [
          "error"
        ]
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      },
      "publicAccessToken": {
        "type": "http",
        "scheme": "bearer",
        "description": "A short-lived JWT scoped to specific resources, returned as `publicAccessToken` from APIs\nsuch as `wait.createToken()` / `POST /api/v1/waitpoints/tokens` and\n`sessions.start()` / `POST /api/v1/sessions`, or minted directly with `auth.createPublicToken()`.\n\nThis token is safe to embed in frontend clients — it can only act on the resources its\nscopes grant (e.g. `read:sessions:{id}`, `write:sessions:{id}`) and cannot be used for any\nother API operations. For session tokens see the [session scopes](/management/authentication#session-scopes).\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/sessions/create

---

# List sessions

> List sessions in the current environment, newest first. Filter by type, tags, task identifier, external id, status, and creation window. Use cursor-based pagination with `page[after]` and `page[before]` to navigate pages.

List rows omit `triggerConfig`; retrieve a single session to read it.

## OpenAPI

````json v3-openapi GET /api/v1/sessions
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/sessions": {
      "get": {
        "x-trigger-access": "read:sessions",
        "operationId": "list_sessions_v1",
        "summary": "List sessions",
        "description": "List sessions in the current environment, newest first. Filter by type, tags, task identifier, external id, status, and creation window. Use cursor-based pagination with `page[after]` and `page[before]` to navigate pages.\n\nList rows omit `triggerConfig`; retrieve a single session to read it.",
        "parameters": [
          {
            "$ref": "#/components/parameters/sessionsCursorPagination"
          },
          {
            "$ref": "#/components/parameters/sessionsFilter"
          }
        ],
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ListSessionsResult"
                }
              }
            }
          },
          "400": {
            "description": "Invalid query parameters",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorWithDetailsResponse"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          }
        },
        "tags": [
          "sessions"
        ],
        "security": [
          {
            "secretKey": []
          },
          {
            "publicAccessToken": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "label": "List sessions",
            "source": "import { sessions } from \"@trigger.dev/sdk\";\n\nfor await (const session of sessions.list({\n  type: \"chat.agent\",\n  status: \"ACTIVE\",\n  limit: 50,\n})) {\n  console.log(session.id, session.externalId, session.createdAt);\n}"
          }
        ]
      }
    }
  },
  "components": {
    "parameters": {
      "sessionsCursorPagination": {
        "in": "query",
        "name": "page",
        "style": "deepObject",
        "explode": true,
        "description": "Paginate the results. Specify the number of sessions per page, and the ID of the session to start the page after or before.\n\nFor object fields like `page`, use the \"form\" encoding style. For example, to get the next page, use `page[after]=session_1234`.\n",
        "schema": {
          "type": "object",
          "properties": {
            "size": {
              "type": "integer",
              "maximum": 100,
              "minimum": 1,
              "default": 20,
              "description": "Number of sessions per page. Maximum is 100."
            },
            "after": {
              "type": "string",
              "description": "The ID of the session to start the page after. Sets the pagination direction to forward."
            },
            "before": {
              "type": "string",
              "description": "The ID of the session to start the page before. Sets the pagination direction to backward."
            }
          }
        }
      },
      "sessionsFilter": {
        "in": "query",
        "name": "filter",
        "style": "deepObject",
        "explode": true,
        "description": "Use this parameter to filter the sessions. You can filter by type, tags, task identifier, external id, status, and created at.\n\nFor array fields, you can provide multiple values to filter by using a comma-separated list. For example, to get ACTIVE and CLOSED sessions, you can use `filter[status]=ACTIVE,CLOSED`.\n\nFor object fields, you should use the \"form\" encoding style. For example, to filter by the period, you can use `filter[createdAt][period]=1d`.\n",
        "schema": {
          "$ref": "#/components/schemas/SessionsFilter"
        }
      }
    },
    "schemas": {
      "SessionsFilter": {
        "type": "object",
        "properties": {
          "type": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "description": "The session type(s) to filter by.",
            "example": [
              "chat.agent"
            ]
          },
          "tags": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "description": "The tags to filter by."
          },
          "taskIdentifier": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "description": "The task identifier(s) to filter by."
          },
          "externalId": {
            "type": "string",
            "description": "Exact match on your `externalId`."
          },
          "status": {
            "type": "array",
            "items": {
              "type": "string",
              "enum": [
                "ACTIVE",
                "CLOSED",
                "EXPIRED"
              ]
            },
            "description": "The lifecycle status(es) to filter by."
          },
          "createdAt": {
            "type": "object",
            "properties": {
              "from": {
                "type": "integer",
                "format": "int64",
                "description": "The start of the window, as a Unix timestamp in milliseconds.",
                "example": 1735689600000
              },
              "to": {
                "type": "integer",
                "format": "int64",
                "description": "The end of the window, as a Unix timestamp in milliseconds.",
                "example": 1735776000000
              },
              "period": {
                "type": "string",
                "description": "The period to filter the sessions by.",
                "example": "1d"
              }
            }
          }
        }
      },
      "ListSessionsResult": {
        "type": "object",
        "properties": {
          "data": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/SessionObject"
            }
          },
          "pagination": {
            "type": "object",
            "properties": {
              "next": {
                "type": "string",
                "description": "The session ID to start the next page after. Pass it as the `page[after]` parameter on the next request.",
                "example": "session_abc123"
              },
              "previous": {
                "type": "string",
                "description": "The session ID to start the previous page before. Pass it as the `page[before]` parameter on the next request.",
                "example": "session_xyz789"
              }
            }
          }
        }
      },
      "SessionObject": {
        "type": "object",
        "description": "A session row.",
        "required": [
          "id",
          "type",
          "taskIdentifier",
          "tags",
          "createdAt",
          "updatedAt"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The session's friendly ID, prefixed with `session_`.",
            "example": "session_abc123"
          },
          "externalId": {
            "type": "string",
            "nullable": true,
            "description": "Your stable identity for the session, if one was set.",
            "example": "chat_1234"
          },
          "type": {
            "type": "string",
            "description": "The session type discriminator.",
            "example": "chat.agent"
          },
          "taskIdentifier": {
            "type": "string",
            "description": "The task this session triggers runs against.",
            "example": "my-chat"
          },
          "triggerConfig": {
            "$ref": "#/components/schemas/SessionTriggerConfig"
          },
          "currentRunId": {
            "type": "string",
            "nullable": true,
            "description": "Friendly ID of the live run for this session, if any. Prefixed with `run_`. Omitted on list rows.",
            "example": "run_def456"
          },
          "tags": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "description": "Tags on the session row.",
            "example": [
              "chat:1234"
            ]
          },
          "metadata": {
            "type": "object",
            "additionalProperties": true,
            "nullable": true,
            "description": "Arbitrary JSON metadata, or `null` if unset."
          },
          "closedAt": {
            "type": "string",
            "format": "date-time",
            "nullable": true,
            "description": "When the session was closed, or `null` if open."
          },
          "closedReason": {
            "type": "string",
            "nullable": true,
            "description": "The optional reason recorded when the session was closed."
          },
          "expiresAt": {
            "type": "string",
            "format": "date-time",
            "nullable": true,
            "description": "The session's retention deadline, or `null` if none."
          },
          "createdAt": {
            "type": "string",
            "format": "date-time"
          },
          "updatedAt": {
            "type": "string",
            "format": "date-time"
          }
        }
      },
      "SessionTriggerConfig": {
        "type": "object",
        "description": "Trigger options applied to every run a session schedules. `basePayload` is the wire payload merged into each run; the remaining fields map onto the standard trigger options.",
        "required": [
          "basePayload"
        ],
        "properties": {
          "basePayload": {
            "type": "object",
            "additionalProperties": true,
            "description": "Base payload passed to every run this session triggers. For `chat.agent` this carries `{ chatId, ...clientData }`."
          },
          "machine": {
            "type": "string",
            "description": "Machine preset for each run, e.g. `small-1x`.",
            "example": "small-1x"
          },
          "queue": {
            "type": "string",
            "maxLength": 128,
            "description": "Queue to schedule runs on."
          },
          "tags": {
            "type": "array",
            "maxItems": 5,
            "items": {
              "type": "string",
              "maxLength": 128
            },
            "description": "Tags applied to every run this session triggers."
          },
          "maxAttempts": {
            "type": "integer",
            "minimum": 1,
            "maximum": 10,
            "description": "Maximum retry attempts per run."
          },
          "maxDuration": {
            "type": "integer",
            "minimum": 1,
            "description": "Per-run wall-clock cap in seconds."
          },
          "lockToVersion": {
            "type": "string",
            "description": "Pin every run to a specific worker version.",
            "example": "20240523.1"
          },
          "region": {
            "type": "string",
            "description": "Region to schedule runs in."
          },
          "idleTimeoutInSeconds": {
            "type": "integer",
            "minimum": 1,
            "maximum": 3600,
            "description": "Idle timeout surfaced to `chat.agent` via the wire payload."
          }
        }
      },
      "ErrorWithDetailsResponse": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "example": "Query Error"
          },
          "details": {
            "type": "array",
            "items": {
              "type": "object",
              "required": [
                "code",
                "message"
              ],
              "properties": {
                "code": {
                  "type": "string",
                  "description": "The error code",
                  "example": "custom"
                },
                "message": {
                  "type": "string",
                  "description": "The error message",
                  "example": "Invalid status values: FOOBAR"
                },
                "path": {
                  "type": "array",
                  "items": {
                    "type": "string"
                  },
                  "description": "The relevant path in the request",
                  "example": [
                    "filter[status]"
                  ]
                }
              }
            }
          }
        },
        "required": [
          "error"
        ]
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      },
      "publicAccessToken": {
        "type": "http",
        "scheme": "bearer",
        "description": "A short-lived JWT scoped to specific resources, returned as `publicAccessToken` from APIs\nsuch as `wait.createToken()` / `POST /api/v1/waitpoints/tokens` and\n`sessions.start()` / `POST /api/v1/sessions`, or minted directly with `auth.createPublicToken()`.\n\nThis token is safe to embed in frontend clients — it can only act on the resources its\nscopes grant (e.g. `read:sessions:{id}`, `write:sessions:{id}`) and cannot be used for any\nother API operations. For session tokens see the [session scopes](/management/authentication#session-scopes).\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/sessions/list

---

# Retrieve session

> Retrieve a single session by its friendly id (`session_…`) or your `externalId`. The response includes `triggerConfig` and the friendly `currentRunId` of the live run, if any.

## OpenAPI

````json v3-openapi GET /api/v1/sessions/{session}
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/sessions/{session}": {
      "parameters": [
        {
          "$ref": "#/components/parameters/session"
        }
      ],
      "get": {
        "x-trigger-access": "read:sessions",
        "operationId": "retrieve_session_v1",
        "summary": "Retrieve a session",
        "description": "Retrieve a single session by its friendly id (`session_…`) or your `externalId`. The response includes `triggerConfig` and the friendly `currentRunId` of the live run, if any.",
        "responses": {
          "200": {
            "description": "Successful request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/SessionObject"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          },
          "404": {
            "description": "Session not found"
          }
        },
        "tags": [
          "sessions"
        ],
        "security": [
          {
            "secretKey": []
          },
          {
            "publicAccessToken": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "label": "Retrieve a session",
            "source": "import { sessions } from \"@trigger.dev/sdk\";\n\nconst session = await sessions.retrieve(chatId);\n\nconsole.log(session.currentRunId, session.tags, session.closedAt);"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "SessionObject": {
        "type": "object",
        "description": "A session row.",
        "required": [
          "id",
          "type",
          "taskIdentifier",
          "tags",
          "createdAt",
          "updatedAt"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The session's friendly ID, prefixed with `session_`.",
            "example": "session_abc123"
          },
          "externalId": {
            "type": "string",
            "nullable": true,
            "description": "Your stable identity for the session, if one was set.",
            "example": "chat_1234"
          },
          "type": {
            "type": "string",
            "description": "The session type discriminator.",
            "example": "chat.agent"
          },
          "taskIdentifier": {
            "type": "string",
            "description": "The task this session triggers runs against.",
            "example": "my-chat"
          },
          "triggerConfig": {
            "$ref": "#/components/schemas/SessionTriggerConfig"
          },
          "currentRunId": {
            "type": "string",
            "nullable": true,
            "description": "Friendly ID of the live run for this session, if any. Prefixed with `run_`. Omitted on list rows.",
            "example": "run_def456"
          },
          "tags": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "description": "Tags on the session row.",
            "example": [
              "chat:1234"
            ]
          },
          "metadata": {
            "type": "object",
            "additionalProperties": true,
            "nullable": true,
            "description": "Arbitrary JSON metadata, or `null` if unset."
          },
          "closedAt": {
            "type": "string",
            "format": "date-time",
            "nullable": true,
            "description": "When the session was closed, or `null` if open."
          },
          "closedReason": {
            "type": "string",
            "nullable": true,
            "description": "The optional reason recorded when the session was closed."
          },
          "expiresAt": {
            "type": "string",
            "format": "date-time",
            "nullable": true,
            "description": "The session's retention deadline, or `null` if none."
          },
          "createdAt": {
            "type": "string",
            "format": "date-time"
          },
          "updatedAt": {
            "type": "string",
            "format": "date-time"
          }
        }
      },
      "SessionTriggerConfig": {
        "type": "object",
        "description": "Trigger options applied to every run a session schedules. `basePayload` is the wire payload merged into each run; the remaining fields map onto the standard trigger options.",
        "required": [
          "basePayload"
        ],
        "properties": {
          "basePayload": {
            "type": "object",
            "additionalProperties": true,
            "description": "Base payload passed to every run this session triggers. For `chat.agent` this carries `{ chatId, ...clientData }`."
          },
          "machine": {
            "type": "string",
            "description": "Machine preset for each run, e.g. `small-1x`.",
            "example": "small-1x"
          },
          "queue": {
            "type": "string",
            "maxLength": 128,
            "description": "Queue to schedule runs on."
          },
          "tags": {
            "type": "array",
            "maxItems": 5,
            "items": {
              "type": "string",
              "maxLength": 128
            },
            "description": "Tags applied to every run this session triggers."
          },
          "maxAttempts": {
            "type": "integer",
            "minimum": 1,
            "maximum": 10,
            "description": "Maximum retry attempts per run."
          },
          "maxDuration": {
            "type": "integer",
            "minimum": 1,
            "description": "Per-run wall-clock cap in seconds."
          },
          "lockToVersion": {
            "type": "string",
            "description": "Pin every run to a specific worker version.",
            "example": "20240523.1"
          },
          "region": {
            "type": "string",
            "description": "Region to schedule runs in."
          },
          "idleTimeoutInSeconds": {
            "type": "integer",
            "minimum": 1,
            "maximum": 3600,
            "description": "Idle timeout surfaced to `chat.agent` via the wire payload."
          }
        }
      }
    },
    "parameters": {
      "session": {
        "in": "path",
        "name": "session",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The session's friendly ID (`session_…`) or your `externalId`. The server disambiguates by the `session_` prefix.",
        "example": "session_abc123"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      },
      "publicAccessToken": {
        "type": "http",
        "scheme": "bearer",
        "description": "A short-lived JWT scoped to specific resources, returned as `publicAccessToken` from APIs\nsuch as `wait.createToken()` / `POST /api/v1/waitpoints/tokens` and\n`sessions.start()` / `POST /api/v1/sessions`, or minted directly with `auth.createPublicToken()`.\n\nThis token is safe to embed in frontend clients — it can only act on the resources its\nscopes grant (e.g. `read:sessions:{id}`, `write:sessions:{id}`) and cannot be used for any\nother API operations. For session tokens see the [session scopes](/management/authentication#session-scopes).\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/sessions/retrieve

---

# Update session

> Update a session's `tags` or `metadata`. Pass `metadata: null` to clear it.

Requires a secret key — a session public token cannot update a session. `externalId` is read-only after create: it cannot be changed or cleared. Sending a value different from the current one (including `null` when one is set) returns `422`; sending the same value is accepted as a no-op.

## OpenAPI

````json v3-openapi PATCH /api/v1/sessions/{session}
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/sessions/{session}": {
      "parameters": [
        {
          "$ref": "#/components/parameters/session"
        }
      ],
      "patch": {
        "x-trigger-access": "admin:sessions",
        "operationId": "update_session_v1",
        "summary": "Update a session",
        "description": "Update a session's `tags` or `metadata`. Pass `metadata: null` to clear it.\n\nRequires a secret key — a session public token cannot update a session. `externalId` is read-only after create: it cannot be changed or cleared. Sending a value different from the current one (including `null` when one is set) returns `422`; sending the same value is accepted as a no-op.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/UpdateSessionRequestBody"
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Session updated successfully",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/SessionObject"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          },
          "404": {
            "description": "Session not found"
          },
          "422": {
            "description": "Validation failed — for example an attempt to change `externalId` to a different value, or a body exceeding 32KB.",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ErrorWithDetailsResponse"
                }
              }
            }
          }
        },
        "tags": [
          "sessions"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "label": "Update a session",
            "source": "import { sessions } from \"@trigger.dev/sdk\";\n\nconst session = await sessions.update(chatId, {\n  tags: [\"priority\"],\n  metadata: { lastSeenBy: \"support\" },\n});"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "UpdateSessionRequestBody": {
        "type": "object",
        "description": "Body for `PATCH /api/v1/sessions/{session}`. The whole body must be 32KB or smaller. Every field is optional; omitted fields are left unchanged.",
        "properties": {
          "tags": {
            "type": "array",
            "maxItems": 10,
            "items": {
              "type": "string",
              "maxLength": 128
            },
            "description": "Replaces the tags on the session row."
          },
          "metadata": {
            "type": "object",
            "additionalProperties": true,
            "nullable": true,
            "description": "Replaces the metadata. Pass `null` to clear it."
          },
          "externalId": {
            "type": "string",
            "nullable": true,
            "minLength": 1,
            "maxLength": 256,
            "description": "Read-only after create: cannot be changed or cleared. Sending a value different from the current one (including `null` when one is set) returns `422`; sending the same value is idempotent."
          }
        }
      },
      "SessionObject": {
        "type": "object",
        "description": "A session row.",
        "required": [
          "id",
          "type",
          "taskIdentifier",
          "tags",
          "createdAt",
          "updatedAt"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The session's friendly ID, prefixed with `session_`.",
            "example": "session_abc123"
          },
          "externalId": {
            "type": "string",
            "nullable": true,
            "description": "Your stable identity for the session, if one was set.",
            "example": "chat_1234"
          },
          "type": {
            "type": "string",
            "description": "The session type discriminator.",
            "example": "chat.agent"
          },
          "taskIdentifier": {
            "type": "string",
            "description": "The task this session triggers runs against.",
            "example": "my-chat"
          },
          "triggerConfig": {
            "$ref": "#/components/schemas/SessionTriggerConfig"
          },
          "currentRunId": {
            "type": "string",
            "nullable": true,
            "description": "Friendly ID of the live run for this session, if any. Prefixed with `run_`. Omitted on list rows.",
            "example": "run_def456"
          },
          "tags": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "description": "Tags on the session row.",
            "example": [
              "chat:1234"
            ]
          },
          "metadata": {
            "type": "object",
            "additionalProperties": true,
            "nullable": true,
            "description": "Arbitrary JSON metadata, or `null` if unset."
          },
          "closedAt": {
            "type": "string",
            "format": "date-time",
            "nullable": true,
            "description": "When the session was closed, or `null` if open."
          },
          "closedReason": {
            "type": "string",
            "nullable": true,
            "description": "The optional reason recorded when the session was closed."
          },
          "expiresAt": {
            "type": "string",
            "format": "date-time",
            "nullable": true,
            "description": "The session's retention deadline, or `null` if none."
          },
          "createdAt": {
            "type": "string",
            "format": "date-time"
          },
          "updatedAt": {
            "type": "string",
            "format": "date-time"
          }
        }
      },
      "SessionTriggerConfig": {
        "type": "object",
        "description": "Trigger options applied to every run a session schedules. `basePayload` is the wire payload merged into each run; the remaining fields map onto the standard trigger options.",
        "required": [
          "basePayload"
        ],
        "properties": {
          "basePayload": {
            "type": "object",
            "additionalProperties": true,
            "description": "Base payload passed to every run this session triggers. For `chat.agent` this carries `{ chatId, ...clientData }`."
          },
          "machine": {
            "type": "string",
            "description": "Machine preset for each run, e.g. `small-1x`.",
            "example": "small-1x"
          },
          "queue": {
            "type": "string",
            "maxLength": 128,
            "description": "Queue to schedule runs on."
          },
          "tags": {
            "type": "array",
            "maxItems": 5,
            "items": {
              "type": "string",
              "maxLength": 128
            },
            "description": "Tags applied to every run this session triggers."
          },
          "maxAttempts": {
            "type": "integer",
            "minimum": 1,
            "maximum": 10,
            "description": "Maximum retry attempts per run."
          },
          "maxDuration": {
            "type": "integer",
            "minimum": 1,
            "description": "Per-run wall-clock cap in seconds."
          },
          "lockToVersion": {
            "type": "string",
            "description": "Pin every run to a specific worker version.",
            "example": "20240523.1"
          },
          "region": {
            "type": "string",
            "description": "Region to schedule runs in."
          },
          "idleTimeoutInSeconds": {
            "type": "integer",
            "minimum": 1,
            "maximum": 3600,
            "description": "Idle timeout surfaced to `chat.agent` via the wire payload."
          }
        }
      },
      "ErrorWithDetailsResponse": {
        "type": "object",
        "properties": {
          "error": {
            "type": "string",
            "example": "Query Error"
          },
          "details": {
            "type": "array",
            "items": {
              "type": "object",
              "required": [
                "code",
                "message"
              ],
              "properties": {
                "code": {
                  "type": "string",
                  "description": "The error code",
                  "example": "custom"
                },
                "message": {
                  "type": "string",
                  "description": "The error message",
                  "example": "Invalid status values: FOOBAR"
                },
                "path": {
                  "type": "array",
                  "items": {
                    "type": "string"
                  },
                  "description": "The relevant path in the request",
                  "example": [
                    "filter[status]"
                  ]
                }
              }
            }
          }
        },
        "required": [
          "error"
        ]
      }
    },
    "parameters": {
      "session": {
        "in": "path",
        "name": "session",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The session's friendly ID (`session_…`) or your `externalId`. The server disambiguates by the `session_` prefix.",
        "example": "session_abc123"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/sessions/update

---

# Close session

> Close a session. Closing is terminal and idempotent — closing an already-closed session returns the existing row unchanged. A closed session cannot be reopened, and reusing its `externalId` on create returns `409`.

Requires a secret key — a session public token cannot close a session.

## OpenAPI

````json v3-openapi POST /api/v1/sessions/{session}/close
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/sessions/{session}/close": {
      "parameters": [
        {
          "$ref": "#/components/parameters/session"
        }
      ],
      "post": {
        "x-trigger-access": "admin:sessions",
        "operationId": "close_session_v1",
        "summary": "Close a session",
        "description": "Close a session. Closing is terminal and idempotent — closing an already-closed session returns the existing row unchanged. A closed session cannot be reopened, and reusing its `externalId` on create returns `409`.\n\nRequires a secret key — a session public token cannot close a session.",
        "requestBody": {
          "required": false,
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/CloseSessionRequestBody"
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Session closed successfully. Returns the session row.",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/SessionObject"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized request"
          },
          "404": {
            "description": "Session not found"
          }
        },
        "tags": [
          "sessions"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "label": "Close a session",
            "source": "import { sessions } from \"@trigger.dev/sdk\";\n\nawait sessions.close(chatId, { reason: \"user signed out\" });"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "CloseSessionRequestBody": {
        "type": "object",
        "description": "Body for `POST /api/v1/sessions/{session}/close`. Up to 1KB.",
        "properties": {
          "reason": {
            "type": "string",
            "maxLength": 256,
            "description": "Optional reason recorded on the session row.",
            "example": "user signed out"
          }
        }
      },
      "SessionObject": {
        "type": "object",
        "description": "A session row.",
        "required": [
          "id",
          "type",
          "taskIdentifier",
          "tags",
          "createdAt",
          "updatedAt"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The session's friendly ID, prefixed with `session_`.",
            "example": "session_abc123"
          },
          "externalId": {
            "type": "string",
            "nullable": true,
            "description": "Your stable identity for the session, if one was set.",
            "example": "chat_1234"
          },
          "type": {
            "type": "string",
            "description": "The session type discriminator.",
            "example": "chat.agent"
          },
          "taskIdentifier": {
            "type": "string",
            "description": "The task this session triggers runs against.",
            "example": "my-chat"
          },
          "triggerConfig": {
            "$ref": "#/components/schemas/SessionTriggerConfig"
          },
          "currentRunId": {
            "type": "string",
            "nullable": true,
            "description": "Friendly ID of the live run for this session, if any. Prefixed with `run_`. Omitted on list rows.",
            "example": "run_def456"
          },
          "tags": {
            "type": "array",
            "items": {
              "type": "string"
            },
            "description": "Tags on the session row.",
            "example": [
              "chat:1234"
            ]
          },
          "metadata": {
            "type": "object",
            "additionalProperties": true,
            "nullable": true,
            "description": "Arbitrary JSON metadata, or `null` if unset."
          },
          "closedAt": {
            "type": "string",
            "format": "date-time",
            "nullable": true,
            "description": "When the session was closed, or `null` if open."
          },
          "closedReason": {
            "type": "string",
            "nullable": true,
            "description": "The optional reason recorded when the session was closed."
          },
          "expiresAt": {
            "type": "string",
            "format": "date-time",
            "nullable": true,
            "description": "The session's retention deadline, or `null` if none."
          },
          "createdAt": {
            "type": "string",
            "format": "date-time"
          },
          "updatedAt": {
            "type": "string",
            "format": "date-time"
          }
        }
      },
      "SessionTriggerConfig": {
        "type": "object",
        "description": "Trigger options applied to every run a session schedules. `basePayload` is the wire payload merged into each run; the remaining fields map onto the standard trigger options.",
        "required": [
          "basePayload"
        ],
        "properties": {
          "basePayload": {
            "type": "object",
            "additionalProperties": true,
            "description": "Base payload passed to every run this session triggers. For `chat.agent` this carries `{ chatId, ...clientData }`."
          },
          "machine": {
            "type": "string",
            "description": "Machine preset for each run, e.g. `small-1x`.",
            "example": "small-1x"
          },
          "queue": {
            "type": "string",
            "maxLength": 128,
            "description": "Queue to schedule runs on."
          },
          "tags": {
            "type": "array",
            "maxItems": 5,
            "items": {
              "type": "string",
              "maxLength": 128
            },
            "description": "Tags applied to every run this session triggers."
          },
          "maxAttempts": {
            "type": "integer",
            "minimum": 1,
            "maximum": 10,
            "description": "Maximum retry attempts per run."
          },
          "maxDuration": {
            "type": "integer",
            "minimum": 1,
            "description": "Per-run wall-clock cap in seconds."
          },
          "lockToVersion": {
            "type": "string",
            "description": "Pin every run to a specific worker version.",
            "example": "20240523.1"
          },
          "region": {
            "type": "string",
            "description": "Region to schedule runs in."
          },
          "idleTimeoutInSeconds": {
            "type": "integer",
            "minimum": 1,
            "maximum": 3600,
            "description": "Idle timeout surfaced to `chat.agent` via the wire payload."
          }
        }
      }
    },
    "parameters": {
      "session": {
        "in": "path",
        "name": "session",
        "required": true,
        "schema": {
          "type": "string"
        },
        "description": "The session's friendly ID (`session_…`) or your `externalId`. The server disambiguates by the `session_` prefix.",
        "example": "session_abc123"
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/sessions/close

---

# Session channels

> The raw HTTP endpoints behind a session's .in and .out streams: append records, read them over SSE, and drain them non-streaming.

Every session has two durable streams: `.in` carries records from your clients to the task, `.out` carries records from the task back to your clients. The [`sessions` SDK](https://trigger.dev/docs/ai-chat/sessions.md) wraps these as `session.in.*` and `session.out.*`. This page documents the underlying HTTP endpoints for callers that aren't using the TypeScript SDK.

All channel endpoints live under `/realtime/v1/sessions/{session}/{io}`, where:

- `{session}` is the session's friendly ID (`session_…`) or your `externalId`. One token authorizes both forms.
- `{io}` is either `in` or `out`.

Authorize requests with a secret key or a [session public token](https://trigger.dev/docs/management/authentication.md#session-scopes). The token's scopes decide what you can do — see [Authorization](https://trigger.dev/docs/management/sessions/channels.md#authorization) below.

## Append a record

Append a single record to a channel.

```bash Append to .in
curl -X POST "https://api.trigger.dev/realtime/v1/sessions/{session}/in/append" \
  -H "Authorization: Bearer $TRIGGER_TOKEN" \
  -H "Content-Type: application/json" \
  -H "X-Part-Id: 0f8c2b1e-..." \
  --data '{"type":"user-message","text":"hello"}'
```

The body is the raw record — any text up to 1MiB (records over the per-record cap return `413`). The response is `{ "ok": true, "seq": <number> }`, where `seq` is the sequence number of the appended record. `seq` is omitted when no new record was written, for example when a retry reuses an `X-Part-Id` that was already appended. When the session's run is parked awaiting its deployment, the response also includes `"pendingVersion": true`.

Set the `X-Part-Id` header to a unique value per record to make the append idempotent: replaying the same `X-Part-Id` does not duplicate the record. Appending to a closed session returns `409` (`code: "session_closed"`); appending to an expired session returns `400` (`code: "session_expired"`).

> [!WARNING]
> Appending to `.out` requires a **secret key**. A session public token (even one with
> `write:sessions`) can only append to `.in` — appending to `.out` with a public token returns
> `403`. The `.out` stream is the task's to write.

## Read a channel over SSE

Subscribe to a channel as a Server-Sent Events stream. New records are delivered as they arrive.

```bash Read .out
curl -N "https://api.trigger.dev/realtime/v1/sessions/{session}/out" \
  -H "Authorization: Bearer $TRIGGER_TOKEN" \
  -H "Last-Event-ID: 42" \
  -H "Timeout-Seconds: 60"
```

| Header            | Direction | Description                                                                                  |
| ----------------- | --------- | -------------------------------------------------------------------------------------------- |
| `Last-Event-ID`   | request   | Resume after this sequence number. Set it to the `seq_num` of the last record you processed. |
| `Timeout-Seconds` | request   | How long the server holds the stream open with no new records before closing, `1`–`600`.     |

The stream is passed through from S2. Events are `batch` (records), `ping` (keepalive) and a final `data: [DONE]`. The `id:` line is an internal S2 cursor (`startSeq,endSeq,byteOffset`); do not parse it. Each `batch` event has `data: {"records":[{"seq_num":42,"timestamp":1712150400000,"body":"{\"data\":<record>,\"id\":\"<partId>\"}","headers":[...]}],"tail":{...}}`, where `body` is a JSON string (empty for control records). See the [stream format](https://trigger.dev/docs/ai-chat/client-protocol.md#stream-format-s2) for details.

### Control records

Some `.out` events are **control records** rather than data. A control record has an empty body and carries a `trigger-control` header naming its subtype:

| Subtype            | Meaning                                                                                                                                                                                                                                                 |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `turn-complete`    | The current turn finished. Can carry sibling headers `session-in-event-id` and `session-in-consumed-id`. It also carries a `session-closed` header (and `session-closed-reason`, when a reason was given) when the session was closed during that turn. |
| `upgrade-required` | The session needs to hand off to a run on a newer deployed version.                                                                                                                                                                                     |
| `session-closed`   | The session was closed. Carries a `session-closed-reason` header when a reason was given.                                                                                                                                                               |
| `pending-version`  | The session's run is waiting for its deployment to land.                                                                                                                                                                                                |

Route control records by their subtype instead of treating them as message content. The TypeScript SDK does this for you — `session.out.read` filters control records out of the chunk stream and surfaces them through `onControl`.

## Drain records non-streaming

Fetch a batch of records without holding an SSE connection open. Useful for polling or for reading a tail at startup.

```bash Drain .out
curl "https://api.trigger.dev/realtime/v1/sessions/{session}/out/records?afterEventId=42" \
  -H "Authorization: Bearer $TRIGGER_TOKEN"
```

Pass `afterEventId` to return only records after that sequence number; omit it to read from the start of the retained window. The response is:

```json
{
  "records": [
    { "data": "{\"type\":\"text\",\"text\":\"echo: hello\"}", "id": "a1b2c3d", "seqNum": 43 }
  ]
}
```

Each record carries `data` (the appended record body as a string), `id` (the part ID: the `X-Part-Id` you sent on append, otherwise a generated ID; empty string on control records), `seqNum` (the sequence number), and an optional `headers` array. Page forward by passing the highest `seqNum` you received as the next `afterEventId`.

## Authorization

The action you can take depends on your token and the channel:

| Action                    | Endpoint              | Required authorization                           |
| ------------------------- | --------------------- | ------------------------------------------------ |
| Subscribe to `.out` (SSE) | `GET .../out`         | `read:sessions:{id}` or `read:sessions:{id}:out` |
| Drain `.out` records      | `GET .../out/records` | `read:sessions:{id}` or `read:sessions:{id}:out` |
| Subscribe to `.in` (SSE)  | `GET .../in`          | Secret key only                                  |
| Drain `.in` records       | `GET .../in/records`  | Secret key only                                  |
| Append to `.in`           | `POST .../in/append`  | `write:sessions:{id}`                            |
| Append to `.out`          | `POST .../out/append` | Secret key only                                  |

Each direction has one side that is the task's alone: `.out` is written by the task and read by clients, `.in` is written by clients and read by the task. A public token can read `.out` and append to `.in`; reading `.in` or appending to `.out` requires a secret key. `read:sessions:{id}:out` narrows a read token to the `.out` stream, so a browser-held token cannot also retrieve the session row or read named channels. See [session scopes](https://trigger.dev/docs/management/authentication.md#session-scopes) for how to mint a token.

## Using the SDK instead

If you're writing TypeScript, the [`sessions` SDK](https://trigger.dev/docs/ai-chat/sessions.md) is the ergonomic path. `sessions.open(idOrExternalId)` returns a `SessionHandle` whose `session.in` and `session.out` channels call these endpoints for you, with auto-retry, `Last-Event-ID` resume, and control-record routing built in:

```ts Your backend
import { sessions } from "@trigger.dev/sdk";

const session = sessions.open(chatId);

// append to .in
await session.in.send({ type: "user-message", text: "hello" });

// read .out over SSE
const stream = await session.out.read({ signal: AbortSignal.timeout(30_000) });
for await (const chunk of stream) {
  console.log(chunk);
}
```

See [`session.in`](https://trigger.dev/docs/ai-chat/sessions.md) and [`session.out`](https://trigger.dev/docs/ai-chat/sessions.md) for the full handle API.


Source: https://trigger.dev/docs/management/sessions/channels

---

# Execute a query

> Execute a TRQL (Trigger.dev Query Language) query against your run data. TRQL is a SQL-style query language that allows you to analyze runs, calculate metrics, and export data.

See the [Query documentation](https://trigger.dev/docs/observability/query.md#example-queries) for comprehensive examples including:

- Failed runs analysis
- Task success rates over time
- Cost tracking and optimization
- Performance metrics and percentiles

## OpenAPI

````json v3-openapi POST /api/v1/query
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/query": {
      "post": {
        "x-trigger-access": "read:query",
        "operationId": "execute_query_v1",
        "summary": "Execute a TRQL query",
        "description": "Execute a TRQL (Trigger.dev Query Language) query against your run data. TRQL is a SQL-style query language that allows you to analyze runs, calculate metrics, and export data.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/ExecuteQueryRequestBody"
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Query executed successfully",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ExecuteQueryResponse"
                }
              }
            }
          },
          "400": {
            "description": "Invalid query or request parameters",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string",
                      "description": "Error message describing the query error"
                    }
                  }
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized - API key is missing or invalid"
          },
          "429": {
            "description": "Query service is busy or rate limited - retry shortly",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "error": {
                      "type": "string",
                      "description": "Error message describing why the query was turned away"
                    }
                  }
                }
              }
            }
          },
          "500": {
            "description": "Internal server error during query execution"
          }
        },
        "tags": [
          "query"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "label": "SDK - Basic query",
            "source": "import { query } from \"@trigger.dev/sdk\";\n\n// Basic query with defaults (environment scope, json format)\nconst result = await query.execute(\n  \"SELECT run_id, status FROM runs LIMIT 10\"\n);\nconsole.log(result.results);"
          },
          {
            "lang": "typescript",
            "label": "SDK - Type-safe query",
            "source": "import { query, type QueryTable } from \"@trigger.dev/sdk\";\n\n// Type-safe query using QueryTable\nconst result = await query.execute<\n  QueryTable<\"runs\", \"run_id\" | \"status\" | \"triggered_at\">\n>(\n  \"SELECT run_id, status, triggered_at FROM runs LIMIT 10\"\n);\n\nresult.results.forEach(row => {\n  console.log(row.run_id, row.status); // Fully typed!\n});"
          },
          {
            "lang": "typescript",
            "label": "SDK - With options",
            "source": "import { query } from \"@trigger.dev/sdk\";\n\nconst result = await query.execute(\n  \"SELECT COUNT(*) as count FROM runs WHERE status = 'Failed'\",\n  {\n    period: \"7d\",           // Last 7 days\n    format: \"json\"\n  }\n);"
          },
          {
            "lang": "typescript",
            "label": "SDK - CSV export",
            "source": "import { query } from \"@trigger.dev/sdk\";\n\nconst csvResult = await query.execute(\n  \"SELECT run_id, status, triggered_at FROM runs\",\n  {\n    format: \"csv\",\n    period: \"30d\"\n  }\n);\n\n// csvResult.results is a CSV string\nconst lines = csvResult.results.split('\\n');"
          },
          {
            "lang": "curl",
            "label": "cURL - Basic query",
            "source": "curl -X POST \"https://api.trigger.dev/api/v1/query\" \\\n  -H \"Authorization: Bearer tr_dev_sk_1234\" \\\n  -H \"Content-Type: application/json\" \\\n  -d '{\n    \"query\": \"SELECT run_id, status FROM runs LIMIT 10\",\n    \"scope\": \"environment\",\n    \"period\": \"7d\",\n    \"format\": \"json\"\n  }'"
          },
          {
            "lang": "curl",
            "label": "cURL - Aggregation query",
            "source": "curl -X POST \"https://api.trigger.dev/api/v1/query\" \\\n  -H \"Authorization: Bearer tr_dev_sk_1234\" \\\n  -H \"Content-Type: application/json\" \\\n  -d '{\n    \"query\": \"SELECT task_identifier, count() as runs, countIf(status = '\\''Failed'\\'') as failures FROM runs GROUP BY task_identifier\",\n    \"scope\": \"environment\",\n    \"from\": \"2024-01-01T00:00:00Z\",\n    \"to\": \"2024-01-31T23:59:59Z\",\n    \"format\": \"json\"\n  }'"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "ExecuteQueryRequestBody": {
        "type": "object",
        "required": [
          "query"
        ],
        "properties": {
          "query": {
            "type": "string",
            "description": "The TRQL query to execute",
            "example": "SELECT run_id, status, triggered_at FROM runs WHERE status = 'Failed' LIMIT 10"
          },
          "scope": {
            "type": "string",
            "enum": [
              "environment",
              "project",
              "organization"
            ],
            "default": "environment",
            "description": "The scope of data to query. With an API key, every scope reads the key's own environment. Project and organization wide queries are available on the dashboard's Query page."
          },
          "period": {
            "type": "string",
            "nullable": true,
            "description": "Time period shorthand (e.g., \"7d\", \"30d\", \"1h\"). Cannot be used with from/to.",
            "example": "7d"
          },
          "from": {
            "type": "string",
            "format": "date-time",
            "nullable": true,
            "description": "Start of time range as ISO 8601 timestamp. Must be used with 'to'.",
            "example": "2024-01-01T00:00:00Z"
          },
          "to": {
            "type": "string",
            "format": "date-time",
            "nullable": true,
            "description": "End of time range as ISO 8601 timestamp. Must be used with 'from'.",
            "example": "2024-01-31T23:59:59Z"
          },
          "format": {
            "type": "string",
            "enum": [
              "json",
              "csv"
            ],
            "default": "json",
            "description": "Response format - \"json\" returns structured data (default), \"csv\" returns CSV string"
          }
        }
      },
      "ExecuteQueryResponse": {
        "oneOf": [
          {
            "type": "object",
            "description": "JSON format response",
            "properties": {
              "format": {
                "type": "string",
                "enum": [
                  "json"
                ]
              },
              "results": {
                "type": "array",
                "items": {
                  "type": "object"
                },
                "description": "Array of result rows"
              }
            }
          },
          {
            "type": "object",
            "description": "CSV format response",
            "properties": {
              "format": {
                "type": "string",
                "enum": [
                  "csv"
                ]
              },
              "results": {
                "type": "string",
                "description": "CSV-formatted results"
              }
            }
          }
        ]
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/query/execute

---

# Get query schema

> Get the schema for TRQL queries, including all available tables, their columns, data types, descriptions, and allowed values.

## OpenAPI

````json v3-openapi GET /api/v1/query/schema
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/query/schema": {
      "get": {
        "x-trigger-access": "read:query",
        "operationId": "get_query_schema_v1",
        "summary": "Get query schema",
        "description": "Get the schema for TRQL queries, including all available tables, their columns, data types, descriptions, and allowed values.",
        "responses": {
          "200": {
            "description": "Schema retrieved successfully",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "tables": {
                      "type": "array",
                      "items": {
                        "type": "object",
                        "properties": {
                          "name": {
                            "type": "string",
                            "description": "Table name used in TRQL queries"
                          },
                          "description": {
                            "type": "string",
                            "description": "Description of the table"
                          },
                          "timeColumn": {
                            "type": "string",
                            "description": "The primary time column for this table"
                          },
                          "columns": {
                            "type": "array",
                            "items": {
                              "type": "object",
                              "properties": {
                                "name": {
                                  "type": "string",
                                  "description": "Column name"
                                },
                                "type": {
                                  "type": "string",
                                  "description": "ClickHouse data type"
                                },
                                "description": {
                                  "type": "string",
                                  "description": "Column description"
                                },
                                "example": {
                                  "type": "string",
                                  "description": "Example value"
                                },
                                "allowedValues": {
                                  "type": "array",
                                  "items": {
                                    "type": "string"
                                  },
                                  "description": "Allowed values for enum-like columns"
                                },
                                "coreColumn": {
                                  "type": "boolean",
                                  "description": "Whether this is a core column included in default queries"
                                }
                              }
                            }
                          }
                        }
                      }
                    }
                  }
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized - API key is missing or invalid"
          }
        },
        "tags": [
          "query"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "curl",
            "label": "cURL",
            "source": "curl \"https://api.trigger.dev/api/v1/query/schema\" \\\n  -H \"Authorization: Bearer tr_dev_sk_1234\""
          }
        ]
      }
    }
  },
  "components": {
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/query/schema

---

# List dashboards

> List the built-in dashboards and your organization's custom dashboards, with their widgets. Built-in dashboards contain pre-built TRQL queries for common metrics like run success rates, costs, and LLM usage.

## OpenAPI

````json v3-openapi GET /api/v1/query/dashboards
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/query/dashboards": {
      "get": {
        "x-trigger-access": "read:query",
        "operationId": "list_dashboards_v1",
        "summary": "List dashboards",
        "description": "List the built-in dashboards and your organization's custom dashboards, with their widgets. Built-in dashboards contain pre-built TRQL queries for common metrics like run success rates, costs, and LLM usage.",
        "responses": {
          "200": {
            "description": "Dashboards listed successfully",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "dashboards": {
                      "type": "array",
                      "items": {
                        "type": "object",
                        "properties": {
                          "key": {
                            "type": "string",
                            "description": "Dashboard identifier. Built-in dashboards use a key like \"overview\" or \"llm\"; custom dashboards use their id."
                          },
                          "title": {
                            "type": "string",
                            "description": "Dashboard display title"
                          },
                          "type": {
                            "type": "string",
                            "enum": [
                              "builtIn",
                              "custom"
                            ],
                            "description": "Built-in dashboards are read-only. Custom dashboards can be changed with the endpoints below."
                          },
                          "description": {
                            "type": "string",
                            "description": "The dashboard description (custom dashboards only)"
                          },
                          "widgets": {
                            "type": "array",
                            "items": {
                              "type": "object",
                              "properties": {
                                "id": {
                                  "type": "string",
                                  "description": "Widget identifier"
                                },
                                "title": {
                                  "type": "string",
                                  "description": "Widget display title"
                                },
                                "query": {
                                  "type": "string",
                                  "description": "The TRQL query this widget executes"
                                },
                                "type": {
                                  "type": "string",
                                  "enum": [
                                    "bignumber",
                                    "chart",
                                    "table"
                                  ],
                                  "description": "Widget display type"
                                }
                              }
                            }
                          }
                        }
                      }
                    }
                  }
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized - API key is missing or invalid"
          }
        },
        "tags": [
          "query"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "curl",
            "label": "cURL",
            "source": "curl \"https://api.trigger.dev/api/v1/query/dashboards\" \\\n  -H \"Authorization: Bearer tr_dev_sk_1234\""
          }
        ]
      }
    }
  },
  "components": {
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/query/dashboards

---

# Create dashboard

> Create a custom dashboard, optionally with its widgets. Every widget query is checked against the queryable tables before it is saved. Creating more dashboards than your plan allows returns a 403.

## OpenAPI

````json v3-openapi POST /api/v1/query/dashboards
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/query/dashboards": {
      "post": {
        "x-trigger-access": "write:query",
        "operationId": "create_dashboard_v1",
        "summary": "Create a dashboard",
        "description": "Create a custom dashboard, optionally with its widgets. Every widget query is checked against the queryable tables before it is saved. Creating more dashboards than your plan allows returns a 403.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "additionalProperties": false,
                "required": [
                  "title"
                ],
                "properties": {
                  "title": {
                    "type": "string",
                    "maxLength": 200
                  },
                  "description": {
                    "type": "string",
                    "maxLength": 2000
                  },
                  "widgets": {
                    "type": "array",
                    "description": "Widgets without a position are stacked full width below the positioned ones, in order.",
                    "items": {
                      "$ref": "#/components/schemas/DashboardWidgetInput"
                    }
                  }
                }
              }
            }
          }
        },
        "responses": {
          "201": {
            "description": "Dashboard created",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/DashboardObject"
                }
              }
            }
          },
          "400": {
            "description": "Invalid request, for example an invalid widget query"
          },
          "401": {
            "description": "Unauthorized - API key is missing or invalid"
          },
          "403": {
            "description": "The dashboard or widget limit for your plan was reached, or the credentials cannot write dashboards"
          }
        },
        "tags": [
          "query"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { query } from \"@trigger.dev/sdk\";\n\nconst dashboard = await query.dashboards.create({\n  title: \"Email tasks\",\n  widgets: [\n    {\n      title: \"Total runs\",\n      query: \"SELECT count() AS total FROM runs\",\n      display: { type: \"bignumber\", column: \"total\", aggregation: \"sum\" },\n    },\n  ],\n});"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "DashboardWidgetInput": {
        "type": "object",
        "required": [
          "title",
          "display"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "Omit to generate one. Letters, numbers, `_` and `-`, unique within the dashboard."
          },
          "title": {
            "type": "string",
            "maxLength": 200
          },
          "query": {
            "type": "string",
            "description": "A TRQL query. Required unless the display type is `title`."
          },
          "display": {
            "$ref": "#/components/schemas/DashboardWidgetDisplay"
          },
          "fillGaps": {
            "type": "boolean",
            "description": "Fill empty time buckets, carrying gauges forward and zero-filling counters."
          },
          "position": {
            "$ref": "#/components/schemas/DashboardWidgetPosition"
          }
        }
      },
      "DashboardWidgetDisplay": {
        "description": "How the widget renders its query results.",
        "oneOf": [
          {
            "type": "object",
            "title": "Table",
            "required": [
              "type"
            ],
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "table"
                ]
              },
              "prettyFormatting": {
                "type": "boolean",
                "default": true
              },
              "sorting": {
                "type": "array",
                "items": {
                  "type": "object",
                  "properties": {
                    "id": {
                      "type": "string"
                    },
                    "desc": {
                      "type": "boolean"
                    }
                  }
                }
              }
            }
          },
          {
            "type": "object",
            "title": "Chart",
            "required": [
              "type",
              "chartType",
              "xAxisColumn",
              "yAxisColumns",
              "groupByColumn",
              "stacked",
              "sortByColumn",
              "sortDirection",
              "aggregation"
            ],
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "chart"
                ]
              },
              "chartType": {
                "type": "string",
                "enum": [
                  "bar",
                  "line"
                ]
              },
              "xAxisColumn": {
                "type": "string",
                "nullable": true
              },
              "yAxisColumns": {
                "type": "array",
                "items": {
                  "type": "string"
                }
              },
              "groupByColumn": {
                "type": "string",
                "nullable": true
              },
              "stacked": {
                "type": "boolean"
              },
              "sortByColumn": {
                "type": "string",
                "nullable": true
              },
              "sortDirection": {
                "type": "string",
                "enum": [
                  "asc",
                  "desc"
                ]
              },
              "aggregation": {
                "type": "string",
                "enum": [
                  "sum",
                  "avg",
                  "count",
                  "min",
                  "max"
                ]
              },
              "seriesColors": {
                "type": "object",
                "additionalProperties": {
                  "type": "string"
                }
              }
            }
          },
          {
            "type": "object",
            "title": "Big number",
            "required": [
              "type",
              "column",
              "aggregation"
            ],
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "bignumber"
                ]
              },
              "column": {
                "type": "string"
              },
              "aggregation": {
                "type": "string",
                "enum": [
                  "sum",
                  "avg",
                  "count",
                  "min",
                  "max",
                  "first",
                  "last"
                ]
              },
              "sortDirection": {
                "type": "string",
                "enum": [
                  "asc",
                  "desc"
                ]
              },
              "abbreviate": {
                "type": "boolean",
                "default": false
              },
              "prefix": {
                "type": "string"
              },
              "suffix": {
                "type": "string"
              }
            }
          },
          {
            "type": "object",
            "title": "Section title",
            "required": [
              "type"
            ],
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "title"
                ]
              }
            }
          }
        ]
      },
      "DashboardWidgetPosition": {
        "type": "object",
        "description": "A position on the dashboard's 12-column grid.",
        "required": [
          "x",
          "y",
          "w",
          "h"
        ],
        "properties": {
          "x": {
            "type": "integer",
            "minimum": 0,
            "maximum": 11
          },
          "y": {
            "type": "integer",
            "minimum": 0
          },
          "w": {
            "type": "integer",
            "minimum": 1,
            "maximum": 12
          },
          "h": {
            "type": "integer",
            "minimum": 1
          }
        }
      },
      "DashboardObject": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "description": "The dashboard id, starting with `dashboard_`"
          },
          "title": {
            "type": "string"
          },
          "description": {
            "type": "string"
          },
          "revision": {
            "$ref": "#/components/schemas/DashboardRevision"
          },
          "createdAt": {
            "type": "string",
            "format": "date-time"
          },
          "updatedAt": {
            "type": "string",
            "format": "date-time"
          },
          "widgets": {
            "type": "array",
            "description": "Widgets in grid order, top to bottom then left to right.",
            "items": {
              "type": "object",
              "properties": {
                "id": {
                  "type": "string"
                },
                "title": {
                  "type": "string"
                },
                "query": {
                  "type": "string"
                },
                "display": {
                  "$ref": "#/components/schemas/DashboardWidgetDisplay"
                },
                "fillGaps": {
                  "type": "boolean"
                },
                "position": {
                  "$ref": "#/components/schemas/DashboardWidgetPosition"
                }
              }
            }
          }
        }
      },
      "DashboardRevision": {
        "type": "string",
        "description": "The `revision` from the dashboard you last read. Send it to reject the write with a 409 if someone else changed the dashboard in the meantime."
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/query/create-dashboard

---

# Retrieve dashboard

> Retrieve a custom dashboard with every widget, its query, display and grid position.

## OpenAPI

````json v3-openapi GET /api/v1/query/dashboards/{dashboardId}
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/query/dashboards/{dashboardId}": {
      "parameters": [
        {
          "name": "dashboardId",
          "in": "path",
          "required": true,
          "description": "The custom dashboard id, starting with `dashboard_`",
          "schema": {
            "type": "string"
          }
        }
      ],
      "get": {
        "x-trigger-access": "read:query",
        "operationId": "retrieve_dashboard_v1",
        "summary": "Retrieve a dashboard",
        "description": "Retrieve a custom dashboard with every widget, its query, display and grid position.",
        "responses": {
          "200": {
            "description": "The dashboard",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/DashboardObject"
                }
              }
            }
          },
          "404": {
            "description": "Dashboard not found"
          }
        },
        "tags": [
          "query"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { query } from \"@trigger.dev/sdk\";\n\nconst dashboard = await query.dashboards.retrieve(\"dashboard_1234\");"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "DashboardObject": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "description": "The dashboard id, starting with `dashboard_`"
          },
          "title": {
            "type": "string"
          },
          "description": {
            "type": "string"
          },
          "revision": {
            "$ref": "#/components/schemas/DashboardRevision"
          },
          "createdAt": {
            "type": "string",
            "format": "date-time"
          },
          "updatedAt": {
            "type": "string",
            "format": "date-time"
          },
          "widgets": {
            "type": "array",
            "description": "Widgets in grid order, top to bottom then left to right.",
            "items": {
              "type": "object",
              "properties": {
                "id": {
                  "type": "string"
                },
                "title": {
                  "type": "string"
                },
                "query": {
                  "type": "string"
                },
                "display": {
                  "$ref": "#/components/schemas/DashboardWidgetDisplay"
                },
                "fillGaps": {
                  "type": "boolean"
                },
                "position": {
                  "$ref": "#/components/schemas/DashboardWidgetPosition"
                }
              }
            }
          }
        }
      },
      "DashboardRevision": {
        "type": "string",
        "description": "The `revision` from the dashboard you last read. Send it to reject the write with a 409 if someone else changed the dashboard in the meantime."
      },
      "DashboardWidgetDisplay": {
        "description": "How the widget renders its query results.",
        "oneOf": [
          {
            "type": "object",
            "title": "Table",
            "required": [
              "type"
            ],
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "table"
                ]
              },
              "prettyFormatting": {
                "type": "boolean",
                "default": true
              },
              "sorting": {
                "type": "array",
                "items": {
                  "type": "object",
                  "properties": {
                    "id": {
                      "type": "string"
                    },
                    "desc": {
                      "type": "boolean"
                    }
                  }
                }
              }
            }
          },
          {
            "type": "object",
            "title": "Chart",
            "required": [
              "type",
              "chartType",
              "xAxisColumn",
              "yAxisColumns",
              "groupByColumn",
              "stacked",
              "sortByColumn",
              "sortDirection",
              "aggregation"
            ],
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "chart"
                ]
              },
              "chartType": {
                "type": "string",
                "enum": [
                  "bar",
                  "line"
                ]
              },
              "xAxisColumn": {
                "type": "string",
                "nullable": true
              },
              "yAxisColumns": {
                "type": "array",
                "items": {
                  "type": "string"
                }
              },
              "groupByColumn": {
                "type": "string",
                "nullable": true
              },
              "stacked": {
                "type": "boolean"
              },
              "sortByColumn": {
                "type": "string",
                "nullable": true
              },
              "sortDirection": {
                "type": "string",
                "enum": [
                  "asc",
                  "desc"
                ]
              },
              "aggregation": {
                "type": "string",
                "enum": [
                  "sum",
                  "avg",
                  "count",
                  "min",
                  "max"
                ]
              },
              "seriesColors": {
                "type": "object",
                "additionalProperties": {
                  "type": "string"
                }
              }
            }
          },
          {
            "type": "object",
            "title": "Big number",
            "required": [
              "type",
              "column",
              "aggregation"
            ],
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "bignumber"
                ]
              },
              "column": {
                "type": "string"
              },
              "aggregation": {
                "type": "string",
                "enum": [
                  "sum",
                  "avg",
                  "count",
                  "min",
                  "max",
                  "first",
                  "last"
                ]
              },
              "sortDirection": {
                "type": "string",
                "enum": [
                  "asc",
                  "desc"
                ]
              },
              "abbreviate": {
                "type": "boolean",
                "default": false
              },
              "prefix": {
                "type": "string"
              },
              "suffix": {
                "type": "string"
              }
            }
          },
          {
            "type": "object",
            "title": "Section title",
            "required": [
              "type"
            ],
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "title"
                ]
              }
            }
          }
        ]
      },
      "DashboardWidgetPosition": {
        "type": "object",
        "description": "A position on the dashboard's 12-column grid.",
        "required": [
          "x",
          "y",
          "w",
          "h"
        ],
        "properties": {
          "x": {
            "type": "integer",
            "minimum": 0,
            "maximum": 11
          },
          "y": {
            "type": "integer",
            "minimum": 0
          },
          "w": {
            "type": "integer",
            "minimum": 1,
            "maximum": 12
          },
          "h": {
            "type": "integer",
            "minimum": 1
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/query/retrieve-dashboard

---

# Update dashboard

> Rename a custom dashboard or change its description.

## OpenAPI

````json v3-openapi PATCH /api/v1/query/dashboards/{dashboardId}
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/query/dashboards/{dashboardId}": {
      "parameters": [
        {
          "name": "dashboardId",
          "in": "path",
          "required": true,
          "description": "The custom dashboard id, starting with `dashboard_`",
          "schema": {
            "type": "string"
          }
        }
      ],
      "patch": {
        "x-trigger-access": "write:query",
        "operationId": "update_dashboard_v1",
        "summary": "Update a dashboard",
        "description": "Rename a custom dashboard or change its description.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "additionalProperties": false,
                "properties": {
                  "title": {
                    "type": "string",
                    "maxLength": 200
                  },
                  "description": {
                    "type": "string",
                    "maxLength": 2000
                  },
                  "revision": {
                    "$ref": "#/components/schemas/DashboardRevision"
                  }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "The updated dashboard",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/DashboardObject"
                }
              }
            }
          },
          "404": {
            "description": "Dashboard not found"
          },
          "409": {
            "description": "The dashboard changed since `revision` was read"
          }
        },
        "tags": [
          "query"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { query } from \"@trigger.dev/sdk\";\n\nawait query.dashboards.update(\"dashboard_1234\", { title: \"Email pipeline\" });"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "DashboardRevision": {
        "type": "string",
        "description": "The `revision` from the dashboard you last read. Send it to reject the write with a 409 if someone else changed the dashboard in the meantime."
      },
      "DashboardObject": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "description": "The dashboard id, starting with `dashboard_`"
          },
          "title": {
            "type": "string"
          },
          "description": {
            "type": "string"
          },
          "revision": {
            "$ref": "#/components/schemas/DashboardRevision"
          },
          "createdAt": {
            "type": "string",
            "format": "date-time"
          },
          "updatedAt": {
            "type": "string",
            "format": "date-time"
          },
          "widgets": {
            "type": "array",
            "description": "Widgets in grid order, top to bottom then left to right.",
            "items": {
              "type": "object",
              "properties": {
                "id": {
                  "type": "string"
                },
                "title": {
                  "type": "string"
                },
                "query": {
                  "type": "string"
                },
                "display": {
                  "$ref": "#/components/schemas/DashboardWidgetDisplay"
                },
                "fillGaps": {
                  "type": "boolean"
                },
                "position": {
                  "$ref": "#/components/schemas/DashboardWidgetPosition"
                }
              }
            }
          }
        }
      },
      "DashboardWidgetDisplay": {
        "description": "How the widget renders its query results.",
        "oneOf": [
          {
            "type": "object",
            "title": "Table",
            "required": [
              "type"
            ],
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "table"
                ]
              },
              "prettyFormatting": {
                "type": "boolean",
                "default": true
              },
              "sorting": {
                "type": "array",
                "items": {
                  "type": "object",
                  "properties": {
                    "id": {
                      "type": "string"
                    },
                    "desc": {
                      "type": "boolean"
                    }
                  }
                }
              }
            }
          },
          {
            "type": "object",
            "title": "Chart",
            "required": [
              "type",
              "chartType",
              "xAxisColumn",
              "yAxisColumns",
              "groupByColumn",
              "stacked",
              "sortByColumn",
              "sortDirection",
              "aggregation"
            ],
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "chart"
                ]
              },
              "chartType": {
                "type": "string",
                "enum": [
                  "bar",
                  "line"
                ]
              },
              "xAxisColumn": {
                "type": "string",
                "nullable": true
              },
              "yAxisColumns": {
                "type": "array",
                "items": {
                  "type": "string"
                }
              },
              "groupByColumn": {
                "type": "string",
                "nullable": true
              },
              "stacked": {
                "type": "boolean"
              },
              "sortByColumn": {
                "type": "string",
                "nullable": true
              },
              "sortDirection": {
                "type": "string",
                "enum": [
                  "asc",
                  "desc"
                ]
              },
              "aggregation": {
                "type": "string",
                "enum": [
                  "sum",
                  "avg",
                  "count",
                  "min",
                  "max"
                ]
              },
              "seriesColors": {
                "type": "object",
                "additionalProperties": {
                  "type": "string"
                }
              }
            }
          },
          {
            "type": "object",
            "title": "Big number",
            "required": [
              "type",
              "column",
              "aggregation"
            ],
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "bignumber"
                ]
              },
              "column": {
                "type": "string"
              },
              "aggregation": {
                "type": "string",
                "enum": [
                  "sum",
                  "avg",
                  "count",
                  "min",
                  "max",
                  "first",
                  "last"
                ]
              },
              "sortDirection": {
                "type": "string",
                "enum": [
                  "asc",
                  "desc"
                ]
              },
              "abbreviate": {
                "type": "boolean",
                "default": false
              },
              "prefix": {
                "type": "string"
              },
              "suffix": {
                "type": "string"
              }
            }
          },
          {
            "type": "object",
            "title": "Section title",
            "required": [
              "type"
            ],
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "title"
                ]
              }
            }
          }
        ]
      },
      "DashboardWidgetPosition": {
        "type": "object",
        "description": "A position on the dashboard's 12-column grid.",
        "required": [
          "x",
          "y",
          "w",
          "h"
        ],
        "properties": {
          "x": {
            "type": "integer",
            "minimum": 0,
            "maximum": 11
          },
          "y": {
            "type": "integer",
            "minimum": 0
          },
          "w": {
            "type": "integer",
            "minimum": 1,
            "maximum": 12
          },
          "h": {
            "type": "integer",
            "minimum": 1
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/query/update-dashboard

---

# Replace dashboard widgets

> Replace every widget on a custom dashboard, and optionally its title and description. A widget that already exists keeps its position unless you pass a new one; new widgets without a position are stacked full width below the others, in order.

## OpenAPI

````json v3-openapi PUT /api/v1/query/dashboards/{dashboardId}
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/query/dashboards/{dashboardId}": {
      "parameters": [
        {
          "name": "dashboardId",
          "in": "path",
          "required": true,
          "description": "The custom dashboard id, starting with `dashboard_`",
          "schema": {
            "type": "string"
          }
        }
      ],
      "put": {
        "x-trigger-access": "write:query",
        "operationId": "replace_dashboard_v1",
        "summary": "Replace a dashboard's widgets",
        "description": "Replace every widget on a custom dashboard, and optionally its title and description. A widget that already exists keeps its position unless you pass a new one; new widgets without a position are stacked full width below the others, in order.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "additionalProperties": false,
                "required": [
                  "widgets"
                ],
                "properties": {
                  "title": {
                    "type": "string",
                    "maxLength": 200
                  },
                  "description": {
                    "type": "string",
                    "maxLength": 2000
                  },
                  "widgets": {
                    "type": "array",
                    "items": {
                      "$ref": "#/components/schemas/DashboardWidgetInput"
                    }
                  },
                  "revision": {
                    "$ref": "#/components/schemas/DashboardRevision"
                  }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "The updated dashboard",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/DashboardObject"
                }
              }
            }
          },
          "400": {
            "description": "Invalid request, for example an invalid widget query or a duplicate widget id"
          },
          "403": {
            "description": "The widget limit for your plan was reached"
          },
          "404": {
            "description": "Dashboard not found"
          },
          "409": {
            "description": "The dashboard changed since `revision` was read"
          }
        },
        "tags": [
          "query"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { query } from \"@trigger.dev/sdk\";\n\nconst current = await query.dashboards.retrieve(\"dashboard_1234\");\n\nawait query.dashboards.replace(\"dashboard_1234\", {\n  widgets: [\n    {\n      title: \"Runs by status\",\n      query: \"SELECT status, count() AS runs FROM runs GROUP BY status\",\n      display: { type: \"table\" },\n    },\n  ],\n  revision: current.revision,\n});"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "DashboardWidgetInput": {
        "type": "object",
        "required": [
          "title",
          "display"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "Omit to generate one. Letters, numbers, `_` and `-`, unique within the dashboard."
          },
          "title": {
            "type": "string",
            "maxLength": 200
          },
          "query": {
            "type": "string",
            "description": "A TRQL query. Required unless the display type is `title`."
          },
          "display": {
            "$ref": "#/components/schemas/DashboardWidgetDisplay"
          },
          "fillGaps": {
            "type": "boolean",
            "description": "Fill empty time buckets, carrying gauges forward and zero-filling counters."
          },
          "position": {
            "$ref": "#/components/schemas/DashboardWidgetPosition"
          }
        }
      },
      "DashboardWidgetDisplay": {
        "description": "How the widget renders its query results.",
        "oneOf": [
          {
            "type": "object",
            "title": "Table",
            "required": [
              "type"
            ],
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "table"
                ]
              },
              "prettyFormatting": {
                "type": "boolean",
                "default": true
              },
              "sorting": {
                "type": "array",
                "items": {
                  "type": "object",
                  "properties": {
                    "id": {
                      "type": "string"
                    },
                    "desc": {
                      "type": "boolean"
                    }
                  }
                }
              }
            }
          },
          {
            "type": "object",
            "title": "Chart",
            "required": [
              "type",
              "chartType",
              "xAxisColumn",
              "yAxisColumns",
              "groupByColumn",
              "stacked",
              "sortByColumn",
              "sortDirection",
              "aggregation"
            ],
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "chart"
                ]
              },
              "chartType": {
                "type": "string",
                "enum": [
                  "bar",
                  "line"
                ]
              },
              "xAxisColumn": {
                "type": "string",
                "nullable": true
              },
              "yAxisColumns": {
                "type": "array",
                "items": {
                  "type": "string"
                }
              },
              "groupByColumn": {
                "type": "string",
                "nullable": true
              },
              "stacked": {
                "type": "boolean"
              },
              "sortByColumn": {
                "type": "string",
                "nullable": true
              },
              "sortDirection": {
                "type": "string",
                "enum": [
                  "asc",
                  "desc"
                ]
              },
              "aggregation": {
                "type": "string",
                "enum": [
                  "sum",
                  "avg",
                  "count",
                  "min",
                  "max"
                ]
              },
              "seriesColors": {
                "type": "object",
                "additionalProperties": {
                  "type": "string"
                }
              }
            }
          },
          {
            "type": "object",
            "title": "Big number",
            "required": [
              "type",
              "column",
              "aggregation"
            ],
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "bignumber"
                ]
              },
              "column": {
                "type": "string"
              },
              "aggregation": {
                "type": "string",
                "enum": [
                  "sum",
                  "avg",
                  "count",
                  "min",
                  "max",
                  "first",
                  "last"
                ]
              },
              "sortDirection": {
                "type": "string",
                "enum": [
                  "asc",
                  "desc"
                ]
              },
              "abbreviate": {
                "type": "boolean",
                "default": false
              },
              "prefix": {
                "type": "string"
              },
              "suffix": {
                "type": "string"
              }
            }
          },
          {
            "type": "object",
            "title": "Section title",
            "required": [
              "type"
            ],
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "title"
                ]
              }
            }
          }
        ]
      },
      "DashboardWidgetPosition": {
        "type": "object",
        "description": "A position on the dashboard's 12-column grid.",
        "required": [
          "x",
          "y",
          "w",
          "h"
        ],
        "properties": {
          "x": {
            "type": "integer",
            "minimum": 0,
            "maximum": 11
          },
          "y": {
            "type": "integer",
            "minimum": 0
          },
          "w": {
            "type": "integer",
            "minimum": 1,
            "maximum": 12
          },
          "h": {
            "type": "integer",
            "minimum": 1
          }
        }
      },
      "DashboardRevision": {
        "type": "string",
        "description": "The `revision` from the dashboard you last read. Send it to reject the write with a 409 if someone else changed the dashboard in the meantime."
      },
      "DashboardObject": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "description": "The dashboard id, starting with `dashboard_`"
          },
          "title": {
            "type": "string"
          },
          "description": {
            "type": "string"
          },
          "revision": {
            "$ref": "#/components/schemas/DashboardRevision"
          },
          "createdAt": {
            "type": "string",
            "format": "date-time"
          },
          "updatedAt": {
            "type": "string",
            "format": "date-time"
          },
          "widgets": {
            "type": "array",
            "description": "Widgets in grid order, top to bottom then left to right.",
            "items": {
              "type": "object",
              "properties": {
                "id": {
                  "type": "string"
                },
                "title": {
                  "type": "string"
                },
                "query": {
                  "type": "string"
                },
                "display": {
                  "$ref": "#/components/schemas/DashboardWidgetDisplay"
                },
                "fillGaps": {
                  "type": "boolean"
                },
                "position": {
                  "$ref": "#/components/schemas/DashboardWidgetPosition"
                }
              }
            }
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/query/replace-dashboard

---

# Delete dashboard

> Delete a custom dashboard.

## OpenAPI

````json v3-openapi DELETE /api/v1/query/dashboards/{dashboardId}
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/query/dashboards/{dashboardId}": {
      "parameters": [
        {
          "name": "dashboardId",
          "in": "path",
          "required": true,
          "description": "The custom dashboard id, starting with `dashboard_`",
          "schema": {
            "type": "string"
          }
        }
      ],
      "delete": {
        "x-trigger-access": "write:query",
        "operationId": "delete_dashboard_v1",
        "summary": "Delete a dashboard",
        "description": "Delete a custom dashboard.",
        "responses": {
          "200": {
            "description": "Dashboard deleted",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "id": {
                      "type": "string"
                    }
                  }
                }
              }
            }
          },
          "404": {
            "description": "Dashboard not found"
          }
        },
        "tags": [
          "query"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { query } from \"@trigger.dev/sdk\";\n\nawait query.dashboards.del(\"dashboard_1234\");"
          }
        ]
      }
    }
  },
  "components": {
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/query/delete-dashboard

---

# Add dashboard widget

> Add a widget to a custom dashboard. Without a position it is placed full width at the bottom.

## OpenAPI

````json v3-openapi POST /api/v1/query/dashboards/{dashboardId}/widgets
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/query/dashboards/{dashboardId}/widgets": {
      "parameters": [
        {
          "name": "dashboardId",
          "in": "path",
          "required": true,
          "description": "The custom dashboard id, starting with `dashboard_`",
          "schema": {
            "type": "string"
          }
        }
      ],
      "post": {
        "x-trigger-access": "write:query",
        "operationId": "add_dashboard_widget_v1",
        "summary": "Add a dashboard widget",
        "description": "Add a widget to a custom dashboard. Without a position it is placed full width at the bottom.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "allOf": [
                  {
                    "$ref": "#/components/schemas/DashboardWidgetInput"
                  },
                  {
                    "type": "object",
                    "properties": {
                      "revision": {
                        "$ref": "#/components/schemas/DashboardRevision"
                      }
                    }
                  }
                ]
              }
            }
          }
        },
        "responses": {
          "201": {
            "description": "Widget added",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "widgetId": {
                      "type": "string"
                    },
                    "dashboard": {
                      "$ref": "#/components/schemas/DashboardObject"
                    }
                  }
                }
              }
            }
          },
          "400": {
            "description": "Invalid widget, for example an invalid query"
          },
          "403": {
            "description": "The widget limit for your plan was reached"
          },
          "404": {
            "description": "Dashboard not found"
          },
          "409": {
            "description": "A widget with this id already exists, or the dashboard changed since `revision` was read"
          }
        },
        "tags": [
          "query"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { query } from \"@trigger.dev/sdk\";\n\nconst { widgetId } = await query.dashboards.widgets.add(\"dashboard_1234\", {\n  title: \"Failed runs\",\n  query: \"SELECT count() AS failed FROM runs WHERE status = 'Failed'\",\n  display: { type: \"bignumber\", column: \"failed\", aggregation: \"sum\" },\n});"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "DashboardWidgetInput": {
        "type": "object",
        "required": [
          "title",
          "display"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "Omit to generate one. Letters, numbers, `_` and `-`, unique within the dashboard."
          },
          "title": {
            "type": "string",
            "maxLength": 200
          },
          "query": {
            "type": "string",
            "description": "A TRQL query. Required unless the display type is `title`."
          },
          "display": {
            "$ref": "#/components/schemas/DashboardWidgetDisplay"
          },
          "fillGaps": {
            "type": "boolean",
            "description": "Fill empty time buckets, carrying gauges forward and zero-filling counters."
          },
          "position": {
            "$ref": "#/components/schemas/DashboardWidgetPosition"
          }
        }
      },
      "DashboardWidgetDisplay": {
        "description": "How the widget renders its query results.",
        "oneOf": [
          {
            "type": "object",
            "title": "Table",
            "required": [
              "type"
            ],
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "table"
                ]
              },
              "prettyFormatting": {
                "type": "boolean",
                "default": true
              },
              "sorting": {
                "type": "array",
                "items": {
                  "type": "object",
                  "properties": {
                    "id": {
                      "type": "string"
                    },
                    "desc": {
                      "type": "boolean"
                    }
                  }
                }
              }
            }
          },
          {
            "type": "object",
            "title": "Chart",
            "required": [
              "type",
              "chartType",
              "xAxisColumn",
              "yAxisColumns",
              "groupByColumn",
              "stacked",
              "sortByColumn",
              "sortDirection",
              "aggregation"
            ],
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "chart"
                ]
              },
              "chartType": {
                "type": "string",
                "enum": [
                  "bar",
                  "line"
                ]
              },
              "xAxisColumn": {
                "type": "string",
                "nullable": true
              },
              "yAxisColumns": {
                "type": "array",
                "items": {
                  "type": "string"
                }
              },
              "groupByColumn": {
                "type": "string",
                "nullable": true
              },
              "stacked": {
                "type": "boolean"
              },
              "sortByColumn": {
                "type": "string",
                "nullable": true
              },
              "sortDirection": {
                "type": "string",
                "enum": [
                  "asc",
                  "desc"
                ]
              },
              "aggregation": {
                "type": "string",
                "enum": [
                  "sum",
                  "avg",
                  "count",
                  "min",
                  "max"
                ]
              },
              "seriesColors": {
                "type": "object",
                "additionalProperties": {
                  "type": "string"
                }
              }
            }
          },
          {
            "type": "object",
            "title": "Big number",
            "required": [
              "type",
              "column",
              "aggregation"
            ],
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "bignumber"
                ]
              },
              "column": {
                "type": "string"
              },
              "aggregation": {
                "type": "string",
                "enum": [
                  "sum",
                  "avg",
                  "count",
                  "min",
                  "max",
                  "first",
                  "last"
                ]
              },
              "sortDirection": {
                "type": "string",
                "enum": [
                  "asc",
                  "desc"
                ]
              },
              "abbreviate": {
                "type": "boolean",
                "default": false
              },
              "prefix": {
                "type": "string"
              },
              "suffix": {
                "type": "string"
              }
            }
          },
          {
            "type": "object",
            "title": "Section title",
            "required": [
              "type"
            ],
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "title"
                ]
              }
            }
          }
        ]
      },
      "DashboardWidgetPosition": {
        "type": "object",
        "description": "A position on the dashboard's 12-column grid.",
        "required": [
          "x",
          "y",
          "w",
          "h"
        ],
        "properties": {
          "x": {
            "type": "integer",
            "minimum": 0,
            "maximum": 11
          },
          "y": {
            "type": "integer",
            "minimum": 0
          },
          "w": {
            "type": "integer",
            "minimum": 1,
            "maximum": 12
          },
          "h": {
            "type": "integer",
            "minimum": 1
          }
        }
      },
      "DashboardRevision": {
        "type": "string",
        "description": "The `revision` from the dashboard you last read. Send it to reject the write with a 409 if someone else changed the dashboard in the meantime."
      },
      "DashboardObject": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "description": "The dashboard id, starting with `dashboard_`"
          },
          "title": {
            "type": "string"
          },
          "description": {
            "type": "string"
          },
          "revision": {
            "$ref": "#/components/schemas/DashboardRevision"
          },
          "createdAt": {
            "type": "string",
            "format": "date-time"
          },
          "updatedAt": {
            "type": "string",
            "format": "date-time"
          },
          "widgets": {
            "type": "array",
            "description": "Widgets in grid order, top to bottom then left to right.",
            "items": {
              "type": "object",
              "properties": {
                "id": {
                  "type": "string"
                },
                "title": {
                  "type": "string"
                },
                "query": {
                  "type": "string"
                },
                "display": {
                  "$ref": "#/components/schemas/DashboardWidgetDisplay"
                },
                "fillGaps": {
                  "type": "boolean"
                },
                "position": {
                  "$ref": "#/components/schemas/DashboardWidgetPosition"
                }
              }
            }
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/query/add-dashboard-widget

---

# Update dashboard widget

> Change a widget's title, query, display or position.

## OpenAPI

````json v3-openapi PATCH /api/v1/query/dashboards/{dashboardId}/widgets/{widgetId}
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/query/dashboards/{dashboardId}/widgets/{widgetId}": {
      "parameters": [
        {
          "name": "dashboardId",
          "in": "path",
          "required": true,
          "description": "The custom dashboard id, starting with `dashboard_`",
          "schema": {
            "type": "string"
          }
        },
        {
          "name": "widgetId",
          "in": "path",
          "required": true,
          "description": "The widget id",
          "schema": {
            "type": "string"
          }
        }
      ],
      "patch": {
        "x-trigger-access": "write:query",
        "operationId": "update_dashboard_widget_v1",
        "summary": "Update a dashboard widget",
        "description": "Change a widget's title, query, display or position.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "additionalProperties": false,
                "properties": {
                  "title": {
                    "type": "string"
                  },
                  "query": {
                    "type": "string"
                  },
                  "display": {
                    "$ref": "#/components/schemas/DashboardWidgetDisplay"
                  },
                  "fillGaps": {
                    "type": "boolean"
                  },
                  "position": {
                    "$ref": "#/components/schemas/DashboardWidgetPosition"
                  },
                  "revision": {
                    "$ref": "#/components/schemas/DashboardRevision"
                  }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "The updated dashboard",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/DashboardObject"
                }
              }
            }
          },
          "400": {
            "description": "Invalid widget, for example an invalid query"
          },
          "404": {
            "description": "Dashboard or widget not found"
          },
          "409": {
            "description": "The dashboard changed since `revision` was read"
          }
        },
        "tags": [
          "query"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { query } from \"@trigger.dev/sdk\";\n\nawait query.dashboards.widgets.update(\"dashboard_1234\", \"widget_1\", {\n  position: { x: 0, y: 0, w: 6, h: 10 },\n});"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "DashboardWidgetDisplay": {
        "description": "How the widget renders its query results.",
        "oneOf": [
          {
            "type": "object",
            "title": "Table",
            "required": [
              "type"
            ],
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "table"
                ]
              },
              "prettyFormatting": {
                "type": "boolean",
                "default": true
              },
              "sorting": {
                "type": "array",
                "items": {
                  "type": "object",
                  "properties": {
                    "id": {
                      "type": "string"
                    },
                    "desc": {
                      "type": "boolean"
                    }
                  }
                }
              }
            }
          },
          {
            "type": "object",
            "title": "Chart",
            "required": [
              "type",
              "chartType",
              "xAxisColumn",
              "yAxisColumns",
              "groupByColumn",
              "stacked",
              "sortByColumn",
              "sortDirection",
              "aggregation"
            ],
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "chart"
                ]
              },
              "chartType": {
                "type": "string",
                "enum": [
                  "bar",
                  "line"
                ]
              },
              "xAxisColumn": {
                "type": "string",
                "nullable": true
              },
              "yAxisColumns": {
                "type": "array",
                "items": {
                  "type": "string"
                }
              },
              "groupByColumn": {
                "type": "string",
                "nullable": true
              },
              "stacked": {
                "type": "boolean"
              },
              "sortByColumn": {
                "type": "string",
                "nullable": true
              },
              "sortDirection": {
                "type": "string",
                "enum": [
                  "asc",
                  "desc"
                ]
              },
              "aggregation": {
                "type": "string",
                "enum": [
                  "sum",
                  "avg",
                  "count",
                  "min",
                  "max"
                ]
              },
              "seriesColors": {
                "type": "object",
                "additionalProperties": {
                  "type": "string"
                }
              }
            }
          },
          {
            "type": "object",
            "title": "Big number",
            "required": [
              "type",
              "column",
              "aggregation"
            ],
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "bignumber"
                ]
              },
              "column": {
                "type": "string"
              },
              "aggregation": {
                "type": "string",
                "enum": [
                  "sum",
                  "avg",
                  "count",
                  "min",
                  "max",
                  "first",
                  "last"
                ]
              },
              "sortDirection": {
                "type": "string",
                "enum": [
                  "asc",
                  "desc"
                ]
              },
              "abbreviate": {
                "type": "boolean",
                "default": false
              },
              "prefix": {
                "type": "string"
              },
              "suffix": {
                "type": "string"
              }
            }
          },
          {
            "type": "object",
            "title": "Section title",
            "required": [
              "type"
            ],
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "title"
                ]
              }
            }
          }
        ]
      },
      "DashboardWidgetPosition": {
        "type": "object",
        "description": "A position on the dashboard's 12-column grid.",
        "required": [
          "x",
          "y",
          "w",
          "h"
        ],
        "properties": {
          "x": {
            "type": "integer",
            "minimum": 0,
            "maximum": 11
          },
          "y": {
            "type": "integer",
            "minimum": 0
          },
          "w": {
            "type": "integer",
            "minimum": 1,
            "maximum": 12
          },
          "h": {
            "type": "integer",
            "minimum": 1
          }
        }
      },
      "DashboardRevision": {
        "type": "string",
        "description": "The `revision` from the dashboard you last read. Send it to reject the write with a 409 if someone else changed the dashboard in the meantime."
      },
      "DashboardObject": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "description": "The dashboard id, starting with `dashboard_`"
          },
          "title": {
            "type": "string"
          },
          "description": {
            "type": "string"
          },
          "revision": {
            "$ref": "#/components/schemas/DashboardRevision"
          },
          "createdAt": {
            "type": "string",
            "format": "date-time"
          },
          "updatedAt": {
            "type": "string",
            "format": "date-time"
          },
          "widgets": {
            "type": "array",
            "description": "Widgets in grid order, top to bottom then left to right.",
            "items": {
              "type": "object",
              "properties": {
                "id": {
                  "type": "string"
                },
                "title": {
                  "type": "string"
                },
                "query": {
                  "type": "string"
                },
                "display": {
                  "$ref": "#/components/schemas/DashboardWidgetDisplay"
                },
                "fillGaps": {
                  "type": "boolean"
                },
                "position": {
                  "$ref": "#/components/schemas/DashboardWidgetPosition"
                }
              }
            }
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/query/update-dashboard-widget

---

# Delete dashboard widget

> Remove a widget from a custom dashboard.

## OpenAPI

````json v3-openapi DELETE /api/v1/query/dashboards/{dashboardId}/widgets/{widgetId}
{
  "openapi": "3.2.0",
  "info": {
    "title": "Trigger.dev v3 REST API",
    "description": "The REST API lets you trigger and manage runs on Trigger.dev. You can trigger a run, get the status of a run, and get the results of a run. ",
    "version": "2024-04",
    "license": {
      "name": "Apache 2.0",
      "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
    }
  },
  "servers": [
    {
      "url": "https://api.trigger.dev",
      "description": "Trigger.dev API"
    }
  ],
  "paths": {
    "/api/v1/query/dashboards/{dashboardId}/widgets/{widgetId}": {
      "parameters": [
        {
          "name": "dashboardId",
          "in": "path",
          "required": true,
          "description": "The custom dashboard id, starting with `dashboard_`",
          "schema": {
            "type": "string"
          }
        },
        {
          "name": "widgetId",
          "in": "path",
          "required": true,
          "description": "The widget id",
          "schema": {
            "type": "string"
          }
        }
      ],
      "delete": {
        "x-trigger-access": "write:query",
        "operationId": "delete_dashboard_widget_v1",
        "summary": "Delete a dashboard widget",
        "description": "Remove a widget from a custom dashboard.",
        "parameters": [
          {
            "name": "revision",
            "in": "query",
            "required": false,
            "description": "The revision you last read. The delete fails with a 409 if the dashboard changed since.",
            "schema": {
              "type": "string"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "The updated dashboard",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/DashboardObject"
                }
              }
            }
          },
          "404": {
            "description": "Dashboard or widget not found"
          },
          "409": {
            "description": "The dashboard changed since `revision` was read"
          }
        },
        "tags": [
          "query"
        ],
        "security": [
          {
            "secretKey": []
          }
        ],
        "x-codeSamples": [
          {
            "lang": "typescript",
            "source": "import { query } from \"@trigger.dev/sdk\";\n\nawait query.dashboards.widgets.del(\"dashboard_1234\", \"widget_1\");"
          }
        ]
      }
    }
  },
  "components": {
    "schemas": {
      "DashboardObject": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "description": "The dashboard id, starting with `dashboard_`"
          },
          "title": {
            "type": "string"
          },
          "description": {
            "type": "string"
          },
          "revision": {
            "$ref": "#/components/schemas/DashboardRevision"
          },
          "createdAt": {
            "type": "string",
            "format": "date-time"
          },
          "updatedAt": {
            "type": "string",
            "format": "date-time"
          },
          "widgets": {
            "type": "array",
            "description": "Widgets in grid order, top to bottom then left to right.",
            "items": {
              "type": "object",
              "properties": {
                "id": {
                  "type": "string"
                },
                "title": {
                  "type": "string"
                },
                "query": {
                  "type": "string"
                },
                "display": {
                  "$ref": "#/components/schemas/DashboardWidgetDisplay"
                },
                "fillGaps": {
                  "type": "boolean"
                },
                "position": {
                  "$ref": "#/components/schemas/DashboardWidgetPosition"
                }
              }
            }
          }
        }
      },
      "DashboardRevision": {
        "type": "string",
        "description": "The `revision` from the dashboard you last read. Send it to reject the write with a 409 if someone else changed the dashboard in the meantime."
      },
      "DashboardWidgetDisplay": {
        "description": "How the widget renders its query results.",
        "oneOf": [
          {
            "type": "object",
            "title": "Table",
            "required": [
              "type"
            ],
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "table"
                ]
              },
              "prettyFormatting": {
                "type": "boolean",
                "default": true
              },
              "sorting": {
                "type": "array",
                "items": {
                  "type": "object",
                  "properties": {
                    "id": {
                      "type": "string"
                    },
                    "desc": {
                      "type": "boolean"
                    }
                  }
                }
              }
            }
          },
          {
            "type": "object",
            "title": "Chart",
            "required": [
              "type",
              "chartType",
              "xAxisColumn",
              "yAxisColumns",
              "groupByColumn",
              "stacked",
              "sortByColumn",
              "sortDirection",
              "aggregation"
            ],
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "chart"
                ]
              },
              "chartType": {
                "type": "string",
                "enum": [
                  "bar",
                  "line"
                ]
              },
              "xAxisColumn": {
                "type": "string",
                "nullable": true
              },
              "yAxisColumns": {
                "type": "array",
                "items": {
                  "type": "string"
                }
              },
              "groupByColumn": {
                "type": "string",
                "nullable": true
              },
              "stacked": {
                "type": "boolean"
              },
              "sortByColumn": {
                "type": "string",
                "nullable": true
              },
              "sortDirection": {
                "type": "string",
                "enum": [
                  "asc",
                  "desc"
                ]
              },
              "aggregation": {
                "type": "string",
                "enum": [
                  "sum",
                  "avg",
                  "count",
                  "min",
                  "max"
                ]
              },
              "seriesColors": {
                "type": "object",
                "additionalProperties": {
                  "type": "string"
                }
              }
            }
          },
          {
            "type": "object",
            "title": "Big number",
            "required": [
              "type",
              "column",
              "aggregation"
            ],
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "bignumber"
                ]
              },
              "column": {
                "type": "string"
              },
              "aggregation": {
                "type": "string",
                "enum": [
                  "sum",
                  "avg",
                  "count",
                  "min",
                  "max",
                  "first",
                  "last"
                ]
              },
              "sortDirection": {
                "type": "string",
                "enum": [
                  "asc",
                  "desc"
                ]
              },
              "abbreviate": {
                "type": "boolean",
                "default": false
              },
              "prefix": {
                "type": "string"
              },
              "suffix": {
                "type": "string"
              }
            }
          },
          {
            "type": "object",
            "title": "Section title",
            "required": [
              "type"
            ],
            "properties": {
              "type": {
                "type": "string",
                "enum": [
                  "title"
                ]
              }
            }
          }
        ]
      },
      "DashboardWidgetPosition": {
        "type": "object",
        "description": "A position on the dashboard's 12-column grid.",
        "required": [
          "x",
          "y",
          "w",
          "h"
        ],
        "properties": {
          "x": {
            "type": "integer",
            "minimum": 0,
            "maximum": 11
          },
          "y": {
            "type": "integer",
            "minimum": 0
          },
          "w": {
            "type": "integer",
            "minimum": 1,
            "maximum": 12
          },
          "h": {
            "type": "integer",
            "minimum": 1
          }
        }
      }
    },
    "securitySchemes": {
      "secretKey": {
        "type": "http",
        "scheme": "bearer",
        "description": "Use a named environment API key. It starts with `tr_dev_sk_`, `tr_prod_sk_`, `tr_stg_sk_`, etc.\n\nCreate a named API key in the API Keys section of your Trigger.dev project dashboard. Choose the narrowest access preset that supports your integration.\n\nOur TypeScript SDK will default to using the value of the `TRIGGER_SECRET_KEY` environment variable if it is set. If you are using the SDK in a different environment, you can set the key using the `configure` function.\n\n```typescript\nimport { configure } from \"@trigger.dev/sdk\";\n\nconfigure({ accessToken: \"tr_dev_sk_1234\" });\n```\n"
      }
    }
  }
}
````


Source: https://trigger.dev/docs/management/query/delete-dashboard-widget
