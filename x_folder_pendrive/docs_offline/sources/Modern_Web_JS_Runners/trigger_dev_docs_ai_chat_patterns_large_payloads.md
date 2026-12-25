# Reference: trigger_dev_docs_ai_chat_patterns_large_payloads
> Source: https://trigger.dev/docs/ai-chat/patterns/large-payloads.md | Category: Modern_Web_JS_Runners

---
title: "Large payloads in chat.agent"
description: "Why a single chunk on the chat stream is capped at ~1 MiB, what error you'll see, and how to work around it with ID references."
url: "https://trigger.dev/docs/ai-chat/patterns/large-payloads"
last_updated: 2026-07-02
section: "Documentation"
group: "Agents"
related:
  - title: "Tool result auditing"
    url: "https://trigger.dev/docs/ai-chat/patterns/tool-result-auditing"
    rel: previous
  - title: "Agent Skills"
    url: "https://trigger.dev/docs/ai-chat/patterns/skills"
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

# Large payloads in chat.agent

> Why a single chunk on the chat stream is capped at \~1 MiB, what error you'll see, and how to work around it with ID references.

The realtime stream that backs `chat.agent` enforces a **per-record cap of \~1 MiB** (`1048576` bytes minus a small envelope reserve). Anything written through the chat output — auto-piped LLM chunks, `chat.response.write`, custom `writer.write` parts — counts as one record per chunk and is rejected if it crosses the cap.

This is a platform-level limit and cannot be raised per project or per stream.

## What you'll see

When a chunk crosses the cap, the run fails with a typed [`ChatChunkTooLargeError`](https://trigger.dev/docs/ai-chat/error-handling.md):

```
ChatChunkTooLargeError: chat.agent chunk of type "tool-output-available" is 2000126 bytes,
over the realtime stream's per-record cap of 1047552 bytes. For oversized payloads
(e.g. large tool outputs), write the value to your own store and emit only an id/url
through the chat stream — see https://trigger.dev/docs/ai-chat/patterns/large-payloads.
```

The error includes:

- `chunkType` — discriminant on the chunk that failed (e.g. `tool-output-available`, `data-handover`, `text-delta`).
- `chunkSize` — UTF-8 byte count of the JSON-serialized record.
- `maxSize` — the effective cap.

You can catch and re-throw / log it explicitly:

```ts
import { ChatChunkTooLargeError, isChatChunkTooLargeError } from "@trigger.dev/sdk";

try {
  await someWrite();
} catch (err) {
  if (isChatChunkTooLargeError(err)) {
    logger.error("Oversized chunk", { type: err.chunkType, size: err.chunkSize });
  }
  throw err;
}
```

## Most common cause: large tool outputs

If you return a `streamText` result from `run()`, the AI SDK auto-pipes its `UIMessageStream` into the chat output. A tool whose result object is large (a fetched HTML body, a CSV blob, an image as base64, a deep DB row dump) gets emitted as one `tool-output-available` chunk — and that's the chunk that overruns.

**Diagnose first**: log tool sizes during development.

```ts
const fetchPage = tool({
  inputSchema: z.object({ url: z.string().url() }),
  execute: async ({ url }) => {
    const html = await (await fetch(url)).text();
    if (html.length > 500_000) {
      logger.warn("Large tool output", { tool: "fetchPage", bytes: html.length });
    }
    return { html };
  },
});
```

If the size is unbounded by input, fix the tool — not the stream.

## ID-reference pattern

Store the large value in your own database (or object store) and emit only an identifier through the chat stream. The frontend fetches the full payload separately on demand.

This keeps the chat stream small, predictable, and resumable, and lets you reuse the value across turns or sessions without re-streaming it.

**task.ts**

```ts task.ts
import { chat } from "@trigger.dev/sdk/ai";
import { tool } from "ai";
import { z } from "zod";

const fetchPage = tool({
  description: "Fetch a URL and store the HTML for later inspection.",
  inputSchema: z.object({ url: z.string().url() }),
  execute: async ({ url }) => {
    const html = await (await fetch(url)).text();
    const docId = await db.documents.create({
      data: { url, html, byteSize: html.length },
    });

    // Tool result is small — just an id and metadata.
    // The model and the UI both work with this lightweight handle.
    return {
      docId,
      url,
      byteSize: html.length,
      preview: html.slice(0, 500),
    };
  },
});
```

**api/document/\[id]/route.ts**

```ts api/document/[id]/route.ts
// Frontend fetches the full document on demand.
import { auth, currentUser } from "@/lib/auth";

export async function GET(_req: Request, { params }: { params: { id: string } }) {
  const user = await currentUser();
  const doc = await db.documents.findUniqueOrThrow({
    where: { id: params.id, userId: user.id },
  });
  return new Response(doc.html, { headers: { "content-type": "text/html" } });
}
```

**component.tsx**

```tsx component.tsx
function ToolResultCard({ part }: { part: ToolUIPart<"fetchPage"> }) {
  const { docId, url, byteSize, preview } = part.output;
  return (
    <div>
      <p>{url} — {(byteSize / 1024).toFixed(0)} KB</p>
      <pre>{preview}…</pre>
      <a href={`/api/document/${docId}`}>Open full HTML</a>
    </div>
  );
}
```

The same pattern works for `chat.response.write` — push the heavy value to your DB, then emit a small data part with the id:

```ts
const id = await db.attachments.create({ data: { content: hugeReport } });
chat.response.write({ type: "data-report", data: { id, summary: shortSummary } });
```

> [!TIP]
> Persist the large value **before** you emit the id chunk. If the chunk reaches the UI before the row is written, the frontend gets a 404 on the follow-up fetch.

## Transient UI parts

For progress indicators or status data that should stream to the UI but not persist into the response message, use `chat.response.write` with `transient: true`. The chunk still travels on the chat stream (so the 1 MiB per-record cap still applies), but it never lands in `responseMessage` or `uiMessages`:

```ts
chat.response.write({
  type: "data-progress",
  data: { percent: 50 },
  transient: true,
});
```

For genuinely high-volume diagnostic data (per-token traces, large debug dumps), don't try to ship it through the realtime stream at all. Log to your own store (DB, object storage, OTel logger) and surface it through a separate UI route that isn't tied to the chat session.

## What does **not** trigger the cap

These calls don't go through the realtime stream and have no per-record cap:

- [`chat.history.set` / `slice` / `replace` / `remove`](https://trigger.dev/docs/ai-chat/backend.md#chat-history) — locals-only mutations on the in-memory message list.
- [`chat.inject`](https://trigger.dev/docs/ai-chat/background-injection.md#chat-inject) — appends to the run's pending message queue, not the stream.
- [`chat.defer`](https://trigger.dev/docs/ai-chat/background-injection.md#chat-defer-standalone) — promise registry; awaited at turn boundaries, never serialized to the stream.

The control markers `chat.agent` emits internally (`trigger:turn-complete`, `trigger:upgrade-required`) are tiny by construction.

## See also

- [Error handling](https://trigger.dev/docs/ai-chat/error-handling.md) — how `ChatChunkTooLargeError` flows through the layers.
- [Database persistence](https://trigger.dev/docs/ai-chat/patterns/database-persistence.md) — your own store as the durable backing for ID references.
- [Client protocol](https://trigger.dev/docs/ai-chat/client-protocol.md) — chunk shapes that travel on the chat stream.
