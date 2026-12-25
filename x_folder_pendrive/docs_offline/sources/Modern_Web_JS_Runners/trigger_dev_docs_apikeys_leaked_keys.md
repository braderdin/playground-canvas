# Reference: trigger_dev_docs_apikeys_leaked_keys
> Source: https://trigger.dev/docs/apikeys/leaked-keys.md | Category: Modern_Web_JS_Runners

---
title: "Leaked API keys"
description: "What happens when GitHub finds a Trigger.dev API key or personal access token in public, and how to replace it."
url: "https://trigger.dev/docs/apikeys/leaked-keys"
last_updated: 2026-12-08
section: "Documentation"
group: "Fundamentals"
related:
  - title: "Custom API key access"
    url: "https://trigger.dev/docs/apikeys/custom-access"
    rel: previous
  - title: "OpenID Connect (OIDC)"
    url: "https://trigger.dev/docs/oidc"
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

# Leaked API keys

> What happens when GitHub finds a Trigger.dev API key or personal access token in public, and how to replace it.

**When GitHub finds a Trigger.dev credential in a public repository, we contain it automatically: Production and Staging keys can only trigger tasks for up to 24 hours, and everything else stops working at once.** Your organization's Owners and Admins get an email saying where the key was found, and the dashboard shows what to do next.

This runs on Trigger.dev Cloud. A self-hosted instance doesn't receive GitHub's alerts, so its keys are never contained this way.

## How it works

