# Reference: trigger_dev_docs_ai_chat_agent_compute_costs
> Source: https://trigger.dev/docs/ai-chat/agent-compute-costs.md | Category: Modern_Web_JS_Runners

---
title: "Agents are only billed while they're working"
description: "You don't pay for compute while your AI agent waits for a user reply, an approval or a webhook. See what stops billing, what keeps an agent billed, and when an idle agent's run ends."
url: "https://trigger.dev/docs/ai-chat/agent-compute-costs"
last_updated: 2026-12-02
section: "Documentation"
group: "Agents"
related:
  - title: "How the AI Agents SDK works"
    url: "https://trigger.dev/docs/ai-chat/how-it-works"
    rel: previous
  - title: "Prompts"
    url: "https://trigger.dev/docs/ai/prompts"
    rel: next
  - title: "AI Agents"
    url: "https://trigger.dev/docs/ai-chat/overview"
    rel: sibling
  - title: "Quick Start"
    url: "https://trigger.dev/docs/ai-chat/quick-start"
    rel: sibling
  - title: "Migrate from an AI SDK route handler"
    url: "https://trigger.dev/docs/ai-chat/migrating-from-a-route-handler"
    rel: sibling
  - title: "Anatomy of an agent"
    url: "https://trigger.dev/docs/ai-chat/anatomy"
    rel: sibling
  - title: "Backend"
    url: "https://trigger.dev/docs/ai-chat/backend"
    rel: sibling
  - title: "Lifecycle hooks"
    url: "https://trigger.dev/docs/ai-chat/lifecycle-hooks"
    rel: sibling
  - title: "Tools"
    url: "https://trigger.dev/docs/ai-chat/tools"
    rel: sibling
  - title: "Frontend"
    url: "https://trigger.dev/docs/ai-chat/frontend"
    rel: sibling
  - title: "Server-Side Chat"
    url: "https://trigger.dev/docs/ai-chat/server-chat"
    rel: sibling
  - title: "Sessions"
    url: "https://trigger.dev/docs/ai-chat/sessions"
    rel: sibling
---

# Agents are only billed while they're working

> You don't pay for compute while your AI agent waits for a user reply, an approval or a webhook. See what stops billing, what keeps an agent billed, and when an idle agent's run ends.

**On Trigger.dev Cloud, you pay for an agent's compute while its code is running, not while it waits for a user, an approval or a webhook.** By default an agent stays on for 30 seconds after each reply before billing stops, and every run also has a small invocation cost.

## When an agent is billed

- **Working** means its code is running on a machine. That includes waiting for the model to reply, because your code is still running.
- **Waiting** means it's waiting on something outside itself, like the user's next message. Billing stops once the agent is in the wait, after the wait itself is set up (for example, `triggerAndWait()` first triggers the child task). For the user's next message, it stops once the short idle window below ends. Soon after, we save the agent and switch the machine off, which we call suspending. When there's something to do, we switch it back on and your code carries on from the same line, with its variables intact. Nothing is replayed.

With the settings in the example below, an agent that works for 10 seconds and then waits a day for a person to reply is billed for the 10 seconds, not the day, plus the run's invocation cost.

## An agent stays on for 30 seconds after each reply

