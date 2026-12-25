# Reference: docs_fireworks_ai_nexus_data_security
> Source: https://docs.fireworks.ai/nexus/data-security.md | Category: Agent_Frameworks_AI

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

# Data Security & Privacy

> Nexus is Zero Data Retention on every account. Learn when Nexus can retain your content, how it uses product usage data, and where to manage privacy settings.

## Zero Data Retention on every account

Nexus is Zero Data Retention (ZDR) on every account and every plan.

Fireworks never uses your content to train or improve any model.

### What types of data does Nexus handle, and how?

| Data | Examples | How Fireworks uses it |
| :- | :- | :- |
| **Content** | Prompts, code, files, traces, tool calls and results, and model responses | To serve your request. Not stored after the response by default; see exceptions below. |
| **Routing metadata** | Routing scores, model chosen, estimated chance of success, feedback signals, and user or request IDs | To route for your account. Identifiable for up to 30 days, then deleted or de-identified. |
| **Usage data** | Models used, token counts, cost, timing, feature usage, and errors | Kept as needed to run, secure, and improve Nexus or meet legal obligations. |
| **Account data** | Account, contact, sign-in, and billing details | To manage your account. Kept while it's open and up to 30 days after closure. |
| **Billing records** | Invoices and billable usage | To bill for usage. Kept as required by tax, accounting, or legal obligations. |
| **Security data** | IDs and logs used to detect fraud, abuse, and security incidents | To detect and investigate abuse and fraud. Kept 13 months; longer for confirmed fraud, security incidents, or legal claims. |

### When Fireworks may keep content

By default, Fireworks doesn't store your content after returning a response. The only exceptions are:

* **Features you turn on.** Features like Responses API storage are off by default. Fireworks keeps content only as long as the feature needs it.
* **Support requests.** For a specific case, you must identify the requests and authorize retention in writing. Fireworks deletes that content when the case closes and no later than 30 days after retaining it.
* **Legal requirements.** Fireworks keeps content only as required by law.

Routing metadata and usage data never include your content, and usage data excludes routing scores and signals. Fireworks uses identifiable routing metadata only to route for your account and de-identifies it before using it to improve routing models.

When Fireworks collects usage data through cookies and similar technologies, it follows your cookie settings.

## Nexus Desktop diagnostics

Desktop app usage and crash events are separate from request metadata. See [Desktop diagnostics](https://docs.fireworks.ai/nexus/desktop.md#desktop-diagnostics) for what Nexus shares and how to stop signed-in diagnostics.

## Where your requests go

* **Open models** run on Fireworks. The Nexus retention rules above apply to those requests.
* **Subprocessors.** Fireworks may send data to its [registered subprocessors](https://trust.fireworks.ai/subprocessors) to serve a request. Fireworks gives at least 10 days' notice before adding a new subprocessor, in Nexus or by email if you sign up for notifications.
* **Your own provider accounts.** When Nexus Auto sends a turn to Anthropic, OpenAI, or Amazon Bedrock on your own account, that provider's data policies apply. The same is true for MCP servers you connect.
* **Inference and Dedicated Training Location.** On Enterprise, [the location setting](https://docs.fireworks.ai/accounts/inference-and-dedicated-training-location.md) pins the Fireworks side to one region. With US selected, every call a Fireworks model serves runs on [US-only Serverless](https://docs.fireworks.ai/serverless/us-only-serverless.md), reached by sending `auto` or a US-only model ID. US is the only region Nexus supports. It governs where calls run, not where data is stored; contact Fireworks if you need a storage location guarantee. Calls that go to Anthropic, OpenAI, or Amazon Bedrock run on your own account with that provider, in the region you configured with them. See [Enterprise Controls](https://docs.fireworks.ai/nexus/enterprise-controls.md#inference-and-dedicated-training-location).

When you connect a tool with Nexus CLI on a US-residency account, the CLI configures it to send inference to `us.api.fireworks.ai`. The CLI lists available US-only routers at US rates.

## How Nexus protects your data

* **Your key stays on your machine.** `nexus login` saves your Nexus key in the OS keychain, or in an encrypted file when no keychain is available.
* **Provider credentials stay with admins.** [Model Providers](https://docs.fireworks.ai/nexus/provider-keys.md) are encrypted at rest and never returned in full, so developers never handle them.
* **Platform security.** Fireworks encrypts data in transit and at rest, and holds SOC 2 Type II, ISO 27001, ISO 27701, and ISO 42001 certifications. Reports are available in the [Trust Center](https://trust.fireworks.ai/).

## Download or delete your data

To request a copy or deletion of personal data, email [privacy@fireworks.ai](mailto:privacy@fireworks.ai). If you're on a team or an account covered by an order form, ask your account admin to make the request on your organization's behalf.

For other requests about your personal information or to manage cookies, open [Nexus Privacy settings](https://nexus.fireworks.ai/settings/privacy) and expand **Your rights and choices**.

Fireworks may email you about Nexus features and plan options. You can opt out of Nexus marketing at any time by [contacting Fireworks](https://fireworks.ai/contact) or visiting [Nexus Unsubscribe](https://nexus.fireworks.ai/unsubscribe). You'll still receive service emails such as billing and security notices.

For more details, see the [Nexus Terms of Service](https://fireworks.ai/terms-of-service-nexus) and [Nexus Data Processing Addendum](https://fireworks.ai/data-processing-addendum-nexus).

For SSO, roles, and other admin settings, see [Enterprise Controls](https://docs.fireworks.ai/nexus/enterprise-controls.md).

## FAQ

> [accordion] Do I need to turn on the Fireworks Platform ZDR setting for Nexus?
>
> No. Nexus is Zero Data Retention by default on every account. There's no Nexus ZDR setting to turn on or opt out of. The separate [Fireworks Platform ZDR setting](https://docs.fireworks.ai/accounts/data-retention.md) lets account admins block Platform requests and jobs that would store or log content. It doesn't affect Nexus.

> [accordion] Do you train on my data?
>
> Fireworks never uses your content to train or improve any model. Fireworks uses identifiable routing metadata only to run and personalize routing for your account. It uses routing metadata to improve routing models only after de-identifying it and won't try to re-identify it.

> [accordion] Are routing scores just my prompt in another form?
>
> No. Nexus can calculate a score from your request, such as the estimated chance that a model will succeed. The score doesn't contain the prompt itself. Routing metadata never includes your content.

> [accordion] Who else sees my prompts?
>
> The model provider that serves your request receives your content. Third-party providers reached through Fireworks' accounts are [listed subprocessors](https://trust.fireworks.ai/subprocessors). Nexus may also send limited parts of a request to a subprocessor's scoring model to select a model, or send web search queries to a subprocessor's search provider. If you use your own provider key, your agreement with that provider applies.

> [accordion] Does turning on ZDR delete data already retained?
>
> No. Nexus ZDR is already on by default and isn't a deletion control. To request deletion of personal data Fireworks still holds, follow the steps in [Download or delete your data](#download-or-delete-your-data). Fireworks completes verified requests within 30 days, subject to applicable retention exceptions.

> [accordion] What if I need help debugging a request?
>
> For a specific support case, identify the requests you want Fireworks to investigate and authorize retention in writing. Email is sufficient. Fireworks uses the content only to diagnose and resolve that issue and deletes it when the case closes, no later than 30 days after retaining it.

> [accordion] Can I use Nexus with confidential data or PHI?
>
> Please [contact our team](https://fireworks.ai/contact) to arrange a Business Associate Agreement (BAA). Don't submit protected health information (PHI) unless Fireworks has agreed in writing.