Trigger.dev is a [GitHub secret scanning partner](https://docs.github.com/en/code-security/secret-scanning/secret-scanning-partnership-program/secret-scanning-partner-program). GitHub scans public repositories for strings that look like Trigger.dev credentials and sends each one it finds to us. We look the credential up, and if it's one we issued and it still works, we contain it. Strings that aren't one of our credentials are ignored.

```mermaid
sequenceDiagram
    participant GH as GitHub
    participant T as Trigger.dev
    participant You as Owners and Admins
    GH->>T: Credential found at <url>
    T->>T: Quarantine or revoke it
    T->>You: Email with where it was found
    T->>You: Security notice in the dashboard
```

A key found in several places is contained once, and you get one email and one notice for it.

## What happens to each kind of credential

| Credential                                                      | What we do                                                                                                                                                                         |
| --------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Production or Staging secret key (`tr_prod_`, `tr_stg_`)        | We replace it with a new secret key. Deployed runs get the new key automatically. The old key is quarantined: for up to 24 hours it can only trigger tasks, then it stops working. |
| Production or Staging API key (`tr_prod_sk_`, `tr_stg_sk_`)     | Quarantined: for up to 24 hours it can only trigger tasks, then it stops working.                                                                                                  |
| Development or Preview secret key (`tr_dev_`, `tr_preview_`)    | We replace it with a new secret key, and the old one stops working at once.                                                                                                        |
| Development or Preview API key (`tr_dev_sk_`, `tr_preview_sk_`) | Revoked at once.                                                                                                                                                                   |
| Personal access token (`tr_pat_`)                               | Revoked at once. Requests with it get `This personal access token was revoked. Create a new one and log in again.`                                                                 |
| Organization access token (`tr_oat_`)                           | Revoked at once. Trigger.dev creates one for each build, so there's nothing for you to replace.                                                                                    |

The quarantine gives you time to move your backend to a new key without failing triggers in production. It can end sooner than 24 hours: an API key that was due to expire earlier keeps its expiry, and a secret key you had already replaced keeps its earlier deadline. The email, the security notice and the API keys page all show the exact time the key stops working. Development and Preview keys rarely back production traffic, so they stop working straight away.

## What a quarantined key can do

A quarantined key can trigger tasks, batch trigger tasks, and upload large payloads for those triggers. Every other request is refused, including reading runs, environment variables and schedules, deploying, and creating [public access tokens](https://trigger.dev/docs/realtime/auth.md).

The public access token a trigger response returns grants nothing while the key is quarantined. If your frontend subscribes to a run with `handle.publicAccessToken`, that subscription fails until you switch to a new key.

A refused request gets a `401` or `403` response:

```json
{
  "error": "This API key can only trigger tasks until 2026-12-05T13:20:00.000Z. See the security notice on your API keys page."
}
```

The deadline is in UTC. After it, the key gets the same `Invalid API key` error as a key that doesn't exist.

## Who is told

- **Email.** Every Owner and Admin of the organization gets one email per leaked credential, naming the key by its last four characters (and its name, for an API key), its project and environment, and where GitHub found it. For a personal access token, the email goes to the token's owner and names the token.
- **Security notice.** For Production, Staging, Development and Preview keys, Owners and Admins see a red banner on the project's pages and a notice on the **Security notices** page, with each step below and its status.
- **API keys page.** A quarantined key shows the status **Trigger only** with the time it stops working. A replaced secret key shows as **Previous root API key** until it stops working.

## If you find a leak yourself

Don't wait for a notice: GitHub only scans public repositories, and a key can leak anywhere. Revoke the exposed credential straight away. If something must keep working, switch it to a replacement first, then revoke:

- **Secret key:** to avoid failing requests, [create an API key](https://trigger.dev/docs/apikeys.md#create-an-api-key) and switch your integrations to it first. Then, on the [API keys](https://cloud.trigger.dev/_/apikeys) page, open the root key's menu, choose **Regenerate…** and select **Revoke the previous key immediately**. The new secret key can't be viewed, which is why you switch to an API key first.
- **API key (`sk_`):** choose **Revoke API key…** in the key's menu.
- **Personal access token:** choose **Revoke token…** on the [Personal Access Tokens](https://cloud.trigger.dev/account/tokens) page.

Then rotate the environment's variables and remove the key from wherever it was published, as below.

## What to do

### 1. Switch to a new key

- **Secret key:** copy the new secret key from the [API keys](https://cloud.trigger.dev/_/apikeys) page and set it as `TRIGGER_SECRET_KEY` everywhere you trigger tasks from, including Vercel environment variables, GitHub Actions secrets and other CI secrets. If the secret key is hidden, [create an API key](https://trigger.dev/docs/apikeys.md#create-an-api-key) and use that instead.
- **API key (`sk_`):** [create a new API key](https://trigger.dev/docs/apikeys.md#create-an-api-key) with the same access and switch to it.
- **Development secret key:** restart any running `trigger dev` sessions so they pick up the new key.
- **Personal access token:** run `npx trigger.dev@latest login` again, or create a new token on the [Personal Access Tokens](https://cloud.trigger.dev/account/tokens) page. A personal access token can reach every organization and project you belong to, including their environment variables, so rotate the secrets in any environment it could read. If CI used the token, switch CI to a **Deploy only** API key instead, as [GitHub Actions](https://trigger.dev/docs/github-actions.md) shows: it's tied to one environment, not to your account.

### 2. Revoke the old key

Once nothing uses the quarantined key, revoke it so it stops working before its deadline. For a replaced secret key, open the **Previous root API key** row's menu and choose **Revoke now…**. For an API key, choose **Revoke** in the key's menu. Revoking needs permission to manage API keys in that environment.

### 3. Rotate the environment's variables

A leaked key could read the environment's variables before we contained it, so treat every value in that environment as exposed. Revoke each secret at the service that issued it, create a new one, and update it on the **Environment variables** page.

### 4. Remove the key from the repository

Delete the key from the file and from the repository's history. A key in an old commit is still public.

### 5. Mark the environment as handled

On the **Security notices** page, click **Mark as handled** to clear the banner.

A quarantine can't be lifted, even if the key was published by mistake: anyone who saw it can use it. If you can't switch a Production or Staging key before its deadline, reply to the email.

## Keep keys out of public repositories

- Store keys in a secret manager or backend environment variables, never in source files. See [API keys](https://trigger.dev/docs/apikeys.md#security-recommendations).
- Newer keys end in a checksum that secret scanners can check, so they're recognized with very few false positives. See [Key format](https://trigger.dev/docs/apikeys.md#key-format).
- [Restrict keys to IP addresses](https://trigger.dev/docs/apikeys.md#restrict-a-key-to-ip-addresses) so a leaked key is useless outside your network.

## Next steps

- [API keys](https://trigger.dev/docs/apikeys.md): Create, restrict and revoke environment API keys.
- [Management API authentication](https://trigger.dev/docs/management/authentication.md): Authenticate with API keys and personal access tokens.