After each reply, the agent stays on in case the user answers quickly. That time is billed, and the agent keeps its concurrency slot. Set [`idleTimeoutInSeconds`](https://trigger.dev/docs/ai-chat/reference.md#chatagentoptions) to `0` to skip that window, so billing stops right after each reply, once any `onChatSuspend` hook has run, unless a message is already waiting. The agent suspends soon after if it's still waiting.

## The run ends after an hour without a message

If no message arrives within an hour after that idle window, the run ends. The next message starts a new run that picks the conversation up from [transcript storage](https://trigger.dev/docs/ai-chat/transcript-storage.md). That's slower than waking a suspended agent, the new run has its own [invocation cost](https://trigger.dev/pricing), and it runs on your latest deployed version, unless the session is [pinned to a version](https://trigger.dev/docs/ai-chat/patterns/version-upgrades.md). Change the hour with [`turnTimeout`](https://trigger.dev/docs/ai-chat/reference.md#chatagentoptions).

## A refund agent stops billing while it waits for approval

This agent asks before it issues a refund, and billing stops while it waits for the user to approve.

```ts trigger/support-agent.ts
import { chat } from "@trigger.dev/sdk/ai";
import { tool, stepCountIs } from "ai";
import { anthropic } from "@ai-sdk/anthropic";
import { z } from "zod";
import { refund } from "@/lib/refunds"; // Your own refund code

const issueRefund = tool({
  description: "Refund an order after the user approves.",
  inputSchema: z.object({ orderId: z.string() }),
  needsApproval: true,
  execute: async ({ orderId }) => refund(orderId),
});

export const supportAgent = chat.agent({
  id: "support-agent",
  tools: { issueRefund },
  idleTimeoutInSeconds: 0, // Stop billing as soon as each reply ends
  turnTimeout: "24h", // Keep the run open for a day between messages
  run: async ({ messages, tools, signal, streamText }) => {
    return streamText({
      model: anthropic("claude-sonnet-5-5"),
      messages,
      tools,
      abortSignal: signal,
      stopWhen: stepCountIs(15),
    });
  },
});
```

See [human-in-the-loop](https://trigger.dev/docs/ai-chat/patterns/human-in-the-loop.md) for the frontend side.

## What stops billing

Billing stops while an agent waits on something outside itself:

- The user's next message ([chat agents](https://trigger.dev/docs/ai-chat/how-it-works.md))
- Someone approving a tool or answering a question ([human-in-the-loop](https://trigger.dev/docs/ai-chat/patterns/human-in-the-loop.md)), or completing a [wait token](https://trigger.dev/docs/wait-for-token.md)
- A subtask started with [`triggerAndWait()`](https://trigger.dev/docs/triggering.md#yourtask-triggerandwait)
- A [webhook](https://trigger.dev/docs/webhooks/waiters.md) or data on an [input stream](https://trigger.dev/docs/tasks/streams.md#input-streams) (`.wait()`)
- A [`wait.for()`](https://trigger.dev/docs/wait-for.md) or [`wait.until()`](https://trigger.dev/docs/wait-until.md) longer than 5 seconds

## What keeps an agent billed

Everything else, including:

- The idle window after each reply (30 seconds by default)
- Waiting for a model or API to reply (`streamText()`, `generateText()`, `fetch()`)
- Running tools
- Polling, `setTimeout` and sleep helpers
- Streaming a [sub-agent](https://trigger.dev/docs/ai-chat/patterns/sub-agents.md)'s reply with `chat.forwardSubAgent()`
- Listening on an input stream with `.once()` or `.on()`
- A `wait.for()` or `wait.until()` of 5 seconds or less, which runs in your process

If your agent polls another system, have that system complete a [wait token](https://trigger.dev/docs/wait-for-token.md) or send a [webhook](https://trigger.dev/docs/webhooks/waiters.md) instead. Your agent then stops billing while it waits.

## Other details that affect what you pay

- **Suspended agents don't use your concurrency.** An agent keeps its slot during the idle window and until it's suspended. When it wakes up, it keeps its original place in the queue, so it usually runs before newer runs. A newer run with a higher priority can still go first.
- **Subtasks are billed separately.** A subtask started with `triggerAndWait()` is billed for its own working time and has its own invocation cost.
- **Waiting time doesn't count toward [`maxDuration`](https://trigger.dev/docs/runs/max-duration.md).** The idle window after each reply does.
- **Database connections can be closed while an agent is suspended.** Use a pool that reconnects ([details](https://trigger.dev/docs/database-connections.md#how-suspend-affects-connections)).
- **An agent that wakes up runs on the version it started on**, even if you deploy while it's waiting ([version locking](https://trigger.dev/docs/versioning.md#version-locking)).

## Check what an agent cost

Once a run finishes, its details panel in the dashboard shows its usage duration, invocation cost and compute cost. See [pricing](https://trigger.dev/pricing) for rates and [how to reduce your spend](https://trigger.dev/docs/how-to-reduce-your-spend.md) for other savings.
