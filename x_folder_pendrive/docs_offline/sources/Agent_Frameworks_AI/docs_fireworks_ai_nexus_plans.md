# Reference: docs_fireworks_ai_nexus_plans
> Source: https://docs.fireworks.ai/nexus/plans.md | Category: Agent_Frameworks_AI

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

# Plans and Accounts

> Compare prices and included usage for Nexus Pro, Max, Ultra, Team, and Enterprise.

Nexus has its own accounts and plans at [nexus.fireworks.ai](https://nexus.fireworks.ai). Choose a plan when you sign up, and change it later from **Plans** in the app.

## Compare plans

### For individuals

### For teams

| Plan | Price | Included open model usage | Seats | What you get |
| - | - | - | - | - |
| Pro | \$8 per month | \$40 per month | 1 | Nexus Auto, choice of open models, Ultra-fast boosts, and your own OpenAI and Anthropic keys |
| Max | \$24 per month | \$120 per month | 1 | Everything in Pro, with 3× the usage |
| Ultra | \$80 per month | \$400 per month | 1 | Everything in Pro, with 10× the usage |
| Team | \$10 per seat per month | \$50 per seat per month | Up to 200 | Everything in Pro, plus central billing and member management |
| Enterprise | Usage-based. [Contact sales](https://fireworks.ai/contact) | Pay for what you use | Unlimited | AWS or Azure commitments, SSO, SCIM, audit logs, model policy, spend limits, and a US-only inference option |

Current prices are on the [Plans page](https://nexus.fireworks.ai/plans).

* Every plan works with the same [harnesses](https://docs.fireworks.ai/nexus/harnesses.md) and the [Nexus CLI](https://docs.fireworks.ai/nexus/cli.md).
* Every plan includes [Zero Data Retention](https://docs.fireworks.ai/nexus/data-security.md).
* On every plan, use [Nexus Auto](https://docs.fireworks.ai/nexus/auto.md) or choose an [open model](https://docs.fireworks.ai/nexus/open-models.md).
* To use Anthropic or OpenAI models in Nexus Auto, [sign in to a supported tool with your Claude or ChatGPT subscription, save a local API key, or connect a Provider Key](https://docs.fireworks.ai/nexus/auto.md#provide-anthropic-and-openai-credentials).
* To move from Pro to Team, open **Plans**, choose **Team**, and confirm the change by email.

## How included usage works

Included usage covers turns that run on Fireworks open models. Anthropic and OpenAI turns use your own subscription allowance or bill to your provider account.

Usage has a monthly limit and a 5-hour session limit. When you reach either one, Fireworks turns pause until it resets. For more usage, upgrade to Max or Ultra. Check your usage in [Nexus Home](https://nexus.fireworks.ai/home).

## Manage billing

In [Billing](https://nexus.fireworks.ai/settings/billing), an account admin can manage the plan and payment methods. If you pay for a subscription with Stripe Link, it appears under **Payment method**. Use its menu to select **Set as default**. To remove it, set another method as the default first, then select **Delete**.

### Cancel a subscription

In [Billing](https://nexus.fireworks.ai/settings/billing), select **Cancel** under **Cancel plan**. Choose a reason, then confirm the cancellation. You keep access until the end date shown in Billing, and your subscription won't renew.

## Refer a friend

If referrals are available for your account, open [Invite & Earn](https://nexus.fireworks.ai/invite) from the Nexus sidebar. Select **Copy invite**, or share through WhatsApp, Messages, email, or X. If your browser supports it, select **Share** to open your device's sharing menu. You can also copy your referral link from **Invite friends** in your Nexus Home setup steps when that option appears.

* **Your friend:** Gets a free week of Nexus Pro when they claim your invitation.
* **You:** If you're on an active, paid Pro plan, you earn one free month of Pro for each friend who starts a paid plan. The free month unlocks 14 days after your friend's first payment and applies to your next Pro renewal.

## Nexus and platform accounts are separate

Nexus and the Fireworks platform use separate accounts, sign-ins, and billing.

| | Nexus | Fireworks platform |
| - | - | - |
| **Web app** | [nexus.fireworks.ai](https://nexus.fireworks.ai) | [app.fireworks.ai](https://app.fireworks.ai) |
| **Use it for** | Connecting AI tools with Nexus CLI or Nexus Desktop | Serverless and dedicated inference, fine-tuning, and the Fireworks API |
| **API keys** | Created by `nexus login`, or under **Settings** in the Nexus app | Created in the platform console |

* You can have both accounts under the same email.
* Each site keeps its own sign-in, so you can be signed in to both at once.
* A platform API key does not carry a Nexus plan, and a Nexus key does not work for platform features such as deployments or fine-tuning.

If you use Nexus features on a platform account, [contact us](https://fireworks.ai/contact) for help moving to a Nexus account.
