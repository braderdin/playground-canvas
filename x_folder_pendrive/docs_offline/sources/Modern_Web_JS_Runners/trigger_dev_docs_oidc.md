# Reference: trigger_dev_docs_oidc
> Source: https://trigger.dev/docs/oidc.md | Category: Modern_Web_JS_Runners

---
title: "OpenID Connect (OIDC)"
description: "Use workload identity to access external services from your tasks without storing long-lived credentials."
url: "https://trigger.dev/docs/oidc"
last_updated: 2026-12-16
section: "Documentation"
group: "Fundamentals"
related:
  - title: "Leaked API keys"
    url: "https://trigger.dev/docs/apikeys/leaked-keys"
    rel: previous
  - title: "Connect to AWS"
    url: "https://trigger.dev/docs/oidc/aws"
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

# OpenID Connect (OIDC)

> Use workload identity to access external services from your tasks without storing long-lived credentials.

Trigger.dev uses **workload identity** in an OpenID Connect (OIDC) flow to let your tasks authenticate to external services without storing long-lived access keys.

Instead of saving a service's credentials as environment variables, configure it to trust Trigger.dev as an identity provider. Your task requests a signed, short-lived token that identifies its environment. The service verifies that identity and grants the permissions you configure, usually by exchanging the token for temporary credentials.

This gives you:

- **No stored access keys**: tasks obtain short-lived credentials when they need them.
- **Environment-specific access**: grant different permissions to Production, Staging, and individual Preview environments.
- **Organization-scoped trust**: each organization has its own issuer URL, `https://oidc.trigger.dev/YOUR_ORG_SLUG`.

## Get started

Choose an official integration, or connect a service that supports external OIDC workload identities yourself.

### Official integrations

