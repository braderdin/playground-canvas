# Reference: docs_fireworks_ai_nexus_signals
> Source: https://docs.fireworks.ai/nexus/signals.md | Category: Agent_Frameworks_AI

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

# Signals API

> Send judge scores, user ratings, and outcomes for your Nexus sessions so Fireworks can tune Nexus Auto for your account.

A signal is one piece of feedback about a Nexus session or request, such as a judge score, a thumbs up, or "PR merged". Send signals from your backend with one REST endpoint. Fireworks stores them per account and joins them to the matching sessions, so feedback from your account only affects your account.

> [!NOTE]
>
> The Signals API is separate from the [Responses API](https://docs.fireworks.ai/guides/response-api.md) and the training APIs. Use this page for submitting feedback about Nexus traffic. For every field, limit, and error, see the [Create Signals](https://docs.fireworks.ai/api-reference/create-signals.md) reference.

## Before you start

You need three things:

1. **Your account ID.** It's the account your Nexus traffic runs on. To look it up from a key:

   ```bash wrap theme={null}
   curl -s -o /dev/null -D - https://api.fireworks.ai/verifyApiKey \
     -H "Authorization: Bearer $FIREWORKS_API_KEY" | grep -i x-fireworks-account-id
   ```

   Drop any `accounts/` prefix from the value.

2. **An API key for that account.** See [Which API key to use](#which-api-key-to-use).

3. **Session IDs on your inference requests.** Send a stable `x-fireworks-session-id` header on every turn of a conversation, and use the same value as `session_id` when you send a signal. See [Session headers](https://docs.fireworks.ai/nexus/llm-gateways.md#session-headers).

> [!WARNING]
>
> If you don't send a session header, Fireworks assigns a placeholder that isn't unique to the session, and your signals can't be joined to it. For feedback on one request, use the `x-firerouter-trace-id` response header as `trace_id` instead.

## Which API key to use

Use a Fireworks API key (`fw_...`) for a [service account](https://docs.fireworks.ai/nexus/service-accounts.md) or member of the account with a standard role (Admin, Member, Contributor, or Inference User). For backend integrations and pipelines, prefer a service account key stored in your secret manager.

* The key must belong to the account in the URL. A key from another account, such as a separate Fireworks Platform account, gets `404`.
* Service accounts with custom roles aren't supported yet and get `403`.

Send the key in one of these headers:

* `Authorization: Bearer fw_...`
* `X-Api-Key: fw_...`
* `X-Fireworks-Api-Key: fw_...`

## Send a signal

`POST https://api.fireworks.ai/v1/accounts/{account_id}/signals:batch`

```bash wrap theme={null}
curl -X POST "https://api.fireworks.ai/v1/accounts/$ACCOUNT_ID/signals:batch" \
  -H "Authorization: Bearer $FIREWORKS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "d0adee69-0689-48c2-9a39-44fef34fd816",
    "external_event_id": "evt_task_42",
    "signal_name": "task_passed",
    "value": {"bool_value": true}
  }'
```

Each signal needs:

* `session_id` (or `trace_id`): what the feedback is about.
* `external_event_id`: your ID for the event. Retrying with the same ID is safe and doesn't create a duplicate.
* `signal_name`: what you're measuring, such as `task_passed` or `judge_score`.
* `value`: one of `bool_value`, `int_value`, or `double_value`. Text values aren't supported.

To send up to 100 signals in one request, wrap them in `{"signals": [...]}`. The batch is atomic: if any signal is invalid, none are stored.

## Limitations

* You can't read signals back through the API yet.
* Keyless (workload identity) auth and write-only custom-role service accounts aren't supported yet.

## See also

* [Create Signals](https://docs.fireworks.ai/api-reference/create-signals.md): fields, response, retries, limits, and errors
* [APIs and SDKs](https://docs.fireworks.ai/nexus/apis-and-sdks.md)
* [Service accounts](https://docs.fireworks.ai/nexus/service-accounts.md)
