# Reference: docs_fireworks_ai_nexus_provider_keys_microsoft_foundry
> Source: https://docs.fireworks.ai/nexus/provider-keys/microsoft-foundry.md | Category: Agent_Frameworks_AI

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

# Microsoft Foundry Setup

> Connect your own Microsoft Foundry resource so Nexus serves Claude and GPT models from deployments in your Azure subscription, with no API key or client secret.

This guide connects your own Microsoft Foundry resource to Fireworks Nexus, so that Nexus serves Claude and GPT models from deployments in your Azure subscription. Microsoft bills that usage to your Azure account under your own agreement. Plan on about 15 minutes if your models are already deployed in Foundry.

You give Nexus no API key or client secret. Instead, you create an app in Microsoft Entra ID and tell it to trust Fireworks' sign-in service for your Nexus account only (workload identity federation). On each request, Nexus gets a short-lived token from Fireworks, exchanges it with Entra for an access token to your app, and calls your Foundry deployment with it. You can cut access at any time by disconnecting in Nexus, or by deleting the app or its role in Azure.

![How one request reaches your Foundry deployment](https://mintcdn.com/fireworksai/o8SjL5pXsmHM0l9L/images/nexus/foundry/request-flow.png?fit=max\&auto=format\&n=o8SjL5pXsmHM0l9L\&q=85\&s=d41924c40b132b859631eaaf44e2b878)

How one request reaches your Foundry deployment

Each token lasts about an hour, works only for your Nexus account, and is accepted only by the app you create in [Step 4](#step-4-give-nexus-access-in-azure).

What you will do:

1. In Azure, make sure you have a Foundry resource with the models you want deployed.
2. In Nexus, open **Model Providers** and start **Connect Microsoft Foundry**.
3. Enter your Foundry resource endpoint.
4. In Azure, create the app Nexus signs in as and grant it access to that one resource, with a script or in the portal.
5. Paste the app's IDs into Nexus. Nexus checks the access and lists your deployments.
6. Choose which Nexus models use which deployment.
7. Call the models through the Nexus API, as you do today.

* This page is for Nexus calling models in the customer's own Foundry resource. To point a harness directly at Fireworks models deployed in Foundry with an Azure API key, see [Nexus for Microsoft Foundry](https://docs.fireworks.ai/nexus/microsoft-foundry).
* Shared states, rotation, and security are on [Provider Keys](https://docs.fireworks.ai/nexus/provider-keys.md).
* The token Fireworks presents has issuer `https://oidc.fireworks.ai`, subject `account:<FIREWORKS_ACCOUNT_ID>:nexus`, and audience `api://AzureADTokenExchange`.

## Before you begin

You need the following. The Azure items are often held by different people; if you can't do one yourself, Step 4 can email the setup to an Azure admin.

| What | Details |
| - | - |
| Nexus account | A Nexus workspace where you can open **Settings → Model Providers**. |
| Nexus API key | Any key in the workspace. Requests made with it use the models you connect. |
| Azure subscription | The subscription that holds (or will hold) your Foundry resource. |
| Foundry resource | A Microsoft Foundry resource whose endpoint ends in `.services.ai.azure.com`. [Step 1](#step-1-prepare-your-foundry-resource-in-azure) shows how to create one. |
| Model deployments | At least one deployment of a supported model (table below), of type **Global Standard**, **Data Zone Standard** or **Standard**. Provisioned and batch deployments are not supported. |
| Permission to create an app | In Microsoft Entra ID: the **Application Developer** role, or a tenant that lets users register apps. |
| Permission to grant roles | On the Foundry resource: **Owner**, **User Access Administrator** or **Role Based Access Control Administrator**. |

Models Nexus can serve from Foundry:

| Nexus model ID | Model | API Nexus uses |
| - | - | - |
| `claude-opus-5-5` | Claude Opus 5.5 | Anthropic Messages |
| `claude-opus-5` | Claude Opus 5 | Anthropic Messages |
| `claude-opus-4-8` | Claude Opus 4.8 | Anthropic Messages |
| `claude-sonnet-5-5` | Claude Sonnet 5.5 | Anthropic Messages |
| `claude-sonnet-5` | Claude Sonnet 5 | Anthropic Messages |
| `claude-haiku-5-5` | Claude Haiku 5.5 | Anthropic Messages |
| `claude-fable-5-2` | Claude Fable 5.2 | Anthropic Messages |
| `gpt-6.2-sol` | GPT-6.2 Sol | OpenAI Responses |
| `gpt-6.1-sol` | GPT-6.1 Sol | OpenAI Responses |
| `gpt-6-sol` | GPT-6 Sol | OpenAI Responses |
| `gpt-6.2-astra` | GPT-6.2 Astra | OpenAI Responses |
| `gpt-6-astra` | GPT-6 Astra | OpenAI Responses |
| `gpt-6-luna` | GPT-6 Luna | OpenAI Responses |

If your workspace has US data residency, Nexus uses only deployments in US Azure regions, and a Global Standard deployment only where your residency settings allow global processing.

Claude Fable 5.2 is in preview on Foundry and is available only as a Global Standard deployment.

## Step 1: Prepare your Foundry resource in Azure

Nexus calls deployments that already exist in your Foundry resource; it never creates or changes them. If you already have a Foundry resource with your models deployed as Global Standard, Data Zone Standard or Standard, skip to [Step 2](#step-2-open-model-providers-in-nexus).

1. Sign in to the [Azure portal](https://portal.azure.com). If you have no Foundry resource yet, choose **Create a resource**, search for **Microsoft Foundry**, and create one in the subscription and region you want. Its name becomes your endpoint, `https://<name>.services.ai.azure.com`.
2. Open the resource and choose **Go to Foundry portal**.

   ![Foundry resource Overview page in the Azure portal, with Go to Foundry portal at the top](https://mintcdn.com/fireworksai/o8SjL5pXsmHM0l9L/images/nexus/foundry/azure-resource-overview.jpg?fit=max\&auto=format\&n=o8SjL5pXsmHM0l9L\&q=85\&s=34c7b4aa538f60431dbeb8d191671130)
3. In the Foundry portal, open **Catalog** and search for a model Nexus supports, for example `claude-opus-5-5`. Open its card and choose **Deploy → Custom settings**.

   ![claude-opus-5-5 model card in the Foundry catalog, with the Deploy button at the top right](https://mintcdn.com/fireworksai/o8SjL5pXsmHM0l9L/images/nexus/foundry/foundry-catalog-model-card.jpg?fit=max\&auto=format\&n=o8SjL5pXsmHM0l9L\&q=85\&s=620ad7df99e8b702cb7060f4957c7fec)
4. The first time you deploy a Claude model, Foundry asks you to accept Anthropic's Azure Marketplace terms and to describe your use case. Fill these in and choose **Agree and proceed**.

   ![Deploy claude-opus-5-5 dialog asking to accept Anthropic's terms and give use case details](https://mintcdn.com/fireworksai/o8SjL5pXsmHM0l9L/images/nexus/foundry/foundry-accept-terms.jpg?fit=max\&auto=format\&n=o8SjL5pXsmHM0l9L\&q=85\&s=86c41b28b94ebb4fe05678a1f47dc1e1)
5. In the deployment settings, set **Deployment type** to **Global Standard**, **Data Zone Standard** or **Standard**, and give the deployment a name. Naming it after the model (`claude-opus-5-5`, `gpt-6-sol`) makes it easy to pick in Step 6. Choose **Deploy**.
6. Repeat for each model you want Nexus to use. Under **Models → Deployments**, each deployment should show **Succeeded**; open one and check its **Deployment type** on the **Details** tab.

   ![Models, Deployments list in the Foundry portal with the Deploy menu open](https://mintcdn.com/fireworksai/o8SjL5pXsmHM0l9L/images/nexus/foundry/foundry-deployments-list.jpg?fit=max\&auto=format\&n=o8SjL5pXsmHM0l9L\&q=85\&s=bcb0adec417b3ad0696219d8fcfb9d6b)

   ![Deployment Details tab showing Deployment type GlobalStandard and state Succeeded](https://mintcdn.com/fireworksai/o8SjL5pXsmHM0l9L/images/nexus/foundry/foundry-deployment-details.jpg?fit=max\&auto=format\&n=o8SjL5pXsmHM0l9L\&q=85\&s=6b68de37ea5aae1c8c5a26b792ba3140)

## Step 2: Open Model Providers in Nexus

1. Go to [nexus.fireworks.ai](https://nexus.fireworks.ai) and sign in.
2. If you belong to several workspaces, pick the one to connect in the workspace switcher at the top left. The connection applies to that workspace only.
3. In the left menu, choose **Model Providers**.
4. On the **Microsoft Foundry** card, choose **Connect**.

   ![Nexus Model Providers page with the Microsoft Foundry card and its Connect button](https://mintcdn.com/fireworksai/o8SjL5pXsmHM0l9L/images/nexus/foundry/nexus-model-providers.jpg?fit=max\&auto=format\&n=o8SjL5pXsmHM0l9L\&q=85\&s=7926b81fb0c6c4ba15a70c1f22d04c75)

## Step 3: Enter your Foundry endpoint

Nexus asks which Foundry resource to use. You need its endpoint, which ends in `.services.ai.azure.com`.

1. In the Azure portal, open your Foundry resource and choose **Resource Management → Keys and Endpoint**. Copy the **API endpoint** on the **Foundry** tab. You don't need the keys: Nexus never uses them.

   ![Keys and Endpoint page of the Foundry resource, with the API endpoint on the Foundry tab](https://mintcdn.com/fireworksai/o8SjL5pXsmHM0l9L/images/nexus/foundry/azure-keys-and-endpoint.jpg?fit=max\&auto=format\&n=o8SjL5pXsmHM0l9L\&q=85\&s=e0a9045d625b241b95cea326e673c520)
2. Paste it into **Resource endpoint** in Nexus. The `https://` and a trailing slash are optional.
3. Choose **Continue**.

   ![Connect Microsoft Foundry dialog with the resource endpoint entered](https://mintcdn.com/fireworksai/o8SjL5pXsmHM0l9L/images/nexus/foundry/nexus-enter-endpoint.jpg?fit=max\&auto=format\&n=o8SjL5pXsmHM0l9L\&q=85\&s=dd67358544eb23731f32a940e84608e6)

## Step 4: Give Nexus access in Azure

This step creates the app Nexus signs in as and lets it use your Foundry resource, and nothing else. Nexus shows a setup script built for your workspace and resource; Option A runs it, Option B does the same by hand in the Azure portal. If someone else administers your Azure tenant, choose **Send to an admin** in the dialog to email them the script, then paste the two IDs they send back in Step 5.

![Give Nexus access in Azure dialog: run the setup script, or create the app in the Azure portal, then paste your IDs](https://mintcdn.com/fireworksai/o8SjL5pXsmHM0l9L/images/nexus/foundry/nexus-give-access.jpg?fit=max\&auto=format\&n=o8SjL5pXsmHM0l9L\&q=85\&s=4cbd7c87583f22d59c15052224a3bb43)

Choose **What it does** to see exactly what will be set up. The issuer and subject shown there are specific to your workspace; Option B needs them.

![What it does, expanded: the app, the federated credential's issuer, subject and audience, and the two roles](https://mintcdn.com/fireworksai/o8SjL5pXsmHM0l9L/images/nexus/foundry/nexus-what-it-does.jpg?fit=max\&auto=format\&n=o8SjL5pXsmHM0l9L\&q=85\&s=48aad940ced57ee6687b05ae305d1494)

| What gets set up | Value |
| - | - |
| App in Microsoft Entra ID | **Fireworks Nexus**, with no client secret or certificate |
| Federated credential: issuer | `https://oidc.fireworks.ai` |
| Federated credential: subject | `account:<your Nexus account ID>:nexus` |
| Federated credential: audience | `api://AzureADTokenExchange` |
| Role on your Foundry resource | **Cognitive Services User**: call the resource's model deployments |
| Role on your Foundry resource | **Reader**: list deployments with their region and SKU |

> [tab] Option A: Azure Cloud Shell (recommended)
>
> You need permission to create apps and to assign roles on the resource (see [Before you begin](#before-you-begin)).
>
> 1. In the Nexus dialog, under **Run the setup script**, choose **Show all** to read it, then the copy icon at its top right to copy it. Always copy it from Nexus: it carries your own subject and resource name.
>
>    ![Setup script expanded in the Nexus dialog, with the copy icon at its top right](https://mintcdn.com/fireworksai/o8SjL5pXsmHM0l9L/images/nexus/foundry/nexus-setup-script.jpg?fit=max\&auto=format\&n=o8SjL5pXsmHM0l9L\&q=85\&s=319b1c345c66b2d313d5b5932fb7f617)
> 2. Open [Azure Cloud Shell](https://shell.azure.com) in a new tab (or the Cloud Shell icon in the Azure portal's top bar). The first time, choose **Bash**.
>
>    ![Welcome to Azure Cloud Shell: choose Bash](https://mintcdn.com/fireworksai/o8SjL5pXsmHM0l9L/images/nexus/foundry/cloud-shell-choose-bash.jpg?fit=max\&auto=format\&n=o8SjL5pXsmHM0l9L\&q=85\&s=325e9cde5e7432a3829452102f076bca)
> 3. If Cloud Shell asks how to start, choose **No storage account required**, select the subscription that holds your Foundry resource, and choose **Apply**.
>
>    ![Cloud Shell Getting started: No storage account required and the subscription selected](https://mintcdn.com/fireworksai/o8SjL5pXsmHM0l9L/images/nexus/foundry/cloud-shell-getting-started.jpg?fit=max\&auto=format\&n=o8SjL5pXsmHM0l9L\&q=85\&s=6bf6a70dfe76463c37649156de9205bb)
> 4. At the prompt, paste the script and press **Enter**.
>
>    ![Azure Cloud Shell ready at the Bash prompt](https://mintcdn.com/fireworksai/o8SjL5pXsmHM0l9L/images/nexus/foundry/cloud-shell-prompt.jpg?fit=max\&auto=format\&n=o8SjL5pXsmHM0l9L\&q=85\&s=70816bec29c57aea3d3bd12e338c926a)
> 5. The commands print JSON as they run. The last two lines are the IDs you need in Step 5:
>
> ```text theme={null}
> Directory (tenant) ID: 11111111-2222-3333-4444-555555555555
> Application (client) ID: aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee
> ```
>
> If it prints `No Foundry resource named <name> in this subscription`, your resource is in another subscription. Run `az account set --subscription <subscription id>`, then paste the script again from the line that starts with `SCOPE=`.

> [tab] Option B: Azure portal
>
> **Create the app**
>
> 1. In the Nexus dialog, choose **Or create app in Azure portal**. It opens **App registrations → Register an application** in Microsoft Entra ID.
> 2. Enter the name **Fireworks Nexus**. Keep **Single tenant only** and leave **Redirect URI** empty. Choose **Register**.
>
>    ![Register an application with the name Fireworks Nexus and Single tenant only](https://mintcdn.com/fireworksai/o8SjL5pXsmHM0l9L/images/nexus/foundry/entra-register-app.jpg?fit=max\&auto=format\&n=o8SjL5pXsmHM0l9L\&q=85\&s=af2d4ccd306d37601bed9ccb20f4aeec)
> 3. On the app's **Overview** page, copy the **Application (client) ID** and the **Directory (tenant) ID**. You need both in Step 5.
>
>    ![App Overview page showing the Application (client) ID and Directory (tenant) ID](https://mintcdn.com/fireworksai/o8SjL5pXsmHM0l9L/images/nexus/foundry/entra-app-overview.jpg?fit=max\&auto=format\&n=o8SjL5pXsmHM0l9L\&q=85\&s=3323c6ad4ba6ccedd1acaba236f4b880)
>
> **Add the federated credential**
>
> 4. In the app's menu, choose **Manage → Certificates & secrets**, open the **Federated credentials** tab, and choose **Add credential**.
> 5. For **Federated credential scenario**, choose **Other issuer**.
>
>    ![Add a credential with the Other issuer scenario selected](https://mintcdn.com/fireworksai/o8SjL5pXsmHM0l9L/images/nexus/foundry/entra-add-credential.jpg?fit=max\&auto=format\&n=o8SjL5pXsmHM0l9L\&q=85\&s=a48b96b04f298be46aefef7edc0bb7e5)
> 6. Fill in the form with the values from **What it does** in Nexus, then choose **Add**:
>
>    * **Issuer**: `https://oidc.fireworks.ai`
>    * **Type**: **Explicit subject identifier**
>    * **Value**: `account:<your Nexus account ID>:nexus`, exactly as Nexus shows it
>    * **Name**: `fireworks-nexus`
>    * **Audience**: keep `api://AzureADTokenExchange`
>
>    ![Federated credential form filled in: issuer, explicit subject, name and audience](https://mintcdn.com/fireworksai/o8SjL5pXsmHM0l9L/images/nexus/foundry/entra-federated-credential-form.jpg?fit=max\&auto=format\&n=o8SjL5pXsmHM0l9L\&q=85\&s=367baeb5b81f214e69ca674658de1913)
>
> **Grant the two roles on your Foundry resource**
>
> 7. Open your Foundry resource in the Azure portal and choose **Access control (IAM) → Add → Add role assignment**.
> 8. On the **Role** tab, search for **Cognitive Services User**, select it and choose **Next**.
> 9. On the **Members** tab, keep **User, group, or service principal**, choose **Select members**, search for **Fireworks Nexus**, select it, and choose **Review + assign** twice.
> 10. Repeat steps 7 to 9 with the **Reader** role.
>
> Assign both roles on the Foundry resource itself, not on its resource group or subscription, so the app can reach nothing else.

## Step 5: Paste your IDs and verify

1. Back in Nexus, under **Paste your IDs**, enter the **Directory (tenant) ID** and the **Application (client) ID** from Step 4.
2. Choose **Continue**. Nexus now checks the whole path: it signs in to Microsoft Entra as your app, reads your resource's deployments through Azure Resource Manager, and sends one tiny test request to a deployment. This takes a few seconds.

   ![Directory (tenant) ID and Application (client) ID pasted, with Continue enabled](https://mintcdn.com/fireworksai/o8SjL5pXsmHM0l9L/images/nexus/foundry/nexus-paste-ids.jpg?fit=max\&auto=format\&n=o8SjL5pXsmHM0l9L\&q=85\&s=e39dfc64571ddf7eb251b43fd0705327)

If the check fails, the dialog shows Microsoft's reason. A federated credential created a moment ago can take a minute or two to start working: wait, then choose **Continue** again. Other errors are listed under [Troubleshooting](#troubleshooting).

## Step 6: Choose models

Nexus lists each model it can serve from your resource, with a deployment it found for it.

1. Tick each Nexus model that should run on your Foundry resource.
2. Check the deployment under each model. Where Nexus can't tell that a deployment runs that exact model, it shows the model the deployment runs in red, for example `runs claude-fable-5-2, not claude-opus-5-5`. Requests for that Nexus model will be answered by that deployment, so pick one that runs the model you expect.

   ![Choose models: each Nexus model with the deployment found for it](https://mintcdn.com/fireworksai/o8SjL5pXsmHM0l9L/images/nexus/foundry/nexus-choose-models.jpg?fit=max\&auto=format\&n=o8SjL5pXsmHM0l9L\&q=85\&s=5db9b0cba2ad6d05370ea41835c34653)
3. Where a model has more than one possible deployment, choose it from the drop-down.

   ![Deployment drop-down for GPT-6 Sol listing the resource's deployments](https://mintcdn.com/fireworksai/o8SjL5pXsmHM0l9L/images/nexus/foundry/nexus-deployment-dropdown.jpg?fit=max\&auto=format\&n=o8SjL5pXsmHM0l9L\&q=85\&s=9832e79fdbea3674fe7c64fb6f45b4bf)
4. Choose **Continue**. Nexus shows "Connecting…"; it can take up to a minute before requests use Foundry.

   ![Claude Opus 5.5 and GPT-6 Sol selected, ready to Continue](https://mintcdn.com/fireworksai/o8SjL5pXsmHM0l9L/images/nexus/foundry/nexus-models-selected.jpg?fit=max\&auto=format\&n=o8SjL5pXsmHM0l9L\&q=85\&s=a952aa8a23d3060fb92633bf388dd5d2)

When it is done, the **Microsoft Foundry** card shows your endpoint with a green dot and the models that use it.

![Connected Microsoft Foundry card listing the models that use Foundry and their deployments](https://mintcdn.com/fireworksai/o8SjL5pXsmHM0l9L/images/nexus/foundry/nexus-foundry-connected.jpg?fit=max\&auto=format\&n=o8SjL5pXsmHM0l9L\&q=85\&s=19f4aadc1e87ff7d4c36e82ff7893a90)

If the same model is also connected through [Amazon Bedrock](https://docs.fireworks.ai/nexus/provider-keys/bedrock.md), the dialog marks it **Moves to Foundry**: once connected, Nexus serves it from Foundry instead.

## Step 7: Call your models through Nexus

Nothing changes in your code. Call Nexus with your Nexus API key and the Nexus model ID, as you do today. Nexus sends the request to your Foundry deployment.

```bash theme={null}
curl https://api.fireworks.ai/inference/v1/chat/completions \
  -H "Authorization: Bearer $NEXUS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-opus-5-5",
    "max_tokens": 200,
    "messages": [{"role": "user", "content": "Say hello in five words."}]
  }'
```

The response's `model` field ends in `-foundry` when your Foundry deployment served it:

```json theme={null}
{
  "model": "claude-opus-5-5-foundry",
  "choices": [{"message": {"role": "assistant", "content": "Hello! Lovely to meet you."}, "finish_reason": "stop"}]
}
```

The same holds for the Anthropic Messages API (`/inference/v1/messages`), the OpenAI Responses API (`/inference/v1/responses`), streaming, tools and Claude Code through Nexus. When you route with `auto`, Nexus also uses your Foundry deployments whenever it picks one of the connected models.

Usage on these requests is billed by Microsoft to your Azure subscription. You can follow it in Foundry under **Monitor**, or in Azure **Cost Management** for the resource.

## Routing and failover

| Situation | What Nexus does |
| - | - |
| Request pinned to a Foundry model, and Nexus can't get an Azure token or Foundry returns an error | Returns the error. Nexus does not send a pinned request to a different model. |
| `auto` request, and the Foundry model is unavailable for the same reasons | Nexus Auto routes the turn to another model your account can use, either through another provider you've connected or a Fireworks model. |

To change this routing behavior, contact the Fireworks sales team.

## Manage, change models, or disconnect

Everything is on the **Microsoft Foundry** card under **Model Providers**.

* **Add a model**: choose **Add model**, tick the models to add, and choose **Add**. Only models not yet using Foundry are listed. Deploy the model in Foundry first ([Step 1](#step-1-prepare-your-foundry-resource-in-azure)).

  ![Add model dialog listing the models not yet using Foundry](https://mintcdn.com/fireworksai/o8SjL5pXsmHM0l9L/images/nexus/foundry/nexus-add-model.jpg?fit=max\&auto=format\&n=o8SjL5pXsmHM0l9L\&q=85\&s=293b49de199c808abf8baf9bc1226866)
* **Stop using Foundry for one model**: choose the **⋮** menu on that model's row and remove it. The model goes back to its own provider.
* **Disconnect Foundry**: choose the **⋮** menu on the card, then **Remove**, and confirm. Nexus stops using your Foundry resource within a minute, and every model goes back to its own provider.

  ![Microsoft Foundry card menu with Remove](https://mintcdn.com/fireworksai/o8SjL5pXsmHM0l9L/images/nexus/foundry/nexus-card-menu-remove.jpg?fit=max\&auto=format\&n=o8SjL5pXsmHM0l9L\&q=85\&s=bd3aa562a9b33e7a4776a72cbd0eafbb)

  ![Remove Microsoft Foundry Key confirmation dialog](https://mintcdn.com/fireworksai/o8SjL5pXsmHM0l9L/images/nexus/foundry/nexus-remove-confirm.jpg?fit=max\&auto=format\&n=o8SjL5pXsmHM0l9L\&q=85\&s=b24ecb8761f15bf0726afbcbceacb39a)
* **Revoke from Azure**: deleting the **Fireworks Nexus** app, its federated credential or its role assignment also stops access, but can take hours to take effect everywhere. Disconnecting in Nexus is immediate.
* **Reconnect** later by running Steps 2 to 6 again. If the app still exists in Azure, skip Step 4 and reuse its IDs.

## Troubleshooting

| What you see | Cause | Fix |
| - | - | - |
| "Use the endpoint ending in .services.ai.azure.com" | An Azure OpenAI (`.openai.azure.com`) or other URL was pasted | Copy the **API endpoint** from the **Foundry** tab of **Keys and Endpoint** ([Step 3](#step-3-enter-your-foundry-endpoint)). |
| Entra error `AADSTS70021` (no matching federated identity record) | The federated credential is missing, or was created a moment ago | Wait one or two minutes and choose **Continue** again. If it persists, check the credential exists on the app (Step 4). |
| Entra error `AADSTS700213` (subject doesn't match) | The credential's **Value** differs from your subject | Set it to `account:<your Nexus account ID>:nexus`, exactly as **What it does** shows it, with issuer `https://oidc.fireworks.ai`. |
| Entra error `AADSTS700212` (audience doesn't match) | The credential's audience was edited | Set the audience back to `api://AzureADTokenExchange`. |
| Entra error `AADSTS700016` or `AADSTS70025` | The client ID is wrong, the app is in another tenant, or it has no federated credential | Check both IDs on the app's **Overview** page, and that the credential is on that app. |
| "No Foundry resource named … was found", or "can't read the Azure subscription's resources" | The app lacks **Reader** on the resource, or the endpoint is wrong | Assign **Reader** on the Foundry resource to **Fireworks Nexus** (Step 4). |
| "The Foundry resource rejected the call" | The app lacks a role that can call the resource | Assign **Cognitive Services User** on the Foundry resource to **Fireworks Nexus**. |
| "No model deployments were found", or "This resource has no deployment Nexus can use" | No deployment exists, or none is Global Standard, Data Zone Standard or Standard | Deploy a supported model with one of those types (Step 1). |
| The response's `model` doesn't end in `-foundry` | The model is not connected to Foundry, or the change has not applied yet | Check the model is listed on the Foundry card; wait a minute after connecting. |
| Requests fail with an authorization error after working before | The app, its credential or a role was removed in Azure | Restore it, or remove Microsoft Foundry in Nexus and connect again. |

* Nexus runs its checks in order and stops at the first failure: `issuer_mint` (Fireworks token), `entra_exchange` (Entra sign-in), `arm_read` (list deployments), `foundry_access` (test request).
* Role assignments can take several minutes to apply in Azure.

## Reference

| Item | Value |
| - | - |
| Nexus console | [nexus.fireworks.ai](https://nexus.fireworks.ai) → **Model Providers** |
| Nexus API base URL | `https://api.fireworks.ai/inference/v1` |
| Foundry endpoint format | `https://<resource name>.services.ai.azure.com` |
| Federated credential issuer | `https://oidc.fireworks.ai` |
| Federated credential subject | `account:<your Nexus account ID>:nexus` |
| Federated credential audience | `api://AzureADTokenExchange` |
| Roles on the Foundry resource | **Cognitive Services User** and **Reader**, scoped to the resource |
| Supported deployment types | Global Standard, Data Zone Standard, Standard |
| Supported models | `claude-opus-5-5`, `claude-opus-5`, `claude-opus-4-8`, `claude-sonnet-5-5`, `claude-sonnet-5`, `claude-haiku-5-5`, `claude-fable-5-2`, `gpt-6.2-sol`, `gpt-6.1-sol`, `gpt-6-sol`, `gpt-6.2-astra`, `gpt-6-astra`, `gpt-6-luna` |
| What Nexus stores | Your endpoint, tenant ID and client ID, and which deployment each model uses. No secret. |

## Related documentation

* [Provider Keys](https://docs.fireworks.ai/nexus/provider-keys.md): connect Anthropic, OpenAI, and Amazon Bedrock
* [Amazon Bedrock Setup](https://docs.fireworks.ai/nexus/provider-keys/bedrock.md)
* [Nexus for Microsoft Foundry](https://docs.fireworks.ai/nexus/microsoft-foundry): connect harnesses directly to Fireworks models deployed in Foundry
