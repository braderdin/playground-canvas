# Reference: trigger_dev_docs_oidc_custom
> Source: https://trigger.dev/docs/oidc/custom.md | Category: Modern_Web_JS_Runners

---
title: "Custom OIDC integrations"
description: "Connect tasks to services without an official Trigger.dev OIDC integration."
url: "https://trigger.dev/docs/oidc/custom"
last_updated: 2026-12-16
section: "Documentation"
group: "Fundamentals"
related:
  - title: "Connect to OpenRouter"
    url: "https://trigger.dev/docs/oidc/openrouter"
    rel: previous
  - title: "MCP servers"
    url: "https://trigger.dev/docs/mcp-introduction"
    rel: next
  - title: "Tasks: Overview"
    url: "https://trigger.dev/docs/tasks/overview"
    rel: sibling
  - title: "schemaTask"
    url: "https://trigger.dev/docs/tasks/schemaTask"
    rel: sibling
  - title: "Scheduled tasks (cron)"
    url: "https://trigger.dev/docs/tasks/scheduled"
    rel: sibling
  - title: "Triggering"
    url: "https://trigger.dev/docs/triggering"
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
---

# Custom OIDC integrations

> Connect tasks to services without an official Trigger.dev OIDC integration.

Use `auth.getOIDCToken()` with a service that accepts external OIDC identities for workload authentication. You configure trust in that service and implement its authentication flow.

Support for OIDC user login does not necessarily mean a service accepts workload identities. Check the service's federation documentation before starting.

## Configure trust

Follow the [OIDC prerequisites](https://trigger.dev/docs/oidc.md#prerequisites), then go to the [OIDC](https://cloud.trigger.dev/_/oidc) page for your environment and copy the issuer URL and subject.

In the receiving service:

1. Register your organization's issuer, `https://oidc.trigger.dev/YOUR_ORG_SLUG`, using its [discovery endpoint](https://trigger.dev/docs/oidc.md#how-tokens-work) or signing keys as required.
2. Configure the expected audience. Use the service's required value, or choose one if it allows you to.
3. Restrict access to the exact environment subject, directly or through the service's identity-mapping rules. To limit access to one task, also require the `task_id` claim to equal the task's `id`, if the service can match custom claims. See [token claims](https://trigger.dev/docs/oidc.md#token-claims).
4. Grant the identity only the permissions your task needs.

The service must verify the signature, issuer, audience, and expiry, and enforce the subject restriction. Trusting the issuer and audience alone does not isolate access to one environment.

## Request a token

Request a token inside your task with the exact audience configured in the receiving service:

```typescript
import { auth, task } from "@trigger.dev/sdk";

export const federatedTask = task({
  id: "federated-task",
  run: async () => {
    const { token } = await auth.getOIDCToken({
      audience: "https://service.example.com",
    });

    // Use the service's documented token exchange or authentication flow here.
    // Never log or return the token.
  },
});
```

`auth.getOIDCToken({ audience })` returns `Promise<{ token: string; expiresAt: Date }>`.

Most services exchange the token for service-specific credentials. Follow their documentation for the endpoint, request format, and credential refresh behavior. Send the OIDC token directly as a bearer token only if the service explicitly supports that flow.

Keep tokens and credentials within the executing run and refresh before expiry. Redeploy with the updated CLI and SDK, then start a new run. For local Development runs, use the service's own development credentials instead.