- [AWS](https://trigger.dev/docs/oidc/aws.md): Assume an IAM role using the SDK's AWS credential provider.
- [Anthropic](https://trigger.dev/docs/oidc/anthropic.md): Call Claude from tasks and chat agents without an API key.
- [Infisical](https://trigger.dev/docs/oidc/infisical.md): Read secrets using your task's workload identity.

For other services, follow [Custom integrations](https://trigger.dev/docs/oidc/custom.md) to request a token and implement the service's authentication flow.

The OIDC page in the dashboard lists the environment variables in your project that hold credentials OIDC could replace, such as `AWS_ACCESS_KEY_ID` or `ANTHROPIC_API_KEY`, grouped by service with a link to each service's guide. The same keys are listed under **Replace with OIDC** on the environment variables [Needs attention page](https://trigger.dev/docs/deploy-environment-variables.md#values-that-need-attention).

## Prerequisites

- Use `@trigger.dev/sdk` and the Trigger.dev CLI (`trigger.dev`) **4.8.3 or later**, including the CLI used in CI.
- **Redeploy after upgrading the CLI**, then start a new run on that deployment. Updating the SDK alone or replaying a run against an old deployment does not update its runner.
- Request tokens inside an executing task attempt in Production, Staging, or Preview. Local Development runs cannot mint OIDC tokens; use the service's local credentials instead.

## Connection details

Go to the [OIDC](https://cloud.trigger.dev/_/oidc) page for your environment. Copy the exact values from that page when configuring your service.

| Value                  | Purpose                                                                                                                                                                                                       |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Issuer URL** (`iss`) | Your organization's identity provider URL, such as `https://oidc.trigger.dev/YOUR_ORG_SLUG`. The service uses it to verify who issued the token.                                                              |
| **Subject** (`sub`)    | Identifies your organization, project, and environment. The service uses it to decide which identity receives access.                                                                                         |
| **Audience** (`aud`)   | Identifies the intended recipient. Request the value the service expects and configure it to require the same value. The AWS helper uses `sts.amazonaws.com`; other services may require something different. |

The audience is supplied when requesting a token, not a fixed setting on your environment. Some services require a particular value; others let you choose one. Checking only the issuer and audience is not enough to restrict access to one environment: configure an exact subject match or the service's equivalent identity mapping too.

Subjects have this format:

```text
org:YOUR_ORG_ID:project:YOUR_PROJECT_REF:env:ENVIRONMENT_TYPE:ENVIRONMENT_SLUG
```

Copy the full subject rather than constructing it. For Preview environments, it uses the individual environment's persisted slug, not a branch display name. The subject stays the same across integrations and identifies every task in that environment, not an individual task. To restrict access to one task, also match the `task_id` claim. See [Restrict access to one task](https://trigger.dev/docs/oidc.md#restrict-access-to-one-task).

## How tokens work

Tokens are signed with `RS256` and expire after five minutes. They include the issuer, subject, audience, issue time (`iat`), expiry (`exp`), a unique token ID (`jti`), and the [claims below](https://trigger.dev/docs/oidc.md#token-claims). Credentials issued by the receiving service can have a different lifetime.

Services can discover your organization's issuer at:

```text
https://oidc.trigger.dev/YOUR_ORG_SLUG/.well-known/openid-configuration
```

Public signing keys are available at `https://oidc.trigger.dev/YOUR_ORG_SLUG/.well-known/jwks.json`. Configure the service to validate the token's signature, issuer, audience, expiry, and authorized subject. Merely decoding a token does not verify it.

Keep tokens and credentials within the executing run. Do not log them, return them as task output, or silently fall back to static credentials if OIDC fails in a deployed environment. OIDC tokens for external services cannot be used to call Trigger.dev APIs.

## Token claims

Trigger.dev adds these claims to every token. Their values come from the run that requested the token, which must be the currently executing attempt. They are not taken from the task payload or from the options passed to `auth.getOIDCToken()`, so a task cannot request a token that carries another task's values.

| Claim              | Value                                                     |
| ------------------ | --------------------------------------------------------- |
| `org_id`           | Organization ID                                           |
| `project_id`       | Project ID                                                |
| `project_ref`      | Project reference, such as `proj_...`                     |
| `environment_id`   | Environment ID                                            |
| `environment_type` | `PRODUCTION`, `STAGING`, or `PREVIEW`                     |
| `run_id`           | ID of the run that requested the token, such as `run_...` |
| `attempt`          | Attempt number of that run                                |
| `task_id`          | The task's `id`, such as `read-from-s3`                   |

The only values a task chooses when requesting a token are:

- `audience`: required. It becomes the token's `aud` claim. Configure the service to accept only the value it expects.
- `awsSessionTags`: optional, defaults to `false`. When `true`, the token also carries the [AWS session tags](https://trigger.dev/docs/oidc/aws.md#session-tags-and-task-level-access) claim, `https://aws.amazon.com/tags`, built from the same verified values. It is only allowed with the audience `sts.amazonaws.com`; requests with any other audience are rejected. The AWS helper sets it when you pass `sessionTags: true`.

### Restrict access to one task

The subject identifies an environment, so a service that only checks the subject gives access to every task in that environment. If the service can also match custom claims, require `task_id` to equal the task's `id` in addition to the exact subject. Only runs of that task then receive access.

The `task_id` value is the `id` passed to `task()`. Renaming the task's `id` breaks the match until you update the service's configuration. This restriction protects against other tasks in the environment, not against people who can deploy: anyone who can deploy to the environment can deploy a task with the same `id`.

| Service         | How to restrict to one task                                                                                                      |
| --------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| AWS             | Trust policies cannot match custom claims. Use [session tags](https://trigger.dev/docs/oidc/aws.md#restrict-a-role-to-one-task). |
| Anthropic       | [Additional claim condition](https://trigger.dev/docs/oidc/anthropic.md#restrict-access-to-a-single-task)                        |
| Google Cloud    | [Attribute condition](https://trigger.dev/docs/oidc/gcp.md#restrict-access-to-a-single-task)                                     |
| HashiCorp Vault | [`bound_claims`](https://trigger.dev/docs/oidc/vault.md#restrict-access-to-a-single-task)                                        |
| Infisical       | [Claims binding](https://trigger.dev/docs/oidc/infisical.md#restrict-access-to-a-single-task)                                    |
