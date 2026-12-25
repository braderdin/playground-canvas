# Reference: trigger_dev_docs_quick_start
> Source: https://trigger.dev/docs/quick-start.md | Category: Modern_Web_JS_Runners

---
title: "Quick start: add Trigger.dev to your project"
description: "Set up Trigger.dev in your existing project in under 3 minutes. Install the SDK, create your first task, and trigger it from your code."
url: "https://trigger.dev/docs/quick-start"
last_updated: 2026-12-11
section: "Documentation"
group: "Getting started"
related:
  - title: "Building with AI"
    url: "https://trigger.dev/docs/building-with-ai"
    rel: previous
  - title: "Manual setup"
    url: "https://trigger.dev/docs/manual-setup"
    rel: next
  - title: "Trigger.dev docs"
    url: "https://trigger.dev/docs/introduction"
    rel: sibling
  - title: "How Trigger.dev works"
    url: "https://trigger.dev/docs/how-it-works"
    rel: sibling
  - title: "Limits"
    url: "https://trigger.dev/docs/limits"
    rel: sibling
  - title: "Security and compliance"
    url: "https://trigger.dev/docs/security-and-compliance"
    rel: sibling
---

# Quick start: add Trigger.dev to your project

> Set up Trigger.dev in your existing project in under 3 minutes. Install the SDK, create your first task, and trigger it from your code.

## Copy the setup prompt

Copy this prompt into your AI coding assistant from your app's directory:

Fastest way to start

```text
Bootstrap a Trigger.dev project: https://trigger.dev/SKILL.md
```

Your agent guides you through login, choosing or creating an organization and project, and running your first task locally. You authorize login yourself, and the agent asks when a choice is ambiguous.

[Read the full setup instructions](https://trigger.dev/SKILL.md) before running.

## Manual setup

### 1. Create a Trigger.dev account

Sign up at [Trigger.dev Cloud](https://cloud.trigger.dev) (or [self-host](https://trigger.dev/docs/self-hosting/overview.md)). The onboarding flow will guide you through creating your first organization and project.

### 2. Run the CLI `init` command

The easiest way to get started is to use the CLI. It will add Trigger.dev to your existing project, create a `/trigger` folder and give you an example task.

Run this command in the root of your project to get started:

**npm**

```bash npm
npx trigger.dev@latest init
```

**pnpm**

```bash pnpm
pnpm dlx trigger.dev@latest init
```

**yarn**

```bash yarn
yarn dlx trigger.dev@latest init
```

It will do a few things:

> [!TIP]
> **MCP Server**
>
> Our [Trigger.dev MCP server](https://trigger.dev/docs/mcp-introduction.md) gives your AI assistant direct access to Trigger.dev tools; search docs, trigger tasks, deploy projects, and monitor runs. We recommend installing it for the best developer experience.

1. Ask if you want to set up AI tooling: the [Trigger.dev MCP server](https://trigger.dev/docs/mcp-introduction.md) and/or Trigger.dev agent skills (shown the first time you run init). If you choose either, you can let your AI assistant finish the setup instead of the CLI.
2. Log you into the CLI if you're not already logged in.
3. Ask you to select your project.
4. Install the required SDK packages.
5. Ask where you'd like to create the `/trigger` directory and create it with an example task.
6. Create a `trigger.config.ts` file in the root of your project.

Install the "Hello World" example task when prompted. We'll use this task to test the setup.

### 3. Run the CLI `dev` command

The CLI `dev` command runs a server for your tasks. It watches for changes in your `/trigger` directory and communicates with the Trigger.dev platform to register your tasks, perform runs, and send data back and forth.

It can also update your `@trigger.dev/*` packages to prevent version mismatches and failed deploys. You will always be prompted first.

**npm**

```bash npm
npx trigger.dev@latest dev
```

**pnpm**

```bash pnpm
pnpm dlx trigger.dev@latest dev
```

**yarn**

```bash yarn
yarn dlx trigger.dev@latest dev
```

### 4. Perform a test run using the dashboard

The CLI `dev` command spits out various useful URLs, including a link to the dashboard. Open it, find your Example task on the Tasks page, and press the "Test" button to open its test page.

Most tasks have a "payload" which you enter in the JSON editor, but our example task doesn't need any input. You can also configure run options, pre-populate the form from recent runs, and save run templates.

Press the "Run test" button.

\[Dashboard: A task's test page in the dashboard, for the hello-world task in Development. Top right: Templates and Recent runs. On the left, a JSON editor with Payload and Metadata tabs holds the payload { "name": "Acme" }. On the right, the Options tab sets the machine, version, region and queue (more options below), next to AI and Schema tabs. At the bottom: "This test will run in Development", a button to save a template and the Run test button.]

### 5. View your run

Congratulations, you should see the run page which will live reload showing you the current state of the run.

\[Dashboard: The run page for a finished hello-world run, in Development. At the top are the run ID, a Run docs button, and a toolbar with a log search box, Queue time and Errors only switches, and the Replay run button at the right. On the left is the trace: hello-world (Root, Completed), Attempt 1, run(), the log "Hello, world!", wait.for() 5 seconds and a warning, each with its bar or dot on the timeline beside it. On the right the inspector shows the run's Overview tab (the other tabs are Detail, Context and Metadata): Completed, the Triggered, Dequeued, Started and Finished times, the Payload and the Output.]

If you go back to your terminal you'll see that the dev command also shows the task status and links to the run log.

![Terminal showing completed run](https://trigger.dev/docs/images/terminal-completed-run.png)

> [!NOTE]
> Two install and startup warnings are safe to ignore: npm 12 [blocking install scripts](https://trigger.dev/docs/troubleshooting.md#install-scripts-blocked-by-npm-12), and a [`localStorage` warning](https://trigger.dev/docs/troubleshooting.md#localstorage-warning-on-node-25-and-later) on Node 25 and later, as long as `trigger dev` reaches "Local worker ready".

## Triggering tasks from your app

The test page in the dashboard verifies that your task works. To trigger tasks from your own code, open the API Keys page for your Development environment and create a named key with **Trigger only** access. Set the key as `TRIGGER_SECRET_KEY` in your `.env` file.

```bash .env
TRIGGER_SECRET_KEY=tr_dev_sk_...
```

See [Triggering](https://trigger.dev/docs/triggering.md) for the full guide, or jump straight to framework-specific setup for [Next.js](https://trigger.dev/docs/guides/frameworks/nextjs.md), [Remix](https://trigger.dev/docs/guides/frameworks/remix.md), or [Node.js](https://trigger.dev/docs/guides/frameworks/nodejs.md).

## Next steps

- [How to trigger your tasks](https://trigger.dev/docs/triggering.md): Trigger tasks from your backend code
- [Writing tasks](https://trigger.dev/docs/tasks/overview.md): Task options, lifecycle hooks, retries, and queues
- [Guides and example projects](https://trigger.dev/docs/guides/introduction.md): Framework guides and working example repos
- [Building with AI](https://trigger.dev/docs/building-with-ai.md): Build Trigger.dev projects using AI coding assistants
